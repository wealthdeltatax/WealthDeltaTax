# 247c: reinvest the yield (wealth that compounds, 0 to 100% of the yield)

Analysis only; nothing under `model/` changes. Household arm, `median_mid`, 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, case E0, p 0.75, o 20 bp, x 1 to 10%. Driver `run.py`, tables `tables.py`. Numbers: `summary.csv`, `boundary.csv`, `wealth_by_decade.csv`, `measures_by_decade.csv`, `factors_by_decade.csv`, `p14.csv`, `fundmoves_s100.csv`, `equality.json`, `s<PCT>_*.json|npz|csv`. **One seed and 200 paths: every figure is directional, not a point estimate** (one share of 0.5% of paths is 1 path; a gap of under about 5 points of failure share between neighbouring s is inside the noise).

## Answer
- **Reinvesting the yield moves the picture a long way, and all of it comes through wealth growth.** The household arm consumes the regime yield (gain = r − y on net financial and pension, y = 4.261%). Reinvesting a share s adds s·y to those two gains. Realised growth of payer wealth over GDP goes from −0.07% a year (s 0) to 0.13, 0.40, 0.61, 0.84, 1.07, 1.31, 1.62, 1.92, 2.26, **2.62%** (s 10 to 100). The 75% boundary x goes from 2.2 (s 0) to 3.2 (s 50), 4.8 (s 80), 5.9 (s 90) and **6.7 (s 100)**. Political success at x 5% goes from 25% to 52%, 74%, 81%, **83%**.
- **s 100 is above the 236r range.** It gives 2.6% a year, 0.5 points above the high case (2.1%); payer wealth over GDP goes from 5.3 (decade 1) to 59.6 (decade 10), a factor of 11. s of about 51% gives the central 1.1% and s of about 85% the high 2.1% (linear interpolation on the grid).
- **The L drain mostly goes at the top of the range.** At x 5% the paths where L empties after it first fills fall from 75% (s 0) to 47.5% (s 50), 26.5% (s 80), 17% (s 100); the share at zero in year 100 from 67% to 22%, 7%, 3.5%. At s 100 the median L in year 100 is 1,890% of GDP (s 0: 0), so the fund no longer runs dry in the median path; it does in a minority.
- **Fund failure does not move** (1 to 3% of paths at x 5%, 2 to 11% at x 10%, no trend in s).

## Table (x 5% unless stated)
| s % | Extra gain pp | Growth %/yr | Payer W/GDP dec 1 → 10 | Boundary x | Success x 1 / 2 / 3 / 5 / 10 | L ever empties | L at zero y100 |
|---|---|---|---|---|---|---|---|
| 0 | 0 | −0.07 | 5.05 → 4.67 | 2.24 | 99 / 81.5 / 54 / 25 / 4.5 | 75% | 67% |
| 10 | 0.43 | 0.13 | 5.06 → 5.49 | 2.31 | 99 / 83 / 57.5 / 30.5 / 5.5 | 69.5% | 58.5% |
| 20 | 0.85 | 0.40 | 5.06 → 7.22 | 2.39 | 99 / 84.5 / 60 / 36 / 7 | 64% | 49.5% |
| 30 | 1.28 | 0.61 | 5.06 → 8.93 | 2.58 | 99 / 85.5 / 67.5 / 42 / 11 | 58% | 43% |
| 40 | 1.70 | 0.84 | 5.08 → 10.9 | 2.80 | 99.5 / 87 / 72 / 48 / 17.5 | 52% | 28.5% |
| 50 | 2.13 | 1.07 | 5.12 → 13.6 | 3.21 | 100 / 90 / 79 / 52.5 / 22.5 | 47.5% | 22% |
| 60 | 2.56 | 1.31 | 5.16 → 17.5 | 3.50 | 100 / 93 / 82.5 / 57 / 26.5 | 43% | 16% |
| 70 | 2.98 | 1.62 | 5.19 → 23.0 | 4.10 | 100 / 94.5 / 84.5 / 65.5 / 34 | 34.5% | 9.5% |
| 80 | 3.41 | 1.92 | 5.23 → 31.1 | 4.83 | 100 / 95.5 / 88 / 73.5 / 40 | 26.5% | 7% |
| 90 | 3.84 | 2.26 | 5.27 → 42.9 | 5.85 | 100 / 97 / 93 / 80.5 / 49 | 19.5% | 4% |
| 100 | 4.26 | 2.62 | 5.32 → 59.6 | 6.73 | 100 / 98.5 / 95.5 / 83 / 53 | 17% | 3.5% |

