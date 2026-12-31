# 549: What taxing inflation would do

- **Status:** hold; S1 and S2 merged (PR 363); S3 starts once 554c's default switch is merged
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** the built stack 531c to 546c (soft: same files)
- **Read:** `project/WDT.md` 3, 5 and 11.6; `model/model_v3/core/kernel.py`, `schedule.py`, `threshold.py`; `model-specs/corporate-levy.md`

## Goal
A sensitivity the council can read: receipts, refunds, payers, retirement pace and the fund when the tax applies to the change in cash value instead of the change after inflation.

## Decisions (author, 2026-12-29)
Whether to tax inflation is a council decision. The model shows the sensitivity; it does not choose.

## Design
- Lever `inflation_tax`: a constant rate p a year, default 0, bit for bit with today.
- The model stays in real terms. At p > 0 the year's taxed change is today's real value less last year's basis divided by (1 + p). So a small real fall can be a taxed rise.
- Every stored money figure that a nominal system would leave unindexed loses the same factor each year: the basis, refund caps and paid records, unit start values. S1 lists each one, says whether it is deflated and why, before any code.
- The threshold and rate bands keep their real values (indexed). Liens carry the fund's real return as now.
- Runs: p = 0, 2, 4% on the two centrals, area and end-point.

## Touches
`model/model_v3/core/`, the lever register, `results/549c-inflation/`, a workflow named `549c-*`.

## Stages and session budget
S1: the list and the rule, push. S2: build and tests. S3: runs and report.

## Acceptance criteria
p = 0 is byte-equal. A hand case (one line, three years: a rise, a small real fall, a large fall) matches the kernel. The report gives each headline measure against p = 0 and by decile or wealth band where the run records it.

## Checks to run
Model tests, the hand case, `standard-checks` on the pull request.

## Out of scope
Bands fixed in cash terms; variable or historical inflation; choosing a rate.

## Notes
Branch from the head of the built stack; merge after 546c. Do not dispatch large runs while another large run is going (`project/STATUS.md`).

## Added (guru, 2026-12-30)
Baseline for runs: 508c's new arms plus 554c's two lien levers, once 554c is merged. Refunds do not yet reduce the pension lien in every case (`results/552c-rules-against-code/report.md`), which moves long-run receipts. If the author has not switched the defaults by then, set the levers in the driver.

## Added (guru, 2026-12-31): what the finished briefs change
- The stack is on `main`. The line budgets it raised are accepted.
- S3 runs on the defaults after the switch; no lien levers need setting in the driver then.
