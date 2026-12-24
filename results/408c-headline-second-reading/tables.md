# Tables: a second reading of run 9 (brief 408c)

Every table is made by `run_all.py` from the stored files of run 49184342133 (brief 392c, commit fae72ed4) joined with the six rows of its rerun (run 49251464422, commit 0bfdb0ad; 456 rows), checked against `INPUTS.sha256`; the source of each is under it. Nothing here is a new model run. Situations a and b are never pooled.

## Q1. The council's remaining slowness, and when failure starts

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

**Reference point (x 10, N1, unreactive, 10,000 paths a situation): the decade of first breach**

| sit | decade | paths first breaching | share of all paths % | share of breaching paths % |
|---|---|---|---|---|
| a | 91-100 | 3 | 0.03 | 0.2 |
| a | 101-110 | 23 | 0.23 | 1.5 |
| a | 111-120 | 33 | 0.33 | 2.2 |
| a | 121-130 | 83 | 0.83 | 5.5 |
| a | 131-140 | 94 | 0.94 | 6.2 |
| a | 141-150 | 144 | 1.44 | 9.5 |
| a | 151-160 | 134 | 1.34 | 8.8 |
| a | 161-170 | 135 | 1.35 | 8.9 |
| a | 171-180 | 144 | 1.44 | 9.5 |
| a | 181-190 | 111 | 1.11 | 7.3 |
| a | 191-200 | 116 | 1.16 | 7.6 |
| a | 201-210 | 89 | 0.89 | 5.9 |
| a | 211-220 | 85 | 0.85 | 5.6 |
| a | 221-230 | 75 | 0.75 | 4.9 |
| a | 231-240 | 66 | 0.66 | 4.3 |
| a | 241-250 | 47 | 0.47 | 3.1 |
| a | 251-260 | 49 | 0.49 | 3.2 |
| a | 261-270 | 22 | 0.22 | 1.4 |
| a | 271-280 | 23 | 0.23 | 1.5 |
| a | 281-290 | 29 | 0.29 | 1.9 |
| a | 291-300 | 14 | 0.14 | 0.9 |
| b | 101-110 | 1 | 0.01 | 1.5 |
| b | 111-120 | 2 | 0.02 | 2.9 |
| b | 121-130 | 2 | 0.02 | 2.9 |
| b | 131-140 | 9 | 0.09 | 13.2 |
| b | 141-150 | 5 | 0.05 | 7.4 |
| b | 151-160 | 11 | 0.11 | 16.2 |
| b | 161-170 | 2 | 0.02 | 2.9 |
| b | 171-180 | 7 | 0.07 | 10.3 |
| b | 181-190 | 6 | 0.06 | 8.8 |
| b | 191-200 | 6 | 0.06 | 8.8 |
| b | 201-210 | 6 | 0.06 | 8.8 |
| b | 211-220 | 4 | 0.04 | 5.9 |
| b | 221-230 | 1 | 0.01 | 1.5 |
| b | 231-240 | 1 | 0.01 | 1.5 |
| b | 241-250 | 1 | 0.01 | 1.5 |
| b | 251-260 | 1 | 0.01 | 1.5 |
| b | 271-280 | 3 | 0.03 | 4.4 |

Source: paths.csv, column first_breach_year.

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

## Q2. Why the schedule moved breach so much

**The schedule shapes (arm 397c, unreactive, N1): breach and the fund at year 100, three seeds of 1,000 paths a cell**

