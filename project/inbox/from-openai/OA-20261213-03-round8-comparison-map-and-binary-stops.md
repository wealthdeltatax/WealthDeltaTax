---
id: OA-20261213-03
type: brief-deliverable
question: What can be prepared for the corrected Round 8 comparison map, and which binary source workbooks still need author attachment?
in-reply-to: 402r
supersedes: none
repo-commit: 749646d
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (edition list and notice, read 2026-12-13); `literature/readable/data/rates/totalwealthtables.xlsx.md` (generated reading copy, converted 2026-11-23); `model-specs/parameter-provenance.csv` (I-D4, I-D9, I-W5, I-W6 and ST10 rows, main 749646d)
verified: read-only
confidence: high
status: new
---

## Answer

**ONS Round 8 workbook: still the Jan 2025 edition.** The ONS dataset page still lists the 24 January 2025 workbook as the latest edition (103.3 KB). Its 3 December 2026 notice says the affected Round 7 and 8 data tables have been corrected internally, but will be updated alongside the upcoming full back-series release. No corrected workbook or before/after cell schedule is currently listed.

A useful table-level comparison map can be prepared from the committed reading copy, but the requested exact sheet/row/column addresses cannot responsibly be supplied yet. The binary workbook itself was not opened. The reading copy preserves the tables and their displayed period columns but not verified original workbook coordinates or formulas. The guru's instruction is not to guess those addresses; the author needs to attach the held workbook for exact mapping.

## Evidence

Read 2026-12-13. The ONS page's edition list names “July 2006 to June 2016 and April 2014 to March 2022 edition” and links a 103.3 KB workbook. The notice states that the errors affect April 2018 to March 2022 only and that corrected tables “will be updated alongside the upcoming full back series release.” This is consistent with the held reading copy's cover sheet, which says it was published 24 January 2025 and warns of a private-pension methodology break between April 2018–March 2020 and April 2020–March 2022.

**Table-level map only (not verified cell addresses):**

| Parameter group | Held workbook table(s) | Evidence type | What the corrected comparison must do |
|---|---|---|---|
| I-D4a | Table 2.1; cross-check Table 2.2 | Reported aggregate; GDP ratio derived | Compare Round 8 total wealth including private pensions, then recalculate the ratio using the same 2020–22 GDP basis as the register |
| I-D4c | Tables 2.2 and 2.5 | Estimated/interpolated threshold share | Reconstruct the wealth share above £150,000; no exact threshold total is directly tabulated |
| I-D9a–d | No direct wealth-by-income cell in this workbook | Assumptions/estimates | Keep income-by-wealth-band values separate from ONS wealth tables; identify the external income source and allocation assumptions |
| I-D9e–h, I-D9l–n | Table 2.2 | Derived ratios | Recalculate net financial wealth divided by total wealth for the relevant wealth decile groupings; the lowest decile ratio is negative because net financial wealth is negative |
| I-W5a | Table 2.2 | Derived from reported decile totals | Recalculate the top-decile wealth share from the highest-decile total divided by all deciles |
| I-W5b | Tables 2.2, 2.4 and 2.5 | Pareto-implied estimate | Refit/check the top-tail assumption; the top 1% share is not directly reported |
| I-W5c–d | Not this workbook | Published literature | These adult net-personal-wealth estimates come from the separate Advani et al. source |
| I-W5e | Table 2.2; cross-check Table 2.1 | Derived share / rounded reported cross-check | Recalculate total private-pension wealth divided by total household wealth; preserve the Round 8 pension correction caveat |
| I-W6a–g | Tables 2.2, 2.4 and 2.5 | Estimated/interpolated thresholds | Re-estimate household shares and wealth shares at £150k, £250k, £500k, £1m, £2m, £5m and £10m; these exact cut-offs are not all published bands |
| ST10: I-T4a–d | Table 2.2 | Derived sums of reported cells | Recalculate property plus financial wealth for D4–5, D6–7, D8–9 and D10 |
| ST10: I-T6b–j | Table 2.2 | Derived ratios of reported cells | Recalculate private pension, property and financial wealth shares for D6–7, D8–9 and D10 |
| ST10: I-T2c–e, I-T4e–f, I-T5e–f, I-T6m, I-H4a | Table 2.2 is a denominator/wealth-distribution input only | Mixed: assumptions and cross-source derivations | Keep the HMRC/other-source numerators and judgement assumptions distinct; do not present these as direct ONS observations |

The reading copy identifies Table 2.2 as “Aggregate household total wealth and components by total wealth deciles”, Table 2.4 as wealth summary percentiles, and Table 2.5 as the banded household distribution with within-band 25th, 50th and 75th percentile points. These support the map above but do not expose verifiable workbook coordinates.

**Other binary workbook stop:** the November 2026 OBR Public Finances Databank is also a binary workbook. It could not be read through the available repository-text interface. The accessible October 2026 EFO HTML was sufficient for the pack reconciliation in OA-20261213-01, but it does not substitute for the requested exact November databank cells. Do not infer those cells from the October EFO.

## What I could not check

I could not open the held January 2025 ONS binary workbook to confirm sheet names, row numbers, column letters, formulas or hidden rows. I therefore do not provide guessed Excel addresses. I could not open the November 2026 OBR databank workbook either. The corrected ONS workbook is not yet published on the dataset page. The 95 sourceless provenance rows remain on hold until 394c S2 lists their one-line questions.

## Suggested next step

Ask the author to attach both `data/rates/totalwealthtables.xlsx` and the November 2026 OBR Public Finances Databank workbook. Once attached, map exact cells for each parameter group, then when ONS releases its corrected Round 8 workbook compare the same addresses before and after and report only the rows and amounts that move.
