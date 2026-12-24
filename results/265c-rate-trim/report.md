# 265c, a council that trims the rate only once replacement is complete

Household arm, net financial and pension reinvestment at the 255c corrected shares (s = 68.64% for 1.1% growth, 98.17% for 2.1%), E0, n 3, p 0.75, o 20 bp, the 217c schedule, seed 20261118, 200 paths (directional only). x of 2 and 3 at 1.1%; 3, 4 and 5 at 2.1%. Commit `ba3ac3f0`; study run 47340781847, read through read run 47404372239 (tables from its log). Data: `table_all.csv` (180 runs), `compare.csv` (each trim against the same cell with no rule), `tables.md`. Driver `trim.py`; the rules are in its header. No pace is recommended and nothing under `model/` changed.

**Rules.** The multiplier mu on the schedule is 1 until a path's phi6 (the six taxes' replaced share) reaches 1; the replay then decides each year from the previous year's closing L/L*. T1: L/L* above 3, mu falls by d (2% or 5%); below 1.5, mu rises by d; floor 0.25, cap 1.111. T2: the same band, the step proportional to the distance from it (at most 10% a year). T3: T1 with the cut on the part of the marginal rate above the base rate tau_0 (the base rate is unchanged). Bases: P0 and G1. Late stalls: A1L (zero growth, years 60 to 79) and A2L (a 30% fall, year 70).

**Checks.** A trim that never moves equals the passive base: 0 differences in four checks (both growths, both bases, both T1 and T3 forms). The multiplier recomputed from each run's own L and phi6 equals the one used: 0 cells differing in all 150 trimmed runs.

**Reading the measures.** "Wealth-tax equivalent" is receipts over the payers' wealth (the M2 reading, percent a year). No income-tax equivalent is computed in the run; the income-side figure is receipts over GDP (M1a). "In band" is L/L* between 1.5 and 3; "reaches the band" means 10 years running in it. L/L* by decade is in the run's `results.json` and `series.npz` (artifact, not read here); the tables below give the years 91 to 100 and the figures after year 80. Success and fund failure in the none scenario are beside every row.

## Results, no stall (200 paths)


#### code 1 (1.1% growth), x 2

