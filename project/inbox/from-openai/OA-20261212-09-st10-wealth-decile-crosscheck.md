---
id: OA-20261212-09
type: brief-deliverable
question: Do the wealth-decile aggregates and component shares attributed to Round 8 Table 2.2 reproduce from the held ONS table?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: `literature/readable/data/rates/totalwealthtables.xlsx.md` (Table 2.2); https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (read 2026-12-12)
verified: read-only
confidence: high
status: new
---

## Answer

The sampled wealth-decile aggregates and component shares reproduce from ONS Round 8 Table 2.2, to the rounding used in the parameter register. These are derived sums of reported decile cells, not separately reported totals. They inherit the Round 8 correction caveat in OA-20261212-08.

## Evidence

Read 2026-12-12. Source: `data/rates/totalwealthtables.xlsx`, Table 2.2, April 2020 to March 2022 column, as represented in the committed reading copy `literature/readable/data/rates/totalwealthtables.xlsx.md`.

**Sample:**

| Parameter | Register | Recalculation from Table 2.2 | Result |
|---|---:|---:|---|
| I-T4a | £460bn | D4-5 net property plus net financial wealth = £459.686bn | Match, derived |
| I-T4b | £1,251bn | D6-7 net property plus net financial wealth = £1,250.772bn | Match, derived |
| I-T4c | £2,460bn | D8-9 net property plus net financial wealth = £2,460.393bn | Match, derived |
| I-T4d | £3,181bn | D10 net property plus net financial wealth = £3,181.292bn | Match, derived |
| I-T6b | 32.5% | D6-7 private-pension wealth divided by D6-7 total wealth = 32.47% | Match, derived |

Further checks also reproduce: I-T6e 45.6% and I-T6h 9.3% for D6-7; I-T6c 35.4%, I-T6f 42.7% and I-T6i 12.8% for D8-9; I-T6d 36.4%, I-T6g 38.3% and I-T6j 19.3% for D10.

The gain rows are different evidence types. I-T4e (35% accrued gain share) is an assumption sourced to HMRC holding-period statistics, not an ONS Table 2.2 observation. I-T4f (£1,113bn accrued gains in D10) is the product of the assumed 35% and I-T4d, rounded. It should remain labelled derived/assumption, not data.

The ONS Table 2.2 note says there is a break in the private-pension wealth series between April 2018 to March 2020 and April 2020 to March 2022. ONS's 3 December 2026 notice also says Round 8 aggregate totals and pension classification are being corrected; see OA-20261212-08.

## What I could not check

The binary workbook was not opened directly; I used its committed reading copy. I did not independently check the HMRC holding-period source behind I-T4e, or the calculations for the other ST10 assumptions.

## Suggested next step

Keep the four I-T4 wealth aggregates as rounded sums, with their Round 8 vintage caveat. Have the guru spot-check one of the component-share calculations and ensure the accrued-gain rows retain their assumption status.
