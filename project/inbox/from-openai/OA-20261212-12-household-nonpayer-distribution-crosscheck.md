---
id: OA-20261212-12
type: brief-deliverable
question: Do the household non-payer shares attributed to ONS Round 8 Table 2.6 follow directly from the source and the current threshold inputs?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: `literature/readable/data/rates/totalwealthtables.xlsx.md` (Table 2.6); `model-specs/inputs.md` (I-D4b and I-D4c); `model-specs/parameter-provenance.csv` (SN1 and SN3 rows); https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/totalwealthwealthingreatbritain (read 2026-12-12)
verified: read-only
confidence: high
status: new
---

## Answer

The ten I-H2a decile shares are not directly reported by ONS Table 2.6. The table gives wealth quartiles by net equivalised household income decile, not the percentage below a £150,000 or household-equivalent threshold. The provenance text also cites an obsolete threshold basis: it says I-D4b adult share 54.9% and I-D4c household threshold 1.61 times W_min, while current `model-specs/inputs.md` gives 52.4% and 1.78 times W_min (£267,412). The non-payer decile rows therefore need a refreshed derivation and provenance check.

## Evidence

Read 2026-12-12. Table 2.6 of the held Round 8 workbook reports the 25th percentile, median and 75th percentile of total wealth for each net equivalised income decile, for April 2020 to March 2022. It does not report a cumulative distribution function or the proportion below a chosen threshold.

**Five-row sample:**

| Parameter | Register value | Table 2.6 2020-22 wealth quartiles (£) | Direct source match? |
|---|---:|---|---|
| I-H2a1 | 63.8% | D1: £17,200 / £132,000 / £376,600 | No; model-derived |
| I-H2a2 | 67.7% | D2: £21,000 / £109,800 / £332,500 | No; model-derived |
| I-H2a3 | 65.1% | D3: £31,500 / £122,800 / £361,700 | No; model-derived |
| I-H2a4 | 61.3% | D4: £41,800 / £155,600 / £402,500 | No; model-derived |
| I-H2a5 | 52.7% | D5: £51,000 / £236,500 / £522,800 | No; model-derived |

The same issue applies to I-H2a6 through I-H2a10. These values may be useful model estimates, but the table does not itself state them. The exact interpolation/distribution-fitting procedure is not recorded in the provenance row, so I have not claimed that the values reproduce.

There is a direct provenance inconsistency. The SN1/SN3 source text in `model-specs/parameter-provenance.csv` says the derivation uses I-D4b adult share 54.9% and I-D4c household threshold 1.61 times W_min. Current `model-specs/inputs.md` says I-D4b central 52.4% and I-D4c central household threshold 1.78 times W_min, £267,412, following the 2026-11-21 refit. The CSV's source text is therefore stale relative to the current input specification. I did not assume the ten shares were updated when the threshold inputs changed.

The Round 8 correction notice dated 3 December 2026 also applies to the April 2020 to March 2022 period. See OA-20261212-08; the held source workbook is pre-correction.

## What I could not check

I could not reconstruct the ten CDF estimates from the cited quartiles alone, because the exact fitted distribution and current threshold mapping are not stated in the provenance row. I did not read the original research note behind brief 028r, and did not update any values. The binary workbook was not opened directly; I used its committed reading copy.

## Suggested next step

Have the guru trace I-H2a1 to I-H2a10 back to the derivation from brief 028r, then refresh it using the current I-D4b/I-D4c values and the corrected Round 8 tables when available. Keep the ten rows labelled as derived estimates, not direct ONS observations.
