# 432: The majority block on the calibrated fund and the final schedule shape

- **Status:** retired 2026-12-18 without a run: absorbed into 434c as S5a (the household-arm driver replaces the legacy one; the return and fund-size sensitivities and the comparability list carry over)
- **Agent:** 4
- **Needs:** 415c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-16
- **Depends on:** 430c; 434c; 426c; 431c; 415c
- **Read:** `results/ldw-majority/report.md`, `tables.md`, `run.py`, `definition.md` (430c); `results/fund-size-rule/report_s3.md` (426c); the 431c report; run 10's report (415c)

## Goal (amended 2026-12-17)
**This is now the final LDW on the household arm, not a rerun of 430c.** 434c builds the block on the household arm with the rate cap lifted and labelled; this brief reruns it once with what run 10 gives (the final most appropriate schedule shape and the council's reactions) and the fund size calibrated from 426c and 431c (the 431c report: a 4 to 16 times GDP year-100 median, the gate not the architecture decides). It also states what in the 430c numbers is no longer comparable (the legacy arm; independence of wealth and income) and gives the paper-facing headline only when the author chooses one. The original text follows.

## Goal (original)
430c measured the majority block (households paying less net of the WDT, all adults liable, the nine retired, the fund in balance) on a grid: 85 to 100% of households, the share set by the fund (break-even fund 287 to 889% of GDP). It did not fix a fund size or a schedule shape. Rerun it at the two inputs the author names: **the final most appropriate schedule shape once run 10 has run** (author, 2026-12-16) and **the fund size calibrated to the most appropriate** from 426c and 431c (author: "426c is needed to answer this"). One headline number with its range, not a grid.

## Decisions (author, 2026-12-16)
Shape: the final most appropriate one after run 10. Fund size: calibrated from 426c and 431c. Households first, adults second.

## Design
1. Read the final shape's parameters from run 10 and the fund size from the 426c/431c architecture chosen by the author; say which arm and why.
2. Rerun `results/ldw-majority/run.py` with `--fund-file` (the hook 430c left for 426c) on the current base (pack receipts 404c: factor 0.9381, the nine 31.13% of GDP; ledger N1).
3. Report the block share, the members' saving, the complement, and the sensitivity to the return (3.5%, 4.74%, 5.5%) and to the fund size across the calibrated range. Name the tree and the run ids.

## Touches
`results/ldw-majority/` (a new run directory or a rerun; no model change).

## Stages and session budget
One stage: the rerun and the report. Checkpoint: pushed.

## Inputs and early check (build stages)
Reproduce 430c's council-shape cell at 7.7% of GDP, 4.74% (block 92 to 95% as reported) before any change.

## Acceptance criteria
The block share and saving at the calibrated fund and the final shape, with the range and the run ids; the paper-facing numbers (0.9381, 98.3%) used, not 0.927.

## Checks to run
The driver's test (`tests/project/test_ldw_majority.py`) and the smoke size.

## Out of scope
A by-age split; the expected-bill variants; spouse transfers and defined-benefit schemes; political and practical implementation.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/432c.md`.
