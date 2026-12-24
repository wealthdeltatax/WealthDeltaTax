# 498c: the size of the short reserve

Run 51581648907, 240 of 240 jobs, no unsettled path, every walk stepped, S at 1.46% flat, 9.2 runner-hours in the cells. Recommended policy (Fast T2, band 40 to 80), 489c's six scenarios and the two centrals, 3 seeds of 1,000 paths. Rows: `rows.csv` (sha256 4b0c0836676881b0e8be172fc41f067265e1248408503949c14edfcc6c075cf7), `series.csv.gz`; all read-outs by arm and scenario: `tables.md`. Model results under named scenarios, not forecasts. No level is chosen: the author chooses.

S is `s` reserve units A (today s = 6). "Added" raises S's target and leaves L's. "Moved" also takes (s - 6) A off L's target (`l_target_less`). `sb1.5` sets S* = 1.5 x the largest refund of the last 10 years.

## Answer
**No size tried brings tier 1 under 10% in all eight scenarios.** By scenario, added arms:

| scenario | tier 1 %: s6 | s9 | s12 | s18 | s24 | first s under 10% / 5% / 1% |
|---|---|---|---|---|---|---|
| central b | 0.9 | 0.6 | 0.4 | 0.3 | 0.3 | 6 / 6 / 6 |
| central a | 26.8 | 19.3 | 16.3 | 13.4 | 12.1 | none |
| X1-1929-y5-a | 27.0 | 19.1 | 15.9 | 13.5 | 11.9 | none |
| X2-y30-a | 40.2 | 26.2 | 21.9 | 17.5 | 16.0 | none |
| res10-a r3.5 | 56.3 | 38.9 | 31.3 | 16.2 | 9.0 | 24 / none / none |
| res10-a r4.74 | 62.5 | 41.2 | 33.7 | 17.0 | 9.7 | 24 / none / none |
| res10-a r5.5 | 64.3 | 43.0 | 35.1 | 18.8 | 10.4 | none |
| X5-y30-a | 73.4 | 68.1 | 65.3 | 63.5 | 63.2 | none |

## What it costs (added)
| arm | retired P50, central a | fund year 100, central a, % GDP | worst tier 2 % | worst short >0.5% GDP % |
|---|---|---|---|---|
| s6 | 89 | 1367 | 0.13 | 0.37 |
| s9 | 94 | 1268 | 0.03 | 0.27 |
| s12 | 97 | 1192 | 0.00 | 0.33 |
| s18 | 105 | 1035 | 0.00 | 5.23 |
| s24 | 112 | 908 | 0.00 | 22.43 |

- s = 9 and 12 cut tier 1 by up to about half and remove most or all tier 2, for 5 to 8 years later retirement in central a.
- From s = 18 the replacement falls short far more often (central b: 5% of paths, 22% at s = 24), and retirement starts years later.

## Moved from L: the plan mostly never starts
In every moved arm and scenario the median path never starts retiring a tax, and 70 to 100% of paths are unfinished at year 300. A start needs `Lt > 0` (`model/model_v3/core/replacement.py:292`), and early L* is about 3 A, so taking 3 A or more off it sets it to zero. The zero shortfall and the tier 2 figures of these arms describe a fund that is mostly not replacing any tax; **they are not a cost of moving reserve and should not be compared with the added arms.** Pauses among started years fall (central a: 28% to 17 to 21%) over the few paths that start. Measuring a moved target would need a different start condition or a smaller k (under 3); neither was run.

## sb1.5
The stress-based target makes tier 1 certain (100% of paths, up to 61% of GDP drawn at the median): early on there are few refunds, so S* is near zero. It keeps retirement as early as s = 6 and the fund larger.

## The L draws (the brief's S1 question)
At s = 6, a path with a draw has 1 to 2 draw years at the median, 1.3 to 2.8% of GDP in total; the first is around year 100 (year 50 in X5). The largest year reaches 6.7% of GDP at P90. So: few events, not many small ones. The 488c and 489c series did not hold the draws; these are from this run's control arm.

## Checks
- Control against 488c (24 cell-seeds, 358 shared columns): 354 are equal. `M1`, `M1c` and their `_own` forms differ: 497c (merged after 488c's run) credits S at its own rate. This run's `M1` and `M1c` equal 488c's `M1_own` and `M1c_own` exactly. **Do not quote `M1_own` or `M1c_own` from this run:** the measures still subtract the gap, now twice.
- The lever: off gives the rough run's numbers unchanged (only `levers_sha256` differs); hand case and stepped-equals-passes in `tests/model/model_v3/`.
- 3,000 paths a scenario: a share of zero means at most 0.1%.
