---
id: OA-20261213-04
type: repo-question
question: Does the Round 8 comparison map in OA-20261213-03 cover every I-D9 row?
in-reply-to: OA-20261213-03
supersedes: OA-20261213-03
repo-commit: 749646d
sources: `model-specs/parameter-provenance.csv` (I-D9a to I-D9n); `literature/readable/data/rates/totalwealthtables.xlsx.md` (Tables 2.2, 2.5), main 749646d
verified: read-only
confidence: high
status: new
---

## Answer

The I-D9 group in OA-20261213-03 omitted I-D9i to I-D9k from its table-level map. Those three rows, like I-D9a to I-D9d, are income-by-wealth-band estimates and do not have direct income-by-wealth cells in the held total-wealth workbook. The corrected group mapping is: I-D9a–d and I-D9i–k are assumed/estimated gross household income values; I-D9e–h and I-D9l–n are derived net-financial-wealth-to-total-wealth ratios from Table 2.2.

## Evidence

In `model-specs/parameter-provenance.csv`, I-D9a to I-D9d describe mean gross household income for wealth bands D4–5, D6–7, D8–9 and D10. I-D9i to I-D9k describe the same measure for D1, D2 and D3. Their source records do not identify a table in the held ONS total-wealth workbook that reports household gross income by wealth decile.

I-D9e to I-D9h describe net financial wealth as a share of total wealth for D4–5, D6–7, D8–9 and D10. I-D9l to I-D9n cover D1, D2 and D3. The held reading copy's Table 2.2 reports total wealth and net financial wealth by wealth decile; the ratios are derived by aggregating the relevant deciles and dividing net financial wealth by total wealth. They are not directly reported percentages.

## What I could not check

The exact original Excel cell addresses remain unavailable because the binary workbook was not opened. This correction does not change the S3 stop instruction: do not guess sheet/row/column coordinates.

## Suggested next step

Use this corrected grouping when the author attaches the ONS workbook; verify the exact cells and formulas for the Table 2.2 ratios then.