| base | rule | success % | fund failure % | L/L* after year 80: p10 / median / mean / p90 | share of paths in the 1.5 to 3 band, years 91 to 100 | share above 3 | paths that reach the band (10 years) | median year | mu at year 100: p10 / median / mean / p90 | at floor | wealth-tax equivalent %, years 91 to 100: p10 / median / mean / p90 |
|---|---|--:|--:|---|--:|--:|--:|--:|---|--:|---|
| P0 | no trim | 89.5 | 0.0 | 1.6 / 34.8 / 63.4 / 152.8 | 1.8% | 86% | 5.0% | 58 | n/a | n/a | 0.33 / 0.57 / 0.64 / 1.05 |
| P0 | T1_2 | 89.0 | 0.0 | 1.3 / 37.0 / 66.8 / 152.7 | 1.8% | 86% | 5.5% | 66 | 0.40 / 0.40 / 0.48 / 0.72 | 0% | 0.20 / 0.39 / 0.42 / 0.67 |
| P0 | T1_5 | 88.0 | 0.0 | 0.9 / 40.0 / 70.1 / 170.8 | 1.3% | 85% | 6.0% | 66 | 0.25 / 0.25 / 0.34 / 0.56 | 85% | 0.12 / 0.26 / 0.29 / 0.54 |
| P0 | T2 | 89.0 | 0.0 | 1.0 / 37.9 / 67.0 / 165.4 | 1.6% | 85% | 6.0% | 66 | 0.25 / 0.25 / 0.34 / 0.75 | 85% | 0.11 / 0.27 / 0.30 / 0.58 |
| P0 | T3_2 | 89.5 | 0.0 | 1.5 / 36.3 / 65.6 / 149.7 | 2.1% | 86% | 5.0% | 58 | 0.40 / 0.40 / 0.48 / 0.69 | 0% | 0.23 / 0.44 / 0.48 / 0.78 |
| P0 | T3_5 | 89.0 | 0.0 | 1.2 / 36.8 / 67.5 / 155.1 | 1.7% | 85% | 5.5% | 66 | 0.25 / 0.25 / 0.34 / 0.47 | 86% | 0.17 / 0.36 / 0.40 / 0.68 |
| G1 | no trim | 93.5 | 0.0 | 3.2 / 38.9 / 68.8 / 161.8 | 2.6% | 89% | 5.0% | 78 | n/a | n/a | 0.33 / 0.57 / 0.64 / 1.05 |
| G1 | T1_2 | 93.5 | 0.0 | 2.9 / 41.3 / 72.8 / 161.5 | 2.4% | 89% | 5.0% | 78 | 0.44 / 0.44 / 0.49 / 0.56 | 0% | 0.22 / 0.39 / 0.43 / 0.69 |
| G1 | T1_5 | 91.5 | 0.0 | 2.9 / 46.1 / 77.8 / 185.5 | 1.9% | 89% | 3.5% | 73 | 0.25 / 0.25 / 0.32 / 0.29 | 88% | 0.13 / 0.25 / 0.28 / 0.52 |
| G1 | T2 | 92.0 | 0.0 | 2.8 / 43.9 / 75.9 / 178.7 | 1.8% | 89% | 4.0% | 74 | 0.25 / 0.25 / 0.32 / 0.32 | 88% | 0.10 / 0.25 / 0.28 / 0.54 |
| G1 | T3_2 | 93.5 | 0.0 | 3.0 / 40.9 / 71.4 / 157.3 | 2.4% | 89% | 5.0% | 78 | 0.44 / 0.44 / 0.49 / 0.55 | 0% | 0.25 / 0.45 / 0.49 / 0.80 |
| G1 | T3_5 | 93.5 | 0.0 | 2.9 / 42.7 / 74.5 / 173.7 | 2.3% | 89% | 5.0% | 78 | 0.25 / 0.25 / 0.32 / 0.28 | 90% | 0.17 / 0.35 / 0.39 / 0.65 |

#### code 1 (1.1% growth), x 3

