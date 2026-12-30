# <Project>: rules for people and AI
**What this is:** <one or two sentences, and the question it answers>
**Owner:** <who decides>. Don't move content to a project with a different owner.
**Goes with:** <related projects and what each holds, or "nothing">

## Working together
- Lead with the answer. Disagree when the numbers do.
- Say where each number came from: measured, published, derived, estimated, recalled or unknown. Don't use an unknown one.
- The owner decides. Give options, the case against each, and what would change the choice.
- Check before claiming something works.

## Finding things
1. Picking the project up: read `STATE.md`.
2. Any other question: `python tools/kb.py find "words"`, then `python tools/kb.py show PATH:LINE`.
3. Open a whole file only to edit it. Never read raw data whole; query it with a script.
4. Before suggesting something, run `python tools/kb.py find "words" --in decisions`. If it was ruled out, say so, and why.
5. If two pages disagree, an approved document beats a draft. Otherwise the later date wins. Say so.

## Filing something new
Don't look for a folder named after the type of document. If nobody will need it again, don't file it. Otherwise answer these in order.
1. Who is allowed to see it? If fewer people than this workbook, stop: it belongs in theirs. Tell the owner in private, and write nothing about it here.
2. What is it about? Put it at the lowest level shared by everyone who needs it.
3. How does it change? First that fits: it says what happened, or came from outside (record, `records/`); people or software act on it, and a wrong change could cause harm or waste (controlled, `documents/`); a tool rebuilds it from other pages (generated, beside its source); anything else (living, `notes/`).
4. Which question does it answer? Only a label for searching. A decision: why, and for whom. Any other record: what happened. Otherwise, the first that fits: where are we, why and for whom, what must it do, what is it, how is it made and supported, what do we know, how do we work.

If 1, 2 or 3 has two answers, it does two jobs, so split it. If you can't answer 2 or 3 yet, leave it in `inbox/`. If you aren't sure about 1, ask, and don't put it anywhere.

## The inbox
- Nothing in `inbox/` has been checked. Never build from it or rely on it.
- When asked to review it, list every item with one suggestion and the reason: file it (where, and its label), add it to an existing page (which), keep it (whose, and until when), or delete it. Say if something may belong to a smaller group, without repeating what it says.
- Move or delete nothing until a person agrees. Then file it, add its header and links, and take it out of `inbox/`.

## Never
- Choose an owner, or settle who something belongs to. Leave it blank, say what you found, and ask a person.
- Build, buy or test from a draft. Approved copies are in `issued/`. If a draft is the only safety instruction there is, keep following it and get it checked today.
- Edit a record, a frozen review pack or raw data. Add a correction.
- Change a released document or an accepted decision in place. Start a new revision or decision, and leave approval to a person.
- Copy anything from another workbook, or mention that it exists. Work in one workbook at a time.
- <hard rule for this project, and why>

## Where things go
- <any folder of your own>: <what>

## Before you finish
- Rewrite `STATE.md` if anything in it changed, including its dates.
- Git: <push straight to main | ask first>.
