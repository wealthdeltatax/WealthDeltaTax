# A second reading of run 9: what the stored data already says (brief 408c)

By `code`, 2026-12-15. No model run, no new lever. Every table below is built by `run_all.py` from the stored files of run **49184342133** (brief 392c, commit `fae72ed4`; the merged files on branch `results/288c-49184342133-chunk-1000`), checked against `INPUTS.sha256`; `tables.md` and `tables/*.csv` hold all of them and the source of each is printed under it. Prose numbers are read from those tables. Situations a and b are never pooled. Arm cells are three seeds of 1,000 paths; a grid cell is exact over 3,000 paths. The report is run 9's, read again; the predictions are the guru's.

**What is stored limits what can be said.** Per-path outputs exist only for the unreactive reference point (`paths.csv`, x 10, 10,000 paths a situation). The council and schedule cells are stored as quantiles and shares, so "which paths" is answered below as far as a quantile and a share go; no council path is identified.

## Answers in brief
1. **The council does not slow the six; it holds the nine, in a.** The council's six median is within 0.5 years of the unreactive six in all 14 cells. The nine is slow in three different ways: pace-bound at x 5 and 10, a half-replaced stall in a from x 20, and a funding wait of 20 to 62 years after the six in every cell from x 20 (the pace alone needs 1.4 to 5).
2. **The schedule moved breach so much because the fund sits near the level its own return needs.** Where the median fund is close to `l* = (D - take)/(r - g)` a small shift in the fund moves breach by tens of points; where it is far above (b x 10) it moves by 2.6 points. The guru's range was read at x 10; the same schedule at x 20 is in the other regime.
3. **The fund's return carries the fund from year 21 on, in the mean.** In a the return exceeds the take in every decade from year 21 at x 5 to 50, and is 97% of gross additions by years 91 to 100 at x 5 and 10, 91% at x 30. This is the mean over paths, carried by the minority whose fund compounds; the median path at a x 30 has fallen to 30% of GDP by year 100.
4. **The six flatten because of a fixed first step in year 8 and a floor that stops falling, not because of the pace.** At x 70 the six take 25 (a) and 22 (b) years: 8 to the first step, 10 for the floor (carry on), 5 to 7 above it. A pace up to 100 could take at most 4 years off.
5. **The misses cluster by type.** Where a variable is bounded the extreme cells were less extreme than predicted (breach and six at x 70); the council did better than predicted at x 40 and above; the schedule did more than predicted at x 20. Eight of the 13 missed cells are at x 40 and above, outside run 8's grid.

## 1. The council's remaining slowness, and when failure starts

**Council (lag 1, N1) by cell: years to the six and the nine, calendar years from launch, next to the unreactive cell on the same paths**

| sit | x | six_p10 | six_p50 | six_p90 | six never % | nine_p10 | nine_p50 | nine_p90 | nine never % | nine p50 unreact. | nine never % unreact. | nine p10 - six p10 | 100/x | breach % | breach % unreact. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | 5 | 150 | 175 | 206 | 0.13 | >300 | >300 | >300 | 100.0 | >300 | 100.0 | 151 | 20.0 | 0.03 | 0.4 |
| a | 10 | 79 | 96 | 119 | 0.57 | 198 | 226 | >300 | 14.2 | 226 | 13.8 | 119 | 10.0 | 0.73 | 14.8 |
| a | 20 | 43 | 54 | 76 | 0.13 | 104 | 178 | >300 | 39.6 | 148 | 46.5 | 62 | 5.0 | 0.17 | 62.3 |
| a | 30 | 33 | 42 | 64 | 0.00 | 76 | 270 | >300 | 47.1 | >300 | 61.3 | 43 | 3.3 | 0.03 | 82.9 |
| a | 40 | 27 | 34 | 58 | 0.03 | 64 | 272 | >300 | 47.2 | >300 | 68.1 | 36 | 2.5 | 0.03 | 92.4 |
| a | 50 | 23 | 28 | 48 | 0.00 | 62 | 252 | >300 | 44.8 | >300 | 72.7 | 39 | 2.0 | 0.03 | 96.3 |
| a | 70 | 21 | 25 | 43 | 0.00 | 57 | 182 | >300 | 35.6 | >300 | 75.7 | 36 | 1.4 | 0.03 | 98.1 |
| b | 5 | 136 | 147 | 162 | 0.00 | >300 | >300 | >300 | 100.0 | >300 | 100.0 | 165 | 20.0 | 0.00 | 0.0 |
| b | 10 | 72 | 79 | 89 | 0.00 | 180 | 194 | 215 | 0.1 | 194 | 0.0 | 108 | 10.0 | 0.03 | 0.6 |
| b | 20 | 41 | 45 | 53 | 0.00 | 93 | 106 | 194 | 0.2 | 103 | 3.3 | 52 | 5.0 | 0.53 | 40.7 |
| b | 30 | 32 | 34 | 42 | 0.00 | 67 | 104 | 187 | 0.4 | 82 | 10.1 | 35 | 3.3 | 0.13 | 70.4 |
| b | 40 | 26 | 29 | 37 | 0.00 | 53 | 106 | 178 | 0.3 | 134 | 14.0 | 27 | 2.5 | 0.03 | 84.3 |
| b | 50 | 22 | 24 | 31 | 0.00 | 46 | 105 | 169 | 0.1 | 142 | 16.5 | 24 | 2.0 | 0.00 | 92.2 |
| b | 70 | 20 | 22 | 28 | 0.00 | 40 | 93 | 155 | 0.0 | 147 | 18.1 | 20 | 1.4 | 0.00 | 96.1 |

