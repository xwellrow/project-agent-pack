---
type: state
project: <name>
portfolio: <portfolio>
kind: project            # project | product | platform | programme | portfolio | company
owner:                   # a person, chosen by people. An AI leaves this blank and asks
status: active           # active | waiting | paused | closed
next-action: <one thing, and whose it is>
updated: YYYY-MM-DD
review-by: YYYY-MM-DD    # four weeks ahead at most
depends-on: []           # name, or name@release for a shared platform
workbook: main           # which group of people may see this: the name in that workbook's ACCESS.md
stage:                   # explore | prove | develop | pilot | produce. A platform gives one for each release in use
next-review:             # the next gate or stage check, and its date
---
# State
**In one line:** <what is going on, in plain words>

## Now
## Next (three at most)
## Waiting on
<!-- Never a list that only grows. What was ruled out stays in its decision. Where a file or part is kept goes on the page that uses it. Never mention anything from a restricted workbook -->
