#!/usr/bin/env python3
"""Build SUMMARY.md and WHERE-USED.md for one workbook. Standard library only.

  python build.py            read ../*/STATE.md and every build record, then write both pages

A workbook is one folder of projects that the same group of people may see. ACCESS.md, beside this script,
gives its name. If any project beside this folder says it belongs to another workbook, nothing is written.
"""
import datetime as dt, glob, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = "Built by `build.py`. Don't edit: change the source page, then run the script.\n\n"


def labels(path):
    with open(path, encoding="utf-8", errors="replace") as h:
        text = h.read()
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    fm = {}
    for line in m.group(1).splitlines() if m else []:
        k = re.match(r"([A-Za-z][\w-]*):\s*(.*)$", line)
        if k:
            v = k.group(2).split("  #")[0].strip()
            fm[k.group(1)] = "" if v.startswith("#") else v.strip('"')
    return fm, text


def row(*cells):
    return "| " + " | ".join(str(c or "").replace("|", "/") for c in cells) + " |\n"


def main():
    access = os.path.join(HERE, "ACCESS.md")
    mine = labels(access)[0].get("workbook", "") if os.path.exists(access) else ""
    if not mine or mine.startswith("<"):
        sys.exit("stopped: ACCESS.md must name this workbook, so that nothing from another one gets in")
    fronts = [(p, labels(p)[0]) for p in sorted(glob.glob(os.path.join(HERE, "..", "*", "STATE.md")))]
    wrong = [(os.path.basename(os.path.dirname(p)), fm.get("workbook") or "no workbook") for p, fm in fronts if fm.get("workbook") != mine]
    if wrong:
        sys.exit(f"stopped, and wrote nothing: this workbook is '{mine}', but " + "; ".join(f"{n} says '{w}'" for n, w in wrong)
                 + ". Move the folder to its own workbook, or correct its STATE.md")
    today, groups, uses, units = dt.date.today().isoformat(), defaultdict(list), defaultdict(set), []
    for path, fm in fronts:
        name = fm.get("project") or os.path.basename(os.path.dirname(path))
        groups[fm.get("portfolio") or "No portfolio"].append((fm.get("review-by") or "none", name, fm))
        for d in fm.get("depends-on", "").strip("[]").split(","):
            if d.strip():
                uses[d.strip()].add(name)
        for rec in sorted(glob.glob(os.path.join(os.path.dirname(path), "**", "*.md"), recursive=True)):
            if os.path.basename(rec).startswith("0000-"):
                continue
            unit, text = labels(rec)
            if unit.get("type") == "build-record":
                part = re.search(r"^## Key parts[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
                for line in part.group(1).splitlines() if part else []:
                    c = [x.strip() for x in line.strip().strip("|").split("|")]
                    if line.startswith("|") and len(c) >= 3 and c[0] not in ("", "Part") and not set(c[0]) <= set("-: "):
                        units.append((c[0], c[1], c[2], f"{unit.get('product', '')} {unit.get('serial', '')}".strip()))
    out = f"# Summary of the {mine} workbook\n" + NOTE
    for g in sorted(groups):
        out += f"## {g}\n" + row("Project", "Kind", "Stage", "Status", "Next action", "Owner", "Next review", "Look again by") + "|---" * 8 + "|\n"
        for due, name, fm in sorted(groups[g], key=lambda x: x[:2]):
            late = " **overdue**" if due < today and fm.get("status") not in ("closed", "paused") else ""
            out += row(name, fm.get("kind"), fm.get("stage"), fm.get("status"), fm.get("next-action"), fm.get("owner"), fm.get("next-review"), due + late)
        out += "\n"
    used = "# Where each release and part is used\n" + NOTE + "## Releases\n" + row("Uses", "Used by") + "|---|---|\n"
    used += "".join(row(k, ", ".join(sorted(v))) for k, v in sorted(uses.items()))
    used += "\n## Built units\n" + row("Part", "Revision or release", "Serial or batch", "Unit") + "|---" * 4 + "|\n" + "".join(row(*u) for u in sorted(units))
    for name, text in (("SUMMARY.md", out), ("WHERE-USED.md", used)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as h:
            h.write(text)
    print(f"{len(fronts)} projects, {len(uses)} releases or projects used, {len(units)} parts in built units")


if __name__ == "__main__":
    main()