| base | rule | success % | fund failure % | L/L* after year 80: p10 / median / mean / p90 | share of paths in the 1.5 to 3 band, years 91 to 100 | share above 3 | paths that reach the band (10 years) | median year | mu at year 100: p10 / median / mean / p90 | at floor | wealth-tax equivalent %, years 91 to 100: p10 / median / mean / p90 |
|---|---|--:|--:|---|--:|--:|--:|--:|---|--:|---|
| P0 | no trim | 78.0 | 0.0 | 0.0 / 20.0 / 47.3 / 125.4 | 5.1% | 72% | 9.5% | 67 | n/a | n/a | 0.33 / 0.57 / 0.64 / 1.05 |
| P0 | T1_2 | 75.5 | 0.0 | 0.0 / 19.4 / 45.7 / 117.4 | 4.8% | 70% | 10.5% | 67 | 0.29 / 0.30 / 0.48 / 1.11 | 0% | 0.17 / 0.36 / 0.42 / 0.73 |
| P0 | T1_5 | 72.0 | 0.0 | 0.0 / 17.7 / 39.6 / 105.5 | 6.3% | 66% | 11.5% | 64 | 0.25 / 0.25 / 0.45 / 1.11 | 68% | 0.14 / 0.33 / 0.39 / 0.73 |
| P0 | T2 | 71.5 | 0.0 | 0.0 / 16.7 / 34.4 / 87.5 | 6.3% | 66% | 10.0% | 63 | 0.25 / 0.25 / 0.46 / 1.11 | 67% | 0.16 / 0.36 / 0.41 / 0.76 |
| P0 | T3_2 | 76.0 | 0.0 | 0.0 / 19.5 / 45.9 / 114.6 | 5.3% | 70% | 10.5% | 67 | 0.29 / 0.30 / 0.48 / 1.11 | 0% | 0.21 / 0.43 / 0.49 / 0.85 |
| P0 | T3_5 | 75.0 | 0.0 | 0.0 / 18.0 / 40.9 / 104.1 | 4.7% | 69% | 10.0% | 58 | 0.25 / 0.25 / 0.44 / 1.11 | 70% | 0.20 / 0.43 / 0.47 / 0.84 |
| G1 | no trim | 83.0 | 0.0 | 0.0 / 25.0 / 53.3 / 139.9 | 1.9% | 81% | 6.0% | 66 | n/a | n/a | 0.33 / 0.57 / 0.64 / 1.05 |
| G1 | T1_2 | 83.0 | 0.0 | 0.0 / 25.3 / 52.8 / 129.7 | 3.5% | 79% | 5.5% | 65 | 0.31 / 0.31 / 0.44 / 1.11 | 0% | 0.18 / 0.35 / 0.39 / 0.69 |
| G1 | T1_5 | 82.0 | 0.0 | 0.0 / 23.9 / 48.0 / 129.7 | 5.7% | 74% | 7.5% | 66 | 0.25 / 0.25 / 0.39 / 1.11 | 77% | 0.13 / 0.30 / 0.34 / 0.64 |
| G1 | T2 | 81.0 | 0.0 | 0.0 / 22.4 / 42.5 / 106.0 | 5.1% | 75% | 7.0% | 74 | 0.25 / 0.25 / 0.39 / 1.11 | 75% | 0.14 / 0.32 / 0.36 / 0.66 |
| G1 | T3_2 | 83.0 | 0.0 | 0.0 / 25.5 / 52.6 / 127.0 | 1.9% | 80% | 5.0% | 64 | 0.31 / 0.31 / 0.44 / 1.11 | 0% | 0.22 / 0.41 / 0.47 / 0.76 |
| G1 | T3_5 | 82.0 | 0.0 | 0.0 / 24.3 / 48.4 / 119.7 | 4.5% | 77% | 6.0% | 64 | 0.25 / 0.25 / 0.38 / 1.11 | 80% | 0.18 / 0.41 / 0.44 / 0.77 |

#### code 2 (2.1% growth), x 3

| base | rule | success % | fund failure % | L/L* after year 80: p10 / median / mean / p90 | share of paths in the 1.5 to 3 band, years 91 to 100 | share above 3 | paths that reach the band (10 years) | median year | mu at year 100: p10 / median / mean / p90 | at floor | wealth-tax equivalent %, years 91 to 100: p10 / median / mean / p90 |
|---|---|--:|--:|---|--:|--:|--:|--:|---|--:|---|
| P0 | no trim | 89.0 | 0.0 | 2.3 / 35.8 / 65.2 / 166.5 | 2.6% | 88% | 6.0% | 66 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| P0 | T1_2 | 87.0 | 0.0 | 1.2 / 34.4 / 61.2 / 160.1 | 2.9% | 87% | 6.5% | 68 | 0.29 / 0.29 / 0.40 / 0.85 | 0% | 0.19 / 0.35 / 0.43 / 0.83 |
| P0 | T1_5 | 84.5 | 0.0 | 1.0 / 27.2 / 52.8 / 124.8 | 3.3% | 86% | 6.0% | 64 | 0.25 / 0.25 / 0.35 / 0.81 | 84% | 0.16 / 0.35 / 0.44 / 0.83 |
| P0 | T2 | 86.0 | 0.0 | 0.9 / 24.2 / 44.3 / 99.6 | 3.6% | 85% | 7.5% | 67 | 0.25 / 0.25 / 0.36 / 0.92 | 83% | 0.18 / 0.40 / 0.48 / 0.84 |
| P0 | T3_2 | 87.0 | 0.0 | 1.4 / 34.4 / 62.2 / 160.1 | 2.4% | 87% | 7.0% | 69 | 0.29 / 0.29 / 0.39 / 0.85 | 0% | 0.21 / 0.41 / 0.47 / 0.86 |
| P0 | T3_5 | 86.5 | 0.0 | 1.1 / 27.4 / 56.4 / 139.5 | 3.3% | 86% | 6.0% | 65 | 0.25 / 0.25 / 0.35 / 0.71 | 84% | 0.18 / 0.42 / 0.49 / 0.93 |
| G1 | no trim | 93.0 | 0.0 | 3.6 / 40.6 / 70.7 / 177.7 | 2.8% | 90% | 5.0% | 62 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| G1 | T1_2 | 91.0 | 0.0 | 2.5 / 40.9 / 68.0 / 171.7 | 1.9% | 89% | 4.5% | 59 | 0.31 / 0.31 / 0.38 / 0.50 | 0% | 0.20 / 0.35 / 0.41 / 0.79 |
| G1 | T1_5 | 89.5 | 0.0 | 1.3 / 33.9 / 61.6 / 144.9 | 2.3% | 87% | 6.5% | 78 | 0.25 / 0.25 / 0.32 / 0.52 | 86% | 0.15 / 0.33 / 0.39 / 0.75 |
| G1 | T2 | 90.0 | 0.0 | 1.1 / 28.9 / 53.2 / 125.3 | 2.5% | 87% | 5.5% | 65 | 0.25 / 0.25 / 0.33 / 0.52 | 85% | 0.17 / 0.37 / 0.43 / 0.78 |
| G1 | T3_2 | 92.5 | 0.0 | 2.9 / 40.3 / 68.7 / 176.3 | 1.8% | 89% | 4.0% | 56 | 0.31 / 0.31 / 0.38 / 0.47 | 0% | 0.21 / 0.40 / 0.45 / 0.83 |
| G1 | T3_5 | 90.0 | 0.0 | 2.2 / 33.3 / 63.9 / 166.0 | 1.9% | 88% | 5.0% | 62 | 0.25 / 0.25 / 0.32 / 0.43 | 88% | 0.18 / 0.40 / 0.45 / 0.81 |

