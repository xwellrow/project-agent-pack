---
type: document
number: ABC-000          # project prefix and next free number; never reused
title:
revision: A
state: draft             # draft | in review | released | replaced, or unconfirmed: in use, but nobody can show that the right person approved it
released-for:            # prototype | qualification | production | use (nothing is built from it)
written-by:
approved-by:             # a named person, never the author
approved-on:             # YYYY-MM-DD
confirm-by:              # only if unconfirmed: the date its owner must approve it or withdraw it
applies-to:              # the product or platform release it is for
made-from:               # the design or decision behind it, with its revision
replaces:
question:                # a label for searching: which of the eight it answers
---
# <Number and title>
<!-- The working copy. Same job and reader: new revision here. Different job or reader: new document, linked in made-from. -->
## Content
<!-- Link to any drawing or spreadsheet in this project, and `issue` copies and locks it with this page.
     Or link to the master in the drawing vault, parts system or quality system, and lock it there. -->
## What changed in this revision, and why
