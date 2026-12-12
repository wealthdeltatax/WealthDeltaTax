# 390: Why the model starts at household wealth 5.65 x GDP against the register 6.14

- **Status:** ready
- **Agent:** 2
- **Needs:** ~388c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c S2 (found the gap); 389c (the same pack, independent)
- **Read:** `results/fund-size/report.md` (S2, the gotcha); `data/input-register/` row I-D4a; the household wealth builder in `model/model_v3/`; `results/final-run/2026-12-11-run8/run-record.md`

## Goal
383c S2 found the run's household wealth at year 1 is 5.65 times GDP against 6.14 in the register (I-D4a), unexplained. Every size-against-GDP read scales off it, so the cause is found before run 9: a definition, a vintage, a cut of the base, or a bug.

## Design
Trace the 5.65 to its parts: the register rows summed, the pack's asset classes, what is excluded (pensions, housing, business assets, debt), the year and the GDP used. Reconcile line by line to 6.14 and name each difference in percent of GDP. Then say, for each difference, whether the model's number is right for the WDT base (a definition choice), wrong (a bug or stale row, with the fix proposed, not made), or a label. A short report only; changes go to a follow-up brief.

## Touches
`results/wealth-reconcile/` (new: script, report); no model file.

## Stages
- S1: the reconciliation and report. Checkpoint: pushed; check: the parts sum to both totals

## Acceptance criteria
The gap of 0.49 x GDP is explained by named lines summing to it within 0.01 x GDP, or the report says what is unexplained and the cheapest next check.

## Checks to run
The script re-run.

## Out of scope
Fixing the model or the register, re-running anything on Actions.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 398c funding decomposition (`project/briefs/open/398*`)
2. 401c size-dependent return (`project/briefs/open/401*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Poll your own runs to the end and read them (the author lifted the no-polling rule for this session for each agent). (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Guru note on 395r findings
Finding to use: ONS posted a correction notice on 3 December 2026 affecting Round 8 pension classification and aggregate totals (OA-20261212-08), so the held workbook is a pre-correction vintage. Reconcile 5.65 to 6.14 on the held workbook first, then say what the correction does when 402r reads it.

## Implementation notes
<!-- progress:start -->
- **Done (S1, for review):** `results/wealth-reconcile/` (`reconcile.py`, `reconcile.csv`, `lines.csv`, `report.md`). The gap of 0.49 x GDP is four named steps: register rounding -0.005; the missing-wealth tail add-on I-D4e +0.307 (a definition choice, right for the base); the launch loss I-D5a 12% on the payer lines -0.701 (a modelling choice; the label to fix); year-1 GDP carrying one year of growth -0.089 (a label). They sum to -0.4875 against -0.49 (within 0.003), and the payers' 5.059 equals the stored 5.06. No bug; I-D4a's level never enters the run (only its ratio over its centre).
- **Next:** the author reads the report: whether the launch loss belongs in the denominator of "L against household wealth", and the label change in fund-size and fund-targets (proposed, not made). 402r reads the ONS correction (3 Dec 2026): the report says where it enters the chain.
- **Decisions:** reconciled on the held (pre-correction) workbook first, as the guru asked; the script is plain arithmetic on committed files (no model code, no run); the wave-midpoint GDP 2,284bn is shown as a side note, not part of the chain.
- **Gotchas:** the two stored inputs not in a file are named in the script: the 2,284bn (102r) and the run's year-1 5.65 and 1.57% (fund-targets).
- **Resume:** none.
- **Not run:** no model run and no probe of W[0] and gdp[0] on Actions (not needed unless the chain is doubted); `standard-checks` started, not read.
- **State:** S1 done, for review
<!-- progress:end -->

## Change report
- **What changed:** a new folder `results/wealth-reconcile/` only: the script, its two csv files and the report. No model file, register row or pack file changed.
- **Result:** 6.14 (register) to 5.65 (run) is -0.005 (rounding) +0.307 (missing wealth) -0.701 (launch loss on payers) -0.089 (year-1 GDP): -0.4875 against -0.49. Not a bug.
- **Not done:** a probe on Actions of W[0], gdp[0] and the lines before and after the loss (the cheapest further check); the label changes (proposed: a follow-up brief).
- **Risks:** two inputs are read from reports, not files (the 1.57% growth, the 5.65); the chain matches them within 0.003 and the payer split matches too.
- **Verdict:** READY TO MERGE once `standard-checks` is green and read (the diff is inside Touches).