| sit | x | shape | breach % | median L y100, % GDP | first breach, median year | six p50 | nine p50 | nine never % | vs default, points |
|---|---|---|---|---|---|---|---|---|---|
| a | 10 | default | 14.8 | 1675 | 181 | 96 | 226 | 13.8 | +0.0 |
| a | 10 | k_4 | 3.7 | 3017 | 216 | 104 | 232 | 3.2 | -11.1 |
| a | 10 | k_2 | 6.8 | 2429 | 195 | 101 | 229 | 6.5 | -8.0 |
| a | 10 | k_0.5 | 27.2 | 1051 | 158 | 92 | 226 | 25.5 | +12.4 |
| a | 10 | end_75k | 5.9 | 2242 | 210 | 102 | 231 | 6.7 | -8.9 |
| a | 10 | end_300k | 25.9 | 1139 | 157 | 91 | 224 | 24.0 | +11.1 |
| a | 10 | flat_0.1 | 27.9 | 963 | 160 | 92 | 227 | 26.2 | +13.1 |
| a | 10 | flat_0.1_end_75k | 24.2 | 1029 | 170 | 93 | 228 | 23.2 | +9.4 |
| a | 10 | flat_0.1_end_300k | 36.3 | 785 | 146 | 90 | 228 | 34.1 | +21.5 |
| a | 20 | default | 62.3 | 523 | 106 | 54 | 148 | 46.5 | +0.0 |
| a | 20 | k_4 | 27.6 | 2238 | 142 | 65 | 130 | 16.2 | -34.7 |
| a | 20 | k_2 | 40.3 | 1473 | 127 | 60 | 129 | 26.7 | -22.0 |
| a | 20 | k_0.5 | 80.8 | 0 | 87 | 52 | >300 | 64.6 | +18.5 |
| a | 20 | end_75k | 43.7 | 1271 | 129 | 59 | 132 | 29.0 | -18.6 |
| a | 20 | end_300k | 77.1 | 7 | 89 | 51 | >300 | 59.5 | +14.8 |
| a | 20 | flat_0.1 | 84.3 | 0 | 85 | 52 | >300 | 68.8 | +22.0 |
| a | 20 | flat_0.1_end_75k | 82.1 | 0 | 88 | 52 | >300 | 66.9 | +19.8 |
| a | 20 | flat_0.1_end_300k | 87.5 | 0 | 78 | 50 | >300 | 69.9 | +25.3 |
| b | 10 | default | 0.6 | 2888 | 158 | 79 | 194 | 0.0 | +0.0 |
| b | 10 | k_4 | 1.6 | 4438 | 201 | 96 | 211 | 1.5 | +1.0 |
| b | 10 | k_2 | 1.4 | 3911 | 211 | 88 | 206 | 1.2 | +0.8 |
| b | 10 | k_0.5 | 1.3 | 1838 | 138 | 75 | 183 | 0.0 | +0.7 |
| b | 10 | end_75k | 1.1 | 3642 | 209 | 85 | 203 | 0.8 | +0.5 |
| b | 10 | end_300k | 0.5 | 2134 | 123 | 75 | 186 | 0.0 | -0.1 |
| b | 10 | flat_0.1 | 3.0 | 1642 | 142 | 75 | 182 | 0.0 | +2.4 |
| b | 10 | flat_0.1_end_75k | 3.0 | 1681 | 144 | 75 | 182 | 0.0 | +2.4 |
| b | 10 | flat_0.1_end_300k | 2.7 | 1511 | 134 | 75 | 181 | 0.0 | +2.1 |
| b | 20 | default | 40.7 | 1120 | 105 | 45 | 103 | 3.3 | +0.0 |
| b | 20 | k_4 | 15.6 | 3466 | 151 | 60 | 120 | 6.4 | -25.1 |
| b | 20 | k_2 | 24.3 | 2508 | 136 | 51 | 113 | 10.8 | -16.4 |
| b | 20 | k_0.5 | 60.4 | 94 | 84 | 43 | 140 | 0.0 | +19.7 |
| b | 20 | end_75k | 27.9 | 2098 | 132 | 48 | 109 | 10.0 | -12.8 |
| b | 20 | end_300k | 52.7 | 316 | 87 | 43 | 105 | 0.0 | +12.0 |
| b | 20 | flat_0.1 | 69.1 | 36 | 84 | 43 | 163 | 0.0 | +28.3 |
| b | 20 | flat_0.1_end_75k | 68.2 | 39 | 84 | 43 | 164 | 0.0 | +27.5 |
| b | 20 | flat_0.1_end_300k | 71.6 | 32 | 81 | 43 | 162 | 0.0 | +30.8 |

Source: arms.csv, arm `schedule_397`; columns fail_pct, L100_p50, first_breach_med, six_p50, nine_p50, nine_never_pct; mean of the three seeds. Prediction 10 (guru, 2026-12-13): flat 0.1 against as built moves breach under 3 points in b and 3 to 10 in a.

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

**Breach against the median year-100 fund over l*, the 36 shape cells (nine shapes where run in a situation and pace)**