#### code 2 (2.1% growth), x 4

| base | rule | success % | fund failure % | L/L* after year 80: p10 / median / mean / p90 | share of paths in the 1.5 to 3 band, years 91 to 100 | share above 3 | paths that reach the band (10 years) | median year | mu at year 100: p10 / median / mean / p90 | at floor | wealth-tax equivalent %, years 91 to 100: p10 / median / mean / p90 |
|---|---|--:|--:|---|--:|--:|--:|--:|---|--:|---|
| P0 | no trim | 82.5 | 0.5 | 0.5 / 26.0 / 53.3 / 141.3 | 4.4% | 84% | 14.5% | 42 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| P0 | T1_2 | 79.0 | 0.0 | 0.4 / 21.7 / 47.3 / 132.0 | 5.0% | 81% | 15.0% | 42 | 0.25 / 0.25 / 0.41 / 1.07 | 64% | 0.18 / 0.37 / 0.46 / 0.91 |
| P0 | T1_5 | 76.0 | 0.5 | 0.3 / 15.0 / 33.9 / 82.5 | 7.7% | 76% | 13.5% | 40 | 0.25 / 0.25 / 0.40 / 1.11 | 72% | 0.21 / 0.45 / 0.54 / 1.03 |
| P0 | T2 | 76.0 | 0.5 | 0.1 / 15.3 / 28.4 / 68.1 | 7.9% | 75% | 14.0% | 41 | 0.25 / 0.25 / 0.41 / 1.11 | 72% | 0.26 / 0.50 / 0.58 / 1.07 |
| P0 | T3_2 | 80.5 | 0.5 | 0.4 / 22.2 / 49.0 / 130.9 | 4.2% | 82% | 15.0% | 42 | 0.25 / 0.25 / 0.41 / 1.11 | 66% | 0.19 / 0.41 / 0.49 / 0.93 |
| P0 | T3_5 | 78.5 | 0.5 | 0.3 / 17.1 / 39.4 / 98.5 | 5.7% | 80% | 13.0% | 38 | 0.25 / 0.25 / 0.39 / 1.11 | 74% | 0.21 / 0.48 / 0.56 / 1.03 |
| G1 | no trim | 86.5 | 0.0 | 1.3 / 31.6 / 59.8 / 154.3 | 3.0% | 86% | 8.0% | 55 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| G1 | T1_2 | 85.0 | 0.0 | 1.0 / 27.2 / 54.7 / 146.3 | 3.7% | 85% | 8.5% | 58 | 0.26 / 0.26 / 0.39 / 0.97 | 0% | 0.18 / 0.35 / 0.44 / 0.84 |
| G1 | T1_5 | 83.0 | 0.0 | 0.5 / 20.6 / 42.8 / 103.9 | 4.6% | 82% | 8.0% | 55 | 0.25 / 0.25 / 0.36 / 0.85 | 80% | 0.17 / 0.39 / 0.48 / 0.94 |
| G1 | T2 | 82.5 | 0.0 | 0.5 / 19.0 / 35.6 / 84.0 | 5.1% | 81% | 10.0% | 60 | 0.25 / 0.25 / 0.37 / 1.02 | 80% | 0.21 / 0.46 / 0.52 / 0.96 |
| G1 | T3_2 | 85.5 | 0.0 | 1.0 / 28.8 / 56.2 / 149.7 | 3.7% | 85% | 8.5% | 55 | 0.26 / 0.26 / 0.38 / 0.94 | 0% | 0.20 / 0.41 / 0.47 / 0.90 |
| G1 | T3_5 | 84.5 | 0.5 | 0.8 / 21.6 / 47.8 / 116.3 | 3.0% | 85% | 8.5% | 55 | 0.25 / 0.25 / 0.36 / 0.85 | 82% | 0.20 / 0.44 / 0.52 / 0.98 |

