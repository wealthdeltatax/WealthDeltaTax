# 237c: wealth that outgrows GDP (screening rerun)

Analysis only; nothing under `model/` changed. Household arm, `median_mid`, seed 20261118, 200 paths, the 207c schedule, n 3, case E0, p 0.75, o 20 bp, x 1 to 10% (the 217c base point is x 5%). Driver `run.py`, tables `tables.py`; the numbers below are in `boundary.csv`, `base_point.csv`, `wealth_by_decade.csv`, `equality.json` and `*_points.json`.

## Answer
- **Receipts are too pessimistic, and by a lot, if wealth over GDP rises.** At the base point (x 5%) the political failure share is 75% flat, 22% at 1.1% a year (central) and 0% at 2.1% (high). The boundary x at the 75% line moves from 2 (flat) to 5 (central) and past 10 (high).
- **The L drain is the political failure.** At x 5% the paths where L empties after it first fills are exactly the paths with a political failure, in every case checked (flat 150 of 200, 0.7%: 97, central 44, 1.6%: 2; no path in one set and not the other). The refund outlay D (% of GDP) is the same in every case to year 50 (2.0, 8.1, 10.9 to 11.0), so what removes the failure is the receipts side, all of it: M1a at year 10 is 1.1% of GDP flat and 2.8% central.
- **The drain does not remain in the high case.** L is never empty after the fill at 2.1% (0 of 200 paths, x 5%). It is nearly gone at 1.6% (1% of paths) and still there at 1.1% (22% of paths; 2% of paths at zero in year 50, 3% in year 100). On this grid it stops between 1.1% and 1.6% a year, and the share of paths where L ever empties after the fill falls 75, 61.5, 55.5, 48.5, 22, 1, 0% at flat, 0.3, 0.5, 0.7, 1.1, 1.6, 2.1% (a slow fall to 0.7%, then a steep one between 0.7% and 1.6%).
- **Read the late years as arithmetic, not forecast.** Compounding 1.1% for 100 years takes payer wealth from 5.0 to 14.4 times GDP and 2.1% takes it to 39 times; M1a at year 100 is 50% and 261% of GDP. The start of the horizon is where the result is credible; the 2.1% case is the full historical pace carried for a century.

## Cases and calibration
Targets from the 236r note (OA-20261202-03): wealth over GDP grows 0% (flat), 1.1% (central), 2.1% (high) a year. Extra real holding gain added to every class (property, net financial, physical, pension) as a driver override of `arm.household_inputs`, calibrated by secant at x 5% so that the **median over paths of ln(R10/R1)/90** hits the target (R: mean payer wealth over GDP in years 91 to 100 and 1 to 10). Three more targets map the drain (0.3, 0.7, 1.6%), and 0.5% is the all-class case matched to the 25% yield route.

| Case | Extra gain (pp) | Realised growth (% a year) |
|---|---|---|
| flat | 0 | -0.065 |
| 0.3% | 0.533 | 0.301 |
| 0.5% | 0.805 | 0.499 |
| 0.7% | 1.103 | 0.699 |
| **1.1% (central)** | **1.817** | 1.099 |
| 1.6% | 2.732 | 1.599 |
| **2.1% (high)** | **3.583** | 2.101 |

**The gain needed is larger than 235c's arithmetic** (1.26 and 2.26 pp for 1.1% and 2.1%): 1.82 and 3.58 pp. 235c's table did not include the tax's own drag on payer wealth and the saving ratios that scale with income, which the run does. The extra gain is a screening input, not a claim about returns: 1.8 pp on top of the 1.65% property and 0.94% financial gain is a sizeable rise.

The fund's safe return (built from the net financial gain in `arm.build`) is held at its 217c value in every case, so the cases change the receipts side only. The high case with the safe return allowed to rise (`high_fundmoves`) gives the same failure shares at every x, so holding it does not matter there. Not run for the central case.

## Wealth over GDP by decade (median over paths, x 5%)
Payer wealth over GDP (start-of-year wealth of the lines taxed that year), decade means:

| Case | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| flat | 5.05 | 4.69 | 4.71 | 4.67 | 4.63 | 4.66 | 4.52 | 4.72 | 4.75 | 4.67 |
| 0.5% | 5.08 | 5.41 | 5.57 | 5.88 | 6.34 | 6.61 | 6.58 | 7.19 | 7.74 | 8.14 |
| 1.1% | 5.27 | 6.09 | 7.00 | 7.77 | 8.86 | 10.02 | 10.90 | 12.38 | 13.60 | 14.44 |
| 2.1% | 5.87 | 7.62 | 9.66 | 12.22 | 15.92 | 19.59 | 22.51 | 27.29 | 33.44 | 39.28 |

All-line wealth over GDP is in `wealth_by_decade.csv` (flat 5.65 to 5.47, central 5.93 to 14.4, high 6.31 to 39.3 in decades 1 and 10).

