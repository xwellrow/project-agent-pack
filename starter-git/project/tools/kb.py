#!/usr/bin/env python3
"""kb 1.6: find, check and issue documents without loading them all. Standard library only.

  kb.py find "words or an ID" [-n 5] [--in FOLDER]   ranked sections: path:line, size, status, date
  kb.py show PATH[:LINE] [--all]                     print one section, table row or function
  kb.py check                                        structure checks; exit 1 on any failure
  kb.py issue documents/FILE.md                      copy an approved document and the files it links to into issued/
  kb.py test                                         golden questions in evals/retrieval.jsonl

Add --with ../other-repo to find or show to include a sibling repo that belongs to the same project.
No good hit? Try once more in the notes' own words, then grep. Sizes are tokens, estimated as bytes / 4.
"""
import argparse, ast, datetime as dt, hashlib, json, math, os, re, shutil, subprocess, sys, unicodedata
from collections import Counter
from urllib.parse import unquote

SKIP_DIRS = {".git", ".obsidian", "archive", "node_modules", ".venv"}  # any folder with "template" in its name is skipped too
AUTOSAVE = "vault backup"  # automatic saves, not work: this is the Obsidian Git default, so change it to match your sync tool
RULES = ("AGENTS.md", "CLAUDE.md")  # the rules page: the first one found is checked. Add your AI agent's file name if it differs
BUDGET = {"rules": 1500, "STATE.md": 800}  # tokens
NOTE_WARN = 4000
STATE_MAX_LAG_DAYS = 7
INBOX_DAYS = 31  # how long something can wait in inbox/ before the check asks about it
ID = r"[A-Z]{1,4}\d?-[A-Z]{0,3}\d+"  # D-14, REQ-3, ABC-001
ROW = re.compile(r"\|\s*\**\[*[^|]*?" + ID + r"|\|\s*[*\[`]*[A-Z]{1,3}\d{1,3}[*\]`]*\s*\|")
SHOW_MAX = 1500  # tokens printed by show unless --all
# Function words and question filler. In technical notes "get" or "their" is rare, so BM25 would rate it highly.
STOP = set("""a about after again all almost already also although always am among an and another any anyone anything are
around as at away be became because become been before being below between both but by came can come could did do does doing
done down during each either else end even ever every everyone few for from further get gets getting give go goes going gone
got had has have having he her here hers him his how however i if in into is it its itself just keep kind know least less let
like likely lot made make many may maybe me might mine more most much must my need neither never no nobody nor not nothing now
of off often on once one only or other others our ours out over own per please put quite rather really same say see seem she
should since so some somebody someone something still stuff such sure take tell than that the their them then there these they
thing things this those though through to together too under until up upon us use used using very want was we well went were
what whatever when where whether which while who whose why will with within without would yet you your""".split())
STALE = re.compile(r"(superseded|replaced|reversed) by", re.I)
STATES = {"unconfirmed", "draft", "in review", "released", "replaced"}  # unconfirmed: already in use at setup, approval not known
NOBODY = re.compile(r"(?:(?:unknown|nobody|no ?one|none|n/?a|tbc|tbd|missing|not|to be)\b|<|\?|-+$)", re.I)  # not a person
HEADED = ("notes/", "records/", "documents/", "decisions/")  # folders whose pages need a header
USES = {"prototype", "qualification", "production", "use"}  # "use": nothing is built from it, such as a rule or a price list


def root():
    p = os.path.abspath(os.getcwd())
    while p != os.path.dirname(p):
        if any(os.path.exists(os.path.join(p, f)) for f in (".git", *RULES)):
            return p
        p = os.path.dirname(p)
    return os.getcwd()


def tok(s):
    return len(s.encode("utf-8")) // 4


def stem(w):
    """Light suffix stripping: rolls, rolled and rolling all become roll."""
    if len(w) < 4 or not w.isascii() or not w.isalpha():
        return w
    if w.endswith("ies") and len(w) > 4:
        w = w[:-3] + "y"
    elif w.endswith("es") and w[-3] in "sxz":
        w = w[:-2]
    elif w.endswith("s") and not w.endswith(("ss", "us", "is")):
        w = w[:-1]
    for suf in ("ing", "ed"):
        base = w[:-len(suf)]
        if w.endswith(suf) and len(base) > 2 and re.search("[aeiouy]", base):
            w = base[:-1] if len(base) > 3 and base[-1] == base[-2] and base[-1] not in "lsz" else base
            break
    if w.endswith("e") and len(w) > 3:
        w = w[:-1]
    if w.endswith("ll"):
        w = w[:-1]
    return w[:-1] + "i" if w.endswith("y") and len(w) > 3 else w


