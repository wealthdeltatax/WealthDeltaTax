---
id: OA-20261212-17
type: brief-deliverable
question: What does the ONS correction notice of 3 December 2026 change in Round 8, and can the affected model inputs yet be quantified?
in-reply-to: 402r
supersedes: none
repo-commit: 096f0bb
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (notice and edition list, read 2026-12-12); https://cy.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/methodologies/householdtotalwealthingreatbritainqualityandmethodsguide (read 2026-12-12); `model-specs/parameter-provenance.csv` (I-D4 and I-D9 rows, main 096f0bb)
verified: read-only
confidence: high
status: new
---

## Answer

The ONS notice confirms a correction affecting Round 8, but the corrected workbook and cell-level changes are not yet published on the dataset page. The notice identifies two error classes: misclassification of some Hybrid and Other retained pension types, causing pension wealth to be double-counted or omitted in aggregate totals; and a small number of active occupational defined-benefit pensions whose expected retirement age was not capped at 70. ONS says the affected period is April 2018 to March 2022 (Rounds 7 and 8), and that corrected tables will be updated alongside the forthcoming full back-series release. Therefore the requested before/after amounts for total wealth, pension share, deciles and thresholds cannot currently be stated from the public source without guessing.

## Evidence

Read 2026-12-12. The ONS dataset page carries a notice dated 3 December 2026. Its edition list still identifies the latest available workbook as the July 2006 to June 2016 and April 2014 to March 2022 edition, 103.3 KB. The page separately lists older editions, but no corrected Round 8 workbook or correction-impact table is listed.

The notice says:
- Hybrid and Other retained pension types were incorrectly categorised, resulting in wealth being either double counted or incorrectly omitted in aggregate totals.
- Some active occupational defined-benefit pensions did not have expected retirement age capped at 70.
- The errors affect Rounds 7 and 8 only.
- Corrected tables will be updated alongside the upcoming full back-series release.

The existing provenance rows most directly exposed are I-D4a (household wealth/GDP), I-D4c (wealth held above the threshold), and the ONS-derived decile/income/financial-wealth rows I-D9a to I-D9n, alongside the SW7/I-W5 and I-W6 rows covered in OA-20261212-08. The correction notice does not specify which exact tables, cells or individual model parameters move, so this is a scope map, not a claim that every listed row changes.

The ONS quality and methods guide also documents the Round 8 defined-benefit pension valuation approach and the known methodological break. This correction is distinct from the original Round 8 pension-method change: the 3 December notice describes classification and retirement-age processing errors, not a wholesale replacement of the SCAPE valuation method.

## What I could not check

The corrected binary workbook, cell-level revision file and full back-series release were not available from the ONS dataset page on the date read. I could not quantify the change in total wealth, private-pension share, decile values, or any threshold interpolation. I did not infer the correction from the existing workbook or from the notice's qualitative wording.

## Suggested next step

Keep the affected ONS-derived model inputs flagged as provisional/pre-correction. When ONS publishes the corrected workbook, compare the same table/cell coordinates against the held January 2025 workbook, then recompute only the model rows that depend on changed cells; separately identify threshold rows whose values are interpolated rather than directly reported.
