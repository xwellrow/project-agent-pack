# Git

Each project is its own folder of plain files, with its own history. A small tool searches and checks it, and a script builds the summary. The starter files hold the blank pages, the tool and the script.

## Where each part lives

A workbook is one parent folder. Inside it, keep the projects side by side, each as its own Git repo.

| Part | Place |
|---|---|
| Main workbook | One parent folder |
| Each restricted workbook | A parent folder of its own, never inside another workbook's |
| Summary | A small repo in each workbook, with `build.py`, which reads every front page and build record, and `ACCESS.md`, which says who can get in |
| Company | One repo in the main workbook: rules, `who-approves-what.md`, `external-sharing.md` |
| Each product, platform and programme | A repo each |

Git opens a whole repo or none of it, so the lock is the access set on each repo where it is hosted. Give every repo in a workbook the same group of people. The workbook's name in each front page is only a safety check: `build.py` stops if a project beside it belongs to another workbook.

Inside each project, the folder follows from how the page changes, not from what kind of document it is:

| How it changes | Folder |
|---|---|
| Living | `notes/`, or folders of your own. Status goes in `STATE.md` only |
| Controlled | `documents/` for the working copy, `issued/` for approved copies |
| Record | `records/` |
| Generated | Beside the page it is built from |

The rest are pages the tool reads, so they need fixed places:

| Page | Place |
|---|---|
| Front page | `STATE.md` |
| Rules for people and AI | `AGENTS.md`, which most AI agents read |
| Decisions | `decisions/` |
| Platform releases | `releases/` |
| Review packs and their records | `reviews/` |
| Change requests | `changes/` |

Other places:

- **Inbox:** `inbox/` in each project. If you don't know the project yet, use the company's. A restricted workbook uses its own.
- **Actions:** one list, in `notes/actions.md`.
- **Code:** `src/`, or a repo of its own. Tag each release.
- **Large files:** a shared drive or storage service with the same access as the workbook. Keep a short page here saying what each file is, where it is and whether it is backed up.
- **Safety rules:** `documents/` and `issued/` in the company repo, as in any other project.
- **Portfolios:** a repo only if the group has work of its own.

## Bringing in a repo you already have

Work on a copy, and leave the original alone until the copy passes.

1.  **Check each page line by line** for work that belongs in another workbook. A word search misses some.
2.  **Check the old versions and commit messages too.** They come along with the repo, even for pages that were moved out long ago.
3.  **Keep the history** of pages that never mentioned restricted work. Start any other page afresh from its cleaned version. Its full history stays in the original.
4.  **Keep your subject folders.** Move only records and controlled documents.
5.  **Don't label every page by hand.** If each page already has a type, one table in the README can say how each type changes and which question it answers.
6.  **Leave the front page and rules page out** of any table that lists every note.
7.  **Test it.** Ask the same search questions before and after, and check that every old link still works.

## Releasing a document

1.  Write it in `documents/`, and set its state to in review.
2.  Once it is approved, fill in the state, the use, both names and the date.
3.  Run `python tools/kb.py issue documents/FILE.md`. The tool copies it to `issued/`, with every drawing or spreadsheet in the project that it links to, and marks the revision it replaces.
4.  For the next revision, change the letter in `documents/` and set the state back to draft. The approved copy stays where it is.

## Freezing a review pack

1.  Choose the tag name and write it in the pack.
2.  Set the pack to frozen, and commit.
3.  Add the tag to this project and to every other project in the list.

## What the tool does

| Command | What it does |
|---|---|
| `find` | Lists matching sections. Shows whether each document is approved, and puts drafts below approved copies |
| `show` | Prints one section |
| `issue` | Copies an approved document and the files it links to into `issued/`. Refuses one with no approver, no date, or its author as the approver |
| `check` | Reports what is wrong, and what an open review pack still needs |

The check reports:

- a front page past its review date, or with no owner or workbook
- a decision with no "revisit if"
- a page with no header, or a number used twice
- an approved document or linked file that has changed since
- a document in use that nobody has confirmed
- how many things are waiting in the inbox, and any that have been there over a month
- a review pack, open or frozen, that doesn't match its documents. It also reads the other projects named in the pack.

## With an AI agent

Open one workbook at a time, so nothing can be carried across. Put the front page in front of the agent at the start of every session, and have it rewrite the page before it finishes. The starter files do the first part for Claude Code, which finds the rules through a one-line CLAUDE.md.

## Limits

- The checks only run when someone runs them.
- Nothing stops a person editing a file directly. The check reports it afterwards.
- The tool can tell that a name or date is missing, but not that the approval really happened.
- It can't protect a file kept outside the project. Lock that where it lives.
- It can't tell whether an open page gives restricted work away. The keeper has to search for that.
- The tool has been tested on Linux only.