Source: arms.csv, arm `council` lag 1 and arm `unreactive_pair`; mean of the three seeds; columns six_*, nine_*, fail_pct. ">300" is the run's 301 marker: not by year 300. "100/x" is the years phase two (the three large taxes, open together) needs at pace alone.

**The six.** Not the council: its six median is within 0.5 years of the unreactive six at every cell and its p10 is identical; only the p90 is later, by at most 3.4 years (a x 30).

**The nine, by group of cells.**
- *Pace-bound, x 5 and 10.* At x 5 the nine never complete in 300 years in either situation (100%): the six alone take 175 (a) and 147 (b). At x 10 the council equals the unreactive cell (nine median 226 a, 194 b; never 14.2% and 0.1% against 13.8% and 0.0%).
- *The stall in a, x 20 to 70.* The nine median is 178, 270, 272, 252 and 182 years, and 39.6, 47.1, 47.2, 44.8 and 35.6% of paths never complete. The unreactive cells never complete in 46.5 to 75.7%, so the council lowers that share by 7 points at x 20 and by 14 to 40 points from x 30, and still leaves 36 to 47% of the paths short. The medians of the two arms are not comparable where the unreactive median is censored (">300").
- *b, x 20 to 70.* The nine complete in 93 to 106 years (median) and at most 0.4% never; the council ends the unreactive never-finish (3.3 to 18.1%). At x 30 it is slower in the median (104 against 82) and faster from x 40 (106 against 134; 93 against 147 at x 70).
- *Not pace.* The fastest decile reaches the nine 20 to 62 years after the fastest decile reaches the six from x 20 (a 62, 43, 36, 39, 36; b 52, 35, 27, 24, 20), against 5 to 1.4 years that phase two needs at the pace alone. The wait is for the fund.

**What the council does with its years (lag 1, N1; started years only for the three shares)**

| sit | x | years at full pace % | years held % | years reinstating % | level changes | paths that reinstate % | reinstated, % GDP-years | reinstaters settled by y300 % | six replaced, mean y100 | nine replaced, mean y100 | nine replaced, mean y300 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| a | 5 | 99.9 | 0.0 | 0.0 | 0.1 | 1.1 | 0.0 | 85.1 | 0.26 | 0.06 | 0.61 |
| a | 10 | 97.0 | 0.9 | 1.2 | 5.0 | 15.4 | 2.3 | 61.4 | 0.87 | 0.26 | 0.90 |
| a | 20 | 83.8 | 5.5 | 5.9 | 33.6 | 62.7 | 21.2 | 48.2 | 0.84 | 0.57 | 0.63 |
| a | 30 | 76.8 | 8.1 | 8.1 | 52.4 | 83.5 | 42.2 | 44.3 | 0.69 | 0.48 | 0.52 |
| a | 40 | 73.8 | 9.3 | 9.0 | 61.9 | 92.7 | 61.3 | 41.6 | 0.66 | 0.42 | 0.47 |
| a | 50 | 72.5 | 9.7 | 9.6 | 66.6 | 96.8 | 80.8 | 39.6 | 0.64 | 0.41 | 0.45 |
| a | 70 | 72.4 | 9.8 | 9.6 | 68.1 | 98.4 | 109.9 | 38.3 | 0.63 | 0.41 | 0.46 |
| b | 5 | 100.0 | 0.0 | 0.0 | 0.0 | 0.2 | 0.0 | 100.0 | 0.37 | 0.09 | 0.73 |
| b | 10 | 99.9 | 0.0 | 0.0 | 0.2 | 1.6 | 0.1 | 100.0 | 1.00 | 0.39 | 1.00 |
| b | 20 | 94.9 | 1.5 | 2.0 | 12.6 | 43.5 | 8.2 | 92.5 | 0.95 | 0.82 | 0.97 |
| b | 30 | 89.6 | 3.3 | 4.1 | 26.8 | 73.0 | 23.9 | 86.0 | 0.88 | 0.72 | 0.92 |
| b | 40 | 87.1 | 4.1 | 5.1 | 34.5 | 86.5 | 38.9 | 82.1 | 0.86 | 0.68 | 0.89 |
| b | 50 | 85.7 | 4.6 | 5.6 | 38.9 | 93.9 | 53.4 | 81.5 | 0.84 | 0.67 | 0.88 |
| b | 70 | 85.1 | 4.8 | 5.7 | 41.4 | 97.3 | 75.6 | 80.2 | 0.83 | 0.67 | 0.88 |

