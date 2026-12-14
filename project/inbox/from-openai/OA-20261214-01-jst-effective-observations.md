---
id: OA-20261214-01
type: brief-deliverable
question: Does I-D1g's effective-observation calculation come from the JST series, and can its 117 observations and 0.30 lag-1 correlation be reproduced?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: https://www.macrohistory.net/database (JST R6 description and download, read 2026-12-14); https://www.nber.org/research/data/jorda-schularick-taylor-macrohistory (coverage and variables, read 2026-12-14); `model-specs/inputs.md` (I-D1g, main dbde9b7); `data/country-packs/GBR/manifest.json` (returns.csv source and vintage, main dbde9b7)
verified: read-only
confidence: medium
status: new
---

## Answer

**The formula is identifiable, but its inputs are not independently verified from the published source or the current pack.** I-D1g records (117(1-0.30)/(1+0.30)=63), which is the standard effective-sample-size adjustment for a first-order autocorrelation. The arithmetic is correct (63.0). JST R6 is the named source family for the model's return history, but the public documentation does not itself establish that the exact UK return sample used here has 117 observations or lag-1 autocorrelation 0.30. Keep I-D1g as a computed/model-derived value, not as an independently sourced observation, until the calculation is reproduced from the exact input series.

## Evidence

- The JST R6 source page describes annual data for 18 advanced economies from 1870, with 48 real and nominal variables, including long-run asset returns. It provides the R6 data download and separate documentation for returns.
- NBER's JST data page independently describes annual macro-financial coverage for advanced economies and the long-run return series.
- The pack manifest identifies `returns.csv` as JST Macrohistory R6, retrieved 2026-09-30, vintage JST R6. The manifest says the file has 150 rows; that count is not the same thing as the 117-observation calculation in I-D1g.
- `model-specs/inputs.md` records I-D1g as “Effective independent annual observations”, central 63, formula `117 x (1 - 0.30)/(1 + 0.30)`, and says “this note” rather than naming an outside source.

## What I could not check

I could not reproduce the 117 complete observations or calculate the 0.30 lag-1 autocorrelation from the precise return series read by the model. The JST documentation establishes the dataset, not those two derived inputs. The 150-row manifest count is a file-row count, not evidence that 117 is wrong; the exact sample/filter may be narrower.

## Suggested next step

Have a full agent trace the I-D1 return series and filters from the pack-generation code, then compute the number of complete annual observations and lag-1 autocorrelation directly. Record the series, sample years, missing-value rule and formula alongside I-D1g; retain 63 only if that reproduction returns it.
