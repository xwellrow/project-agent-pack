---
type: review
review: PDR              # SRR | PDR | CDR | MRR | IRR | TRR | delivery | ARL validation
applies-to:              # product or platform, and release
units:                   # build gates only (MRR, IRR, TRR, delivery): the serial numbers or batch
date: YYYY-MM-DD
freeze-on: YYYY-MM-DD    # a week before the review is usual
status: open             # open | frozen
tag:                     # choose the name now, such as product-pdr
chair:
---
# <Product> <gate>: review pack
<!-- A list, not a folder of copies. Put in anything a reviewer needs to answer the gate's question, and nothing else. "Needed" is one of:
     For approval: arrives in review, leaves approved. Updated: approved earlier, brought up to date. Draft: complete enough to discuss. On file: a finished record.
     Freeze it: set status to frozen, commit, then add the tag here and in every project listed. After that, never edit it. -->
## Documents
| Number | Title | Project | Revision | State | Released for | Needed | Master copy |
|---|---|---|---|---|---|---|---|

<!-- Leave Project blank for documents in this project. List a shared platform's documents only if this review will change them;
     otherwise name its release under "Platform releases used". -->
## Platform releases used
## Pages with no number
<!-- plan, risks, decisions, test reports, minutes: page, needed, ready -->
## Left out, and why
## Ready to hold the review?
- Actions from the last gate, closed or with a date:
- What has changed since the last gate:
- Top risks:
- Requirements not met, or with no result yet:
- Margins against the performance or error budget:
- Known defects, and what was decided (build gates only):

## Could a reviewer find an answer? (PDR and CDR)
<!-- the questions are on the playbook's review page -->
| Question | Yes, partly or no | What is missing |
|---|---|---|