Boundary x: the last x with failure share at most 25% on the 1 to 10 grid, plus a linear interpolation. "Success" is one minus the failure share (the 75% line). Failure and fund failure at every x: `boundary.csv`. The all-line wealth over GDP is within 0.7 of payer wealth in decade 1 and equal from decade 6 at s 100 (`wealth_by_decade.csv`).

## s 0 is 217c, with one note
At s 0 the run reproduces the 217c screening run (`results/217c-screening/household_2_X_*`) and the 237c flat case with **0 differences when the model is at the 217c/237c commit (dead-line floor 1e-12)**: 340 headline measures, 410 per-path arrays, 140 summary series. On current main (the 241c floor 1e-7, `aa8458a`) **1 of 340 headline measures differs** (`D_over_3A_max_median` at x 5%: 1.6104 against 1.6108) and 40 of 410 per-path arrays (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`, at every x; up to 1e-4 relative) and 20 refund summary series, because the floor now sends cap dust to zero. No failure, fund failure or P14 measure changes (checked by rerunning s 0 with the old floor: 0 differences; `equality.json`). The s 10 failure shares and growth equal 237c's `yield10` case.

## Does the yield enter the tax base, and is it taxed?
- **It enters the base as gain.** The WDT base is the year's change in net wealth (`wgain`). Reinvested yield raises the closing wealth of net financial and pension, so the next year's base and the year's gain both rise by it. F3 (gain over wealth) at x 5%, decade 1 goes from 2.8% (s 0) to 4.7% (s 100) and decade 10 from 3.8% to 6.7%.
- **Nothing taxes the yield itself.** In the arm there is no income or capital-gains tax on the yield, and consumed yield (the s 0 case) is not taxed either: the tax acts on the wealth change only. So reinvesting does not add a tax on the yield; it adds base.
- **Caveat: possible double counting at s > 0.** Convention A says saving carries the retained yield once. The arm's saving rule still credits the saving from income, and s·y is added on top as a gain; I did not separate how much of the reinvested yield the saving rule already retains. The effect is that the true "extra gain" at a given s may be below s·y. A check on this belongs to the guru; it does not change the ranking in s.

## Factors F1 to F4 (x 5%, `factors_by_decade.csv`; pooled, median and mean rows for x 1, 5, 10)
M1a = F1 × F2 × F3 × F4 (wealth/GDP × average rate on gains × gain/wealth × net settlement factor). At x 5%, pooled:

| | s 0 d1 | s 0 d5 | s 0 d10 | s 100 d1 | s 100 d5 | s 100 d10 |
|---|---|---|---|---|---|---|
| F1 W/GDP | 5.02 | 5.09 | 5.63 | 5.58 | 16.10 | 89.3 |
| F2 rate on gains | 0.178 | 0.120 | 0.109 | 0.186 | 0.264 | 0.602 |
| F3 gain/wealth | 0.028 | 0.034 | 0.038 | 0.047 | 0.068 | 0.067 |
| F4 net settlement | 1.56 | 1.13 | 1.05 | 1.28 | 0.45 | 0.11 |
| M1a % GDP | 3.9 | 2.4 | 2.4 | 6.2 | 12.9 | 38.8 |

- **F1 carries the s effect** (5.6 to 89 at s 100; pooled is far above the median, 58.7, because a few paths grow more).
- **F2 climbs with s** (0.19 to 0.60) and **F4 falls to 0.11**: at s 100, decade 10, in-life settlement net is 0.2% of the gain (F4a) and death settlement 1.2% (F4b). I did not trace why; listed below.

## Measures by decade (x 5%, median over paths of the decade mean; `measures_by_decade.csv`)
| % GDP | s 0 d1 | s 0 d5 | s 0 d10 | s 100 d1 | s 100 d5 | s 100 d10 |
|---|---|---|---|---|---|---|
| M1a (tax − refunds) | 3.6 | 1.9 | 1.6 | 5.8 | 12.3 | 22.2 |
| Net M1 | 0.06 | 0.20 | −5.1 | 0.08 | 0.97 | 3.5 |
| D (refund outlay) | 0.6 | 10.4 | 11.6 | 0.6 | 10.5 | 16.3 |
| L (fund) | 19.9 | 79.6 | 0 | 26.0 | 443 | 1,707 |
| L share at zero (last year of decade) | 0 | 32.5% | 67% | 0 | 3.5% | 3.5% |

p10 and p90 and the other s are in the CSV. D is about the same through decade 5 across s (10.4 and 10.5 % of GDP), as in 237c: what changes is the receipts side.

## P14 shortfall measures (x 5%, `p14.csv`; failing paths, median)
| | s 0 | s 100 |
|---|---|---|
| P14a unmet years | 46 | 11 |
| P14b unmet share of committed replacement | 40% | 7% |
| P14d first unmet year (median; p10 to p90) | 52 (34 to 84) | 55 (34 to 92) |
| P14d share of years 71 to 100 unmet (median) | 100% | 17% |
| P14c cumulative shortfall (% GDP-years) | 267 | 60 |
| Never-unmet share | 25% | 83% |

When failure occurs the shortfall is far shorter and smaller at s 100 (the check `raw.r['P3']` equals the P14c total, difference 0.0). The first unmet year is about the same (52 and 55); what s changes is how long the shortfall lasts. Other x and the all-path rows: CSV.

## Against 237c's cases
| | Extra gain pp (classes) | Growth | Boundary x | Success x 5 |
|---|---|---|---|---|
| 237c flat | 0 | −0.07 | 2.24 | 25% |
| 237c central (1.1%) | 1.82 (all four classes) | 1.10 | 5.24 | 78% |
| 237c high (2.1%) | 3.58 (all four) | 2.10 | beyond 10 | 100% |
| **247c s 51 (about)** | 2.2 (financial, pension) | 1.1 | 3.2 | 52.5% |
| **247c s 85 (about)** | 3.6 (financial, pension) | 2.1 | 5.3 | 77% |
| 247c s 100 | 4.26 (financial, pension) | 2.62 | 6.7 | 83% |

At the same realised wealth growth the yield route gives a **lower boundary** than 237c's all-class case (3.2 against 5.2 at 1.1%; 5.3 against beyond 10 at 2.1%). Growth in payer wealth over GDP is therefore not the only driver: where the gain lands matters (financial and pension against property and physical assets too), but I did not decompose it. The 237c cases remain the better statement of "if wealth grows at 1.1% or 2.1%"; 247c says what reinvesting the yield alone buys.

## Which s should be the default? (author's call; data only)
- **s 100 is the upper end, not a neutral default.** It is the only point where the high-case growth is exceeded (2.62% against 2.1%), and the pace is the full 4.3-point yield reinvested for a century (59.6 times GDP in decade 10). The brief leans to 100% or nearly.
- **If the default should sit inside the 236r range:** s of about 50% (central 1.1%) or about 85% (high 2.1%). "Nearly 100%" in the sense of s 90 (2.26%) is just above the high case.
- **What the choice does to the headline:** the boundary at s 50 is 3.2%, at s 85 about 5.3%, at s 100 6.7%; the 75% line moves from x 2 to x 3 to x 5 to x 6. The ordering is the same for every s: a wealth tax at x 2% passes (the 75% line) at any s; at x 5% it passes (75%) only from about s 82 (s 80: 73.5%, s 90: 80.5%).
- **"Does L run dry" changes from "usually" to "sometimes".** At s 0 L empties after the fill in 75% of paths at x 5% and is at zero in the median path by year 100; at s 100 it empties in 17% and at zero in 3.5% in year 100, with the median L at 1,890% of GDP. Fund failure share is unchanged at 1 to 3%. At x 10%, 47% of paths still fail politically at s 100.

## Unexpected behaviour of the arm (listed, not changed)
1. **Scale in the late decades.** At s 100, M1a is 22% of GDP in decade 10 (median; 39% pooled) and L 1,707% of GDP; payer wealth is 60 times GDP and the average rate on gains 46 to 60%. Arithmetic of compounding, not a forecast; the early decades (1 to 3) are where the result is usable.
2. **F4 below 1 and falling to 0.11.** The net settlement becomes a small part of the gain as wealth compounds (in-life net 0.2% of the gain at s 100, decade 10); cause not traced. Worth the guru's attention.
3. **The fund's safe return has no effect on any measure.** `high_fundmoves` in 237c found the same. Here, at s 100, the series passed to the fund differs by 4.26 points (13.6% against 17.9% in year 1, path 1) between "held" and `--fund-moves`, and every headline measure at x 1 to 10 is identical to the last digit (`fundmoves_s100.csv`). The waterfall measures do not read it.
4. **s 0 differs slightly from the stored 217c run on current main** (above): the 241c floor.
5. **Double counting** of retained yield (above).

## Reproduce
`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/247c-reinvest/run.py` (about 30 s per s, 11 values, 2 cores), `python -I results/247c-reinvest/run.py --s 100 --fund-moves`, `python -I results/247c-reinvest/tables.py`. Not run: more seeds, more paths, the yield on other classes, consumption by the very rich, saving rates (out of scope).