Source: arms.csv, arm `council` lag 1; mean of the three seeds; columns top_share_pct, zero_share_pct, neg_share_pct, changes_mean, any_reversal_pct, reinstated_gdp_years_pct, rev_settled_by300_pct, phi_*_mean_*. phi is the share of the group's receipts replaced (1 = fully replaced). "Reinstaters settled" is the share of paths that reinstated at least once and then rest at one level to the end.

**What the council does in the stalled cells (a, x 30 to 70).** 72 to 77% of the started years are at full pace, 8 to 10% held and 8 to 10% reinstating; 52 to 68 level changes a path; 83 to 98% of paths reinstate at least once, and of those only 38 to 44% settle at one level by year 300. The mean share of the nine replaced at year 300 is 0.45 to 0.52 (b: 0.88 to 0.92). The council keeps about half of the nine's receipts in force on the average path and the other half is held back. The stored rows do not say which constraint binds in each decade; that is 409c's decomposition.

**Which paths.** Cannot be named from the stored outputs. What they bound: in a at x 30 to 70 between 36 and 47% of paths never complete the nine and 83 to 98% reinstate at some point; in b under 0.4% never complete. A per-path file for the council cells (as `paths.csv` is for the reference point) would answer it; see the run 10 axes.

**When failure starts.**

**Unreactive cells (N1): when failure starts**

| sit | x | breach % | first year 5% of paths in breach at once | first year 25% in breach at once | first year 50% in breach at once | first breach year, p10 of all paths | first breach year, median of all paths |
|---|---|---|---|---|---|---|---|
| a | 5 | 1.4 | - | - | - | - | - |
| a | 10 | 15.8 | 160 | - | - | 193 | - |
| a | 20 | 62.8 | 78 | 100 | 144 | 84 | 136 |
| a | 30 | 83.0 | 57 | 69 | 84 | 60 | 83 |
| a | 40 | 91.4 | 45 | 55 | 66 | 48 | 64 |
| a | 50 | 95.4 | 38 | 45 | 54 | 40 | 52 |
| a | 70 | 97.7 | 33 | 39 | 45 | 35 | 45 |
| b | 5 | 0.3 | - | - | - | - | - |
| b | 10 | 1.0 | - | - | - | - | - |
| b | 20 | 41.0 | 82 | - | - | 89 | - |
| b | 30 | 69.4 | 57 | 72 | - | 61 | 90 |
| b | 40 | 83.7 | 46 | 55 | 67 | 48 | 65 |
| b | 50 | 91.0 | 39 | 45 | 54 | 41 | 52 |
| b | 70 | 94.9 | 34 | 40 | 45 | 36 | 45 |

Source: shortfall_fan.csv (series "shortfall, % of GDP a year", percentiles p50, p75, p95 across paths, breach above 0.01% of GDP) and headline.json grid cases (political_failure_share, severity.shortfall.first_breach_year). A year is the first in which the stated share of paths is in breach in the same year. The two first-breach columns read all paths of the case, a path that never breaches counted at year 300; a dash means that percentile is the horizon.

- *Unreactive.* The first 5% of paths are in breach in the same year in decade 31 to 40 at x 70 and 50, 41 to 50 at x 40, 51 to 60 at x 30, 71 to 90 at x 20, 151 to 160 at a x 10 and not at all at x 5 or b x 10. At the reference point (10,000 paths) the first breach is in years 91 to 100 (3 paths) and peaks in years 141 to 180 (`tables.md`, Q1).
- *Council.* The 0.03 to 0.73% that still breach are of two kinds.

**Council (lag 1, N1): the paths that still breach, by seed**

