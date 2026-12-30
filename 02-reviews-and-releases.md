# Reviews and releases

A controlled document keeps one number for its whole life. Only its labels change: its revision, its state and what it is released for.

## The three labels

| Label | Values | Rule |
|---|---|---|
| Revision | A, B, C | A new one whenever approved content changes |
| State | Draft, in review, released, replaced or unconfirmed | Released means approved, by the person named in "Who approves what" and never by the author. Unconfirmed means it was in use before this system, and nobody can show that the right person approved it |
| Released for | Prototype, qualification, production, or use if nothing is built from it | Nobody builds, buys or tests beyond what it says |

A document is controlled if people or software act on it, and a wrong change could cause harm or waste. Judge it by the finished version, so a first draft is controlled too. Give it a number from its project's prefix, such as ABC-001, and never reuse the number.

## Approved copies stay apart from drafts

People work only from approved copies, kept in their own place. Revision A stays in use there while B is being written somewhere else.

**Approve the file itself,** not only the page about it. If the drawing or spreadsheet can still change afterwards, it isn't approved. Before approving a calculation, have someone other than its author check the sums.

One drawing of a subsystem, through PDR and CDR:

| When | The drawing | What is built |
|---|---|---|
| Prove, at first | Revision A, draft | Nothing |
| Prove, before PDR | Revision A, released for prototype | Test parts, built to A. Their results go to PDR |
| Develop, before CDR | Revision B, drafted and then in review | Nothing new |
| Develop, after CDR | Revision B, released for qualification | The first complete system, built to B |
| Pilot and Produce | Revision B, released for production | Production units, built to B |

- **When B is approved,** A is marked replaced for anything built from then on. Units already built to A keep it on their build record.
- **On a shared platform,** B goes out in a new platform release. A stays in use with the old release until each product moves over.
- **When two product releases are in use,** each can have its own approved revision. The "applies to" line says which is which.
- **When only the permitted use widens,** such as from qualification to production, change the label and issue the document again. The revision stays, because the content did not change.

**New revision or new document?** Make a revision when the document does the same job for the same reader. Make a new, linked document when either changes. A design note leads to a drawing, and a drawing to a work instruction.

## Documents already in use

When you set this up, some documents will be in use without a clear approval. Nobody ever approved them, or the approver, author or date is missing. Mark each one unconfirmed and keep it with the drafts. Never fill in a guess. Give its owner a date by which to approve it afresh or withdraw it. An older approval with nothing missing still counts. Until then:

- **Safety rules:** keep following them.
- **Anything people build, buy or test from:** ask the owner first.

If the only safety instruction for something is a draft, keep following it and get it checked the same day.

## Words that get mixed up

| What people say | What it is | Where you record it |
|---|---|---|
| Concept, design | How mature the product is | Stage, on the front page |
| Formal drawing | A separate document, made from the design | Its own number, linked to the design |
| Prototype | Something built to learn from: a part, a subsystem or a whole system | A build record, naming the revision it was built to |
| Release candidate | A revision waiting for approval | State: in review |
| Product | What all the documents belong to | The product or platform project |

## Change requests

A document changes only through a change request once a gate has approved it, or once it is released for qualification or production. Before that, a new revision is enough.

## The gates

A gate is a review that asks one question before the work goes further. Not every job needs all of them. Choose yours when you plan the work, combine small ones, and write down which you skipped and why.

- **Design gates** (SRR, PDR and CDR) belong to the product or platform, and happen once per design.
- **Build gates** (MRR, IRR, TRR and delivery) belong to a complete unit or a batch, and happen again for each one. A later unit skips the design gates unless the design has changed.
- **ARL validation** (adoption readiness level) belongs to the product, not to each unit, and comes last. It asks whether the customer can really put the product to use, not only whether it passed our own tests.

| Gate | The question | Prompts: can a reviewer see… |
|---|---|---|
| System requirements (SRR) | Do we agree what it must do? | what was asked for, and how each requirement traces back to it; how it will be used; how each point will be proved, and what counts as a pass; what is missing or undecided; what could go wrong |
| Preliminary design (PDR) | Can this design meet that? | how it works and fits together; proof that new or risky parts are ready enough, such as lab results; the main choices, and why; parts that are slow to get; the margins it must keep |
| Critical design (CDR) | Can it be built from this? | finished drawings, parts lists, interfaces and software design; how it will be tested; tests and analysis showing that the whole system should work; how each hazard is dealt with |
| Manufacturing readiness (MRR) | Can we get and make the parts? | approved drawings; suppliers who can work to the standard needed; critical parts, and when each will arrive; how parts will be made and inspected, with clear pass marks |
| Integration readiness (IRR) | Are the parts ready to put together? | parts tested, or on track; interfaces checked against their documents; people, tools and space ready; handling and safety rules; known defects, and what was decided |
| Test readiness (TRR) | Will we trust the results? | approved procedures and pass marks; equipment in calibration; exactly what is being tested; known defects, and what was decided |
| Delivery | Is it ready for the customer? | a result for every requirement; final documents and instructions; departures from the design; known limits |
| ARL validation | Can the customer put it to use? | results from the customer's own conditions, against the targets agreed at SRR; anything else that could stop them adopting it, such as price, supply, support or permits |