| sit | x | shape | breach % | median L y100 | l* (default) | L100 / l* | M2, 397c (x 10) |
|---|---|---|---|---|---|---|---|
| a | 20 | flat_0.1 | 84.3 | 0 | 572 | 0.00 | - |
| a | 20 | flat_0.1_end_300k | 87.5 | 0 | 572 | 0.00 | - |
| a | 20 | flat_0.1_end_75k | 82.1 | 0 | 572 | 0.00 | - |
| a | 20 | k_0.5 | 80.8 | 0 | 572 | 0.00 | - |
| a | 20 | end_300k | 77.1 | 7 | 572 | 0.01 | - |
| b | 20 | flat_0.1_end_300k | 71.6 | 32 | 547 | 0.06 | - |
| b | 20 | flat_0.1 | 69.1 | 36 | 547 | 0.07 | - |
| b | 20 | flat_0.1_end_75k | 68.2 | 39 | 547 | 0.07 | - |
| b | 20 | k_0.5 | 60.4 | 94 | 547 | 0.17 | - |
| b | 20 | end_300k | 52.7 | 316 | 547 | 0.58 | - |
| a | 20 | default | 62.3 | 523 | 572 | 0.92 | - |
| b | 20 | default | 40.7 | 1120 | 547 | 2.05 | - |
| a | 20 | end_75k | 43.7 | 1271 | 572 | 2.22 | - |
| a | 20 | k_2 | 40.3 | 1473 | 572 | 2.58 | - |
| b | 20 | end_75k | 27.9 | 2098 | 547 | 3.83 | - |
| a | 20 | k_4 | 27.6 | 2238 | 572 | 3.92 | - |
| a | 10 | flat_0.1_end_300k | 36.3 | 785 | 192 | 4.10 | - |
| b | 20 | k_2 | 24.3 | 2508 | 547 | 4.58 | - |
| a | 10 | flat_0.1 | 27.9 | 963 | 192 | 5.03 | 0.49 |
| a | 10 | flat_0.1_end_75k | 24.2 | 1029 | 192 | 5.37 | - |
| a | 10 | k_0.5 | 27.2 | 1051 | 192 | 5.49 | 0.96 |
| a | 10 | end_300k | 25.9 | 1139 | 192 | 5.95 | 1.38 |
| b | 20 | k_4 | 15.6 | 3466 | 547 | 6.33 | - |
| a | 10 | default | 14.8 | 1675 | 192 | 8.74 | 1.48 |
| a | 10 | end_75k | 5.9 | 2242 | 192 | 11.71 | 1.70 |
| a | 10 | k_2 | 6.8 | 2429 | 192 | 12.68 | 2.23 |
| a | 10 | k_4 | 3.7 | 3017 | 192 | 15.75 | 3.08 |
| b | 10 | flat_0.1_end_300k | 2.7 | 1511 | 62 | 24.40 | - |
| b | 10 | flat_0.1 | 3.0 | 1642 | 62 | 26.51 | - |
| b | 10 | flat_0.1_end_75k | 3.0 | 1681 | 62 | 27.14 | - |
| b | 10 | k_0.5 | 1.3 | 1838 | 62 | 29.68 | 0.92 |
| b | 10 | end_300k | 0.5 | 2134 | 62 | 34.46 | 1.30 |
| b | 10 | default | 0.6 | 2888 | 62 | 46.63 | 1.39 |
| b | 10 | end_75k | 1.1 | 3642 | 62 | 58.80 | 1.58 |
| b | 10 | k_2 | 1.4 | 3911 | 62 | 63.15 | 2.03 |
| b | 10 | k_4 | 1.6 | 4438 | 62 | 71.65 | 2.74 |

Source: arms.csv arm `schedule_397` (fail_pct, L100_p50); l* of the default schedule from q2_regimes; M2 from results/397c-schedule-authority/cells.csv (397c, run 8 settings, x 10, as built; a dash where 397c did not run the shape). Spearman rank correlation of breach with L100 / l*: -0.985 (36 cells). l* uses the default schedule's take; a shape changes the take, so the ratio is a placement, not an exact test.

**Where the paths sit at the reference point (x 10, N1, unreactive, default schedule, 10,000 paths a situation): the lowest runway from year 50**

