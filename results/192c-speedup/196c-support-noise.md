# How few paths can the support group use? (brief 196c)

**Recommendation: 500 paths holds for all three outputs; 200 does not hold for any of them; nothing below 500 is recommended.** Measurement only: no model file, default count or test is touched. The author rules; adopting a count is a follow-up code brief.

## What was measured
`model/studies/run-cost/support_noise.py` (raw records and the generated tables in `results/192c-speedup/196c-support-noise/`). The support group alone (`evaluate(only=('support',))`, as 193c's level 1 runs it) on the first k of 1,000 return paths drawn as level 1 draws them (the paths are independent, so the first k are a k-path run), for k = 50, 100, 200, 500 and 1,000, with the five C1 seeds (20261118 to 20261122). Cases: the five `quick` grid points with S_central, and S_low and S_high at median_mid (7 cases, 175 evaluations, 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, main `e1145a4`). The named schedules are the ones the `quick` plan chose (192c's plan); no separate final-size plan was made, so "the central final point" is median_mid with the same schedules. Every leaf of O7 (the lower and upper edge; the first element is the constant 1.0), OD1 (8 alphas, two lines, mean and P10 and P90 over paths: 96 leaves per case, indices 0 to 2) and OW2 (9 cells; the one chunk value, which the group repeats over the chunk's paths) is recorded.

O7 and OW2 are one value per chunk and OD1 a mean and range over the chunk's paths, so a count k is a chunk of k paths. The final run averages the chunk values (10 chunks of 1,000 at N1 = 10,000), so its noise is the chunk noise over the square root of the number of chunks; the ratio to the 1,000-path design below holds at any chunk count.

## The rule
The C1 limit rule of 187c: limit = q x sd, q = 4.6126 (the 99th percentile of the range of 5 draws), sd across seeds at the full design (1,000 paths per chunk). A count "holds" when its results stay inside q x sd(1,000) of the 1,000-path mean for at least 99% of the leaves and cases. `ratio` is sd(k)/sd(1,000); the Monte Carlo law predicts sqrt(1000/k). (There are no accepted C1 limits for these three ids: 187c measured O1 to O4a, so the rule is applied to the support leaves' own 1,000-path noise.)

## Table, pooled over every case and leaf, by id and statistic (index 0 = point or mean, 1 = P10 or lower edge, 2 = P90 or upper edge)
| id | stat | paths | leaves | inside | median ratio | 90th pct ratio | sqrt(1000/k) |
|---|---:|---:|---:|---:|---:|---:|---:|
| O7 | 1 | 50 | 7 | 0.457 | 9.58 | 9.58 | 4.47 |
| O7 | 1 | 100 | 7 | 0.629 | 5.71 | 5.71 | 3.16 |
| O7 | 1 | 200 | 7 | 0.629 | 5.04 | 5.04 | 2.24 |
| O7 | 1 | 500 | 7 | 1.000 | 1.37 | 1.42 | 1.41 |
| O7 | 1 | 1000 | 7 | 1.000 | 1.00 | 1.00 | 1.00 |
| O7 | 2 | 50 | 7 | 0.886 | 2.87 | 5.52 | 4.47 |
| O7 | 2 | 100 | 7 | 0.914 | 1.57 | 3.78 | 3.16 |
| O7 | 2 | 200 | 7 | 0.971 | 1.39 | 2.17 | 2.24 |
| O7 | 2 | 500 | 7 | 1.000 | 1.67 | 1.69 | 1.41 |
| O7 | 2 | 1000 | 7 | 1.000 | 1.00 | 1.00 | 1.00 |
| OD1 | 0 | 50 | 98 | 0.682 | 6.13 | 12.01 | 4.47 |
| OD1 | 0 | 100 | 98 | 0.714 | 4.43 | 6.96 | 3.16 |
| OD1 | 0 | 200 | 98 | 0.784 | 2.55 | 6.34 | 2.24 |
| OD1 | 0 | 500 | 98 | 1.000 | 1.21 | 2.06 | 1.41 |
| OD1 | 0 | 1000 | 98 | 1.000 | 1.00 | 1.00 | 1.00 |
| OD1 | 1 | 50 | 98 | 0.633 | 4.29 | 7.37 | 4.47 |
| OD1 | 1 | 100 | 98 | 0.914 | 2.51 | 4.21 | 3.16 |
| OD1 | 1 | 200 | 98 | 0.961 | 1.99 | 2.92 | 2.24 |
| OD1 | 1 | 500 | 98 | 0.994 | 1.43 | 1.89 | 1.41 |
| OD1 | 1 | 1000 | 98 | 1.000 | 1.00 | 1.00 | 1.00 |
| OD1 | 2 | 50 | 98 | 0.765 | 3.08 | 6.46 | 4.47 |
| OD1 | 2 | 100 | 98 | 0.896 | 2.36 | 4.69 | 3.16 |
| OD1 | 2 | 200 | 98 | 0.943 | 1.86 | 2.30 | 2.24 |
| OD1 | 2 | 500 | 98 | 0.996 | 1.35 | 2.04 | 1.41 |
| OD1 | 2 | 1000 | 98 | 1.000 | 1.00 | 1.00 | 1.00 |
| OW2 | 0 | 50 | 63 | 0.689 | 3.78 | 5.18 | 4.47 |
| OW2 | 0 | 100 | 63 | 0.844 | 3.14 | 3.77 | 3.16 |
| OW2 | 0 | 200 | 63 | 0.933 | 2.82 | 3.64 | 2.24 |
| OW2 | 0 | 500 | 63 | 1.000 | 1.46 | 2.33 | 1.41 |
| OW2 | 0 | 1000 | 63 | 1.000 | 1.00 | 1.00 | 1.00 |

The 1,000-path rows are the reference (inside 1.000 by construction). The by-case table is in `results/192c-speedup/196c-support-noise/support-noise-tables.md`; the cases agree with the pooled rows (for example OW2 at 200 paths is 0.933 at every case, 0.689 at 50).

## Per output
| id | 500 paths | 200 paths | verdict |
|---|---|---|---|
| O7 (tolerant zone) | inside 1.000 both edges; ratio 1.37 and 1.67 (law 1.41) | lower edge inside 0.63, ratio 5.0 (law 2.2); upper edge 0.97 | **500 holds, 200 does not**; the lower edge's noise falls faster than the law between 200 and 500 (an edge on a grid, sd at 1,000 small: unexplained, 5 seeds) |
| OD1 (declaration curve) | inside 1.000, 0.994, 0.996; ratio 1.2 to 1.4 | inside 0.78 (mean), 0.96, 0.94; ratio 2.0 to 2.6 | **500 holds, 200 does not** |
| OW2 (CGT lock-in) | inside 1.000; ratio 1.46 (law 1.41) | inside 0.933; ratio 2.8 | **500 holds, 200 does not** |

## Time saved (measured, idle machine, one unit = one (chunk, schedule), median_mid S_central, best of 2)
| support count | the unit: one-path groups 2.9 s + support | against 1,000 | quick level 1 (15 units, 193c's 385 s total with the map) | final level 1 serial, 30 units per point x 5 points |
|---|---:|---:|---:|---:|
| 1,000 (now) | 33.6 s | 1.00 | about 385 s | about 1.4 h |
| 500 | 18.3 s | 0.54 | about 240 s | about 0.76 h |
| 200 | 11.2 s | 0.33 | about 175 s | about 0.47 h |

The `quick` and final figures are estimates from the unit times (the map, 60 s of `quick`, and the other parts are unchanged); a measured run of the lower count is the follow-up brief's job. A 500-path support group saves about 0.6 h of the final level 1 and about 2.4 minutes of `quick`, on 2 cores serial.

## Caveats
- Five seeds: the sd at 1,000 paths has a relative error near 35%, so a share inside near 0.99 is not resolved from 1.00; the statement is "at 500 paths 5 of 1,855 draws fall outside the limit (99.7% inside, all five in OD1's P10 and P90 leaves)", not a proven rate.
- OW2 does not depend on the household point or the schedule (its cells are identical in all 7 cases for a given seed and count), so its 63 pooled leaves are 9 independent cells; the shares for OW2 are over 9 cells x 5 seeds. Leaves that are exactly constant at every seed are dropped (sd 0).
- The final run's 10 chunks make every chunk-level noise 3.2 times smaller; the verdicts are about the ratio to the 1,000-path design, which is unchanged by that.
- The tolerance question (1e-9 on the other ids) is not touched; only O7, OD1 and OW2 move.
