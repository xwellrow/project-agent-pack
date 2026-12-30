# Starter files

The Git version of the Project playbook: blank pages, a search and check tool, and a script that builds each workbook's summary. Nothing to install beyond Python 3.

| Folder | Copy it to | When |
|---|---|---|
| `project/` | Every project's own repo | Always. A small project needs only `STATE.md`, `AGENTS.md` and `inbox/` |
| `engineering/` | Each product and shared platform | When people or software act on your documents, and a wrong change could cause harm or waste |
| `summary/` | One small repo in each workbook | Once there are a few projects, or as soon as you have a restricted workbook |
| `company/` | One repo in the main workbook. Add `engineering/` too, because safety rules are controlled documents | Once |
| `restricted/` | A product's repo in the workbook that holds prices and costs | When you do a stage check |

## Setting up
1. Make one folder for the main workbook. Inside it, give each product, platform and programme its own folder and repo, side by side. The company gets one too. A portfolio needs one only if the group has work of its own.
2. Copy in the pages you need, fill in the parts in `<angle brackets>`, and delete the rest. A person chooses each owner. Until then it stays blank, and the check lists it as a to-do.
3. Fill in `company/who-approves-what.md` first. Releases depend on it.
4. In each project, run `python tools/kb.py check` and fix what it reports.
5. Set the monthly review to repeat in whichever AI agent or tool you use. It covers the inbox, anything past its review date, and who has access.

## Bringing in a repo you already have
Work on a copy. Check each page line by line for work that belongs in another workbook, then check the old versions and commit messages, because they come along with the repo. Pages that never mentioned restricted work can keep their history. Start the others afresh from their cleaned version. The playbook's Git page has all the steps.

## Restricted work
Each different group of people gets its own workbook: a separate parent folder, never inside the main one, with the same layout. Fill in `summary/ACCESS.md`, put the workbook's name in every `STATE.md`, and set the access on each repo where it is hosted. That setting is the real lock, not the name.

- Restricted pages can link to open ones. Open pages never mention restricted ones.
- Open one workbook at a time in an AI agent.
- To bring something out, approve it inside first. The keeper agrees, and a person copies in the approved revision by hand. Give the copy the next number in the open project, and remove anything that points back.

## Filing something new
There is no list of document types to look up. `project/AGENTS.md` has three questions that place anything, and a fourth that labels it, and `project/notes/0000-any-document.md` is a header for anything without a form of its own.

If you can't place something yet, drop it in the project's `inbox/`. If you don't know the project either, use the company's. `inbox/inbox.md` says what can't wait there, and how the review works.

## The tool
Run these from the project's folder.

| Command | What it does |
|---|---|
| `python tools/kb.py find "words"` | Lists matching sections. Shows whether each document is approved, and for what |
| `python tools/kb.py show "PATH:LINE"` | Prints one section |
| `python tools/kb.py issue "documents/FILE.md"` | Copies an approved document and the files it links to into `issued/`, and marks the revision it replaces |
| `python tools/kb.py check` | `FAIL` is something wrong. `todo` is something an open review still needs, a blank owner, a document nobody has confirmed, or something waiting in the inbox |

`python build.py`, run in `summary/`, writes the one-page summary and the list of where each release and part is used. It covers one workbook, and stops if a project beside it says it belongs to another.

## Releasing a document
1. Write it in `documents/`. Set its state to `in review`, and ask the person named in `who-approves-what.md`.
2. Once approved, fill in the state, use, both names and the date. The tool can tell that a name is missing, but not that the approval really happened.
3. Run `issue`. People work from the copies in `issued/`.
4. For the next revision, change the letter in `documents/`, set the state back to `draft` and clear the approval. The approved copy stays where it is.

## Holding a review
1. Copy the review pack, choose its tag name, and list what a reviewer needs. The playbook's review page says how finished each kind of thing should be.
2. Run `check` until the `todo` lines are gone or explained.
3. Set the pack to `frozen`, commit, then tag this project and every other project listed, for example `git tag product-pdr`.
4. Write comments, results and actions in the review record, not in the pack.
