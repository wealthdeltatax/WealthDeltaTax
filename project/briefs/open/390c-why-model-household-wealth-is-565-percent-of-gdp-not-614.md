# 390: Why the model starts at household wealth 5.65 x GDP against the register 6.14

- **Status:** ready
- **Agent:** none
- **Needs:** none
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

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