| sit | x | seed | paths in breach (of 1,000) | first-breach year, median of those | decade |
|---|---|---|---|---|---|
| a | 5 | 20261125 | 1 | 10 | 1-10 |
| a | 10 | 20261118 | 8 | 269 | 261-270 |
| a | 10 | 20261125 | 6 | 254 | 251-260 |
| a | 10 | 20261201 | 8 | 255 | 251-260 |
| a | 20 | 20261118 | 1 | 3 | 1-10 |
| a | 20 | 20261125 | 2 | 6 | 1-10 |
| a | 20 | 20261201 | 2 | 130 | 121-130 |
| a | 30 | 20261125 | 1 | 10 | 1-10 |
| a | 40 | 20261125 | 1 | 10 | 1-10 |
| a | 50 | 20261125 | 1 | 10 | 1-10 |
| a | 70 | 20261125 | 1 | 10 | 1-10 |
| b | 10 | 20261125 | 1 | 138 | 131-140 |
| b | 20 | 20261118 | 7 | 166 | 161-170 |
| b | 20 | 20261125 | 6 | 197 | 191-200 |
| b | 20 | 20261201 | 3 | 144 | 141-150 |
| b | 30 | 20261118 | 3 | 165 | 161-170 |
| b | 30 | 20261125 | 1 | 139 | 131-140 |
| b | 40 | 20261118 | 1 | 163 | 161-170 |

Source: arms.csv, arm `council` lag 1; columns fail_pct, paths, first_breach_med, seed. A cell not listed has no breaching path in any seed. Seeds draw the same paths at every x (common random numbers), so a one-path cell with the same year at several x is, by this file alone, consistent with one path but not proof of it.

(i) One or two paths with a first breach in years 3 to 10, before or at the median first step (year 8), the same at every pace: the year-10 path is seed 20261125 in a at x 5, 30, 40, 50 and 70, consistent with one path the pace does not touch. (ii) Late breaches after year 100, median first-breach year by seed: a x 10 (22 of 3,000 paths) 254 to 269; a x 20 (2 paths of one seed) 130; b x 20 (16 of 3,000) 144 to 197; b x 30 (4) 139 to 165. The council moves the late drain of the unreactive cells out, it does not remove it at x 10 and 20.

## 2. Why the schedule curve and `k_ln` moved breach so far

**The default schedule: where the fund sits against the self-carrying level l* (years 91 to 110, N1, unreactive)**

| sit | x | D, median path | take, median path | fund return r | l* | fund p10 | fund p50 | fund p90 | regime | breach % | shape spread, points |
|---|---|---|---|---|---|---|---|---|---|---|---|
| a | 5 | 2.0 | 1.8 | 0.0508 | 6 | 539 | 2124 | 8736 | 1: p10 above l* | 1.4 | - |
| a | 10 | 8.5 | 1.8 | 0.0509 | 192 | 387 | 1764 | 7918 | 1: p10 above l* | 15.8 | 32.6 |
| a | 20 | 22.0 | 1.8 | 0.0510 | 572 | 10 | 531 | 5225 | 3: p50 below l* | 62.8 | 59.9 |
| a | 30 | 23.5 | 1.8 | 0.0510 | 614 | 7 | 29 | 2654 | 3: p50 below l* | 83.0 | - |
| a | 40 | 21.7 | 1.8 | 0.0507 | 568 | 6 | 24 | 836 | 3: p50 below l* | 91.4 | - |
| a | 50 | 20.5 | 1.8 | 0.0504 | 540 | 6 | 22 | 94 | 3: p50 below l* | 95.4 | - |
| a | 70 | 19.6 | 1.8 | 0.0504 | 514 | 6 | 21 | 68 | 3: p50 below l* | 97.7 | - |
| b | 5 | 2.9 | 10.0 | 0.0508 | - | 1196 | 3677 | 12620 | take covers D | 0.3 | - |
| b | 10 | 12.2 | 10.0 | 0.0509 | 62 | 866 | 3085 | 11544 | 1: p10 above l* | 1.0 | 2.6 |
| b | 20 | 29.3 | 10.0 | 0.0510 | 547 | 65 | 1249 | 8046 | 2: l* between p10 and p50 | 41.0 | 55.9 |
| b | 30 | 31.0 | 10.0 | 0.0511 | 592 | 51 | 126 | 4886 | 3: p50 below l* | 69.4 | - |
| b | 40 | 28.4 | 10.0 | 0.0508 | 524 | 48 | 93 | 2541 | 3: p50 below l* | 83.7 | - |
| b | 50 | 25.9 | 10.0 | 0.0505 | 455 | 46 | 86 | 891 | 3: p50 below l* | 91.0 | - |
| b | 70 | 25.2 | 10.0 | 0.0504 | 437 | 44 | 83 | 394 | 3: p50 below l* | 94.9 | - |

