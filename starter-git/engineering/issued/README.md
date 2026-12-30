# Approved copies
People build, buy and test from these files, and from nothing else.

- Don't write here by hand. Approve the working copy in `documents/`, then run `python tools/kb.py issue documents/FILE.md`.
- Drawings, spreadsheets and other files that a document links to are copied into a folder with its number and revision. The check reports any that change afterwards.
- Each file is one revision. When a new one is issued for the same product release, the old one is marked replaced and stays here, because units were built to it. A change to a shared platform goes out in a new platform release.
- When only the permitted use changes, update the label on the working copy and issue it again. The content must be the same.
