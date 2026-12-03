# 246c: does phase two drive the L drain?

Analysis only; nothing under `model/` changed. Household arm, `median_mid`, the 207c schedule, seed 20261118, **200 paths (directional only)**, n 3, p 0.75, o 20 bp, case E0, x of 1, 2, 3, 5, 10%. Driver `run.py` (the commitment-brake pattern: a `Replacement` subclass put in place for the run and restored), tables `tables.py`. Numbers: `boundary.csv`, `by_case_x.csv`, `series_by_case_x.csv`, `equality.json`, `phase_two_points.json`.

## Answer
**The inference does not hold: phase two is about a third of the drain, not most of it.** With the six phase-one taxes alone, L still reaches zero.
- At x 5% the political failure share is 75% as now and **51% with the six only**: phase two accounts for 24 points, 32% of the failures; the other two thirds fail without it. At x 10% it is 95.5% against 67% (30%), at x 3% 46% against 33.5% (27%), at x 2% 18.5% against 16% (14%).
- **L at the median, six only:** it does not reach zero at x 5% (median L 114% of GDP in year 50, 16% in year 100, though 42.5% of paths are at zero by year 100 and 51% empty at some point after the fill); it does at **x 10%** (median L zero from year 61, against year 37 now). At x 1% to 3% it never does (median L 391% of GDP at year 100 at x 3%).
- **The 75% boundary** moves from 2.24 now to **2.51 with the six only** (case b) and 2.32 at half pace (case c): both still between x 2 and 3. Switching phase two off lifts it by 0.27 points of x.
- Phase two is a real but secondary drain: by pace (m 0, 0.05, 0.1, 0.2) the failure share at x 5% is 51, 62, 75, 85%.

## Political success by case and x (share of paths without a political failure; the line is 75%)
| Case | x 1 | x 2 | x 3 | x 5 | x 10 | Boundary x (linear) |
|---|---|---|---|---|---|---|
| (a) as now | 99% | 81.5% | 54% | 25% | 4.5% | **2.24** (between 2 and 3) |
| (b) six only | 99% | 84% | 66.5% | 49% | 33% | **2.51** (2 and 3) |
| (c) half pace (m 0.05) | 99% | 83% | 58% | 38% | 10% | **2.32** (2 and 3) |
| (d) gated | 99% | 81% | 54% | 26% | 5.5% | 2.22 (2 and 3) |
| (e) double pace (m 0.2) | 99% | 76.5% | 49% | 15% | 1% | 2.05 (2 and 3) |

The boundary is interpolated linearly between grid points and is indicative; the case-(a) value is 2.24 on this grid, the same as the earlier 217c reading. Fund failure (refunds or costs unpaid) stays at 0 to 1% of paths for x up to 5 in every case and is 0.5% (b) to 4% (e) at x 10.

## Base point, the size of the shortfall and the six (x 5%)
| Case | Failing paths: years unmet (median) | Unmet share of what was committed (median, failing) | First unmet year (median) | Nine taxes replaced at year 100 | Phase two replaced at 100 | Phase two opens (median year; paths never) | Net M1 median, year 100 |
|---|---|---|---|---|---|---|---|
| (a) | 46 | 39.8% | 52 | 39.4% | 18.6% | 26; 7% | -4.16 |
| (b) | 44.5 | 30.7% | 48 | 25.6% | 0 | never | +0.07 |
| (c) | 45.5 | 35.9% | 52 | 33.5% | 10.6% | 26; 7% | -1.81 |
| (d) | 45 | 38.7% | 53 | 39.1% | 18.1% | 28; 12.5% | -3.97 |
| (e) | 50 | 46.2% | 49 | 48.0% | 30.2% | 26; 7% | -5.77 |

T(six, 0.5) and T(six, 0.9) are the same in every case (the six are unaffected until phase two opens): at x 5% the median year is **15 and 23** (never 0% and 1.5% of paths), at x 2% 30 and 50, at x 10% 10 and 14. The six are 99.5% replaced at year 100 at x 5% in all cases. Replaced-share, shortfall and first-unmet measures for every x are in `by_case_x.csv`.

