# 270c tables: the corporate levy as a lever

Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, passive rule P0, scenario none, seed 20261118, corrected reinvestment of 255c (s 68.64% and 98.17%). Stage 1 200 paths at x [2, 3, 4, 5, 6, 8]; stage 2 1000 paths at the three x nearest the boundary. Commit d1fadc03. NFW over GDP used for the incidence: 0.866.

## Checks

- code1_vs_255c_leaves_differing: 0
- code2_vs_255c_leaves_differing: 0
- array_route_vs_scalar_differing_arrays: 0

## Growth 1.1%: the cases

| case | boundary x, 200 paths | boundary x, 1,000 paths (95%) | success x 5, 200 paths | fund failure x 5 | realised growth, x 5 (% a year) | six complete (share), x 5 | years to complete six, x 5: p10 / median / mean / p90 | corp tax retired year (median) | levy over gross receipts M1a + M1b, decade 10 / 30 / 60 (median) |
|---|--:|--:|--:|--:|--:|--:|---|--:|---|
| levy 0% GDP (0.00 of corporation tax), constant | <2 | <2 | 28.0% | 71.5% | 1.044 | 0.825 | 20.0 / 20.0 / 28.9 / 65.2 | 26 | 0% / 0% / 0% |
| levy 1.4% GDP (0.42 of corporation tax), constant | 2.08 | 2.29 (2.14 to 2.45) | 40.5% | 8.0% | 1.044 | 0.950 | 20.0 / 20.0 / 23.9 / 21.1 | 26 | 34% / 12% / 12% |
| levy 2.82% GDP (0.84 of corporation tax), constant | 3.17 | 3.40 (3.20 to 3.61) | 54.5% | 1.5% | 1.044 | 0.995 | 20.0 / 20.0 / 20.7 / 20.0 | 25 | 55% / 22% / 22% |
| levy 3.37% GDP (1.00 of corporation tax), constant | 3.58 | 3.94 (3.74 to 4.18) | 58.0% | 0.0% | 1.044 | 1.000 | 20.0 / 20.0 / 20.1 / 20.0 | 25 | 60% / 25% / 25% |
| levy 4.2% GDP (1.25 of corporation tax), constant | 4.54 | 4.77 (4.55 to 5.04) | 69.0% | 0.0% | 1.044 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 66% / 29% / 30% |
| levy 5% GDP (1.48 of corporation tax), constant | 5.39 | 5.69 (5.43 to 5.94) | 79.5% | 0.0% | 1.044 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 71% / 33% / 34% |
| levy 2.82% GDP (0.84 of corporation tax), phased with the retirement | <2 | <2 | 40.5% | 43.5% | 1.044 | 0.845 | 20.0 / 20.0 / 29.4 / 67.6 | 26 | 0% / 13% / 13% |
| levy 3.37% GDP (1.00 of corporation tax), phased with the retirement | <2 | <2 | 44.0% | 43.0% | 1.044 | 0.850 | 20.0 / 20.0 / 29.2 / 66.1 | 26 | 0% / 15% / 15% |
| levy 2.82% GDP (0.84 of corporation tax), GDP^0.5 | 2.56 | 2.82 (2.67 to 3.01) | 48.0% | 6.5% | 1.044 | 0.995 | 20.0 / 20.0 / 21.4 / 20.0 | 25 | 52% / 18% / 15% |
| levy 2.82% GDP (0.84 of corporation tax), GDP^1.5 | 4.12 | 4.39 (4.17 to 4.64) | 60.0% | 0.0% | 1.044 | 1.000 | 20.0 / 20.0 / 20.4 / 20.0 | 25 | 57% / 26% / 31% |
| levy 3.37% GDP (1.00 of corporation tax), GDP^0.5 | 2.96 | 3.25 (3.03 to 3.47) | 51.5% | 4.5% | 1.044 | 1.000 | 20.0 / 20.0 / 20.5 / 20.0 | 25 | 59% / 21% / 18% |
| levy 3.37% GDP (1.00 of corporation tax), GDP^1.5 | 4.78 | 5.27 (4.98 to 5.56) | 72.5% | 0.0% | 1.044 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 63% / 29% / 36% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 25% by shareholders | 2.89 | 3.16 (2.97 to 3.35) | 48.5% | 1.0% | 0.993 | 0.995 | 20.0 / 20.0 / 21.1 / 20.0 | 25 | 57% / 23% / 26% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 50% by shareholders | 2.66 | 2.89 (2.74 to 3.08) | 46.0% | 1.0% | 0.954 | 0.985 | 20.0 / 20.0 / 21.4 / 20.0 | 25 | 59% / 25% / 29% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 75% by shareholders | 2.53 | 2.75 (2.62 to 2.91) | 43.0% | 1.0% | 0.935 | 0.985 | 20.0 / 20.0 / 21.4 / 20.0 | 25 | 61% / 26% / 31% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 100% by shareholders | 2.42 | 2.71 (2.58 to 2.86) | 40.0% | 0.5% | 0.921 | 0.980 | 20.0 / 20.0 / 21.4 / 20.0 | 25 | 63% / 27% / 33% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 25% by shareholders | 4.00 | 4.31 (4.09 to 4.55) | 60.0% | 0.0% | 0.971 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 70% / 32% / 36% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 50% by shareholders | 3.67 | 4.02 (3.83 to 4.23) | 57.0% | 0.0% | 0.935 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 72% / 35% / 40% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 75% by shareholders | 3.55 | 3.80 (3.65 to 3.99) | 55.0% | 0.0% | 0.920 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 74% / 36% / 43% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 100% by shareholders | 3.44 | 3.70 (3.56 to 3.87) | 52.0% | 0.0% | 0.913 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 76% / 37% / 45% |

