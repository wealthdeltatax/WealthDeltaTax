---
id: OA-20261213-01
type: brief-deliverable
question: How do the merged 389c Great Britain receipt-pack values compare with October 2026 EFO Table A.5, including fuel duty and the aggregate totals?
in-reply-to: 402r
supersedes: OA-20261212-18
repo-commit: 749646d
sources: https://www.gov.uk/government/publications/october-2026-economic-and-fiscal-outlook/economic-and-fiscal-outlook-october-2026 (Tables A.3 and A.5, read 2026-12-13); `data/country-packs/GBR/receipts.csv`; `results/308c-current-system-comparator/inputs-real.csv` (main 749646d)
verified: read-only
confidence: high
status: new
---

## Answer

The merged pack now carries October 2026 National Accounts outturn shares for income tax, NICs, VAT, corporation tax, CGT and IHT, but still carries old-vintage cash forecasts for PAYE, self-assessment, fuel duties, total HMRC receipts and total current receipts. Using one denominator throughout—2025-26 nominal GDP of **£3,070bn** from EFO Table A.3—the six outturn lines reproduce Table A.5 to rounding; the three forecast lines do not. The total-HMRC and total-current pack aggregates are not like-for-like with the EFO aggregates and should not be read as forecast errors.

## Evidence

Read 2026-12-13. EFO Table A.3 reports 2025-26 nominal GDP of £3,070bn. Table A.5 reports 2025-26 outturn receipts and labels them as National Accounts measures where applicable. The pack's `pct_gdp` entries are converted to pounds using the same £3,070bn denominator below. These converted pack amounts are **derived**, not stored as £bn in `receipts.csv`.

| Receipt | Pack share | Pack basis | Pack equivalent (£bn, derived) | EFO A.5 (£bn, reported) | EFO less pack (£bn, derived) |
|---|---:|---|---:|---:|---:|
| Income tax | 10.726% | Outturn | 329.29 | 329.3 | +0.01 |
| PAYE | 8.83% | Forecast | 271.08 | 280.5 | +9.42 |
| Self-assessment | 1.97% | Forecast | 60.48 | 54.1 | -6.38 |
| NICs | 6.658% | Outturn | 204.40 | 204.4 | 0.00 |
| VAT | 5.873% | Outturn | 180.30 | 180.3 | 0.00 |
| Corporation tax | 3.202% | Outturn | 98.30 | 98.3 | 0.00 |
| Fuel duties | 0.95% | Forecast | 29.17 | 24.6 | -4.57 |
| CGT | 0.792% | Outturn | 24.31 | 24.3 | -0.01 |
| IHT | 0.277% | Outturn | 8.50 | 8.5 | 0.00 |

The pack's six outturn shares match the EFO figures divided by £3,070bn, to the displayed precision. PAYE, self-assessment and fuel duties remain forecast values in `receipts.csv`; their differences are real mismatches against the EFO outturn, not rounding noise.

**Aggregates:**

| Pack aggregate | Pack share | Pack basis | Pack equivalent (£bn, derived) | EFO Table A.5 comparator (£bn, reported) | EFO less pack (£bn, derived) |
|---|---:|---|---:|---:|---:|
| `total_hmrc` | 31.61% | Forecast | 970.43 | National Accounts taxes: 1,105 | +134.57 |
| `total_current` | 41.20% | Forecast | 1,264.84 | Current receipts: 1,231 | -33.84 |

The first aggregate is **not like-for-like**: the pack row is labelled total HMRC receipts, while the EFO's £1,105bn is the broader National Accounts taxes total. The second is also a basis/vintage comparison: the pack's old cash-basis forecast is being compared with EFO National Accounts current receipts, which include interest and dividends, gross operating surplus and other receipts in addition to taxes. These differences do not isolate forecast error.

**Basis and tax credits:** the EFO Table A.5 figures are on a National Accounts basis; the outturn rows in the merged pack are sourced from that table. The remaining forecast rows retain the IFS/OBR Revenue Composition Spreadsheet's old cash-basis forecast vintage. The EFO footnote says income tax includes PAYE, self-assessment, tax on savings income and other minor components such as income-tax repayments. Table A.5 does not separately label the figures as gross or net of tax credits, and the pack schema has no tax-credit-basis field. Do not silently describe either series as gross of tax credits.

**The -£5.2bn component:** Table A.5 reports income tax £329.3bn, PAYE £280.5bn, self-assessment £54.1bn and other income tax -£5.2bn. The displayed components sum to £329.4bn because each is rounded independently to £0.1bn; the underlying unrounded figures reconcile. The negative item is the table's other-income-tax component, which includes minor adjustments such as repayments. It is not a missing receipt.

**Repository distinction:** `data/country-packs/GBR/receipts.csv` is the current merged pack. `results/308c-current-system-comparator/inputs-real.csv` separately records the former pack/model central values and the real outturn series; its notes explicitly distinguish the old cash forecast values from the new National Accounts outturn values. The current pack's basis column, rather than the old `pack_central` column, is the requested comparison base.

## What I could not check

The November 2026 OBR Public Finances Databank is a binary workbook and was not readable through the available repository-text interface. I therefore did not claim to verify its exact cells or any subsequent revisions to the October EFO outturn. The comparison uses the accessible October 2026 EFO HTML tables and the merged pack text. Tax-credit gross/net treatment is not separately stated in the cited Table A.5 material.

## Suggested next step

Ask the author to attach the November 2026 databank workbook for direct cell-level verification. Until then, retain the merged pack's basis labels, and treat PAYE, self-assessment and fuel duty as the remaining forecast-vintage receipt lines; do not reconcile aggregate totals without matching their definitions first.