def words(s):
    # NFKD makes accented and plain spellings match, and both micro signs
    s = "".join(c for c in unicodedata.normalize("NFKD", s.lower()) if not unicodedata.combining(c))
    s = re.sub(r"['\u2019](s|d|t|re|ve|ll|m)\b", "", s)
    return [stem(w) for w in re.findall(r"[^\W_]+", s) if w not in STOP]


def notes(r, sub=None):
    base = os.path.join(r, sub) if sub else r
    for d, ds, fs in os.walk(base):
        ds[:] = sorted(x for x in ds if x not in SKIP_DIRS and "template" not in x.lower())
        for f in sorted(fs):
            if f.lower().endswith(".md") and ".excalidraw" not in f and inside(r, os.path.join(d, f)):
                yield os.path.relpath(os.path.join(d, f), r).replace(os.sep, "/")


def inside(r, p):
    """True for a real file whose resolved path is within the repo."""
    r, p = os.path.realpath(r), os.path.realpath(p)
    return os.path.isfile(p) and os.path.commonpath([r, p]) == r


def read(r, p):
    if not inside(r, os.path.join(r, p)):
        sys.exit(f"no such note in this repo: {p}")
    with open(os.path.join(r, p), encoding="utf-8", errors="replace") as h:
        return h.read()