| sit | lowest runway from year 50 (years) | paths | share of paths % | of which in breach |
|---|---|---|---|---|
| a | under 5 | 1532 | 15.32 | 1519 |
| a | 5 to 10 | 10 | 0.10 | 0 |
| a | 10 to 20 | 46 | 0.46 | 0 |
| a | 20 to 30 | 151 | 1.51 | 0 |
| a | 30 to 50 | 525 | 5.25 | 0 |
| a | 50 to 100 | 1807 | 18.07 | 0 |
| a | 100 to 500 | 5494 | 54.94 | 0 |
| a | 500 to 998 | 388 | 3.88 | 0 |
| a | no structural gap (999) | 47 | 0.47 | 0 |
| b | under 5 | 112 | 1.12 | 68 |
| b | 5 to 10 | 68 | 0.68 | 0 |
| b | 10 to 20 | 192 | 1.92 | 0 |
| b | 20 to 30 | 245 | 2.45 | 0 |
| b | 30 to 50 | 692 | 6.92 | 0 |
| b | 50 to 100 | 2110 | 21.10 | 0 |
| b | 100 to 500 | 6038 | 60.38 | 0 |
| b | 500 to 998 | 481 | 4.81 | 0 |
| b | no structural gap (999) | 62 | 0.62 | 0 |

Source: paths.csv, columns lowest_runway_from_year_50 and first_breach_year. Runway is years the long reserve covers the gap; 999 marks no structural gap.

## Q3. The fund's return against the take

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

**Situation b (N1, unreactive): the fund's return as a share of its gross additions (return + take), %, by decade to year 100 and by 50 years after**

| years | x 5 | x 10 | x 20 | x 30 | x 40 | x 50 | x 70 |
|---|---|---|---|---|---|---|---|
| 21-30 | 59.7 | 59.5 | 59.0 | 58.3 | 57.2 | 55.8 | 53.5 |
| 31-40 | 74.7 | 74.4 | 73.4 | 71.4 | 68.5 | 63.7 | 56.8 |
| 41-50 | 80.3 | 79.8 | 77.9 | 74.3 | 68.5 | 58.9 | 47.8 |
| 51-60 | 82.8 | 82.2 | 79.3 | 73.7 | 64.5 | 52.5 | 42.2 |
| 61-70 | 88.6 | 88.0 | 84.9 | 78.6 | 68.8 | 57.9 | 48.5 |
| 71-80 | 91.1 | 90.5 | 87.0 | 80.0 | 70.3 | 59.7 | 50.2 |
| 81-90 | 92.2 | 91.5 | 87.6 | 79.8 | 70.0 | 59.1 | 49.0 |
| 91-100 | 95.0 | 94.4 | 91.3 | 85.4 | 77.5 | 67.8 | 58.0 |
| 101-150 | 98.0 | 97.6 | 95.9 | 92.7 | 87.8 | 80.6 | 71.5 |
| 151-200 | 99.6 | 99.5 | 99.1 | 98.4 | 97.2 | 95.2 | 92.0 |
| 201-250 | 99.9 | 99.9 | 99.8 | 99.7 | 99.5 | 99.1 | 98.4 |
| 251-300 | 100.0 | 100.0 | 100.0 | 99.9 | 99.9 | 99.8 | 99.7 |

Source: flows.csv, flows `returns` and `receipts`, mean of the three seeds; share = sum of returns / (sum of returns + sum of receipts) over the years of the band. The take is `receipts`, the wealth-tax and levy receipts into the fund; the return is `returns`. Bands after year 100 are 50 years wide.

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

**The fund's account, situation a, x 30 (N1, unreactive): mean annual flows in % of GDP, stocks in % of GDP**