## Growth 2.1%: the cases

| case | boundary x, 200 paths | boundary x, 1,000 paths (95%) | success x 5, 200 paths | fund failure x 5 | realised growth, x 5 (% a year) | six complete (share), x 5 | years to complete six, x 5: p10 / median / mean / p90 | corp tax retired year (median) | levy over gross receipts M1a + M1b, decade 10 / 30 / 60 (median) |
|---|--:|--:|--:|--:|--:|--:|---|--:|---|
| levy 0% GDP (0.00 of corporation tax), constant | 2.33 | 2.65 (2.48 to 2.87) | 49.0% | 50.0% | 2.075 | 0.950 | 20.0 / 20.0 / 27.0 / 57.1 | 26 | 0% / 0% / 0% |
| levy 1.4% GDP (0.42 of corporation tax), constant | 3.44 | 3.82 | 58.5% | 4.0% | 2.075 | 0.990 | 20.0 / 20.0 / 22.9 / 20.0 | 25 | 28% / 9% / 7% |
| levy 2.82% GDP (0.84 of corporation tax), constant | 4.94 | 5.52 (5.20 to 5.87) | 74.5% | 1.5% | 2.075 | 1.000 | 20.0 / 20.0 / 20.1 / 20.0 | 25 | 48% / 17% / 13% |
| levy 3.37% GDP (1.00 of corporation tax), constant | 5.45 | >6 | 77.5% | 1.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 53% / 20% / 15% |
| levy 4.2% GDP (1.25 of corporation tax), constant | 6.73 | 7.38 (7.02 to 7.78) | 84.0% | 0.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 58% / 23% / 18% |
| levy 5% GDP (1.48 of corporation tax), constant | >8 | >8 | 90.0% | 0.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 65% / 27% / 21% |
| levy 2.82% GDP (0.84 of corporation tax), phased with the retirement | 2.86 | 3.42 (3.07 to 3.79) | 58.5% | 28.0% | 2.075 | 0.955 | 20.0 / 20.0 / 26.7 / 56.0 | 26 | 0% / 12% / 11% |
| levy 3.37% GDP (1.00 of corporation tax), phased with the retirement | 3.18 | 3.75 | 61.0% | 27.0% | 2.075 | 0.955 | 20.0 / 20.0 / 26.6 / 55.0 | 26 | 0% / 14% / 13% |
| levy 2.82% GDP (0.84 of corporation tax), GDP^0.5 | 4.08 | 4.71 (4.44 to 4.96) | 69.5% | 2.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.4 / 20.0 | 25 | 46% / 14% / 8% |
| levy 2.82% GDP (0.84 of corporation tax), GDP^1.5 | 6.12 | 6.81 (6.43 to 7.22) | 82.5% | 0.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.1 / 20.0 | 25 | 50% / 21% / 19% |
| levy 3.37% GDP (1.00 of corporation tax), GDP^0.5 | 4.71 | 5.23 (4.86 to 5.68) | 72.5% | 2.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.1 / 20.0 | 25 | 50% / 16% / 10% |
| levy 3.37% GDP (1.00 of corporation tax), GDP^1.5 | 7.12 | 7.76 | 86.5% | 0.0% | 2.075 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 55% / 24% / 22% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 25% by shareholders | 4.26 | 4.74 (4.47 to 4.97) | 68.0% | 1.5% | 2.054 | 1.000 | 20.0 / 20.0 / 20.4 / 20.0 | 25 | 50% / 18% / 16% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 50% by shareholders | 3.82 | 4.30 (4.07 to 4.55) | 60.5% | 2.5% | 2.047 | 0.995 | 20.0 / 20.0 / 20.4 / 20.0 | 25 | 52% / 20% / 19% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 75% by shareholders | 3.56 | 3.92 (3.72 to 4.16) | 57.5% | 1.5% | 2.043 | 0.995 | 20.0 / 20.0 / 20.6 / 20.0 | 25 | 54% / 21% / 22% |
| levy 2.82% GDP (0.84 of corporation tax), constant, borne 100% by shareholders | 3.42 | 3.69 (3.52 to 3.90) | 56.0% | 0.5% | 2.043 | 0.995 | 20.0 / 20.0 / 20.9 / 20.0 | 25 | 56% / 23% / 24% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 25% by shareholders | 5.67 | >6 | 81.0% | 0.0% | 2.050 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 62% / 26% / 24% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 50% by shareholders | 5.00 | 5.44 (5.15 to 5.75) | 75.0% | 0.0% | 2.043 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 65% / 29% / 29% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 75% by shareholders | 4.62 | 5.01 (4.78 to 5.27) | 70.5% | 0.0% | 2.044 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 68% / 31% / 34% |
| levy 4.2% GDP (1.25 of corporation tax), constant, borne 100% by shareholders | 4.54 | 4.75 (4.57 to 4.96) | 68.5% | 0.0% | 2.049 | 1.000 | 20.0 / 20.0 / 20.0 / 20.0 | 25 | 71% / 32% / 36% |

