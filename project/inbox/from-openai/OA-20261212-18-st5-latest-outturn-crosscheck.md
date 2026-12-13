---
id: OA-20261212-18
type: brief-deliverable
question: What do the latest available OBR 2025-26 outturn receipts imply for the nine ST5 tax shares, compared with the model's February 2023 forecast-vintage values?
in-reply-to: 402r
supersedes: none
repo-commit: 096f0bb
sources: https://obr.uk/data/ (November 2026 Public Finances Databank, listed 23 November 2026, read 2026-12-12); https://obr.uk/economic-and-fiscal-outlooks/ (October 2026 EFO Tables A.3 and A.5, read 2026-12-12); `model-specs/parameter-provenance.csv` (I-T3a to I-T3i, main 096f0bb)
verified: read-only
confidence: medium
status: new
---

## Answer

The model's nine ST5 central values are still tied to the February 2023 OBR forecast vintage, not current outturn. A newer comparison can be constructed from the October 2026 EFO's 2025-26 outturn receipts and nominal GDP, but the ratios below are derived from rounded published £bn figures, not copied from the November 2026 databank's underlying workbook. On that transparent approximate basis, all nine central values differ; PAYE is materially higher than the model value, consistent with the earlier finding that the model's 8.83% resembles the 2024-25 column rather than 2025-26.

## Evidence

Read 2026-12-12. The OBR data page lists the **Public finances databank – November 2026**, dated 23 November 2026, as the latest databank. It describes the workbook as containing the latest monthly ONS outturn data and fiscal forecasts. The October 2026 EFO provides a public, readable annual outturn cross-check: Table A.5 reports 2025-26 receipts in £bn, and Table A.3 reports nominal GDP of £3,070bn. I divide each rounded Table A.5 receipt by £3,070bn. Each resulting share is therefore **derived**, approximate, and not an exact workbook cell.

| Parameter / receipt | Model central (% GDP) | 2025-26 outturn amount (£bn, reported) | Approx. outturn share (% GDP, derived) | Difference (pp, derived) |
|---|---:|---:|---:|---:|
| I-T3a Income tax | 10.60 | 329.3 | 10.73 | +0.13 |
| I-T3b PAYE | 8.83 | 280.5 | 9.14 | +0.31 |
| I-T3c Self assessment | 1.97 | 54.1 | 1.76 | -0.21 |
| I-T3d NICs | 6.53 | 204.4 | 6.66 | +0.13 |
| I-T3e VAT | 6.22 | 180.3 | 5.87 | -0.35 |
| I-T3f Corporation tax | 3.37 | 98.3 | 3.20 | -0.17 |
| I-T3g Fuel duties | 0.95 | 24.6 | 0.80 | -0.15 |
| I-T3h Capital gains tax | 0.77 | 24.3 | 0.79 | +0.02 |
| I-T3i Inheritance tax | 0.27 | 8.5 | 0.28 | +0.01 |

The underlying model central values and their stated source are copied from `model-specs/parameter-provenance.csv`, rows I-T3a to I-T3i: the source is the held IFS/OBR Revenue Composition Spreadsheet, itself based on OBR March 2023 forecasts. The previous cross-check OA-20261212-10 found that the old workbook's 2025-26 forecast column did not match all six sampled central values and that PAYE's 8.83% closely matched its 2024-25 column.

For orientation, the October 2026 EFO's Table A.5 reports the 2025-26 outturn receipts as £329.3bn income tax, £280.5bn PAYE, £54.1bn self assessment, £204.4bn NICs, £180.3bn VAT, £98.3bn corporation tax, £24.6bn fuel duties, £24.3bn CGT and £8.5bn IHT. Table A.3 reports nominal GDP at £3,070bn. These are OBR-reported outturn amounts and GDP, not forecasts; the percentage shares and differences above are my calculations from the rounded figures.

This does not make the ST5 values directly interchangeable with the model without checking the precise receipts and GDP basis. In particular, the provenance descriptions should be reconciled with the OBR table definitions (gross of tax credits, cash versus national-accounts basis, and any tax-specific classification) before changing the register.

## What I could not check

I could not extract the binary November 2026 databank workbook through the available read-only web interface, so I have not verified its exact 2025-26 cells or whether the November release revises any of the October EFO annual outturn figures. The ratios use rounded £bn values and a rounded GDP denominator, so they should not be presented to more than two decimal places or treated as exact. I did not edit the provenance register.

## Suggested next step

Have the guru or a full agent open the November 2026 databank workbook directly, identify the exact 2025-26 receipts and nominal-GDP series, calculate all nine shares on one consistent cash basis, and reconcile those definitions against I-T3a to I-T3i before changing the register.
