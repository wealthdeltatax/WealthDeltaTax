---
id: OA-20261212-08
type: brief-deliverable
question: Do the household-wealth values attributed to ONS Wealth and Assets Survey Round 8 match the cited tables, and what changed in the source vintage?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (read 2026-12-12); `literature/readable/data/rates/totalwealthtables.xlsx.md` (Tables 2.2, 2.4 and 2.5); `model-specs/parameter-provenance.csv` (SW7 rows)
verified: read-only
confidence: high
status: new
---

## Answer

Two Round 8 aggregate shares match the cited table exactly after calculation: the top wealth decile holds 40.7% of total household wealth, and private pension wealth is 35.4% of total wealth. The threshold rows are not direct observations from the cited tables. More importantly, ONS posted a correction notice on 3 December 2026 affecting Round 8 pension classification and aggregate totals. The held January 2025 workbook is therefore a pre-correction vintage. This is the household-wealth section requested by 395r; the 5.65x versus 6.14x reconciliation is left to 390c.

## Evidence

Read 2026-12-12. The held Round 8 workbook is the generated reading copy at `literature/readable/data/rates/totalwealthtables.xlsx.md`. Table 2.2 covers Great Britain households, April 2020 to March 2022.

**Sample:**

| Parameter | Register value | Source comparison | Result |
|---|---:|---|---|
| I-W5a | 40.7% | Table 2.2 top-decile total wealth £5,523,204m divided by the sum of all ten decile totals £13,567,890m = 40.7079% | Match, derived |
| I-W5e | 35.4% | Table 2.2 private-pension wealth summed across deciles, divided by aggregate total wealth = 35.4344% | Match, derived |
| I-W6a1 | 63.7% of households | Table 2.5 is a banded wealth distribution; it does not report an exact £150,000 threshold share | Not directly reported; estimated/assumption |
| I-W6a2 | 95.2% of total wealth | Table 2.5 does not report the aggregate wealth share above an exact £150,000 threshold | Not directly reported; estimated/assumption |
| I-W6b1 | 53.8% of households | Table 2.5 does not report an exact £250,000 threshold share | Not directly reported; estimated/assumption |

The latter three rows are correctly labelled `assumption` in the provenance CSV. They should not be described as ONS-reported statistics. The register cites Tables 2.2, 2.4 and 2.5 but does not, in the row source text, state the interpolation or distributional method that produces the exact threshold shares. The same issue applies to the remaining threshold rows I-W6b2 through I-W6g2. I-W5b (13%, top 1% share) is explicitly Pareto-implied and is also an assumption, not a direct Round 8 observation.

**Changed source vintage:**

The ONS dataset page now carries a notice dated 3 December 2026. ONS says quality assurance found some Hybrid and Other retained pension types wrongly categorised, causing wealth to be double-counted or omitted in aggregate totals. It also found a small number of active occupational defined-benefit pensions where expected retirement age should have been capped at 70. ONS says the issues affect April 2018 to March 2022 (Rounds 7 and 8) and that corrected tables will be updated alongside the upcoming full back-series release. The page still identifies the edition released 24 January 2025. Therefore the held Round 8 file has not yet been replaced by the corrected tables.

Table 2.2 itself also flags a methodological break in private-pension wealth between April 2018 to March 2020 and April 2020 to March 2022. This matters when comparing Round 8 with earlier waves.

For the requested reconciliation, the visible Table 2.2 decile totals sum to £13,567,890m, with £5,523,204m in the top decile. Those are source-table amounts and a derived sum only. I do not convert them to a GDP multiple here.

## What I could not check

The binary workbook was not opened directly; I used its committed reading copy. I did not recalculate the threshold estimates, because the exact method is not recorded in the provenance row and the ONS correction is pending. I did not resolve the 5.65x versus 6.14x GDP discrepancy; that is explicitly assigned to 390c.

## Suggested next step

Have 390c use the corrected Round 8 tables when ONS releases them, and keep the current Round 8-derived figures marked provisional until then. Separately document the interpolation or tail method for every I-W6 threshold row.
