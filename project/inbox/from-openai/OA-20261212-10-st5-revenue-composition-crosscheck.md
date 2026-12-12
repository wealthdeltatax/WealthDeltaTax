---
id: OA-20261212-10
type: brief-deliverable
question: Do the 2025-26 tax-receipt shares attributed to the IFS/OBR revenue-composition spreadsheet match its cited forecast column?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: https://ifs.org.uk/taxlab/taxlab-data-item/ifs-revenue-composition-spreadsheet (read 2026-12-12); `literature/readable/data/rates/Revenue composition spreadsheet.xlsx.md` (Tables 3 and 5); `model-specs/parameter-provenance.csv` (ST5 rows)
verified: read-only
confidence: medium
status: new
---

## Answer

The ST5 source is a February 2023 OBR forecast, not an observed 2025-26 outturn. A sample of six model values does not consistently match the spreadsheet's 2025-26 column. Income tax and self-assessment match the cash-percentage-of-GDP table after rounding; PAYE appears to match the previous year's column, while NICs, VAT and corporation tax do not match the cited 2025-26 values at the displayed precision. The ST5 rows should not be treated as six verified current tax shares.

## Evidence

Read 2026-12-12. The IFS page describes a spreadsheet of UK government revenues and says it was last reviewed 18 August 2023. The workbook reading copy identifies its underlying source as the OBR Public Finances Databank, February 2023 EFO edition. Its 2025-26 column is explicitly labelled Forecast.

I compared the central 2025-26 values in `model-specs/parameter-provenance.csv` with Table 3, `% GDP (cash)`, 2025-26 column in `literature/readable/data/rates/Revenue composition spreadsheet.xlsx.md`:

| Parameter | Register | Table 3 2025-26 | Result |
|---|---:|---:|---|
| I-T3a Income tax | 10.6% GDP | 10.5977% | Match, reported forecast rounded |
| I-T3b PAYE | 8.83% GDP | 8.8772% | Does not match 2025-26; Table 3 2024-25 is 8.8339% |
| I-T3c Self assessment | 1.97% GDP | 1.9736% | Match, reported forecast rounded |
| I-T3d NICs | 6.53% GDP | 6.5238% | Not an exact two-decimal match; ordinary rounding gives 6.52% |
| I-T3e VAT | 6.22% GDP | 6.1560% | Mismatch, 0.064 percentage points |
| I-T3f Corporation tax | 3.37% GDP | 3.5481% | Mismatch, 0.178 percentage points |

Table 5 (`% GDP (national accounts)`) is a different basis and does not resolve the discrepancies: its 2025-26 income tax, PAYE, NIC, VAT and corporation-tax figures are 10.6261%, 8.8592%, 6.5711%, 6.2510% and 3.5015%, respectively. The parameter source text does not specify which basis to prefer.

The IFS page's last-reviewed date and the OBR February 2023 vintage mean these are old forecasts for a financial year that has now ended. They are not actual outturns and should be labelled as such even where the values match the workbook.

## What I could not check

I did not retrieve a newer OBR or HMRC outturn series, because new data and changing the register are outside 395r. The workbook was read through its committed conversion, not opened as a binary file. I did not establish whether the unmatched values were taken from another workbook version, another forecast year, a different receipts basis, or a transcription.

## Suggested next step

Ask the guru to trace I-T3b, I-T3d, I-T3e and I-T3f back to their original cells and identify the intended receipts basis and year. Keep the full set labelled as the February 2023 forecast vintage until a newer source is deliberately adopted.
