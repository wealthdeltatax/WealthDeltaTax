---
id: OA-20261210-05
type: discussion
question: Are the remaining 288c delays protecting the model's foundations, and what should count as the final release gate?
in-reply-to: none
supersedes: none
repo-commit: 25f55f7
sources: project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md; project/briefs/open/350c-the-middle-path-fund-cap-with-l-bounded-s-on-a2-s6.md; project/briefs/open/354c-non-payer-saving-incidence-for-the-nine-taxes.md; project/briefs/open/356c-the-pace-map-under-the-headline-setting.md; model-specs/assumptions-ledger.md; project/STATUS.md; project/decisions.md (2026-12-10 entries)
verified: read-only
confidence: high
status: new
---

## Answer

The delays are mostly justified: several remaining items change what the headline outputs mean, rather than merely adding polish. The strongest unresolved foundation issue is not a missing code feature but the credibility of the 300-year wealth path under the new external anchor. The 341c decision record says the (b) case still reaches 148 to 297 times GDP at year 300 and explicitly notes that a bounded wealth/GDP ratio would need mean reversion, which is out of scope. The 288c pre-release audit says to wait if the fund and receipts are not credible at year 300. That condition needs an explicit author ruling before dispatch.

The current gate is appropriately narrow: 350c, 354c and 356c. I would not add speculative side investigations unless they can change the point, its interpretation, or the outputs required by the paper. Once these three are settled, the guru's pre-release audit should be a real stop/go check, not another invitation to expand the project.

## Evidence

- project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md, “Pre-release audit”: the audit asks whether fund/cap readings remain sane at year 300 under the 341c anchor and says “if not, 288c waits”; it also checks lever coverage, point settings, second-point support, descent rows and run budget.
- project/decisions.md, 2026-12-10 entries on 341c and 356c: the external anchor reduces the former compounding substantially, but (b) remains at 148 to 297 times GDP by year 300; a mean-reversion mechanism is explicitly out of scope. The old pace values are no longer the headline choice; 356c maps outcomes over x for the author to select.
- project/briefs/open/350c-the-middle-path-fund-cap-with-l-bounded-s-on-a2-s6.md: 349c found the extremes unattractive (S short versus a very large L; the cap flag on empties L and produces severe political failure). 350c tests a middle path and measures borrowing rather than treating an unbroken refund promise as a hard constraint. It waits for 356c so the study runs once under the external anchor and new pace.
- project/briefs/open/354c-non-payer-saving-incidence-for-the-nine-taxes.md: the nine-tax non-payer saving was 107 to 120% of the recorded bill, so the author ordered a roughly 0.93 rescaling and disclosure. This changes a headline incidence interpretation and properly gates 288c.
- project/briefs/open/356c-the-pace-map-under-the-headline-setting.md: the map replaces the obsolete 75% pass-line solve. It is not to choose x automatically; the author chooses from the outcome curves.
- model-specs/assumptions-ledger.md: 33 normalisations, substitutions, caps and fixed driver inputs are recorded, but multiple rows remain unlabelled in outputs and seven sizes are not measured. This is useful transparency work, but not every bookkeeping row should block the headline.

## What I could not check

Read-only review of main at 25f55f7; I did not inspect agent branches, run Actions, reproduce any simulation, or verify current workflow status beyond the main-branch status and brief progress blocks. The actual 350c study and 354c implementation results are not yet recorded in the main-branch brief text.

## Suggested next step

Keep the three gates as written. Before releasing 288c, ask the author to rule explicitly whether the (b) 300-year wealth/GDP path is acceptable as a labelled stress/extrapolation or whether a mean-reversion mechanism must be added; then have the guru's pre-release audit confirm the final point, incidence scaling, fund design, and lever/output contract without reopening unrelated research.
