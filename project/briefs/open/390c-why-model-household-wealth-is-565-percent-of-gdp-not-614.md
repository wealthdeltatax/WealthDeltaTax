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
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
