# Templates

Most documents need only the header below. The other forms are for jobs where a missing line causes trouble. Copy them into any tool, and change one if it doesn't fit.

## Any document

Put this at the top of anything that has no form of its own here.

```
Title:
About:           the unit, product, platform, programme, portfolio or company
                 (in a personal workbook, the person)
How it changes:  record / controlled / generated / living
Question:        a label for searching: one of the eight below
Owner:
Date:            last changed, or for a record, when it happened
```

Before adding a document, look for one that already does the job, and update that instead.

## The eight questions

These are only labels for searching, so they never change where a page goes. A decision is "Why, and for whom?". Any other record is "What happened?". For everything else, take the first that fits.

| Question | The reader wants to know |
|---|---|
| Where are we? | Progress, plans, risks and what comes next |
| Why, and for whom? | The need, the market, the money, the choices made |
| What must it do? | What has to be true, and how that will be proved |
| What is it? | The thing itself: its shape, parts and code |
| How is it made and supported? | Getting it, building it, using it, keeping it working |
| What happened? | Anything that took place on a date |
| What do we know? | Understanding worth keeping after the project |
| How do we work? | Rules and agreements between people |

## Front page

Aim for half a page. The first block is what the summary shows. Set the review date four weeks ahead at most.

```
Project:
Workbook:      which group of people may see it, such as main
Portfolio:
Kind:          project / product / platform / programme / portfolio / company
Owner:         a person, chosen by people. Blank until then
Status:        active / waiting / paused / closed
Next action:   one thing, and whose it is
Updated:       YYYY-MM-DD
Review by:     YYYY-MM-DD
Depends on:    other projects, with the release if there is one
Stage:         explore / prove / develop / pilot / produce
               (a platform gives one for each release in use)
Next review:   the next gate or stage check, and its date

IN ONE LINE
What is going on, in plain words.

NOW
NEXT (three at most)
WAITING ON

Never anything from a restricted workbook, and never a list that only grows.
```

## Workbook access

One for each workbook. This is the list, not the lock, so set the same access in the tool.

```
Workbook:
Keeper:        who decides who gets in, and what may leave
What belongs here:
Agreement or rule that limits it:
Rules on where files are stored, and which accounts can be used:
What may leave, and who agrees:
Restricted only: who watches for clashes with the main workbook:
Last checked:

PEOPLE
Name | Role | Agreed by | From | Until
```

## Decision

Write one only when it limits later work. Smaller choices can stay as rows in a table. Once it is accepted, only the status and "replaced by" lines ever change.

```
Decision:      stated so a reader can tell whether later work follows it
Date:
Status:        proposed / accepted / replaced
Replaces:
Replaced by:
Affects:       other projects it limits

CONTEXT
OPTIONS (for, against, what rules it out)
WHY THIS ONE
REVISIT IF (a price, a result, a date: something you would notice)
```

## Rules for an AI agent

Keep it under 6,000 characters, so it fits most agents. Paste it into the agent's own instructions. It counts as controlled, so only the project's owner can approve a change. But it is the one page with no header, status or dates, because the agent reads all of it.

```
This project is: one or two sentences, and the question it answers.
Its owner is: the person who decides.

Working together
- Lead with the answer. Say when the numbers disagree with us.
- Say where each number came from: measured, published, derived, estimated,
  recalled or unknown. Never use an unknown one.
- The owner decides. Give options, the case against each, and what would change it.
- Check before claiming something works.

Finding things
- Picking this up: read the front page first.
- Other questions: search, then read one section. Open whole files only to edit.
- Before suggesting something, search the decisions. If it was ruled out,
  say so, and why.
- If two pages disagree, an approved document beats a draft.
  Otherwise the later date wins. Tell us about it.

Filing something new
- Don't look for a folder named after the type of document.
  If nobody will need it again, don't file it. Otherwise ask, in this order:
  1. Who is allowed to see it? If fewer people than this workbook, stop.
     It belongs in theirs. Tell the owner in private, and write nothing here.
  2. What is it about? Use the lowest level shared by everyone who needs it.
  3. How does it change? Take the first that fits. Says what happened, or came
     from outside: record. People or software act on it, and a wrong change
     could cause harm or waste: controlled. A tool rebuilds it from other
     pages: generated. Anything else: living.
  Then add the label for searching. Put the answers at the top.
- If 1, 2 or 3 has two answers, split it. If you can't answer 2 or 3 yet,
  leave it in the inbox. If you aren't sure about 1, ask, and don't put it
  anywhere.

The inbox
- Nothing in it has been checked. Never build from it or rely on it.
- When asked to review it, list every item with one suggestion and the reason:
  file it (where, and its label), add it to an existing page (which), keep it
  (whose, and until when), or delete it. Say if something may belong to a
  smaller group, without repeating what it says.
- Move or delete nothing until a person agrees.

Never
- Choose an owner, or settle who something belongs to. Leave it blank,
  say what you found, and ask a person.
- Build, buy or test from a draft. If a draft is the only safety instruction
  there is, keep following it and get it checked today.
- Edit raw data, a record or a frozen review pack. Add a correction.
- Change an accepted decision or a released document. Start a new one,
  and leave approval to a person.
- Move content to a project with a different owner.
- Copy anything from another workbook, or mention that it exists.
  Work in one workbook at a time.

Before finishing
- Rewrite the front page if anything on it changed.
```

