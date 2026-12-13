# 405: The exact cell map of the Round 8 wealth workbook and a before-and-after comparer

- **Status:** ready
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
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