def front(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    if not m:
        return {}, 0
    fm = {}
    for line in m.group(1).splitlines():
        k = re.match(r"([A-Za-z][\w-]*):\s*(.*)$", line)
        if k:
            v = k.group(2).split("  #")[0].strip()
            fm[k.group(1)] = "" if v.startswith("#") else v.strip('"')  # a bare # starts a comment, as in YAML
    return fm, m.group(0).count("\n")


def sections(text):
    """Yield (line, heading, body). Table rows that start with an ID are their own section."""
    fm, skip = front(text)
    head, start, buf, fence, title = "", skip + 1, [], "", False
    for n, line in enumerate(text.replace("\r\n", "\n").split("\n")[skip:], skip + 1):
        f = re.match(r"\s*(`{3,}|~{3,})", line)
        if f and not fence:
            fence = f.group(1)
        elif f and f.group(1).startswith(fence) and not line.strip().strip(fence[0]):
            fence = ""
        if not fence and re.match(r"#{1,4} ", line):
            if buf or title:
                yield start, head, "\n".join(buf) if "".join(buf).strip() else head if title else ""
            head, start, buf, title = line.lstrip("# ").strip(), n, [], line.startswith("# ")
        elif not fence and ROW.match(line):
            yield n, head, line
        else:
            buf.append(line)
    if buf or title:
        yield start, head, "\n".join(buf) if "".join(buf).strip() else head if title else ""


def code(r, p):
    """Yield (line, name, docstring) for a Python module and its top-level functions and classes."""
    try:
        with open(os.path.join(r, p), encoding="utf-8", errors="replace") as h:
            tree = ast.parse(h.read())
    except (SyntaxError, ValueError):
        return
    for n in [tree] + [x for x in tree.body if isinstance(x, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]:
        doc = ast.get_docstring(n)
        if doc:
            yield getattr(n, "lineno", 1), getattr(n, "name", os.path.basename(p)), doc


def corpus(r, sub=None, sibling=None):
    if sibling:
        other = os.path.join(r, sibling)
        if not os.path.isdir(other):
            sys.exit(f"no such folder: {sibling}")
        return corpus(r, sub) + [(sibling.rstrip("/") + "/" + d[0], *d[1:]) for d in corpus(other)]
    docs = []
    base = os.path.join(r, sub) if sub else r
    for d, ds, fs in os.walk(base):
        ds[:] = sorted(x for x in ds if x not in SKIP_DIRS and "template" not in x.lower())
        for f in sorted(fs):
            full = os.path.join(d, f)
            if f.endswith(".py") and inside(r, full):
                p = os.path.relpath(full, r).replace(os.sep, "/")
                for line, head, body in code(r, p):
                    c = Counter(words(body))
                    for w in words(head.replace("_", " ") + " " + os.path.splitext(f)[0].replace("_", " ")):
                        c[w] += 3
                    docs.append((p, line, head, body, {}, c, sum(c.values()) or 1))
    for p in notes(r, sub):
        t = read(r, p)
        fm, _ = front(t)
        name = os.path.splitext(os.path.basename(p))[0]
        meta = words(" ".join([name, fm.get("summary", ""), fm.get("aliases", ""), fm.get("type", "")]))
        if fm.get("type") == "document":
            if not p.startswith("issued/") and os.path.exists(os.path.join(r, issued_name(fm))):
                continue  # the issued copy of the same revision is the one to read
            meta += words(fm.get("title", "") + " " + fm.get("number", ""))
        for line, head, body in sections(t):
            c = Counter(words(body))
            for w in words(head):
                c[w] += 3
            for w in meta:
                c[w] += 2
            if c and body.strip():
                docs.append((p, line, head, body, fm, c, sum(c.values())))
    return docs


def stale(d):
    """A replaced or cut note, or a table row that says something replaced it."""
    return d[4].get("status", "").split()[:1] in (["replaced"], ["superseded"], ["cut"], ["archived"]) or (
        d[3].startswith("|") and "\n" not in d[3] and bool(STALE.search(d[3])))


def in_inbox(p):
    """Something nobody has placed or checked yet. inbox.md itself only explains the folder."""
    return "inbox" in p.split("/")[:-1] and not p.endswith("inbox/inbox.md")


def label(d):
    """What a reader must know before using a hit: is it approved, and for what?"""
    fm = d[4]
    if in_inbox(d[0]):
        return " [INBOX: not filed or checked yet]"
    if fm.get("type") == "document":
        rev, state = fm.get("revision", "?"), fm.get("state", "no state")
        if state == "released":
            return f" [rev {rev}, released for {fm.get('released-for', '?')}]"
        if state == "unconfirmed":
            return f" [rev {rev}, UNCONFIRMED: keep following a safety rule, but ask the owner before building from this]"
        return f" [rev {rev}, {state.upper()}: do not build from this]"
    if stale(d):
        return " [REPLACED]"
    return f" [{fm['status'].split()[0]}]" if fm.get("status") else ""


def issued_name(fm):
    return f"issued/{fm.get('number', '')}-{fm.get('revision', '')}.md"


def rank(docs, q, n):
    qs = set(words(q))
    ids = [re.compile(r"(?<![\w-])" + re.escape(i) + r"(?![\w-])") for i in re.findall(r"\b(?:" + ID + r"|[A-Z]{1,3}\d{1,3})\b", q)]
    if not docs or not qs:
        return []
    N, avg = len(docs), sum(d[6] for d in docs) / len(docs)
    df = {w: sum(1 for d in docs if w in d[5]) for w in qs}
    idf = {w: math.log(1 + (N - df[w] + .5) / (df[w] + .5)) for w in qs}
    hits = []
    for d in docs:
        s = sum(idf[w] * d[5][w] * 2.2 / (d[5][w] + 1.2 * (.25 + .75 * d[6] / avg)) for w in qs if d[5][w])
        if s:
            if stale(d) or in_inbox(d[0]) or (d[4].get("type") == "document" and d[4].get("state") != "released"):
                s *= .5
            if d[3].startswith("|") and any(i.search(d[3].split("|")[1]) for i in ids):
                s += 1000  # the row that defines an ID beats every row that cites it
            hits.append((s, d))
    hits.sort(key=lambda h: (-h[0], h[1][0], h[1][1]))
    seen, out = Counter(), []
    for s, d in hits:
        if seen[d[0]] < 2:
            seen[d[0]] += 1
            out.append(d)
        if len(out) == n:
            break
    return out


def workbook(r):
    p = os.path.join(r, "STATE.md")
    return front(read(r, "STATE.md"))[0].get("workbook", "") if os.path.exists(p) else ""


def find(r, q, n, sub, sibling):
    if sibling and workbook(os.path.join(r, sibling)) != workbook(r):
        print(f"note: this project is in the '{workbook(r)}' workbook and {sibling} is in '{workbook(os.path.join(r, sibling))}'. Never copy from a restricted workbook into an open one")
    hits = rank(corpus(r, sub, sibling), q, n)
    if not hits:
        sys.exit("no match; try other words for the same thing")
    for d in hits:
        p, line, head, body, fm = d[:5]
        flat = re.sub(r"\s+", " ", re.sub(r"[*`>\[\]|#]", " ", body)).strip()
        qs = set(words(q))
        at = next((m.start() for m in re.finditer(r"[^\W_]+", flat) if qs & set(words(m.group()))), 0)
        st = label(d)
        st += f" {fm['updated'][:10]}" if fm.get("updated") else ""
        print(f"{p}:{line}  ~{tok(body)}t{st}  {head[:60]}\n    {flat[max(0, at - 30):][:140]}")


def section(r, p, line):
    """The section that starts nearest above a line. Rows are yielded before the text around them, so sort."""
    s = [x for x in sorted(sections(read(r, p)), key=lambda x: x[0]) if x[0] <= line and x[2].strip()]
    return s[-1] if s else None


def show(r, ref, full=False, sibling=None):
    if sibling and ref.startswith(sibling.rstrip("/") + "/"):
        r, ref = os.path.join(r, sibling), ref[len(sibling.rstrip("/")) + 1:]
    m = re.match(r"(.+?\.py):(\d+)$", ref)
    if m:
        lines, n = read(r, m.group(1)).splitlines(), int(m.group(2))
        ends = [x.end_lineno for x in ast.parse("\n".join(lines)).body if x.lineno <= n <= x.end_lineno]
        out = "\n".join(lines[n - 1:ends[0] if ends else n + 40])
        print(out if full or tok(out) <= SHOW_MAX else out[:SHOW_MAX * 4] + "\n... cut; --all prints the rest")
        return
    m = re.match(r"(.+?\.md)(?::(\d+))?$", ref, re.I)
    if not m:
        sys.exit("show needs PATH.md or PATH.md:LINE")
    p, line = m.group(1), m.group(2)
    s = section(r, p, int(line)) if line else (1, "", read(r, p))
    if not s:
        sys.exit(f"nothing at {ref}")
    fm = front(read(r, p))[0]
    props = " | ".join(f"{k}: {v}" for k, v in fm.items() if v and k not in ("type", "tags", "created"))
    out = (f"[{props}]\n" if props else "") + f"## {s[1]}\n{s[2]}" if line else s[2]
    if not full and tok(out) > SHOW_MAX:
        out = out.encode()[:SHOW_MAX * 4].decode("utf-8", "ignore") + f"\n... cut at {SHOW_MAX} of ~{tok(out)} tokens; --all prints the rest"
    print(out)


def git(r, *a):
    try:
        return subprocess.run(["git", "-C", r, *a], capture_output=True, text=True).stdout.strip()
    except OSError:
        return ""


def body(text):
    """A document without its labels, to tell a change of label from a change of content."""
    return text[re.match(r"---\r?\n.*?\r?\n---\r?\n", text, re.S).end():].strip() if front(text)[1] else text.strip()


LINK = re.compile(r"(\]\()(<[^>]+>|[^)\s]+)((?:\s+\"[^\"]*\")?\))|(\[\[)([^\]|#]+)((?:[|#][^\]]*)?\]\])")


def linked(r, p, text):
    """Files in this project, other than pages, that a document links to: {target as written: path}. A path is None if the file isn't there."""
    out = {}
    for m in LINK.finditer(text):
        raw = m.group(2) or m.group(5)
        t = unquote(raw.strip("<>").split("#")[0].strip())
        ext = os.path.splitext(t)[1].lower()
        if not t or re.match(r"[a-z][a-z0-9+.-]*:", t, re.I) or ext in ("", ".md") or (m.group(5) and not re.fullmatch(r"\.[a-z][a-z0-9]{0,7}", ext)):
            continue
        here = [os.path.normpath(os.path.join(os.path.dirname(p), t)), os.path.normpath(t)]
        out[raw] = next((h.replace(os.sep, "/") for h in here if inside(r, os.path.join(r, h))), None)
    return out


def digest(path):
    """A file's fingerprint. Line endings in text files are ignored, because Git can change them."""
    with open(path, "rb") as h:
        b = h.read()
    return hashlib.sha256(b if b"\0" in b[:8000] else b.replace(b"\r\n", b"\n")).hexdigest()[:16]


def as_issued(r, p, text, fm):
    """The text an issued copy should have: links to files point at the approved copies kept beside it."""
    files, d = linked(r, p, text), f"{fm.get('number', '')}-{fm.get('revision', '')}"

    def move(m):
        raw = m.group(2) or m.group(5)
        if not files.get(raw):
            t = unquote((m.group(2) or "").strip("<>").split("#")[0])
            if t.lower().endswith(".md") and not re.match(r"[a-z][a-z0-9+.-]*:|/", t, re.I):  # another page: aim the link from issued/
                at = os.path.normpath(os.path.join(os.path.dirname(p), t))
                new = os.path.relpath(at, "issued").replace(os.sep, "/") + raw.strip("<>")[len((m.group(2) or "").strip("<>").split("#")[0]):]
                return m.group(1) + (f"<{new}>" if " " in new else new) + m.group(3)
            return m.group(0)
        new = f"{d}/{os.path.basename(files[raw])}"
        return m.group(1) + (f"<{new}>" if " " in new else new) + m.group(3) if m.group(2) else m.group(4) + "issued/" + new + m.group(6)
    return LINK.sub(move, text)


def approval_gaps(fm):
    """What stops a document counting as approved."""
    gaps = [f"missing {k}" for k in ("number", "revision", "released-for", "written-by", "approved-by", "approved-on") if not fm.get(k)]
    if fm.get("released-for") and fm["released-for"] not in USES:
        gaps.append(f"released-for is '{fm['released-for']}'; use one of {', '.join(sorted(USES))}")
    for k in ("written-by", "approved-by"):
        if NOBODY.match(fm.get(k, "")):
            gaps.append(f"{k} is '{fm[k]}', which is not a person")
    if fm.get("approved-by") and fm["approved-by"].lower() == fm.get("written-by", "").lower():
        gaps.append("approved by its author")
    if fm.get("approved-on"):
        try:
            if dt.date.fromisoformat(fm["approved-on"]) > dt.date.today():
                gaps.append("approved-on is in the future")
        except ValueError:
            gaps.append(f"approved-on is '{fm['approved-on']}', which is not a date (YYYY-MM-DD)")
    return gaps


def library(r):
    """Every numbered document here: {number: [(path, labels, text), ...]}, working and issued copies. 0000-* are blank templates."""
    docs = {}
    for p in notes(r):
        if not os.path.basename(p).startswith("0000-"):
            t = read(r, p)
            fm = front(t)[0]
            if fm.get("type") == "document":
                docs.setdefault(fm.get("number", ""), []).append((p, fm, t))
    return docs


def check_documents(r, docs):
    """Returns failures, and documents somebody still has to confirm."""
    bad, todo = [], []
    for no, copies in docs.items():
        work = [c for c in copies if not c[0].startswith("issued/")]
        out = [c for c in copies if c[0].startswith("issued/")]
        if len(work) > 1 and no:
            bad.append(f"{work[1][0]}: number {no} is also used by {work[0][0]}")
        for p, fm, t in copies:
            state = fm.get("state", "")
            if not no:
                bad.append(f"{p}: document has no number")
            if state not in STATES:
                bad.append(f"{p}: state is '{state}'; use one of {', '.join(sorted(STATES))}")
            if state == "released" and approval_gaps(fm):
                bad.append(f"{p}: released, but {'; '.join(approval_gaps(fm))}")
            if state == "unconfirmed":
                todo.append(f"{p}: in use, but nobody has shown that the right person approved it")
        for p, fm, t in work:
            rev, same = fm.get("revision"), [c for c in out if c[1].get("revision") == fm.get("revision")]
            if same:
                was = prints(same[0][1])
                moved = sorted(os.path.basename(f) for f in linked(r, p, t).values() if f and was.get(os.path.basename(f)) != digest(os.path.join(r, f)))
                if body(same[0][2]) != body(as_issued(r, p, t, fm)):
                    bad.append(f"{p}: changed since revision {rev} was issued; raise a new revision")
                elif moved:
                    bad.append(f"{p}: {', '.join(moved)} changed since revision {rev} was issued; raise a new revision")
            elif fm.get("state") == "released":
                bad.append(f"{p}: released but not issued; run: python tools/kb.py issue \"{p}\"")
        live = {}
        for p, fm, t in out:
            for name, was in prints(fm).items():
                f = os.path.join(r, "issued", f"{fm.get('number')}-{fm.get('revision')}", name)
                if not os.path.isfile(f) or digest(f) != was:
                    bad.append(f"{p}: the approved copy of {name} is missing or was edited; restore it from Git")
            if fm.get("state") == "released":
                k = (fm.get("applies-to", ""), fm.get("released-for", ""))
                if k in live:
                    bad.append(f"{p}: {live[k]} is also released for the same use and product release; mark the old one replaced")
                live[k] = p
            elif fm.get("state") != "replaced":
                bad.append(f"{p}: only approved copies belong in issued/")
    return bad, todo


def prints(fm):
    """The fingerprints stored in an issued copy: {file name: digest}."""
    return dict(x.strip().rsplit("=", 1) for x in fm.get("files", "").split(";") if "=" in x)


def table(text, heading):
    """Rows of the first table under a heading, as dicts keyed by lower-case column name."""
    m = re.search(rf"^## {heading}[^\n]*\n(.*?)(?=^## |\Z)", text.replace("\r\n", "\n"), re.S | re.M)
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (m.group(1).splitlines() if m else []) if l.strip().startswith("|")]
    rows = [x for x in rows if not set("".join(x)) <= set("-: ")] if rows else []
    return [dict(zip([h.lower() for h in rows[0]], x)) for x in rows[1:] if x and x[0]] if rows else []


def mismatch(x, copies):
    """What a document really is, if a review pack's row says something else. Empty when they agree."""
    want = (x.get("revision"), x.get("state", "").lower())
    use = x.get("released for", "").lower()
    for _, fm, _ in copies:
        if (fm.get("revision"), fm.get("state")) == want and (want[1] != "released" or not use or use == fm.get("released-for")):
            return ""
    return "; ".join(sorted({" ".join(v for v in (f.get("revision"), f.get("state"), f.get("released-for") if f.get("state") == "released" else "") if v) for _, f, _ in copies})) or "nothing with that number"


def library_at(r, tag):
    """The numbered documents as they were when a review pack was frozen."""
    docs = {}
    for ref in git(r, "-c", "core.quotepath=off", "grep", "-l", "^type: document", tag, "--", "*.md").splitlines():
        p = ref[len(tag) + 1:]
        t = git(r, "show", f"{tag}:{p}")
        fm = front(t + "\n")[0]
        if fm.get("type") == "document" and not os.path.basename(p).startswith("0000-"):
            docs.setdefault(fm.get("number", ""), []).append((p, fm, t))
    return docs


def check_reviews(r, pages, docs):
    """Review packs and platform releases. Returns failures, and what an open pack still needs."""
    bad, todo, others = [], [], {"": (r, docs)}
    is_git = bool(git(r, "rev-parse", "--git-dir"))
    for p, fm, text in pages:
        if fm.get("type") == "release":
            if fm.get("state") == "released":
                gaps = [k for k in ("approved-by", "approved-on") if not fm.get(k) or NOBODY.match(fm[k])]
                if gaps:
                    todo.append(f"{p}: released, but its {' and '.join(gaps)} must be filled in")
                for row in table(text, "Contains"):
                    no, rev = row.get("number", "").strip("[]"), row.get("revision", "")
                    if any(f == f"issued/{no}-{rev}.md" for f, _, _ in docs.get(no, [])):
                        continue
                    if any(d.get("state") == "unconfirmed" and d.get("revision") == rev for _, d, _ in docs.get(no, [])):
                        todo.append(f"{p}: contains {no} revision {rev}, which is unconfirmed")
                    else:
                        bad.append(f"{p}: contains {no} revision {rev}, which was never issued")
            continue
        status, tag = fm.get("status", ""), fm.get("tag", "")
        if status not in ("open", "frozen"):
            bad.append(f"{p}: review pack status is '{status}'; use open or frozen")
            continue
        blank = [k for k in ("date", "chair") if not fm.get(k) or NOBODY.match(fm[k]) or fm[k].startswith("YYYY")]
        if blank:
            (bad if status == "frozen" else todo).append(f"{p}: the review has no {' or '.join(blank)}")
        rows = table(text, "Documents")
        for name in {x.get("project", "") for x in rows} - set(others):
            o = os.path.join(r, "..", name)
            others[name] = (o, library(o)) if os.path.isdir(o) else (o, None)
        if status == "frozen":
            if not tag:
                bad.append(f"{p}: frozen without a tag, so the files behind it can still change")
            elif not is_git:
                todo.append(f"{p}: not a Git project, so the tag can't be checked")
            for name in sorted({x.get("project", "") for x in rows} | {""}):
                if tag and is_git and others[name][1] is not None and not git(others[name][0], "tag", "-l", tag):
                    bad.append(f"{p}: tag '{tag}' does not exist in {name or 'this project'}")
                elif tag and is_git and others[name][1] is not None:
                    then = library_at(others[name][0], tag)
                    for x in rows:
                        no = x.get("number", "").strip("[]")
                        if x.get("project", "") == name and x.get("state", "").strip("- "):
                            fault = mismatch(x, then.get(no, []))
                            if fault:
                                bad.append(f"{p}: frozen with {no} as {x.get('revision')} {x.get('state')}, but the tag holds {fault}")
            continue
        for x in rows:
            no, name, need = x.get("number", "").strip("[]"), x.get("project", ""), x.get("needed", "").lower()
            lib, where = others[name][1], f" in {name}" if name else ""
            if lib is None:
                todo.append(f"{p}: {no} is in {name}, which isn't here; check it there")
            elif no not in lib:
                todo.append(f"{p}: {no} is not written yet{where}")
            else:
                fault = mismatch(x, lib[no])
                if fault:
                    bad.append(f"{p}: lists {no} as {' '.join(v for v in (x.get('revision'), x.get('state'), x.get('released for')) if v)}; it is now {fault}{where}")
                    continue
                hit = [c[1] for c in lib[no] if (c[1].get("revision"), c[1].get("state")) == (x.get("revision"), x.get("state", "").lower())]
                state, use = hit[0].get("state"), hit[0].get("released-for", "")
                if need == "for approval" and state not in ("in review", "released"):
                    todo.append(f"{p}: {no} must be in review before the pack is frozen, and is {state}")
                elif need == "updated" and state != "released":
                    todo.append(f"{p}: {no} must be approved already, and is {state}")
                elif state == "released" and use == "prototype" and fm.get("review") == "CDR":
                    todo.append(f"{p}: {no} is released for prototype only; ask the review to widen its use, or raise a new revision")
    return bad, todo


def issue(r, p):
    """Copy an approved document, and the files it links to, into issued/ and mark the revision it replaces."""
    p = os.path.relpath(os.path.join(r, p), r).replace(os.sep, "/")
    t = read(r, p)
    fm = front(t)[0]
    if fm.get("type") != "document" or p.startswith("issued/"):
        sys.exit("issue takes a working document, such as documents/FILE.md")
    gaps = approval_gaps(fm)
    if fm.get("state") != "released" or gaps:
        sys.exit(f"not approved: state is '{fm.get('state', '')}'" + (f"; {'; '.join(gaps)}" if gaps else ""))
    files = linked(r, p, t)
    lost = sorted(k for k, v in files.items() if not v)
    if lost:
        sys.exit(f"links to files that aren't in this project: {', '.join(lost)}")
    files = sorted(set(files.values()))
    names = [os.path.basename(f) for f in files]
    if len(set(n.lower() for n in names)) < len(names):
        sys.exit("two linked files have the same name; rename one, so the approved copies can sit together")
    if any(c in n for n in names for c in ";="):
        sys.exit("a linked file has ; or = in its name; rename it")
    now = {n: digest(os.path.join(r, f)) for n, f in zip(names, files)}
    out = as_issued(r, p, t, fm)
    new = os.path.join(r, issued_name(fm))
    if os.path.exists(new):
        old = read(r, issued_name(fm))
        if body(old) != body(out) or prints(front(old)[0]) != now:
            sys.exit(f"revision {fm['revision']} was issued with different content; raise a new revision")
    os.makedirs(os.path.dirname(new), exist_ok=True)
    for q, old, text in library(r).get(fm["number"], []):
        if q.startswith("issued/") and q != issued_name(fm) and old.get("state") == "released" and old.get("applies-to") == fm.get("applies-to"):
            with open(os.path.join(r, q), "w", encoding="utf-8", newline="") as h:
                h.write(re.sub(r"^state:.*$", "state: replaced", text, count=1, flags=re.M))
            print(f"{q}: marked replaced. Units already built to it keep it")
    if files:
        folder = new[:-3]
        os.makedirs(folder, exist_ok=True)
        for n, f in zip(names, files):
            shutil.copyfile(os.path.join(r, f), os.path.join(folder, n))
        out = re.sub(r"\A(---\r?\n.*?\r?\n)(---\r?\n)", lambda m: m.group(1) + "files: " + "; ".join(f"{n}={d}" for n, d in now.items()) + "\n" + m.group(2), out, count=1, flags=re.S)
    with open(new, "w", encoding="utf-8", newline="") as h:
        h.write(out)
    print(f"{issued_name(fm)}: issued for {fm['released-for']}" + (f", with {', '.join(names)}" if names else ""))
    web = len(set(re.findall(r"https?://[^\s)>\]]+", (re.search(r"^## Content[^\n]*\n(.*?)(?=^## |\Z)", t.replace("\r\n", "\n"), re.S | re.M) or [""])[0])))
    if web:
        print(f"note: its content links to {web} place{'s' if web > 1 else ''} outside this project. This tool can't protect those, so lock each file where it lives")


def check_inbox(r):
    """How many things are waiting in inbox/, and which have waited too long. Any kind of file counts."""
    waiting, today = [], dt.date.today()
    for d, ds, fs in os.walk(os.path.join(r, "inbox")):
        for f in sorted(fs):
            p = os.path.relpath(os.path.join(d, f), r).replace(os.sep, "/")
            if f.startswith(".") or not in_inbox(p):
                continue
            until = front(read(r, p))[0].get("keep-until", "") if f.lower().endswith(".md") and inside(r, os.path.join(r, p)) else ""
            if re.fullmatch(r"\d{4}-\d\d-\d\d", until) and until >= today.isoformat():
                continue
            added = git(r, "log", "--diff-filter=A", "--format=%as", "--", p).splitlines()
            since = dt.date.fromisoformat(added[-1]) if added else dt.date.fromtimestamp(os.path.getmtime(os.path.join(r, p)))
            waiting.append(((today - since).days, p))
    if not waiting:
        return []
    late = sorted((w for w in waiting if w[0] > INBOX_DAYS), reverse=True)
    out = [f"inbox: {len(waiting)} waiting for the next review"]
    return out + [f"{p}: in the inbox for {n} days. File it, delete it, or add a name and a 'keep-until:' date" for n, p in late]


def check(r):
    bad, warn, pages, todo = [], [], [], []
    rules = next((f for f in RULES if os.path.exists(os.path.join(r, f))), None)
    project = rules or os.path.exists(os.path.join(r, "STATE.md"))
    if not project:
        print("note: no STATE.md here, so the project checks are skipped")
    for f, cap in BUDGET.items() if project else ():
        f = (rules or RULES[0]) if f == "rules" else f
        p = os.path.join(r, f)
        if not os.path.exists(p):
            bad.append(f"{f} missing")
        elif tok(read(r, f)) > cap:
            bad.append(f"{f} is ~{tok(read(r, f))} tokens; budget {cap}")
    if os.path.exists(os.path.join(r, "STATE.md")):
        state = front(read(r, "STATE.md"))[0]
        for k in ("owner", "workbook"):
            if not state.get(k) or NOBODY.match(state[k]):  # a blank owner is honest, and needs a person
                (todo if k == "owner" else bad).append(f"STATE.md has no '{k}:'")
        m = re.search(r"^updated:\s*(\d{4}-\d\d-\d\d)", read(r, "STATE.md"), re.M)
        due = re.search(r"^review-by:\s*(\d{4}-\d\d-\d\d)", read(r, "STATE.md"), re.M)
        last = git(r, "log", "-1", "--invert-grep", f"--grep={AUTOSAVE}", "--format=%as")
        if not due:
            bad.append("STATE.md has no 'review-by:' date")
        elif due.group(1) < dt.date.today().isoformat():
            bad.append(f"STATE.md was due for review on {due.group(1)}")
        if not m:
            bad.append("STATE.md has no 'updated:' date")
        elif last and (dt.date.fromisoformat(last) - dt.date.fromisoformat(m.group(1))).days > STATE_MAX_LAG_DAYS:
            bad.append(f"STATE.md says {m.group(1)} but the last commit is {last}")
    bare = []
    for p in notes(r):
        t = read(r, p)
        fm, _ = front(t)
        if not fm and p.startswith(HEADED) and not os.path.basename(p).startswith(("0000-", "README")):
            if p.startswith("documents/"):
                bad.append(f"{p}: no labels, so nobody can tell whether it is approved")
            else:
                bare.append(p)
        if tok(t) > NOTE_WARN:
            warn.append(f"{p}: ~{tok(t)} tokens; read it by section")
        if fm.get("type") == "decision" and not re.search(r"^## Revisit if", t, re.M):
            bad.append(f"{p}: decision has no 'Revisit if'")
        if fm.get("type") in ("release", "review") and not os.path.basename(p).startswith("0000-"):
            pages.append((p, fm, t))
    docs = library(r)
    more, wait = check_reviews(r, pages, docs)
    wrong, confirm = check_documents(r, docs)
    bad, todo = bad + wrong + more, todo + confirm + wait + check_inbox(r)
    for b in bad:
        print("FAIL", b)
    for t in todo:
        print("todo", t)
    if bare:
        print(f"warn {len(bare)} page{'s have' if len(bare) > 1 else ' has'} no header, such as {bare[0]}")
    kinds = Counter(w.split(": ", 1)[1].split(" tokens")[0].lstrip("~0123456789") or "over size" for w in warn)
    for k, v in kinds.items():
        print("warn", v, "notes:", k)
    print("ok" if not bad else f"{len(bad)} failures")
    return 1 if bad else 0


def test(r, k=5):
    """Each case: q, path, contains, and optionally also: [[path, contains], ...] for other right answers."""
    path = os.path.join(r, "evals", "retrieval.jsonl")
    if not os.path.exists(path):
        sys.exit("no evals/retrieval.jsonl")
    docs, ok, n = corpus(r), 0, 0
    with open(path, encoding="utf-8") as h:
        lines = [x for x in enumerate(h, 1) if x[1].strip()]
    for i, line in lines:
        try:
            c = json.loads(line)
            q, want = c["q"], [(c["path"], c.get("contains", ""))] + [tuple(x) for x in c.get("also", [])]
        except (ValueError, KeyError, TypeError) as e:
            sys.exit(f"evals/retrieval.jsonl line {i}: {type(e).__name__} {e}")
        n += 1
        hits = rank(docs, q, k)
        # check what show would print, not only what was ranked
        got = any(h[0] == p and w.lower() in " ".join(section(r, h[0], h[1])[1:]).lower() for h in hits for p, w in want)
        ok += got
        if not got:
            print("MISS", q, "->", [f"{h[0]}:{h[1]}" for h in hits[:3]])
    print(f"{ok}/{n} found in the top {k}")
    return 0 if n and ok == n else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest="cmd", required=True)
    f = s.add_parser("find"); f.add_argument("q"); f.add_argument("-n", type=int, default=5); f.add_argument("--in", dest="sub"); f.add_argument("--with", dest="sib")
    w = s.add_parser("show"); w.add_argument("ref"); w.add_argument("--all", action="store_true"); w.add_argument("--with", dest="sib")
    s.add_parser("check"); s.add_parser("test")
    i = s.add_parser("issue"); i.add_argument("ref")
    o, r = a.parse_args(), root()
    if o.cmd == "find":
        find(r, o.q, o.n, o.sub, o.sib)
    elif o.cmd == "show":
        show(r, o.ref, o.all, o.sib)
    elif o.cmd == "issue":
        issue(r, o.ref)
    else:
        sys.exit(check(r) if o.cmd == "check" else test(r))