The prompts are there to jog your memory, not to be ticked off. Add, drop or reword them to suit the work.

**Every gate starts with three things:** actions from the last gate, closed or with a date; what has changed since; and the main risks now.

**When they fall.** SRR usually comes at the end of Explore, PDR at the end of Prove, and CDR partway through Develop. The build gates follow, starting with the first complete system.

**What goes in.** Anything a reviewer needs to answer that question, and nothing else.

**How finished it should be** depends on what the document is for:

| What the document is for | Draft by | Approved at |
|---|---|---|
| Says what must be true, how it will be proved, or what counts as a pass | Before SRR | SRR |
| Says how the work will be run | SRR | PDR |
| Says how the parts fit together | PDR | CDR, or PDR if another team designs to it |
| Defines what will be built, or plans how it will be tested | PDR | CDR |
| Tells people how to buy, make, assemble, test or use it | One gate earlier | The last gate before anyone uses it |
| Is code still being written | CDR | IRR, as a numbered release |
| Says what happened, what was decided or how things stand | – | Not approved, but up to date at every gate |

In a review pack, **for approval** means the document arrives in review and leaves approved. **Updated** means it was approved at an earlier gate and has been brought up to date.

**Already in use?** Then its last gate has passed, so get it approved now and don't wait for the next one. A calculation or script has to be as finished as the document that relies on it.

**Prototypes.** Parts and subsystems are usually built and tested in the lab before PDR, because the review needs their results. They need only the owner's release for prototype, and can skip the build gates. The first complete system is usually built after CDR, and goes through them. If whole units were built before CDR, treat those as prototypes too.

**Parts that are slow to get** may have to be ordered before CDR. Approve those few documents early, on their own, and write down the risk. Nobody buys from a draft.

## One source of truth

Each piece of evidence has one master copy, and the review pack says where it is kept. Three things often end up with two:

- **Parts lists.** If two tools can each produce one, choose a single master that combines them.
- **Forms.** The blank form is controlled. Each completed one is a record.
- **Pass marks.** Keep them with the requirements. Test plans and procedures link to them.

## Checking for gaps

At PDR and CDR, also check the pack against these questions, not against a list of documents. Could a reviewer find an answer to each one? Write what is missing in the pack.

1.  What must it do, which standards apply, and how will each point be proved?
2.  How does it work, and how do its parts connect?
3.  What exactly will be built, and from which parts?
4.  What software is in it, and which release?
5.  What could go wrong, and what prevents it?
6.  How will it be tested, and what counts as a pass?
7.  What shows that the design works?
8.  How will it be made, used, supported and disposed of?
9.  How is the work being run, and what are the main risks?
10. What will it cost? If costs are restricted, the stage check answers this, and the pack only says who to ask.
11. What has been decided or changed, and why?

For a small product, one page can answer each question. Split a page when its parts start to change at different times. If a question doesn't apply, say so and why.

## Running a review

1.  Copy the review pack, and list what a reviewer needs. For a build gate, name the units or batch it covers. Write down what you left out, and why.
2.  Fill in each document's revision, state and what it is released for. The gaps are your to-do list.
3.  Freeze the list, usually a week before the review. After that, nobody edits it.
4.  Put comments, results and actions in a separate review record.
5.  Approve and issue what passed. That list is the baseline.

**Shared platforms.** Name the platform release the product uses. List a platform document only if this review will change it. The platform's owner approves that change, not the review's chair. Other products are not bound by it until they move to the new release.

## The stage check

The gates ask whether the design and the build are sound. The stage check asks whether it is still worth doing, using cost, price and market. Keep it in the workbook that holds prices and costs. Anyone can ask for one early when cost, price or market moves.

Every form for this is in `04-templates.md`.

## If a standard applies

Some contracts name a standard with its own list of required documents. Follow that list for the review, and file each document with the same questions as anything else.

The prompts for each gate were checked against the published criteria below. NASA uses other names for three of them: its production, system integration and system acceptance reviews match MRR, IRR and delivery here.

## Sources

- [NASA systems engineering requirements, NPR 7123.1D](https://explorers.larc.nasa.gov/APSMEX25/SMEX/pdf_files/NASA02_NPR_7123_1D.pdf), tables G-4 and G-6 to G-11
- [NASA software handbook, entrance and exit criteria](https://swehb.nasa.gov/x/SQH7)
- [US Department of Energy, adoption readiness levels](https://www.energy.gov/technologycommercialization/adoption-readiness-levels-arl-framework)
- [US Air Force, Technical Reviews and Audits, SMC-S-21 (2009)](https://apps.dtic.mil/sti/pdfs/ADA633324.pdf), approved for public release, for the manufacturing readiness review

These were read as page extracts between 27 and 30 December 2026.