| years | take | return | dilution | replacement paid | other out | stock at start | stock at end | stock change | own net return, % of own net return + take |
|---|---|---|---|---|---|---|---|---|---|
| 21-30 | 6.7 | 10.0 | 3.1 | 1.8 | 1.0 | 154 | 260 | 105 | 50.7 |
| 31-40 | 5.3 | 15.1 | 4.6 | 4.8 | 1.3 | 260 | 352 | 92 | 66.5 |
| 41-50 | 5.5 | 19.5 | 6.0 | 9.0 | 1.5 | 352 | 432 | 80 | 71.2 |
| 51-60 | 6.2 | 23.8 | 7.2 | 13.1 | 1.7 | 432 | 508 | 76 | 72.8 |
| 61-70 | 5.1 | 27.5 | 8.3 | 15.6 | 1.9 | 508 | 573 | 65 | 78.9 |
| 71-80 | 5.1 | 30.5 | 9.4 | 15.9 | 2.0 | 573 | 654 | 80 | 80.6 |
| 81-90 | 5.4 | 34.1 | 10.9 | 14.7 | 2.2 | 654 | 770 | 117 | 81.1 |
| 91-100 | 4.6 | 43.1 | 13.1 | 13.2 | 2.4 | 770 | 959 | 189 | 86.8 |
| 101-150 | 4.2 | 95.1 | 30.0 | 10.7 | 4.6 | 959 | 3657 | 2697 | 94.0 |
| 151-200 | 3.6 | 429.3 | 134.0 | 9.2 | 18.4 | 3657 | 17225 | 13569 | 98.8 |
| 201-250 | 3.8 | 2162.6 | 661.8 | 9.1 | 89.0 | 17225 | 87551 | 70326 | 99.7 |
| 251-300 | 4.6 | 10458.1 | 3358.0 | 9.6 | 449.0 | 87551 | 419858 | 332307 | 99.9 |

Source: flows.csv, flows receipts, returns, replacement_paid, refunds_paid_by_fund, carried_refunds_paid, costs_paid, government_grant, rebate, cap_cut, release, closing_stock. dilution = g/(1+g) x the previous stock (what GDP growth takes from the ratio). Mean over paths: the stock mean is carried by the few paths where the fund compounds.

**The fund's account, situation a, x 10 (N1, unreactive): mean annual flows in % of GDP, stocks in % of GDP**

| years | take | return | dilution | replacement paid | other out | stock at start | stock at end | stock change | own net return, % of own net return + take |
|---|---|---|---|---|---|---|---|---|---|
| 21-30 | 6.7 | 10.5 | 3.3 | 0.3 | 1.1 | 158 | 283 | 125 | 51.9 |
| 31-40 | 5.3 | 17.3 | 5.3 | 0.7 | 1.4 | 283 | 434 | 151 | 69.5 |
| 41-50 | 5.5 | 26.0 | 8.1 | 1.2 | 1.8 | 434 | 637 | 203 | 76.6 |
| 51-60 | 6.2 | 38.4 | 11.7 | 1.9 | 2.3 | 637 | 923 | 286 | 81.1 |
| 61-70 | 5.1 | 54.8 | 16.7 | 2.7 | 3.0 | 923 | 1296 | 374 | 88.1 |
| 71-80 | 5.1 | 75.2 | 23.2 | 3.9 | 3.9 | 1296 | 1787 | 491 | 91.1 |
| 81-90 | 5.4 | 101.2 | 31.9 | 5.5 | 5.0 | 1787 | 2428 | 641 | 92.8 |
| 91-100 | 4.6 | 141.4 | 43.4 | 7.2 | 6.5 | 2428 | 3316 | 887 | 95.5 |
| 101-150 | 4.2 | 373.4 | 117.5 | 12.4 | 16.3 | 3316 | 14876 | 11560 | 98.4 |
| 151-200 | 3.6 | 1727.4 | 540.0 | 20.3 | 72.7 | 14876 | 69772 | 54896 | 99.7 |
| 201-250 | 3.8 | 8432.5 | 2608.0 | 25.8 | 349.4 | 69772 | 342424 | 272652 | 99.9 |
| 251-300 | 4.6 | 40328.4 | 12792.1 | 27.0 | 1710.2 | 342424 | 1632615 | 1290191 | 100.0 |

Source: flows.csv, flows receipts, returns, replacement_paid, refunds_paid_by_fund, carried_refunds_paid, costs_paid, government_grant, rebate, cap_cut, release, closing_stock. dilution = g/(1+g) x the previous stock (what GDP growth takes from the ratio). Mean over paths: the stock mean is carried by the few paths where the fund compounds.

## Q4. The six near 22 to 25 years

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

**The floors of the six by pace (every year funded)**