Source: fan.csv (metrics fund_pct_gdp p10/p50/p90, nine_share p50, net_wdt_pct_gdp p50), flows.csv (returns, closing_stock; r = sum of returns over sum of the previous stock in the same GDP units), headline.json grid (political_failure_share), arms.csv arm `schedule_397` (spread = highest minus lowest breach over the nine shapes). l* = (D - take) / (r - g), D = nine_share p50 x 30.958, g = 1.5704%; fund and l* in % of GDP. A median-path identity from medians of separate series: it places the fund against l*, it does not predict a path. "take covers D": D does not exceed the take, l* is not defined.

**The mechanism, in the stored numbers.**
- The fund is bimodal. At the reference point 15.3% of a paths have a lowest runway under 5 years and 0.56% have one between 5 and 20; the rest are above 20 (b: 1.1% and 2.6%). A path either compounds or collapses; a shape moves how many fall into the collapse side, it does not tip marginal paths (`q2_runway_reference`).
- `l*` is the fund the median path needs to carry its own replaced revenue after the take: D is the replaced share of the nine, the take the net wealth-tax receipts, r the fund's return from the stored flows (5.1%) and g 1.57%. Against it the 14 default cells fall in three regimes: p10 of the fund above `l*`, or the take covering D (breach 0.3 to 15.8%); `l*` between p10 and p50 (b x 20, 41.0%); p50 below `l*` (a x 20 at the border, then every higher pace: 62.8 to 97.7%).
- The shape spread (highest minus lowest breach over the nine shapes) is largest where `l*` sits inside the distribution: **59.9 points at a x 20 and 55.9 at b x 20**, against 32.6 at a x 10 (p10 is 2 times `l*`) and **2.6 at b x 10** (p10 is 14 times `l*`).
- Across the 36 shape cells breach falls with the median year-100 fund over `l*` with a Spearman correlation of -0.985, one curve for both situations and both paces (ratio under 0.1: 68 to 88%; 0.2 to 0.6: 53 to 60%; 0.9: 62%, the one inversion of size, a default against b's end_300k; 2.1 to 2.6: 40 to 44%; 3.8 to 4.6: 24 to 36%; 8.7: 14.8%; 15.8: 3.7%; above 24 (all b x 10): 0.5 to 3.0%; `tables.md`, `q2_curve`). The shapes move the median year-100 fund by a factor of 0.5 to 1.8 at a x 10 and from 0 to 4.3 at a x 20 (the flat curves leave none there). M2 alone does not order them (397c: at x 10 M2 of 1.38 gives 25.9% and 1.48 gives 14.8%), the fund's position does.

**What it implies for prediction 10.** The guru read the 397c control table at x 10, where b sits far above `l*` (flat 0.1: +2.4 points, a hit) and a sits at twice `l*` (+13.1, over the range). The same schedule at x 20 puts b in the edge regime (+28.3). The authority of a lever is a function of the pace, because the pace moves D and so `l*`. Where the shapes act: on the lower tail of the fund distribution (p10 to p40) that crosses `l*`, in years after 90 (first breach 91 and later at the reference point). **Not answerable from the stored files:** the shape cells store no fund fan and no per-path outcome, so no path is named, and `l*` for a shape uses the default schedule's take.

## 3. The fund's return against the take, years 21 to 300

**Situation a (N1, unreactive): the fund's return as a share of its gross additions (return + take), %, by decade to year 100 and by 50 years after**

| years | x 5 | x 10 | x 20 | x 30 | x 40 | x 50 | x 70 |
|---|---|---|---|---|---|---|---|
| 21-30 | 61.2 | 61.0 | 60.6 | 59.9 | 58.9 | 57.6 | 55.5 |
| 31-40 | 77.0 | 76.7 | 75.8 | 74.2 | 71.6 | 67.6 | 61.4 |
| 41-50 | 83.0 | 82.6 | 81.1 | 78.1 | 73.2 | 64.8 | 53.7 |
| 51-60 | 86.6 | 86.1 | 83.9 | 79.3 | 71.4 | 59.7 | 47.5 |
| 61-70 | 91.8 | 91.4 | 89.2 | 84.2 | 75.6 | 64.1 | 52.5 |
| 71-80 | 94.1 | 93.7 | 91.3 | 85.7 | 76.6 | 65.0 | 53.0 |
| 81-90 | 95.4 | 94.9 | 92.4 | 86.3 | 77.0 | 64.9 | 52.1 |
| 91-100 | 97.2 | 96.9 | 94.9 | 90.4 | 83.4 | 73.4 | 60.9 |
| 101-150 | 99.1 | 98.9 | 97.9 | 95.8 | 92.3 | 85.9 | 75.9 |
| 151-200 | 99.8 | 99.8 | 99.6 | 99.2 | 98.5 | 97.1 | 94.5 |
| 201-250 | 100.0 | 100.0 | 99.9 | 99.8 | 99.7 | 99.4 | 98.8 |
| 251-300 | 100.0 | 100.0 | 100.0 | 100.0 | 99.9 | 99.8 | 99.7 |

Source: flows.csv, flows `returns` and `receipts`, mean of the three seeds; share = sum of returns / (sum of returns + sum of receipts) over the years of the band. The take is `receipts`, the wealth-tax and levy receipts into the fund; the return is `returns`. Bands after year 100 are 50 years wide. The stock identity closes to 7.5e-03 at worst (year 20, x 70) and 1.5e-04 from year 100 on (relative gap, all 56 cases).

**Years 21 to 300 (N1, unreactive): where the fund's return exceeds the take**

| sit | x | years 21-300 with return > take, % | decades with return > take, of 28 | return > take in every decade from year | lowest decade return / take | at decade |
|---|---|---|---|---|---|---|
| a | 5 | 98.9 | 28 | 21 | 1.58 | 21 |
| a | 10 | 98.9 | 28 | 21 | 1.57 | 21 |
| a | 20 | 98.9 | 28 | 21 | 1.54 | 21 |
| a | 30 | 98.9 | 28 | 21 | 1.49 | 21 |
| a | 40 | 98.6 | 28 | 21 | 1.43 | 21 |
| a | 50 | 96.4 | 28 | 21 | 1.36 | 21 |
| a | 70 | 90.0 | 27 | 61 | 0.91 | 51 |
| b | 5 | 98.9 | 28 | 21 | 1.48 | 21 |
| b | 10 | 98.6 | 28 | 21 | 1.47 | 21 |
| b | 20 | 98.6 | 28 | 21 | 1.44 | 21 |
| b | 30 | 98.6 | 28 | 21 | 1.40 | 21 |
| b | 40 | 98.6 | 28 | 21 | 1.34 | 21 |
| b | 50 | 91.1 | 28 | 21 | 1.11 | 51 |
| b | 70 | 87.9 | 24 | 91 | 0.73 | 51 |

Source: flows.csv, flows `returns` and `receipts`; years and decades 21 to 300. A year with a receipts pulse (every third) can sit above the return in a year-by-year count; the decade columns smooth that.

- *Where the return exceeds the take.* In a at every x from 5 to 50 in every one of the 28 decades from year 21; lowest decade ratio 1.36 to 1.58, in decade 21 to 30. At x 70 in 27 decades (the exception is years 51 to 60, ratio 0.91). Year by year it is 90.0 to 98.9% of years 21 to 300 (the rest are receipts-pulse years, see below). In b the return exceeds the take in all 28 decades to x 50 (lowest ratio 1.11, years 51 to 60) and in 24 at x 70 (lowest 0.73, years 51 to 60); every decade from year 91 is above.
- *Share of the fund's growth that is its own return.* Of gross additions (return plus take) it is 55 to 61% in years 21 to 30 and, in years 91 to 100, 97.2% at x 5, 94.9% at x 20, 90.4% at x 30 and 60.9% at x 70. After GDP growth takes its dilution, the own net return is 51% of own net return plus take in years 21 to 30 at a x 30, 87% in 91 to 100 and 94% in 101 to 150 (`tables.md`, `q3_accounts_a_x30`). From year 151 the take is under 1% of additions at x 5 to 30 (the take is 3.6 to 4.6% of GDP, the return 429% to 10,458% of GDP at x 30).
- *The identity.* The fund's stock closes against its flows to 0.75% at worst (year 20, x 70) and 0.015% from year 100 on, so the decade sums are the run's. L/GDP in a steady state is `(D - take)/(r - g)`; the fund in a x 30 is above it only in the surviving paths: the mean stock at year 100 is 959% of GDP, the p90 2,625% and **the median 30%** (`l*` 614% in Q2). The statement "the fund's return carries the replacement" describes the paths that compound, not the median path of a x 20 and above, where the breach is 63 to 98%.
- *The 3-year pulse.* `receipts` is about 3.4% of GDP in two years and 11.5% in the third (a x 30), a pulse in years 3, 6, 9 and so on in every case; a decade holds three or four pulse years, so its mean take is 5.8 or 6.6, 14% apart, from the count alone. The cause is not traced here (consistent with the death phases of the lines).

## 4. The six near 22 to 25 years

**The six, unreactive, N1: observed years against the two floors (calendar years from launch; "from first step" counts the first step year as 1)**

| sit | x | first step, median year | six p10 | six p50 | six p90 | six p50 from first step | step floor | carry floor | above carry floor, years | floor share of from-start time % |
|---|---|---|---|---|---|---|---|---|---|---|
| a | 5 | 8 | 150 | 175 | 206 | 166.7 | 120 | 120 | 46.7 | 72 |
| a | 10 | 8 | 79 | 96 | 119 | 88.0 | 60 | 60 | 28.0 | 68 |
| a | 20 | 8 | 43 | 54 | 74 | 46.7 | 30 | 30 | 16.7 | 64 |
| a | 30 | 8 | 33 | 42 | 61 | 33.3 | 24 | 21 | 12.3 | 63 |
| a | 40 | 8 | 27 | 34 | 54 | 26.0 | 18 | 17 | 9.0 | 65 |
| a | 50 | 8 | 23 | 28 | 45 | 20.0 | 12 | 12 | 8.0 | 60 |
| a | 70 | 8 | 21 | 25 | 41 | 16.7 | 12 | 10 | 6.7 | 60 |
| b | 5 | 8 | 136 | 147 | 162 | 139.7 | 120 | 120 | 19.7 | 86 |
| b | 10 | 8 | 72 | 79 | 89 | 70.7 | 60 | 60 | 10.7 | 85 |
| b | 20 | 8 | 41 | 45 | 53 | 36.3 | 30 | 30 | 6.3 | 83 |
| b | 30 | 8 | 32 | 34 | 42 | 26.0 | 24 | 21 | 5.0 | 81 |
| b | 40 | 8 | 26 | 29 | 36 | 21.0 | 18 | 17 | 4.0 | 81 |
| b | 50 | 8 | 22 | 24 | 31 | 17.0 | 12 | 12 | 5.0 | 71 |
| b | 70 | 8 | 20 | 22 | 28 | 15.0 | 12 | 10 | 5.0 | 67 |

Source: arms.csv, arm `unreactive_pair`, columns start_p50, six_p10, six_p50, six_p90, six_from_start_p50 (mean of three seeds); floors from `carry_years` over data/country-packs/GBR/receipts.csv (the six: iht 0.277, stamp_duties 0.694, cgt 0.792, business_rates 1.094, council_tax 1.642, corporation_tax 3.202, % of GDP). The council arm gives the same six within 0.5 years at every cell except the p90 (q1). "carry floor" is the six with every year funded and carry on, the rule run 9 used.

- The brief's floor `6 ceil(100/x)` is the carry-off floor. Run 9 ran with `pace_carry` on, where the unused part of a finishing tax's step opens the next tax in the same year; the six then take 10 years at x 70, not 12 (re-played over the pack's six taxes, a computation, not a stored number; it equals the step floor where 100/x is an integer).
- **At x 70** the six median is 25 (a) and 22 (b). The median first step is year 8, the floor 10 years, and the median path's time from its first step is 16.7 (a) and 15.0 (b): 6.7 and 5.0 above the floor (medians of separate quantities do not add exactly). The first step is year 8 in every cell, whatever the pace: it is the fund's fill, not the pace. The time above the floor shrinks with x (a 28.0, 16.7, 12.3, 9.0, 8.0, 6.7 from x 10 to 70), so the observed fall tracks the floor's: x 50 to 70 saves 2.7 (a) and 2.0 (b) years while the floor falls 2.
- 60 to 86% of the time from the first step is the floor.

**A pace above x 70: the most it can take off the six (floors re-played; the observed time above the floor and the first-step year held at their x 70 values)**

| sit | x | step floor | carry floor | most years saved against x 70 | six p50 at x 70 (observed) | bound on six p50 if the rest stayed | first step (observed, any x) |
|---|---|---|---|---|---|---|---|
| a | 70 | 12 | 10 | 0 | 25.3 | 25.3 | 8 |
| a | 80 | 12 | 9 | 1 | 25.3 | 24.3 | 8 |
| a | 90 | 12 | 8 | 2 | 25.3 | 23.3 | 8 |
| a | 99 | 12 | 7 | 3 | 25.3 | 22.3 | 8 |
| a | 100 | 6 | 6 | 4 | 25.3 | 21.3 | 8 |
| b | 70 | 12 | 10 | 0 | 22.0 | 22.0 | 8 |
| b | 80 | 12 | 9 | 1 | 22.0 | 21.0 | 8 |
| b | 90 | 12 | 8 | 2 | 22.0 | 20.0 | 8 |
| b | 99 | 12 | 7 | 3 | 22.0 | 19.0 | 8 |
| b | 100 | 6 | 6 | 4 | 22.0 | 18.0 | 8 |

Source: arms.csv arm `unreactive_pair` (x 70 cells) and `carry_years`. x above 70 was not run: this is a bound from the floors, not a result. The observed excess over the floor shrank with x in the data (previous table), so it may not stay fixed.

**A pace above x 70** can take at most 4 years off, at x 100, and 1 to 3 at x 80 to 99, if the time above the floor and the first-step year do not change: the six median would stay at 21 (a) and 18 (b) or more. The step floor is 12 for any x from 50 to 99, so the only pace that changes the carry-off floor is x 100. By this bound the pace alone cannot bring the six under about 21 (a) and 18 (b) years.

## 5. The predictions that missed

**Hits and misses by prediction (cells scored here)**

| prediction | cells | hit | under | over |
|---|---|---|---|---|
| 1 | 6 | 4 | 2 | 0 |
| 2 | 6 | 4 | 0 | 2 |
| 4 | 8 | 8 | 0 | 0 |
| 5 | 6 | 2 | 4 | 0 |
| 7 | 8 | 8 | 0 | 0 |
| 9 | 6 | 4 | 1 | 1 |
| 10 | 4 | 1 | 0 | 3 |

Source: q5_scored.

Re-scored from the stored files (`q5_scored`, 44 cells; prediction 3 below): 13 cells miss, and the hits and misses agree with run 9's report wherever it scored the same cell. **8 of the 13 are at x 40 and above**, outside run 8's grid (predictions 1, 2, 5); the other five are the cap (2) and the schedule (3), both questions of a lever's authority.

- *Bounded variables saturate (1, 2).* Both misses are at x 70: breach 97.7 and 94.9% against 99 to 100 and 98 to 100 (under), the six at 25 and 22 against 19 to 22 and 16 to 19 (over). The prediction extrapolated the trend of x 10 to 30; the breach cannot pass 100% and the six cannot beat 8 plus the floor.
- *The levy order reverses at high pace (3).* The constant levy is above N3 in 9 of 14 cells, all from a x 20 and b x 30; the full order holds only where breach is small (a x 5, x 10; b x 10, x 20). N1 > N2 > N3 holds in 13 of 14.
- *The council did better than predicted at high pace (5, 9).* All four misses of 5 are under the range (a x 40 to 70 at 0.03%, b x 70 at 0.00%): the council was predicted to weaken as the runway shortens. Cap 2 x GDP missed on both sides at the ends of the grid (a x 30 8.5%, b x 10 98.5%).
- *Lever authority was larger than predicted at the edge (10).* Three of four cells over the range; the one hit is b x 10, far from `l*` (Q2).
- *Hits.* The council's lag order (6, weak in 14 of 14), council plus threshold within 1 point (7, 8 of 8) and the council under 1% to x 30 (4, 8 of 8).

## What it implies for run 10's axes
- **Drop x 50 and 70 from the unreactive grid, or keep one as a control.** Breach is 91 to 98% (a) and 84 to 95% (b) from x 40 and the six is 22 to 34 years: no information. The informative unreactive pace is 10 to 30 (breach 15.8 to 83.0 a, 1.0 to 69.4 b): add 15 and 25.
- **Test the schedule at x 20, not x 10**, and under the council; x 10 is far from the edge in b and near it in a. A shape lever's authority depends on the pace.
- **The nine, not breach, is what the council leaves open.** The council's x 40 to 70 cells cannot lower breach further (0.03% already) and the nine is 252 to 272 at x 30 to 50 in a. The pace is not what limits it (Q1, Q4): the axes are the fund and the take (the schedule shape at the edge pace, the council's runway bands and hold rules), not x. 409c decomposes the early years.
- **Record what would answer the open questions:** a per-path file for each council and shape cell (first breach, six and nine year, phi of the nine at year 100 and 300, lowest runway); the fund's p10, p50 and p90 at years 25, 50 and 100 for every arm cell; the runway for the council cells (prediction 13 was not scorable).
- **Do not carry a lever's authority from one pace to another** (prediction 10 did).

## Not answered, and why
- Which council paths never complete the nine, and which paths each shape moves: no per-path council or shape output is stored (above).
- The binding constraint of the council by decade: 409c.
- Whether `l*` explains a path rather than a median: it is an identity of medians; a path-level test needs the per-path fund.
- Predictions 8, 11, 12, 13 and 14's b clause: scored in run 9's report; not re-scored here (no stored file for 12 (run 8's) or 13).
