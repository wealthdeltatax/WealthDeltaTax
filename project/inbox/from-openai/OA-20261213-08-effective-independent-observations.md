---
id: OA-20261213-08
type: brief-deliverable
question: Is the 0.30 lag-1 autocorrelation measured on the JST series, and which test reads the 63 effective observations?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: model-specs/inputs.md lines 133-142; model/model_v3/core/returns.py lines 41-46; tests/model/model_v3/test_returns.py lines 1-27; model-specs/parameter-provenance.csv row I-D1g
verified: read-only
confidence: high
status: new
---

## Answer

Yes. The 0.30 is the sample lag-1 autocorrelation of the 117 annual UK real-return observations in the JST R6 pack (1896-2019, with 1940-46 absent). The effective-observation calculation gives 63: **derived** (117 × (1 − 0.30) / (1 + 0.30) = 63). The test that asserts 63 is **R1** in `tests/model/model_v3/test_returns.py`, `test_r1_sample_statistics_are_pinned_and_agree_with_the_register`. It asserts `round(st['n_eff']) == 63`; it does not load I-D1g as a register input. It loads I-D1a, I-D1b and I-D1b2.

## Evidence

- `model-specs/inputs.md`, D1 return rows (lines 133-142): I-D1b2 says “Central: sample” and gives 0.30; the coverage is “UK 1896-2019, 117 years, 1940-46 absent”. I-D1g gives the formula `117 x (1 - 0.30)/(1 + 0.30)` and 63.
- `model/model_v3/core/returns.py`, `sample_stats` (lines 41-46): `n_eff` is calculated as `len(r) * (1 - rho) / (1 + rho)`.
- `tests/model/model_v3/test_returns.py` (R1): `PIN = {'n': 117, ..., 'lag1': 0.303}`; `IDS = {'mean': 'I-D1a', 'sd': 'I-D1b', 'phi': 'I-D1b2'}`; the test checks `round(st['n_eff']) == 63`.
- The provenance CSV labels I-D1g “computed in the register, no outside source”. It is a derived diagnostic, not an independently sampled input.

## What I could not check

I read the repository code and test but did not execute them. The repository text establishes the sample statistic and the test assertion; no separate statistical test of the AR(1) effective-sample-size approximation is described here.

## Suggested next step

The guru can close the question with the R1 test as the consumer and retain I-D1g as a derived diagnostic rather than an independent input.