| x | step floor 6 ceil(100/x) | carry-on floor (re-played) | carry-off, re-played |
|---|---|---|---|
| 5 | 120 | 120 | 120 |
| 10 | 60 | 60 | 60 |
| 20 | 30 | 30 | 30 |
| 30 | 24 | 21 | 24 |
| 40 | 18 | 17 | 18 |
| 50 | 12 | 12 | 12 |
| 70 | 12 | 10 | 12 |
| 80 | 12 | 9 | 12 |
| 90 | 12 | 8 | 12 |
| 99 | 12 | 7 | 12 |
| 100 | 6 | 6 | 6 |

Source: `carry_years` over the pack receipts (a computation, not a stored run 9 number).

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

## Q5. The predictions that missed

**The cell-level predictions re-scored from the stored files**

| prediction | sit | x | measure | range | result | verdict |
|---|---|---|---|---|---|---|
| 1 | a | 40 | unreactive breach % | 90 to 95 | 91.39 | hit |
| 2 | a | 40 | six median year | 31 to 35 | 34.00 | hit |
| 1 | a | 50 | unreactive breach % | 95 to 99 | 95.36 | hit |
| 2 | a | 50 | six median year | 26 to 29 | 28.00 | hit |
| 1 | a | 70 | unreactive breach % | 99 to 100 | 97.73 | under |
| 2 | a | 70 | six median year | 19 to 22 | 25.00 | over |
| 1 | b | 40 | unreactive breach % | 80 to 88 | 83.65 | hit |
| 2 | b | 40 | six median year | 26 to 30 | 28.00 | hit |
| 1 | b | 50 | unreactive breach % | 90 to 96 | 91.04 | hit |
| 2 | b | 50 | six median year | 22 to 25 | 24.00 | hit |
| 1 | b | 70 | unreactive breach % | 98 to 100 | 94.86 | under |
| 2 | b | 70 | six median year | 16 to 19 | 22.00 | over |
| 4 | a | 5 | council lag 1 breach % | 0 to 1 | 0.03 | hit |
| 4 | a | 10 | council lag 1 breach % | 0 to 1 | 0.73 | hit |
| 4 | a | 20 | council lag 1 breach % | 0 to 1 | 0.17 | hit |
| 4 | a | 30 | council lag 1 breach % | 0 to 1 | 0.03 | hit |
| 5 | a | 40 | council lag 1 breach % | 1 to 4 | 0.03 | under |
| 5 | a | 50 | council lag 1 breach % | 3 to 10 | 0.03 | under |
| 5 | a | 70 | council lag 1 breach % | 8 to 25 | 0.03 | under |
| 4 | b | 5 | council lag 1 breach % | 0 to 1 | 0.00 | hit |
| 4 | b | 10 | council lag 1 breach % | 0 to 1 | 0.03 | hit |
| 4 | b | 20 | council lag 1 breach % | 0 to 1 | 0.53 | hit |
| 4 | b | 30 | council lag 1 breach % | 0 to 1 | 0.13 | hit |
| 5 | b | 40 | council lag 1 breach % | 0 to 1 | 0.03 | hit |
| 5 | b | 50 | council lag 1 breach % | 0 to 2 | 0.00 | hit |
| 5 | b | 70 | council lag 1 breach % | 1 to 5 | 0.00 | under |
| 7 | a | 5 | council + threshold minus council alone, points | -1 to 1 | -0.03 | hit |
| 7 | a | 10 | council + threshold minus council alone, points | -1 to 1 | 0.53 | hit |
| 7 | a | 20 | council + threshold minus council alone, points | -1 to 1 | 0.47 | hit |
| 7 | a | 30 | council + threshold minus council alone, points | -1 to 1 | -0.03 | hit |
| 7 | b | 5 | council + threshold minus council alone, points | -1 to 1 | 0.00 | hit |
| 7 | b | 10 | council + threshold minus council alone, points | -1 to 1 | 0.03 | hit |
| 7 | b | 20 | council + threshold minus council alone, points | -1 to 1 | -0.30 | hit |
| 7 | b | 30 | council + threshold minus council alone, points | -1 to 1 | 0.13 | hit |
| 9 | a | 10 | council, cap 2 x GDP, breach % | 40 to 100 | 96.00 | hit |
| 9 | a | 20 | council, cap 2 x GDP, breach % | 40 to 100 | 47.83 | hit |
| 9 | a | 30 | council, cap 2 x GDP, breach % | 40 to 100 | 8.50 | under |
| 9 | b | 10 | council, cap 2 x GDP, breach % | 10 to 80 | 98.53 | over |
| 9 | b | 20 | council, cap 2 x GDP, breach % | 10 to 80 | 65.40 | hit |
| 9 | b | 30 | council, cap 2 x GDP, breach % | 10 to 80 | 24.13 | hit |
| 10 | a | 10 | flat 0.1 minus as built, points | 3 to 10 | 13.07 | over |
| 10 | a | 20 | flat 0.1 minus as built, points | 3 to 10 | 22.00 | over |
| 10 | b | 10 | flat 0.1 minus as built, points | under 3 | 2.43 | hit |
| 10 | b | 20 | flat 0.1 minus as built, points | under 3 | 28.33 | over |