#### code 2 (2.1% growth), x 5

| base | rule | success % | fund failure % | L/L* after year 80: p10 / median / mean / p90 | share of paths in the 1.5 to 3 band, years 91 to 100 | share above 3 | paths that reach the band (10 years) | median year | mu at year 100: p10 / median / mean / p90 | at floor | wealth-tax equivalent %, years 91 to 100: p10 / median / mean / p90 |
|---|---|--:|--:|---|--:|--:|--:|--:|---|--:|---|
| P0 | no trim | 74.5 | 1.5 | 0.2 / 19.9 / 43.6 / 124.6 | 5.6% | 79% | 19.5% | 41 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| P0 | T1_2 | 69.5 | 1.0 | 0.0 / 15.4 / 37.6 / 105.8 | 7.4% | 73% | 20.5% | 44 | 0.25 / 0.25 / 0.46 / 1.11 | 55% | 0.19 / 0.40 / 0.50 / 0.97 |
| P0 | T1_5 | 65.0 | 3.5 | 0.0 / 11.2 / 24.4 / 60.2 | 5.8% | 71% | 19.0% | 38 | 0.25 / 0.25 / 0.47 / 1.11 | 60% | 0.24 / 0.52 / 0.63 / 1.16 |
| P0 | T2 | 64.5 | 3.5 | 0.0 / 10.9 / 21.2 / 51.0 | 5.1% | 72% | 18.5% | 41 | 0.25 / 0.25 / 0.48 / 1.11 | 66% | 0.28 / 0.56 / 0.66 / 1.19 |
| P0 | T3_2 | 72.5 | 1.0 | 0.1 / 15.8 / 39.6 / 107.7 | 7.0% | 75% | 21.0% | 47 | 0.25 / 0.25 / 0.45 / 1.11 | 56% | 0.20 / 0.43 / 0.52 / 0.99 |
| P0 | T3_5 | 67.5 | 3.5 | 0.0 / 12.6 / 30.0 / 76.0 | 5.8% | 72% | 20.0% | 41 | 0.25 / 0.25 / 0.45 / 1.11 | 63% | 0.25 / 0.50 / 0.61 / 1.12 |
| G1 | no trim | 82.0 | 0.5 | 0.6 / 24.8 / 50.6 / 140.2 | 3.8% | 84% | 11.0% | 52 | n/a | n/a | 0.34 / 0.53 / 0.60 / 0.99 |
| G1 | T1_2 | 79.5 | 0.5 | 0.3 / 19.8 / 45.1 / 119.9 | 5.7% | 79% | 11.5% | 54 | 0.25 / 0.25 / 0.41 / 1.01 | 64% | 0.18 / 0.38 / 0.47 / 0.92 |
| G1 | T1_5 | 75.5 | 0.5 | 0.1 / 13.2 / 32.1 / 80.3 | 6.9% | 74% | 13.0% | 56 | 0.25 / 0.25 / 0.41 / 1.11 | 69% | 0.21 / 0.47 / 0.56 / 1.05 |
| G1 | T2 | 74.5 | 1.0 | 0.1 / 14.1 / 27.0 / 66.1 | 6.5% | 73% | 12.0% | 57 | 0.25 / 0.25 / 0.42 / 1.11 | 70% | 0.27 / 0.52 / 0.60 / 1.06 |
| G1 | T3_2 | 80.5 | 0.5 | 0.3 / 20.4 / 46.6 / 124.1 | 5.5% | 80% | 12.5% | 60 | 0.25 / 0.25 / 0.41 / 1.00 | 66% | 0.20 / 0.42 / 0.50 / 0.94 |
| G1 | T3_5 | 78.5 | 0.5 | 0.3 / 15.6 / 37.5 / 92.9 | 6.9% | 77% | 11.5% | 54 | 0.25 / 0.25 / 0.39 / 1.01 | 74% | 0.22 / 0.48 / 0.57 / 1.03 |