## Receipt lines by decade at the base point (levy 2.82, constant, b 0, x 5, 200 paths; median over paths, % of GDP)

| growth | decade | M1a WDT | M1b levy | M1c fund | M1d retired | levy over M1a + M1b + M1c (median; above 100% when M1c is negative) | levy over M1a + M1b (median) |
|---|--:|--:|--:|--:|--:|--:|--:|
| 1.1% | 10 | 1.98 | 2.82 | -2.91 | 2.03 | 131% | 55% |
| 1.1% | 20 | 1.90 | 2.82 | 1.52 | 6.08 | 45% | 56% |
| 1.1% | 30 | 10.24 | 2.82 | -3.96 | 8.69 | 31% | 22% |
| 1.1% | 40 | 1.66 | 2.82 | 4.63 | 9.86 | 28% | 56% |
| 1.1% | 50 | 2.41 | 2.82 | 3.04 | 10.91 | 25% | 48% |
| 1.1% | 60 | 9.75 | 2.82 | -2.09 | 12.08 | 22% | 22% |
| 1.1% | 70 | 1.60 | 2.82 | 3.15 | 13.25 | 20% | 48% |
| 1.1% | 80 | 2.70 | 2.82 | 4.03 | 14.41 | 19% | 46% |
| 1.1% | 90 | 9.88 | 2.82 | -0.40 | 15.58 | 18% | 22% |
| 1.1% | 100 | 38.50 | 2.82 | -25.54 | 16.63 | 17% | 7% |
| 2.1% | 10 | 2.63 | 2.82 | -3.57 | 2.03 | 130% | 48% |
| 2.1% | 20 | 3.01 | 2.82 | 0.50 | 6.08 | 45% | 46% |
| 2.1% | 30 | 13.77 | 2.82 | -7.41 | 8.69 | 31% | 17% |
| 2.1% | 40 | 4.01 | 2.82 | 2.66 | 9.86 | 27% | 36% |
| 2.1% | 50 | 5.35 | 2.82 | 2.45 | 11.03 | 24% | 28% |
| 2.1% | 60 | 19.05 | 2.82 | -8.41 | 12.20 | 21% | 13% |
| 2.1% | 70 | 4.03 | 2.82 | 5.49 | 13.25 | 19% | 33% |
| 2.1% | 80 | 4.19 | 2.82 | 8.18 | 14.41 | 18% | 34% |
| 2.1% | 90 | 18.97 | 2.82 | -2.35 | 15.58 | 16% | 13% |
| 2.1% | 100 | 121.13 | 2.82 | -106.18 | 16.75 | 14% | 2% |

## P14, L over L*, p10 / median / mean / p90 at the base point and the extremes (x 5, 200 paths)

