# 426c S3: the fund-size rule on the 14 council cells

Run 49730651598 (the branch at c620c047, 425c merged in; 798 runs: 14 cells x {unconstrained, 18 rule settings} x 3 seeds, 500 paths, 300 years). Tables: `tables_sweep.md`; the settings are the 18 of confidence 1-in-6, 20, 200 x horizon 1, 5 x `commit_share` 0, 0.5, 1. Predictions were written first (`predictions.md`).

## Result: the rule as specified fails at every setting
- **Breach**: with the rule on, 99.8 to 100% of paths breach (a breach: replaced revenue not raised above 0.01% of GDP in a year), in all 756 runs. Without it, 0 to 0.8%. The breach is large: 56 to 100% of paths have a gap of 20% of GDP or more (mean 81%).
- **The fund**: at year 100 the median fund is 22 to 97% of GDP (x 20 to x 70: 24 to 97%; P90 59 to 198%), which is the fund's own floor S* + L*, against 2.2 to 13 times GDP unconstrained. It does not follow T: confidence and horizon move it by at most 18%, `commit_share` by at most 8%.
- **The nine** are reached sooner (median 41 to 92 years against 89 to 123 unconstrained at x 20 to x 70; the six in 10 to 11 years against 22 to 55) and the share that never gets there is about the same (0 to 48% against 0 to 46%). But every path breaches on the way: the nine are "replaced" on paper and not paid for.
- **Binding term by decade** (756 runs x 10 decades): c in the first decade everywhere (693 of 756); from the second decade d where `commit_share` is above 0 (about a third of cases overall), c otherwise; b in about 4%; a never.
- The release was skipped in a council reversal year in 0.3 to 12% of years.

## Why: the commitment arrives after the release
In the first decade nothing has been replaced yet, so the replacement commitment d is 0 and T is the stress capital alone (5 to 20% of GDP at 1-in-20 to 1-in-200). The rule releases everything above L* as extra replacement, the council replaces the six in 11 years, and the fund is at its floor. d then grows to 70 to 90% of T (`commit_share` 0.5 and 1), but the fund cannot be rebuilt: T is above the fund for the rest of the run and nothing in the rule refills it. The rule sizes the fund by the commitment *so far*; the model's commitment is the nine's replaced revenue *once replaced*, which the council takes on after the fund is gone. That is a design property of the reading taken (d from this year's D), not a bug in the hook: the S1 numbers (the fund at 1.8 to 8 times T) were the unconstrained fund, in which the commitment accrues with the fund still there.

## Predictions against the result
| prediction | result |
|---|---|
| 1 share 0: same fund at every confidence and horizon, at the floor | held: fund 22 to 97% of GDP at all six pairs |
| 2 shares 0.5 and 1 size the fund by d, 1.1 to 8.6 times GDP | failed: the fund is at the floor at every share (spread over share at most 8%) |
| 3 breach at or under 5% for shares 0.5 and 1 | failed: 99.8 to 100% |
| 4 the nine are as soon, never-nine within 2 points | half: sooner by 30 to 50 years, never-nine within 2 points; with breach on every path |
| 5 c in decades 1 to 3, d from decade 5 | partly: c in decade 1, d from decade 2 where the share is above 0 |
| 6 if breach exceeds 5% the rule costs the nine | held: it does, in the sense of 3 |

## What this does and does not say
- It says the rule, as a release against the commitment seen so far, is unsafe whatever confidence, horizon and commit share are chosen; none of the 18 settings has breach under 5%, so there is no range of fund sizes the rule can give.
- It does not say a fund-size rule cannot work. The unconstrained fund is 1.8 to 8 times the four-term target (S1) and the failure is of timing. Two readings to test next, not built: d as the commitment *at completion* (the whole of the nine's replaced revenue, known from the schedule, not this year's D), so that T is high from year 1; or no release until the replacement is done. Either is a design choice for the author; neither is in 426c.
- The stress terms (confidence, horizon) hardly matter here: the failure is decided by d.