## What the trims do (all five cells, no stall)

- **Without a trim L grows far past its target.** The median over paths of L/L* after year 80 is 19.9 to 40.6 (p10 0 to 3.6, p90 125 to 178); in years 91 to 100 L/L* is above 3 in 72 to 90% of path-years, and receipts (M1a) are 9.3 to 20.2% of GDP against 3.9 to 6.9% in years 31 to 40. The wealth-tax equivalent is 0.53 to 0.58% of payers' wealth a year. The first half of the hypothesis (L grows once replacement stops being added) holds in this run; "without limit" cannot be read from 100 years.
- **The rules cut, and L still grows.** With any rule on, the median L/L* after year 80 is **10.9 to 46.1 in every one of the 50 cells, so the falsifier is met**: above 10 at every x in range. L/L* is above 3 in 66 to 89% of path-years in years 91 to 100 (passive 72 to 90%), and in the 1.5 to 3 band in only 1.3 to 7.9% of them. Only 3.5 to 21% of paths ever spend 10 years running in the band (passive up to 19.5%), at a median year of 38 to 78.
- **The multiplier hits the floor before L settles.** At year 100 the median mu is 0.25 (the floor) for T1 at 5%, T2 and T3 at 5% in every cell; for the 2% rules 0.25 to 0.44. Mean mu is 0.32 to 0.50; p90 reaches the cap 1.111 in some cells (paths where L never builds and the rule raises the rate). Under the 5% rules and T2, 60 to 90% of paths are at the floor in year 100; under the 2% rules 0 to 66% (the 2% rule is still falling at year 100). 2 to 8.5% of paths are never trimmed. The rate the council ends at, as a multiple of today's, is therefore at the floor in most paths and still falling in the rest; **no equilibrium is reached in 100 years**, and if one exists it is below 0.25 of today's rate (the floor set by the brief).
- **Receipts come back down, L does not.** Under T1 at 5% at 1.1% growth, x 2, receipts in years 91 to 100 fall to 3.8% of GDP (passive 9.3%, years 31 to 40 3.9%), the wealth-tax equivalent to a median of 0.25% (passive 0.57%), and the median L/L* after year 80 is still 46 (passive 39). The trims cut receipts back to their mid-run level and still leave L above target: the outlay (D plus the step) is small against the receipts even then.
- **What the cuts cost without a stall.** Success is lower than the same cell without a trim by 1.1 (T3 at 2%) to 4.5 (T1 at 5%) points on average (up to 10); fund failure is unchanged at 1.1% growth and rises at 2.1% x 5 under P0 (1.5% passive, 3.5% under T1 at 5%, T2 and T3 at 5%).