Source: headline.json grid cases (1, 2), arms.csv arms council, council_threshold, fund_cap_gdp, schedule_397 (4, 5, 7, 9, 10); ranges from results/292c-headline/run9-predictions.md. "under" and "over" are against the range as written.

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

**Prediction 3: the levy order in breach share by cell (unreactive, %)**

| sit | x | N1 | N2 | N3 | constant | N1>N2>N3 | full order N1>N2>N3>constant | constant above N3 |
|---|---|---|---|---|---|---|---|---|
| a | 5 | 1.4 | 1.0 | 0.9 | 0.0 | True | True | False |
| a | 10 | 15.8 | 9.2 | 5.5 | 4.0 | True | True | False |
| a | 20 | 62.8 | 51.0 | 40.6 | 40.8 | True | False | True |
| a | 30 | 83.0 | 75.0 | 66.2 | 68.3 | True | False | True |
| a | 40 | 91.4 | 86.4 | 80.2 | 82.6 | True | False | True |
| a | 50 | 95.4 | 92.0 | 88.1 | 90.2 | True | False | True |
| a | 70 | 97.7 | 95.6 | 92.6 | 94.7 | True | False | True |
| b | 5 | 0.3 | 0.3 | 0.3 | 0.0 | False | False | False |
| b | 10 | 1.0 | 0.7 | 0.5 | 0.1 | True | True | False |
| b | 20 | 41.0 | 31.1 | 23.3 | 22.3 | True | True | False |
| b | 30 | 69.4 | 60.4 | 52.1 | 52.8 | True | False | True |
| b | 40 | 83.7 | 76.6 | 69.0 | 71.1 | True | False | True |
| b | 50 | 91.0 | 86.6 | 80.7 | 83.5 | True | False | True |
| b | 70 | 94.9 | 91.8 | 87.6 | 90.2 | True | False | True |

Source: headline.json grid cases, political_failure_share.

**Prediction 6: council breach by lag (N1, %)**

| sit | x | lag 0 | lag 1 | lag 3 | lag 3 - lag 0 | weak order |
|---|---|---|---|---|---|---|
| a | 5 | 0.03 | 0.03 | 0.07 | 0.03 | True |
| a | 10 | 0.57 | 0.73 | 1.33 | 0.77 | True |
| a | 20 | 0.13 | 0.17 | 1.20 | 1.07 | True |
| a | 30 | 0.03 | 0.03 | 0.10 | 0.07 | True |
| a | 40 | 0.03 | 0.03 | 0.03 | 0.00 | True |
| a | 50 | 0.03 | 0.03 | 0.03 | 0.00 | True |
| a | 70 | 0.03 | 0.03 | 0.07 | 0.03 | True |
| b | 5 | 0.00 | 0.00 | 0.00 | 0.00 | True |
| b | 10 | 0.03 | 0.03 | 0.07 | 0.03 | True |
| b | 20 | 0.27 | 0.53 | 1.13 | 0.87 | True |
| b | 30 | 0.13 | 0.13 | 0.43 | 0.30 | True |
| b | 40 | 0.03 | 0.03 | 0.07 | 0.03 | True |
| b | 50 | 0.00 | 0.00 | 0.13 | 0.13 | True |
| b | 70 | 0.00 | 0.00 | 0.00 | 0.00 | True |

Source: arms.csv arm `council`, fail_pct, mean of three seeds.
