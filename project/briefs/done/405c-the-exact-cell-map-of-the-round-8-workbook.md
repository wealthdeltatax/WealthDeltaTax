# 405: The exact cell map of the Round 8 wealth workbook and a before-and-after comparer

- **Status:** done; PR 201 merged 2026-12-13
- **Agent:** 6
- **Needs:** ~399c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 402r (S3 asked for it; the OpenAI agent cannot open the binary); 390c (done); OA-20261212-17, OA-20261213-03 and -04
- **Read:** `project/inbox/from-openai/OA-20261213-03-*.md` and `-04-*.md` (the table-level map); `data/rates/totalwealthtables.xlsx` and `financialwealthtables.xlsx`; `model-specs/parameter-provenance.csv` (I-D4a, I-D4c, I-D9a to n, I-W5, I-W6 and the SW7 and ST10 rows); `results/wealth-reconcile/report.md`

## Goal
ONS posted a correction on 3 December 2026 to Round 7 and 8 wealth data (pension classification, a retirement-age cap). The corrected workbook is not published yet. When it is, the author needs to know in one step which model inputs move and by how much. The OpenAI agent prepared a table-level map but cannot open the binary workbook. This brief opens it and makes the map exact, and writes the comparer.

## Design
(1) With openpyxl (`pip install` if needed) read the held January 2025 `totalwealthtables.xlsx` and `financialwealthtables.xlsx`. For each exposed row (I-D4a, I-D4c, I-D9a to n, I-W5, I-W6, and the SW7 and ST10 rows) write the exact cell (sheet, row, column, the value, the period column) and mark it `reported`, `derived` (and from which cells) or `interpolated` (and between which cells). Where the OpenAI notes' table-level map and the workbook disagree, say so. (2) A script `results/round8-correction/compare.py`: given a second workbook path, it reads the same cells, prints before and after, the change in percent and in percent of GDP where the row is a ratio, and flags the rows that move more than 0.5 percent. Test it on the January 2025 workbook against itself (all zero) and on a copy with one cell edited. (3) A short report `results/round8-correction/map.md` with the table and the exposure scale: how far 0.1 percent in total wealth moves the 5.65 base and the fund-size reads (use the 390c chain).

## Touches
`results/round8-correction/` (new: script, map, report, test under `tests/project/`); no model file.

## Stages
- S1: the map, the comparer, its test, the report. Checkpoint: pushed; check: the test passes

## Acceptance criteria
Every exposed row has exact cells or is listed with why it has none; the comparer runs on the January 2025 workbook (all zero) and on an edited copy (the edit found).

## Checks to run
The new test; `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any model or register change; guessing the correction's size.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** `results/round8-correction/compare.py`, `map.md` and `tests/project/test_round8_compare.py`. 58 rows mapped to exact cells; every derived and interpolated row reproduces the register within rounding except I-D4c (90.86 against 91.5). Comparer on the held workbook against itself: 0 of 58 move; on a copy with Table 2.2 D10 total +1 percent the edit is found.
- **Next:** the guru reads map.md (the disagreements with OA-03 and -04, and the exposure scale); when ONS publishes the corrected workbook, run `compare.py` on it.
- **Decisions:** the period column is found by its row-3 header; rows with only a denominator in the workbook are reported as `denominator`; the decile bounds and the I-D4e add-on are constants named in the script, not workbook cells.
- **Gotchas:** I-D9a to d come from Table 2.6 through a fitted model (OA-03 said no cell); I-D4c's threshold fit is not in the held files; Table 2.6's column is I.
- **Resume:** none.
- **Not run:** nothing on Actions (reading and arithmetic only); no model file touched.
- **State:** done
<!-- progress:end -->

## Change report
- **What changed:** new folder `results/round8-correction/` (`compare.py`, `map.md`) and `tests/project/test_round8_compare.py`; this brief. No model file, register row or lever.
- **Result:** every exposed row has its cells in `map.md`, kind marked reported, derived, interpolated, denominator, modelled or none. The held workbook reproduces I-D4a, I-D9e to n, I-W5a and e, I-W6a to g, I-W5b, I-T4 and I-T6 within rounding. 0.1 percent in total wealth moves I-D4a by 0.0061 x GDP, the 5.65 base by 0.0057, and every fund-over-base read by minus 0.1 percent of itself.
- **Not done:** the correction's size is not guessed; I-D4c is only reproduced to 0.7 points; the Table 2.6 income rows report the largest cell change, not a recomputed income.
- **Risks:** the decile bounds and I-D4e are constants outside the workbook; a corrected workbook that restructures sheets would need the row numbers re-read.