## A late stall (A1L, A2L)

Averages over the cells of each growth (4 at 1.1%, 6 at 2.1%; `compare.csv`), the trimmed run against the same cell with no trim:

| growth | stall | rule | fund failure % (trim / no trim) | paths with L at zero after year 60 (trim / no trim) | success (trim / no trim) | cells with more fund failure, more L-at-zero |
|---|---|---|---|---|---|---|
| 1.1% | A1L | T1 2% / 5% / T2 | 0.00 / 0.00 | 0.28 / 0.30 / 0.31 vs 0.26 | 0.72 / 0.70 / 0.69 vs 0.74 | 0 of 4; 4 of 4 |
| 1.1% | A2L | T1 2% / 5% / T2 | 0.25 / 0.12 / 0.25 vs 0.12 | 0.24 / 0.25 / 0.25 vs 0.21 | 0.76 / 0.75 / 0.75 vs 0.79 | 1, 0, 1 of 4; 3, 3, 4 of 4 |
| 2.1% | A1L | T1 2% / 5% / T2 | 0.67 / 1.75 / 2.25 vs 0.75 | 0.33 / 0.38 / 0.38 vs 0.28 | 0.67 / 0.62 / 0.61 vs 0.71 | 1, 3, 4 of 6; 6 of 6 |
| 2.1% | A2L | T1 2% / 5% / T2 | 3.00 / 4.17 / 4.00 vs 1.75 | 0.24 / 0.28 / 0.28 vs 0.21 | 0.75 / 0.71 / 0.71 vs 0.78 | 4, 5, 5 of 6; 6 of 6 |

T3 behaves like T1 at the same share, slightly milder (2.1% A2L: 2.75 at 2% and 3.67 at 5% against 1.75). Late stall in absolute terms, passive bases: fund failure 0.0 to 0.5% at 1.1% and 0.0 to 5.5% at 2.1% (P0, x 5, A2L the worst); L at zero after year 60 in 13 to 40% of paths.

So the cuts make a late stall worse than the no-trim base in almost every cell: L is lower when the stall arrives, because it has been cut back, so more paths run dry (in nearly every cell for every rule) and, at 2.1% growth, more fund failures (up to 2.4 times the no-trim rate). The 2% rules and T3 hurt least. A late stall does not fail where the passive base survives outright in the 1.1% cells (fund failure 0 to 0.5% either way), but it does at 2.1%.

## Plain verdict

**"L grows and the council trims until it stabilises."** L does grow once replacement is complete: with no trim the median L/L* after year 80 is 20 to 41 and L is above 3 L* in about four of five path-years. A council that begins cutting only then, by 2% or 5% a year of the rate (or in proportion to the distance from the band), **does not stabilise L in 100 years at any x in range**: the median L/L* after year 80 stays above 10 (10.9 to 46.1), the multiplier reaches its floor of 0.25 of today's in most paths (still falling in the rest), and only 3.5 to 21% of paths spend 10 years in the 1.5 to 3 band. The equilibrium rate is not reached; if there is one it is below a quarter of the present schedule (a median wealth-tax equivalent below 0.25% of payers' wealth a year, and receipts below about 4% of GDP at 1.1% growth). The time to stabilise is longer than the horizon in most paths. **It is not stable under a late stall:** each trim leaves L lower when a stall comes in year 60 or 70, so more paths run dry, and at 2.1% growth fund failure rises (A2L 3.0 to 4.2% against 1.75%). The hypothesis is therefore not shown in this run; the part that holds is that the surplus is large enough that the rate could be much lower.

**Not shown.** A floor below 0.25 and a faster cut (neither in the brief's design); a horizon beyond 100 years; whether a trim to a target for receipts, not L/L*, would settle L; L/L* by decade (in the artifact's `results.json`, not read here); 1,000 paths and other seeds; phase two (260c); the 'high' 254c reading. At 200 paths, differences of 0.5% in fund failure are one path.