## Who approves what

One table for the whole company. One person can hold several roles, but nobody approves their own work: if the approver wrote it, their deputy approves it. When an AI drafts something, the person who checks it and puts it in place is its author. If you work alone, leave a day between writing and approving.

| Decision | Approved by | Name | Deputy |
|---|---|---|---|
| Release for prototype | The project's owner | | |
| Release for qualification | The chair of the critical design review | | |
| Release for production | The engineering lead, once qualification has passed and the stage check says go | | |
| Release for use, such as rules and price lists | The owner of the subject | | |
| Any release of a shared platform's document | The platform's owner, even at a product's review | | |
| Accepting a decision | The project's owner. If it limits other projects, their owners too | | |
| Passing a gate | Its chair, who didn't write or build what is being reviewed. For ARL validation, the customer agrees too | | |
| Change request | Whoever approved the document last | | |
| Departure on one unit | The owner of the part, in writing on the build record | | |
| Requirement not met | The product's owner and the engineering lead, and the customer if it is in the contract | | |
| Interface change | The platform's owner and everyone using that release | | |
| Platform release | The platform's owner | | |
| Stage check | Whoever pays for the next stage | | |
| Who gets into a workbook, and what may leave it | Its keeper, within any agreement that limits it | | |
| Sending something outside the company | The project's owner, and the keeper if it comes from a restricted workbook | | |
| This table | The head of the company | | |

## External sharing list

Nobody outside sees a document unless a row here names it. Letters and reports written to that person don't need one.

```
Person and organisation:
Agreement, and date signed:
Document and revision:
Why they need it:
Approved by:
Sent on:
Return or delete by:
```

## Controlled document

Put this at the top of anything people or software act on, where a wrong change could cause harm or waste.

```
Number:        project prefix and next free number, never reused
Title:
Revision:      A, B, C
State:         draft / in review / released / replaced / unconfirmed
Released for:  prototype / qualification / production / use
Written by:
Approved by:   name and date, never the author
Confirm by:    if unconfirmed, the date its owner must decide
Applies to:    the product or platform release, or serial numbers
Made from:     the design or decision behind it, with its revision
Replaces:
Question:      a label for searching: one of the eight
What changed, and why:
```

## Platform release

```
Platform and release:
State:         in development / released / replaced
Stage:
Owner:
Approved by:   name and date
Replaces:

CONTAINS
Number | Title | Revision

SOFTWARE IN IT
HOW TO CONNECT TO IT (link to the interface document)
WHAT CHANGED, AND WHO HAS TO ACT
```

## Change request

```
Number:
Status:        proposed / approved / rejected / done
Raised by, and date:
What should change, and why:
Documents and revisions affected:
Releases and built units affected:
What to do about units already built:
Who has to agree, and their answers:
Cost and delay:
Approved by:   name and date
```

## Review pack

A list of documents, not copies of them. Once it is frozen, nobody edits it. "Needed" is one of four things: for approval (arrives in review, leaves approved), updated (approved earlier, brought up to date), draft (complete enough to discuss) or on file (a finished record).

```
Review:        SRR / PDR / CDR / MRR / IRR / TRR / delivery / ARL validation
Product and release:
Units or batch: build gates only
Date:          Freeze on:
Chair and reviewers:
Status:        open / frozen

DOCUMENTS
Number | Title | Project | Revision | State | Released for | Needed | Master copy

PLATFORM RELEASES USED
PAGES WITH NO NUMBER (plan, risks, decisions, test reports)
LEFT OUT, AND WHY

READY TO HOLD THE REVIEW?
Actions from the last gate, closed or with a date:
What has changed since the last gate:
Top risks:
Requirements not met, or with no result yet:
Margins against the performance or error budget:
Known defects, and what was decided (build gates only):

COULD A REVIEWER FIND AN ANSWER? (PDR and CDR)
Question | Yes, partly or no | What is missing
```

## Review record

Started when the pack is frozen.

```
Review and date:
Pack:          link to the frozen list
Result:        pass / pass with actions / repeat

COMMENTS
Number | Document and revision | Comment | Raised by | Answer | Closed on

ACTIONS AGREED (track progress in the project's action list, because this
record is never edited)
APPROVED
Number | Revision | Released for
```

## Stage check

The business decision. Keep it in the workbook that holds prices and costs.

```
Product:       Moving from / to:
Date:
Last gate, and its result:
Documents this stage needs:   have / missing / not needed, and why
Requirements without a passed test:
Open risks, and who accepts them:
Cost and price against the business case:
Decision:      go / go with conditions / stop
Decided by:
```

## Build record

One per serial number. It is a record, so add dated corrections and never edit it.

```
Product or part, and serial number:
Built to:      parts list and work instruction, with revisions
Contains:      part, revision or release, serial or batch number
Tests:         link to results, pass or fail
Departures from the design, and who allowed them:
Built by, checked by, date:
Shipped to:
Service history:
```