**Receipts and demand (x 5%, medians, % of GDP, years 10 / 25 / 50 / 100):**
| Case | D | M1a | M1b | M1c | Net M1 | L |
|---|---|---|---|---|---|---|
| (a) | 2.0 / 8.1 / 10.9 / 11.6 | 1.14 / 0.82 / 0.70 / 4.64 | 2.82 all | -2.1 / 4.4 / 5.7 / -1.7 | 0.13 / 0.25 / 0.17 / -4.16 | 48 / 101 / 64 / 0 |
| (b) | 2.0 / 8.1 / 8.1 / 8.1 | same | 2.82 all | -2.1 / 4.4 / 3.6 / -1.5 | 0.13 / 0.25 / 0.26 / 0.07 | 48 / 101 / 114 / 16 |
| (e) | 2.0 / 8.1 / 13.5 / 13.5 | same | 2.82 all | -2.1 / 4.4 / 5.1 / -1.7 | 0.13 / 0.25 / 0.08 / -5.77 | 48 / 101 / 20 / 0 |

M1a and M1b are identical across cases (the wealth tax and the other receipts do not depend on phase two), so the whole difference is demand D and the fund's return M1c. D stays at the six's 8.1% of GDP in (b) while receipts stall near 9%; the six alone already leave net M1 near zero (0.07 at year 100, p10 -3.2 at year 50). Quantile bands by year (p10, median, p90) and the share of paths with L at zero by decade are in `series_by_case_x.csv` and `phase_two_series.npz` for every case and x.

## Net M1 and the first unmet year
The year net M1 first turns negative equals the first unmet-commitment year on 198 or more of 200 paths in each of the four cases I checked (a at x 5%: 200 of 200; the other paths differ by one year), and the shares match (success 25% at x 5% in (a) is also the share of paths where M1 never turns negative). I report it as observed; I did not test why.

## Case (d), the gate
Opening phase two only after the six are 90% replaced and L has met its target 5 years running changes almost nothing (x 5%: 74% failure against 75%). Phase two opens at median year 28 against 26, and not at all on 12.5% of paths against 7%. The gate is a latch evaluated while the fund is healthy, so it does not close again when L later falls; the later failures are untouched.

## Equality of case (a) with 217c
`equality.json`. **Criterion not met on current main, met before 241c.** The same driver, on the code before 241c's dead-line tolerance change (commit `41f6f97`), gives **0 differences** in all counts: 5 of 5 aggregate measures, 205 per-path fields, 112 series of 217c and 60 of 233c, 30 of 240c. On current main (after 241c changed the tolerance in `arm.py`) one path differs in four per-path fields at every x (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`), by up to 3.1 bn in `dL_repl`, and one headline measure differs (`D_over_3A_max_median`, 1.6108 to 1.6104 at x 5%); no failure, fund or political measure changes. Across all 25 runs, comparing current main with the pre-241c code: 28 of 1725 measure values differ (decade-median M1a by at most 0.3%, `D_over_3A_max_median` twice, `political_gbp_bn_sum_mean` once at x 10%, case e: 32541.900 against 32541.885 bn) and none of the 25 political failure shares. The committed outputs are from current main. The stored 217c files predate 241c.

## Limits
- One seed and 200 paths: a 1-path difference is 0.5 points; the differences between (a), (c) and (d) at x 1 to 3 are at most 8 paths (4 points) and are not separable from noise; (b) against (a) is 25, 48 and 57 paths at x 3, 5 and 10, and (e) against (a) 10, 20 and 7. The boundary is bracketed by a five-point grid (x 2 and 3 for every case) and interpolated.
- The household arm is approximate (216c). One schedule (207c), one `median_mid` point, E0 only, p 0.75.
- Case (d) is a latch with a threshold of 90% and 5 years; other gates (a re-closing gate, a different threshold) were not run. Phase two at half or double pace changes only the multiplier m of the three taxes together; the three taxes are not separated.
- Not run: the legacy arm, other x between the grid points, other n, p, o, E1 to E3 (out of scope), and the combination with faster wealth growth (237c, 247c).