| case | growth | P14 unmet years: all paths p10 / p50 / p90, failing paths p10 / p50 / p90, share of paths with no failure | P14 unmet share: same seven | L over L*, decade 5: p10 / median / mean / p90 | L over L*, decade 10 |
|---|---|---|---|---|---|
| levy 0% GDP (0.00 of corporation tax), constant | 1.1% | 0.00 / 25.00 / 65.10 / 10.00 / 39.50 / 70.00 / 0.28 | 0.00 / 0.17 / 0.63 / 0.06 / 0.36 / 0.65 / 0.28 | 0.00 / 0.34 / 4.10 / 12.73 | 0.00 / 0.55 / 6.41 / 24.17 |
| levy 0% GDP (0.00 of corporation tax), constant | 2.1% | 0.00 / 2.50 / 45.00 / 7.00 / 21.00 / 54.90 / 0.49 | 0.00 / 0.00 / 0.38 / 0.02 / 0.15 / 0.47 / 0.49 | 0.00 / 3.15 / 7.74 / 20.35 | 0.10 / 5.19 / 7.65 / 19.59 |
| levy 2.82% GDP (0.84 of corporation tax), constant | 1.1% | 0.00 / 0.00 / 49.10 / 14.00 / 29.00 / 57.00 / 0.55 | 0.00 / 0.00 / 0.36 / 0.06 / 0.24 / 0.43 / 0.55 | 0.00 / 6.50 / 9.46 / 22.13 | 0.00 / 4.50 / 15.94 / 49.89 |
| levy 2.82% GDP (0.84 of corporation tax), constant | 2.1% | 0.00 / 0.00 / 25.00 / 5.00 / 19.00 / 48.00 / 0.75 | 0.00 / 0.00 / 0.18 / 0.02 / 0.11 / 0.38 / 0.75 | 0.09 / 9.13 / 12.48 / 29.16 | 0.36 / 12.62 / 13.99 / 30.07 |
| levy 3.37% GDP (1.00 of corporation tax), constant | 1.1% | 0.00 / 0.00 / 44.00 / 12.00 / 23.00 / 52.00 / 0.58 | 0.00 / 0.00 / 0.31 / 0.05 / 0.23 / 0.39 / 0.58 | 0.00 / 8.17 / 10.74 / 23.10 | 0.00 / 8.35 / 18.38 / 55.64 |
| levy 3.37% GDP (1.00 of corporation tax), constant | 2.1% | 0.00 / 0.00 / 19.10 / 2.80 / 18.00 / 44.00 / 0.77 | 0.00 / 0.00 / 0.15 / 0.00 / 0.11 / 0.35 / 0.77 | 0.59 / 10.22 / 13.49 / 29.94 | 0.39 / 14.93 / 15.52 / 32.04 |
| levy 5% GDP (1.48 of corporation tax), constant | 1.1% | 0.00 / 0.00 / 27.00 / 4.00 / 27.00 / 43.00 / 0.80 | 0.00 / 0.00 / 0.17 / 0.03 / 0.17 / 0.30 / 0.80 | 2.02 / 12.64 / 14.67 / 28.30 | 0.00 / 17.82 / 26.55 / 71.91 |
| levy 5% GDP (1.48 of corporation tax), constant | 2.1% | 0.00 / 0.00 / 0.40 / 6.00 / 14.50 / 39.40 / 0.90 | 0.00 / 0.00 / 0.00 / 0.02 / 0.09 / 0.27 / 0.90 | 3.33 / 13.24 / 16.42 / 33.68 | 1.40 / 20.69 / 20.38 / 38.25 |

## Break-even statements (boundary x at 1,000 paths where the sweep has it, otherwise 200 paths; linear interpolation along the sweep)

1. **A levy equal to one point of extra wealth growth.** Boundary at 1.1% growth with the register levy 2.82: 3.40; at 2.1% growth: 5.52. Boundary at 1.1% growth along the levy sweep: 0: <2; 1.4: 2.29; 2.82: 3.40; 3.37: 3.94; 4.2: 4.77; 5: 5.69.
   Levy at which the 1.1% boundary equals the 2.1% boundary of the register levy: **4.86% of GDP (1.44 of corporation tax retired)**.

2. **The six replaced at x 5 in about 19 years at 1.1% growth.** Median years to complete the six, share of paths that complete, by levy (x 5, 200 paths; the schedule alone takes 20 years from the fill year): 0: median 20, mean 28.9, complete 0.825; 1.4: median 20, mean 23.9, complete 0.950; 2.82: median 20, mean 20.7, complete 0.995; 3.37: median 20, mean 20.1, complete 1.000; 4.2: median 20, mean 20.0, complete 1.000; 5: median 20, mean 20.0, complete 1.000. A path cannot complete faster than the schedule (20 years from the fill year at x 5), so "19 years" is read as the schedule time counted from the fill; the levy changes how many paths reach it, not how fast.

3. **The incidence that cancels a higher levy.** Boundary at levy 4.2 by share borne by shareholders b, against the boundary of the register levy with b 0: growth 1.1%: reference 3.40, b 0: 4.77, b 0.25: 4.31, b 0.5: 4.02, b 0.75: 3.80, b 1: 3.70 -> not reached within b 0 to 1; growth 2.1%: reference 5.52, b 0: 7.38, b 0.25: 5.67, b 0.5: 5.44, b 0.75: 5.01, b 1: 4.75 -> cancels at b = 0.41.