## Base point detail (x 5%, medians over paths; % of GDP)
| Case | Year | M1a | M1 | D | S | L | Paths with L at zero |
|---|---|---|---|---|---|---|---|
| flat | 10 / 25 / 50 / 100 | 1.14 / 0.82 / 0.70 / 4.64 | 0.13 / 0.25 / 0.17 / -4.16 | 2.0 / 8.1 / 10.9 / 11.6 | 69 / 122 / 81 / 16 | 48 / 101 / 64 / 0 | 0 / 0 / 32.5% / 67% |
| central | 10 / 25 / 50 / 100 | 2.83 / 2.79 / 3.45 / 50.1 | 0.17 / 0.41 / 0.76 / 2.08 | 2.0 / 8.1 / 11.0 / 16.8 | 91 / 203 / 376 / 1076 | 64 / 174 / 348 / 1012 | 0 / 0 / 2% / 3% |
| high | 10 / 25 / 50 / 100 | 5.10 / 6.38 / 11.6 / 261 | 0.22 / 0.62 / 1.92 / 9.74 | 2.0 / 8.1 / 11.0 / 16.9 | 117 / 314 / 981 / 5146 | 82 / 271 / 908 / 4861 | 0 / 0 / 0 / 0 |

Refunds due are zero at the median in every case and year (the failures are the tails). The other cases are in `base_point.csv` (it also carries S, refunds and the share of path-years with L at zero after its first positive year: flat 33%, 0.7% 14%, central 3.7%, 1.6% 0.03%, high 0).

## Political failure share by x and the boundary at the 75% line
Failure share of paths (the 75% line is met at 25% or less); first column of the boundary is the last x that passes.

| Case | x 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | Last x passing | Boundary x (linear) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| flat | 1.0% | 18.5% | 46% | 60% | 75% | 80.5% | 87.5% | 92% | 94% | 95.5% | 2 | 2.2 |
| 0.3% | 0 | 13% | 33.5% | 49.5% | 61.5% | 73.5% | 78% | 83% | 89% | 93% | 2 | 2.6 |
| 0.5% | 0 | 9% | 26% | 44.5% | 55.5% | 65.5% | 74% | 78% | 82% | 89% | 2 | 2.9 |
| 0.7% | 0 | 5.5% | 17% | 35.5% | 48.5% | 56.5% | 66% | 74.5% | 78% | 82% | 3 | 3.4 |
| **1.1%** | 0 | 0 | 4% | 14% | 22% | 34.5% | 45% | 49.5% | 57.5% | 66% | **5** | **5.2** |
| 1.6% | 0 | 0 | 0 | 0 | 1% | 3% | 10.5% | 14% | 22.5% | 31% | 9 | 9.3 |
| **2.1%** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.5% | 0.5% | 1% | **10 or more** | beyond the grid |

The boundary is bracketed by the integer grid; the "linear" column interpolates the 25% crossing between two grid points and is indicative only. The flat row equals the 217c result (boundary between 2 and 3). The 0.5% case fails at x 3 by one point (26% against 25%), which is within what 200 paths can resolve (a 1-path difference is 0.5 points).

## Does the route matter? Reinvesting a share of the 4.26% yield
10% and 25% of the regime yield added to net financial and pension only (extra gain 0.426 and 1.065 pp), against an all-class gain calibrated to the same realised growth:

| Route | Growth | Failure x 3 | x 5 | x 10 | Fund failure x 10 | Boundary (last x passing) |
|---|---|---|---|---|---|---|
| yield 10% | 0.127% | 42.5% | 69.5% | 94.5% | 3.0% | 2 |
| all-class, same growth | 0.127% | 40% | 68% | 94% | 2.5% | 2 |
| yield 25% | 0.498% | 37.5% | 61% | 90.5% | 8.5% | 2 |
| all-class, same growth | 0.499% | 26% | 55.5% | 89% | 3.0% | 2 |

The route does not move the boundary at these growth rates (2 in all four), but at 0.5% the yield route leaves a higher failure share (61% against 55.5% at x 5) and a higher fund failure at x 10 (8.5% against 3.0%). Reinvesting a quarter of the yield gives only 0.5% a year of wealth growth, so 1.1% would need most of the yield to be reinvested; that case was not run.

## Equality of the flat case with 217c
`equality.json`: **0 of 340** headline measures differ over x 1 to 10 (34 measures per point); all 140 shared quantile series and all 410 per-path arrays at the base point are identical (the saved 217c file has no per-year means and no 233c series for the new wealth over GDP, so those were not compared). The extra gain is exactly 0, so the equality is by construction of the driver and it also confirms the patch changes nothing when off.

After the merge-time rebase onto main (241c changed the dead-line tolerance in `arm.py`), the flat case was rerun at HEAD: 1 of 340 headline measures differs from the committed output (`D_over_3A_max_median` at x 5%, 1.6108 to 1.6104); no failure, fund or political measure changes. The committed outputs are from the code before 241c.

## Not run, and cautions
- 200 paths and one `median_mid` point; a 1-path difference is 0.5 points. The boundary is bracketed to the integer x.
- The growth target is calibrated at x 5% (x does not touch wealth, 235c) and by the median over paths; the path-level growth differs.
- The L backstop and fund-empty shares of the waterfall are not monotone across cases (S-empty share at x 5%: 5% flat, 14.5% central, 3% high; L backstop 4.5%, 14.5%, 3%). I did not diagnose it; the fund S is positive in every path-year here by my own count, so the waterfall's `s_empty` follows a different definition. A candidate reason is that more paths hold L and so can use the backstop, which is untested.
- The household arm is approximate as 216c labels it; one schedule; legacy arm not run; the wealth-growth cases are screening scenarios (an assumed extra holding gain), not forecasts, and the 2.1% case is far outside the range the household arm was built for after about year 50.
