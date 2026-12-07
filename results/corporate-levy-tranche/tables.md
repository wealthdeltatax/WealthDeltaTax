# 293c stage 1: checks

Neutral check: the `constant` case against 268c's stored first-1,000-path council figures at its x_used (seed 20261118, scenario none). Differences: **0**.

| sit | x | political failures (this run / 268c) | fund failures (this run / 268c) |
|---|---|---|---|
| a | 23.7 | 236 / 236 | 2 / 2 |
| b | 49.4 | 193 / 193 | 0 / 0 |

Special cases (paths whose council outcome differs, of 1,000; the brief's early check: both must be 0):

| sit | n 0, a 0, tau_h = tau_0 against `credited` at s_in 0 | n 1 against no levy |
|---|---|---|
| a | 0 | 0 |
| b | 0 | 0 |

Equal K, different cells (K = 0.14 realised three ways; paths differing in political or fund failure of 1,000, the K reduction needs 0):

| sit | cell 1 vs 2 | cell 1 vs 3 | political failures (cell 1) |
|---|---|---|---|
| a | 0 | 0 | 449 |
| b | 0 | 0 | 309 |

Rows of the three cells: eqK_1: I-D7e 84.1, I-D7g 28.311, I-D7h 1, I-D7i 0, I-D7j 41.2; eqK_2: I-D7e 63.6, I-D7g 22.0126, I-D7h 1, I-D7i 100, I-D7j 0; eqK_3: I-D7e 175.3, I-D7g 7.43604, I-D7h 3, I-D7i 50, I-D7j 46.3

Scaling (200 paths): `levy.lines` net equals K U and gross equals m tau_prov U: eqK_1 True / True; eqK_2 True / True; eqK_3 True / True

# 293c stage 1: the levy per unit of K (U, percent of GDP per unit of K, calm paths)

3,000 paths (seeds [20261118, 20261125, 20261201]). 100-year mean of U across paths: p10 5.10, median 6.05, mean 6.09, p90 7.16; share of path-years with a gain: 71.9%. So a net levy of 1% of GDP needs K = 0.164; today's 2.82% constant is K = 0.463 on a calm mean path (and has no loss years).

| decade | calm: p10 / median / mean / p90 | A1 mean | A2 mean | A3 mean | A4 mean |
|---|---|---|---|---|---|
| year 10 | 2.97 / 5.82 / 6.07 / 9.42 | 6.07 | 6.07 | 6.07 | 6.07 |
| year 20 | 3.02 / 5.90 / 6.11 / 9.48 | 6.11 | 6.11 | 5.55 | 6.11 |
| year 30 | 2.98 / 5.80 / 6.07 / 9.52 | 5.47 | 6.07 | 0.49 | 5.47 |
| year 40 | 2.88 / 5.77 / 6.02 / 9.37 | 0.00 | 5.42 | 0.49 | 6.02 |
| year 50 | 2.94 / 5.73 / 5.99 / 9.30 | 0.59 | 5.99 | 0.49 | 5.99 |
| year 60 | 2.86 / 5.95 / 6.16 / 9.70 | 6.16 | 6.16 | 1.06 | 5.54 |
| year 70 | 3.05 / 5.94 / 6.15 / 9.49 | 6.15 | 6.15 | 6.15 | 6.15 |
| year 80 | 3.08 / 5.91 / 6.10 / 9.32 | 6.10 | 6.10 | 6.10 | 6.10 |
| year 90 | 3.07 / 5.98 / 6.16 / 9.50 | 6.16 | 6.16 | 6.16 | 6.16 |
| year 100 | 2.97 / 5.94 / 6.07 / 9.37 | 6.07 | 6.07 | 6.07 | 6.07 |

# 293c stage 1: the 75% boundary by K (seeds [20261118, 20261125, 20261201]... five seeds of 200 paths pooled; scenario none)

x is 268c's pace (one tax at a time, x% of that tax's original receipts a year). `net` is K x the calm mean U (100-year, % of GDP).

| case | K | net, % of GDP | status a | x* a | nearest x a | status b | x* b | nearest x b |
|---|---|---|---|---|---|---|---|---|
| constant 2.82% of GDP (268c) | - | 2.82 (constant) | solved | 23.30 | 22.0, 23.0, 25 | solved | 48.37 | 45.5, 47.4, 50 |
| tranche, K = 0.00 | 0.00 | 0.00 | solved | 16.94 | 15, 16.1, 16.6 | solved | 35.55 | 35, 35.4, 35.6 |
| tranche, K = 0.02 | 0.02 | 0.12 | solved | 16.67 | 15, 16.4, 17.0 | solved | 35.98 | 35, 35.6, 35.8 |
| tranche, K = 0.04 | 0.04 | 0.24 | solved | 17.04 | 15, 16.6, 17.3 | solved | 36.59 | 35, 36.2, 36.7 |
| tranche, K = 0.07 | 0.07 | 0.43 | solved | 16.60 | 15, 16.7, 16.9 | solved | 37.79 | 37.2, 37.6, 40 |
| tranche, K = 0.10 | 0.10 | 0.61 | solved | 17.33 | 15, 17.2, 17.3 | solved | 38.59 | 37.9, 38.3, 40 |
| tranche, K = 0.14 | 0.14 | 0.85 | solved | 18.26 | 17.7, 18.0, 20 | solved | 39.66 | 38.8, 39.4, 40 |
| tranche, K = 0.18 | 0.18 | 1.10 | solved | 18.85 | 18.1, 18.7, 20 | solved | 39.98 | 35, 39.8, 40 |
| tranche, K = 0.23 | 0.23 | 1.40 | solved | 19.49 | 18.6, 19.2, 20 | solved | 41.29 | 40, 40.8, 41.1 |
| tranche, K = 0.28 | 0.28 | 1.71 | solved | 19.89 | 19.2, 19.7, 20 | solved | 42.81 | 40, 41.4, 42.3 |
| tranche, K = 0.34 | 0.34 | 2.07 | solved | 19.97 | 15, 19.7, 20 | solved | 44.42 | 40, 42.1, 43.6 |
| tranche, K = 0.40 | 0.40 | 2.44 | solved | 21.37 | 20, 20.7, 21.1 | solved | 44.85 | 40, 43.1, 50 |
| tranche, K = 0.50 | 0.50 | 3.04 | solved | 23.26 | 21.9, 23.0, 25 | solved | 47.16 | 40, 45.1, 50 |
| tranche, K = 0.60 | 0.60 | 3.65 | solved | 24.51 | 23.2, 24.1, 25 | solved | 48.61 | 46.7, 50, 55 |
| tranche, K = 0.70 | 0.70 | 4.26 | solved | 24.98 | 24.4, 24.9, 25 | solved | 49.62 | 48.3, 50, 55 |
| tranche, K = 0.80 | 0.80 | 4.87 | solved | 27.23 | 25, 26.4, 27.0 | solved | 50.34 | 50, 50.8, 55 |
| tranche, K = 0.90 | 0.90 | 5.48 | solved | 29.23 | 29.3, 29.5, 30 | solved | 56.80 | 55, 57.7, 60 |

- constant 2.82% of GDP (268c), situation a: x 20: 83.5% (81.1 to 85.7), fund failure 0.0%; x 22: 81.3% (78.8 to 83.6), fund failure 0.0%; x 23: 77.3% (74.6 to 79.8), fund failure 0.0%; x 25: 62.0% (59.0 to 65.0), fund failure 0.8%
- constant 2.82% of GDP (268c), situation b: x 40: 84.8% (82.4 to 86.9), fund failure 0.0%; x 45.5: 81.1% (78.6 to 83.4), fund failure 0.0%; x 47.4: 79.8% (77.2 to 82.2), fund failure 0.0%; x 50: 66.9% (63.9 to 69.7), fund failure 0.0%
- tranche, K = 0.00, situation a: x 15: 81.6% (79.1 to 83.9), fund failure 31.4%; x 16.1: 78.1% (75.4 to 80.6), fund failure 33.4%; x 16.6: 77.6% (74.9 to 80.1), fund failure 33.5%; x 20: 51.4% (48.3 to 54.5), fund failure 54.0%
- tranche, K = 0.00, situation b: x 30: 88.6% (86.5 to 90.4), fund failure 5.3%; x 35: 75.6% (72.8 to 78.2), fund failure 11.4%; x 35.4: 75.3% (72.5 to 77.9), fund failure 11.7%; x 35.6: 74.9% (72.1 to 77.5), fund failure 11.5%; x 40: 67.4% (64.4 to 70.2), fund failure 15.7%
- tranche, K = 0.02, situation a: x 15: 83.0% (80.5 to 85.2), fund failure 30.4%; x 16.4: 79.0% (76.4 to 81.4), fund failure 32.3%; x 17: 70.1% (67.2 to 72.9), fund failure 40.0%; x 20: 53.6% (50.5 to 56.7), fund failure 52.8%
- tranche, K = 0.02, situation b: x 30: 88.7% (86.6 to 90.5), fund failure 5.2%; x 35: 76.0% (73.3 to 78.5), fund failure 11.1%; x 35.6: 75.4% (72.6 to 78.0), fund failure 11.5%; x 35.8: 75.3% (72.5 to 77.9), fund failure 11.5%; x 40: 68.2% (65.2 to 71.0), fund failure 15.0%
- tranche, K = 0.04, situation a: x 15: 84.5% (82.1 to 86.6), fund failure 29.5%; x 16.6: 80.6% (78.0 to 82.9), fund failure 31.5%; x 17.3: 71.6% (68.7 to 74.3), fund failure 39.3%; x 20: 54.5% (51.4 to 57.6), fund failure 52.1%
- tranche, K = 0.04, situation b: x 30: 90.1% (88.1 to 91.8), fund failure 4.9%; x 35: 76.5% (73.8 to 79.0), fund failure 11.0%; x 36.2: 75.7% (72.9 to 78.3), fund failure 11.6%; x 36.7: 74.8% (72.0 to 77.4), fund failure 11.9%; x 40: 70.0% (67.1 to 72.8), fund failure 14.8%
- tranche, K = 0.07, situation a: x 15: 86.3% (84.0 to 88.3), fund failure 28.2%; x 16.7: 74.3% (71.5 to 76.9), fund failure 36.8%; x 16.9: 73.8% (71.0 to 76.4), fund failure 36.9%; x 20: 57.3% (54.2 to 60.3), fund failure 49.6%
- tranche, K = 0.07, situation b: x 30: 90.7% (88.7 to 92.3), fund failure 4.7%; x 35: 77.7% (75.0 to 80.2), fund failure 10.4%; x 37.2: 75.5% (72.7 to 78.1), fund failure 11.9%; x 37.6: 75.3% (72.5 to 77.9), fund failure 11.9%; x 40: 71.5% (68.6 to 74.2), fund failure 14.3%
- tranche, K = 0.10, situation a: x 15: 87.7% (85.5 to 89.6), fund failure 26.9%; x 17.2: 75.3% (72.5 to 77.9), fund failure 35.2%; x 17.3: 75.2% (72.4 to 77.8), fund failure 35.4%; x 20: 59.4% (56.3 to 62.4), fund failure 48.0%
- tranche, K = 0.10, situation b: x 30: 91.2% (89.3 to 92.8), fund failure 4.6%; x 35: 78.4% (75.7 to 80.8), fund failure 10.3%; x 37.9: 75.5% (72.7 to 78.1), fund failure 11.6%; x 38.3: 75.5% (72.7 to 78.1), fund failure 11.7%; x 40: 72.6% (69.8 to 75.3), fund failure 13.4%
- tranche, K = 0.14, situation a: x 15: 89.2% (87.1 to 91.0), fund failure 25.3%; x 17.7: 77.1% (74.4 to 79.6), fund failure 33.6%; x 18: 76.8% (74.1 to 79.3), fund failure 33.6%; x 20: 63.1% (60.1 to 66.0), fund failure 45.2%
- tranche, K = 0.14, situation b: x 30: 91.7% (89.8 to 93.3), fund failure 4.3%; x 35: 79.6% (77.0 to 82.0), fund failure 9.4%; x 38.8: 76.4% (73.7 to 78.9), fund failure 11.0%; x 39.4: 76.1% (73.4 to 78.6), fund failure 11.3%; x 40: 73.6% (70.8 to 76.2), fund failure 12.8%
- tranche, K = 0.18, situation a: x 15: 90.9% (89.0 to 92.5), fund failure 24.2%; x 18.1: 79.7% (77.1 to 82.1), fund failure 31.6%; x 18.7: 76.3% (73.6 to 78.8), fund failure 34.1%; x 20: 65.3% (62.3 to 68.2), fund failure 43.1%
- tranche, K = 0.18, situation b: x 35: 81.0% (78.5 to 83.3), fund failure 9.0%; x 39.8: 77.1% (74.4 to 79.6), fund failure 11.0%; x 40: 74.7% (71.9 to 77.3), fund failure 12.0%
- tranche, K = 0.23, situation a: x 15: 93.2% (91.5 to 94.6), fund failure 23.3%; x 18.6: 79.8% (77.2 to 82.2), fund failure 31.8%; x 19.2: 79.2% (76.6 to 81.6), fund failure 31.9%; x 20: 67.7% (64.7 to 70.5), fund failure 40.3%
- tranche, K = 0.23, situation b: x 40: 76.5% (73.8 to 79.0), fund failure 11.2%; x 40.8: 75.7% (72.9 to 78.3), fund failure 11.3%; x 41.1: 75.4% (72.6 to 78.0), fund failure 11.6%; x 50: 56.5% (53.4 to 59.5), fund failure 23.1%
- tranche, K = 0.28, situation a: x 15: 94.3% (92.7 to 95.6), fund failure 22.6%; x 19.2: 82.3% (79.8 to 84.5), fund failure 30.4%; x 19.7: 81.9% (79.4 to 84.2), fund failure 30.4%; x 20: 71.2% (68.3 to 73.9), fund failure 38.3%
- tranche, K = 0.28, situation b: x 40: 77.8% (75.1 to 80.3), fund failure 10.5%; x 41.4: 77.0% (74.3 to 79.5), fund failure 10.8%; x 42.3: 76.2% (73.5 to 78.7), fund failure 11.2%; x 50: 58.0% (54.9 to 61.0), fund failure 20.9%
- tranche, K = 0.34, situation a: x 15: 95.9% (94.5 to 97.0), fund failure 22.2%; x 19.7: 84.7% (82.3 to 86.8), fund failure 28.6%; x 20: 73.8% (71.0 to 76.4), fund failure 35.8%
- tranche, K = 0.34, situation b: x 40: 79.1% (76.5 to 81.5), fund failure 9.7%; x 42.1: 78.4% (75.7 to 80.8), fund failure 10.2%; x 43.6: 77.2% (74.5 to 79.7), fund failure 10.5%; x 50: 60.0% (56.9 to 63.0), fund failure 20.4%
- tranche, K = 0.40, situation a: x 20: 78.0% (75.3 to 80.5), fund failure 33.8%; x 20.7: 77.0% (74.3 to 79.5), fund failure 34.3%; x 21.1: 76.3% (73.6 to 78.8), fund failure 34.7%; x 25: 57.5% (54.4 to 60.5), fund failure 49.2%
- tranche, K = 0.40, situation b: x 40: 80.5% (77.9 to 82.8), fund failure 9.5%; x 43.1: 79.2% (76.6 to 81.6), fund failure 10.2%; x 50: 62.6% (59.6 to 65.5), fund failure 18.6%; x 55: 59.1% (56.0 to 62.1), fund failure 20.7%
- tranche, K = 0.50, situation a: x 20: 82.5% (80.0 to 84.7), fund failure 29.8%; x 21.9: 81.1% (78.6 to 83.4), fund failure 31.4%; x 23: 76.8% (74.1 to 79.3), fund failure 34.7%; x 25: 63.1% (60.1 to 66.0), fund failure 44.7%
- tranche, K = 0.50, situation b: x 40: 83.4% (81.0 to 85.6), fund failure 7.5%; x 45.1: 80.8% (78.2 to 83.1), fund failure 9.5%; x 50: 67.0% (64.0 to 69.8), fund failure 15.7%; x 55: 63.5% (60.5 to 66.4), fund failure 17.8%
- tranche, K = 0.60, situation a: x 20: 86.9% (84.7 to 88.9), fund failure 26.6%; x 23.2: 81.9% (79.4 to 84.2), fund failure 30.4%; x 24.1: 80.7% (78.1 to 83.0), fund failure 31.7%; x 25: 68.1% (65.1 to 70.9), fund failure 40.3%
- tranche, K = 0.60, situation b: x 40: 85.2% (82.9 to 87.3), fund failure 6.5%; x 46.7: 82.0% (79.5 to 84.3), fund failure 8.2%; x 50: 69.9% (67.0 to 72.7), fund failure 13.7%; x 55: 67.4% (64.4 to 70.2), fund failure 15.4%
- tranche, K = 0.70, situation a: x 20: 90.1% (88.1 to 91.8), fund failure 24.7%; x 24.4: 83.7% (81.3 to 85.9), fund failure 28.7%; x 24.9: 83.1% (80.7 to 85.3), fund failure 29.0%; x 25: 72.8% (70.0 to 75.5), fund failure 37.3%
- tranche, K = 0.70, situation b: x 40: 87.2% (85.0 to 89.1), fund failure 5.1%; x 48.3: 83.8% (81.4 to 86.0), fund failure 7.0%; x 50: 72.5% (69.7 to 75.2), fund failure 12.1%; x 55: 70.6% (67.7 to 73.3), fund failure 13.4%
- tranche, K = 0.80, situation a: x 25: 77.4% (74.7 to 79.9), fund failure 34.2%; x 26.4: 76.1% (73.4 to 78.6), fund failure 35.2%; x 27: 75.5% (72.7 to 78.1), fund failure 35.4%; x 30: 69.1% (66.2 to 71.9), fund failure 39.4%
- tranche, K = 0.80, situation b: x 50: 75.3% (72.5 to 77.9), fund failure 10.8%; x 50.8: 74.6% (71.8 to 77.2), fund failure 11.2%; x 55: 73.3% (70.5 to 75.9), fund failure 12.0%
- tranche, K = 0.90, situation a: x 25: 81.5% (79.0 to 83.8), fund failure 31.2%; x 29.3: 74.9% (72.1 to 77.5), fund failure 36.1%; x 29.5: 74.7% (71.9 to 77.3), fund failure 36.3%; x 30: 74.2% (71.4 to 76.8), fund failure 36.6%
- tranche, K = 0.90, situation b: x 55: 75.6% (72.8 to 78.2), fund failure 10.8%; x 57.7: 74.7% (71.9 to 77.3), fund failure 11.2%; x 60: 74.5% (71.7 to 77.1), fund failure 11.7%

# 293c stage 2: the 1,000-path cells nearest each boundary (three seeds pooled, 3,000 paths per cell)

Success = no political failure; Wilson 95% on the pooled paths. Years from the schedule start; nine median is among the paths that finish within 100 years, "never" the share that does not. x* is the 75% crossing between the x run (linear), where bracketed.

| case | sit | x | success (95%) | fund failure | six never | nine never | six median yr | nine median yr | nine p75, all paths |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| tranche, K = 0.00 | a | 15 | 81.7% (80.2% to 83.0%) | 32.9% | 3.5% | 100.0% | 55 | - | - |
| tranche, K = 0.00 | a | 16.1 | 78.8% (77.3% to 80.2%) | 34.7% | 3.9% | 100.0% | 54 | - | - |
| tranche, K = 0.00 | a | 16.6 | 78.2% (76.7% to 79.6%) | 34.9% | 3.9% | 100.0% | 54 | - | - |
| tranche, K = 0.00 | b | 35 | 76.6% (75.0% to 78.0%) | 11.9% | 0.0% | 10.9% | 22 | 52 | 67 |
| tranche, K = 0.00 | b | 35.4 | 76.2% (74.6% to 77.7%) | 12.3% | 0.0% | 11.0% | 22 | 52 | 68 |
| tranche, K = 0.00 | b | 35.6 | 75.9% (74.3% to 77.4%) | 12.3% | 0.0% | 11.1% | 22 | 52 | 68 |
| tranche, K = 0.02 | a | 15 | 82.7% (81.3% to 84.0%) | 32.2% | 3.4% | 100.0% | 55 | - | - |
| tranche, K = 0.02 | a | 16.4 | 79.6% (78.1% to 81.0%) | 34.2% | 3.5% | 100.0% | 54 | - | - |
| tranche, K = 0.02 | a | 17 | 70.5% (68.8% to 72.1%) | 41.0% | 3.8% | 100.0% | 48 | - | - |
| tranche, K = 0.02 | b | 35 | 77.0% (75.5% to 78.5%) | 11.4% | 0.0% | 10.3% | 22 | 52 | 65 |
| tranche, K = 0.02 | b | 35.6 | 76.6% (75.0% to 78.0%) | 11.9% | 0.0% | 10.6% | 22 | 52 | 66 |
| tranche, K = 0.02 | b | 35.8 | 76.3% (74.7% to 77.8%) | 12.0% | 0.0% | 9.8% | 22 | 51 | 63 |
| tranche, K = 0.04 | a | 15 | 84.2% (82.8% to 85.4%) | 31.1% | 2.8% | 100.0% | 55 | - | - |
| tranche, K = 0.04 | a | 16.6 | 80.9% (79.4% to 82.2%) | 33.3% | 3.2% | 100.0% | 54 | - | - |
| tranche, K = 0.04 | a | 17.3 | 71.5% (69.9% to 73.1%) | 40.0% | 3.1% | 100.0% | 48 | - | - |
| tranche, K = 0.04 | b | 35 | 77.3% (75.7% to 78.7%) | 11.4% | 0.0% | 9.5% | 22 | 52 | 62 |
| tranche, K = 0.04 | b | 36.2 | 76.7% (75.2% to 78.2%) | 11.9% | 0.0% | 9.4% | 22 | 51 | 62 |
| tranche, K = 0.04 | b | 36.7 | 76.1% (74.6% to 77.6%) | 12.2% | 0.0% | 9.3% | 22 | 51 | 63 |
| tranche, K = 0.07 | a | 15 | 86.3% (85.0% to 87.5%) | 29.6% | 2.2% | 100.0% | 55 | - | - |
| tranche, K = 0.07 | a | 16.7 | 74.9% (73.4% to 76.5%) | 37.7% | 2.3% | 100.0% | 48 | - | - |
| tranche, K = 0.07 | a | 16.9 | 74.7% (73.1% to 76.2%) | 37.8% | 2.3% | 100.0% | 48 | - | - |
| tranche, K = 0.07 | b | 37.2 | 76.6% (75.1% to 78.1%) | 12.0% | 0.0% | 8.4% | 22 | 50 | 59 |
| tranche, K = 0.07 | b | 37.6 | 76.5% (74.9% to 78.0%) | 12.2% | 0.0% | 8.5% | 22 | 50 | 60 |
| tranche, K = 0.07 | b | 40 | 71.7% (70.0% to 73.3%) | 14.7% | 0.0% | 8.8% | 21 | 47 | 64 |
| tranche, K = 0.10 | a | 15 | 87.7% (86.5% to 88.9%) | 28.1% | 2.0% | 100.0% | 55 | - | - |
| tranche, K = 0.10 | a | 17.2 | 76.4% (74.8% to 77.9%) | 36.1% | 2.0% | 100.0% | 48 | - | - |
| tranche, K = 0.10 | a | 17.3 | 76.4% (74.8% to 77.9%) | 36.3% | 2.0% | 100.0% | 48 | - | - |
| tranche, K = 0.10 | b | 37.9 | 76.7% (75.2% to 78.2%) | 11.7% | 0.0% | 7.8% | 22 | 50 | 59 |
| tranche, K = 0.10 | b | 38.3 | 76.8% (75.2% to 78.2%) | 11.7% | 0.0% | 8.2% | 22 | 50 | 59 |
| tranche, K = 0.10 | b | 40 | 72.5% (70.9% to 74.1%) | 14.1% | 0.0% | 7.9% | 21 | 47 | 60 |
| tranche, K = 0.14 | a | 17.7 | 78.0% (76.5% to 79.5%) | 34.9% | 1.8% | 100.0% | 48 | - | - |
| tranche, K = 0.14 | a | 18 | 77.8% (76.2% to 79.2%) | 35.0% | 1.8% | 99.7% | 48 | 96 | - |
| tranche, K = 0.14 | a | 20 | 62.3% (60.6% to 64.1%) | 46.9% | 1.9% | 74.2% | 40 | 89 | - |
| tranche, K = 0.14 | b | 38.8 | 77.3% (75.8% to 78.8%) | 11.3% | 0.0% | 7.6% | 22 | 49 | 56 |
| tranche, K = 0.14 | b | 39.4 | 77.2% (75.7% to 78.7%) | 11.6% | 0.0% | 7.3% | 22 | 49 | 56 |
| tranche, K = 0.14 | b | 40 | 74.0% (72.4% to 75.6%) | 13.3% | 0.0% | 7.5% | 21 | 47 | 57 |
| tranche, K = 0.18 | a | 18.1 | 79.9% (78.4% to 81.3%) | 33.5% | 1.4% | 99.5% | 48 | 96 | - |
| tranche, K = 0.18 | a | 18.7 | 77.5% (75.9% to 78.9%) | 35.4% | 1.6% | 95.1% | 47 | 93 | - |
| tranche, K = 0.18 | a | 20 | 64.8% (63.1% to 66.5%) | 44.5% | 1.4% | 73.4% | 41 | 89 | - |
| tranche, K = 0.18 | b | 35 | 81.2% (79.8% to 82.6%) | 9.0% | 0.0% | 7.3% | 22 | 52 | 58 |
| tranche, K = 0.18 | b | 39.8 | 77.8% (76.2% to 79.2%) | 11.0% | 0.0% | 7.1% | 22 | 49 | 56 |
| tranche, K = 0.18 | b | 40 | 75.6% (74.1% to 77.1%) | 12.6% | 0.0% | 7.0% | 21 | 47 | 55 |
| tranche, K = 0.23 | a | 18.6 | 80.1% (78.7% to 81.5%) | 33.5% | 1.2% | 95.1% | 47 | 93 | - |
| tranche, K = 0.23 | a | 19.2 | 79.6% (78.2% to 81.0%) | 33.7% | 1.2% | 92.8% | 47 | 93 | - |
| tranche, K = 0.23 | a | 20 | 68.4% (66.7% to 70.0%) | 41.9% | 0.9% | 72.8% | 41 | 89 | - |
| tranche, K = 0.23 | b | 40 | 77.0% (75.5% to 78.5%) | 11.5% | 0.0% | 6.3% | 21 | 47 | 54 |
| tranche, K = 0.23 | b | 40.8 | 76.5% (75.0% to 78.0%) | 11.8% | 0.0% | 6.6% | 21 | 47 | 54 |
| tranche, K = 0.23 | b | 41.1 | 76.2% (74.6% to 77.7%) | 11.9% | 0.0% | 6.6% | 21 | 47 | 54 |
| tranche, K = 0.28 | a | 19.2 | 82.5% (81.1% to 83.9%) | 32.1% | 0.6% | 92.9% | 47 | 93 | - |
| tranche, K = 0.28 | a | 19.7 | 82.0% (80.6% to 83.3%) | 32.4% | 0.7% | 88.4% | 47 | 92 | - |
| tranche, K = 0.28 | a | 20 | 71.7% (70.0% to 73.3%) | 39.5% | 0.8% | 72.1% | 41 | 89 | - |
| tranche, K = 0.28 | b | 40 | 78.5% (77.0% to 80.0%) | 10.7% | 0.0% | 5.9% | 21 | 47 | 53 |
| tranche, K = 0.28 | b | 41.4 | 77.4% (75.9% to 78.9%) | 11.3% | 0.0% | 6.3% | 21 | 47 | 53 |
| tranche, K = 0.28 | b | 42.3 | 77.1% (75.5% to 78.5%) | 11.7% | 0.0% | 6.0% | 21 | 46 | 52 |
| tranche, K = 0.34 | a | 15 | 96.4% (95.7% to 97.0%) | 23.7% | 0.5% | 100.0% | 56 | - | - |
| tranche, K = 0.34 | a | 19.7 | 84.6% (83.3% to 85.9%) | 30.2% | 0.5% | 88.2% | 47 | 92 | - |
| tranche, K = 0.34 | a | 20 | 75.5% (73.9% to 77.0%) | 36.6% | 0.6% | 71.3% | 41 | 89 | - |
| tranche, K = 0.34 | b | 40 | 79.7% (78.3% to 81.1%) | 9.8% | 0.0% | 5.1% | 21 | 47 | 52 |
| tranche, K = 0.34 | b | 42.1 | 79.1% (77.6% to 80.5%) | 10.4% | 0.0% | 5.5% | 21 | 46 | 51 |
| tranche, K = 0.34 | b | 43.6 | 77.9% (76.3% to 79.3%) | 10.8% | 0.0% | 5.1% | 21 | 45 | 50 |
| tranche, K = 0.40 | a | 20 | 78.9% (77.4% to 80.3%) | 34.7% | 0.4% | 70.7% | 41 | 89 | - |
| tranche, K = 0.40 | a | 20.7 | 78.2% (76.7% to 79.7%) | 35.0% | 0.4% | 67.4% | 41 | 89 | - |
| tranche, K = 0.40 | a | 21.1 | 77.2% (75.7% to 78.7%) | 35.2% | 0.4% | 63.6% | 41 | 89 | - |
| tranche, K = 0.40 | b | 40 | 80.8% (79.4% to 82.2%) | 8.8% | 0.0% | 4.7% | 21 | 47 | 51 |
| tranche, K = 0.40 | b | 43.1 | 79.5% (78.0% to 80.9%) | 10.0% | 0.0% | 4.9% | 21 | 46 | 51 |
| tranche, K = 0.40 | b | 50 | 63.1% (61.4% to 64.8%) | 19.3% | 0.0% | 5.9% | 16 | 37 | 60 |
| tranche, K = 0.50 | a | 21.9 | 81.3% (79.9% to 82.7%) | 33.1% | 0.2% | 55.8% | 41 | 88 | - |
| tranche, K = 0.50 | a | 23 | 77.9% (76.3% to 79.3%) | 35.2% | 0.3% | 49.1% | 39 | 85 | - |
| tranche, K = 0.50 | a | 25 | 63.1% (61.3% to 64.8%) | 46.5% | 0.2% | 41.0% | 33 | 77 | - |
| tranche, K = 0.50 | b | 40 | 83.7% (82.3% to 84.9%) | 7.4% | 0.0% | 3.8% | 21 | 47 | 50 |
| tranche, K = 0.50 | b | 45.1 | 80.8% (79.3% to 82.1%) | 9.1% | 0.0% | 3.7% | 21 | 45 | 48 |
| tranche, K = 0.50 | b | 50 | 66.2% (64.5% to 67.8%) | 16.9% | 0.0% | 4.6% | 16 | 37 | 48 |
| tranche, K = 0.60 | a | 23.2 | 82.1% (80.7% to 83.5%) | 32.5% | 0.2% | 47.3% | 39 | 86 | - |
| tranche, K = 0.60 | a | 24.1 | 81.2% (79.8% to 82.6%) | 33.3% | 0.2% | 42.1% | 39 | 84 | - |
| tranche, K = 0.60 | a | 25 | 68.4% (66.7% to 70.1%) | 41.8% | 0.2% | 36.2% | 33 | 77 | - |
| tranche, K = 0.60 | b | 46.7 | 82.6% (81.2% to 83.9%) | 8.1% | 0.0% | 2.8% | 21 | 44 | 46 |
| tranche, K = 0.60 | b | 50 | 70.1% (68.4% to 71.7%) | 14.7% | 0.0% | 3.8% | 16 | 37 | 42 |
| tranche, K = 0.60 | b | 55 | 66.6% (64.9% to 68.2%) | 16.8% | 0.0% | 4.2% | 16 | 36 | 43 |
| tranche, K = 0.70 | a | 24.4 | 84.5% (83.1% to 85.7%) | 30.8% | 0.1% | 37.9% | 39 | 84 | - |
| tranche, K = 0.70 | a | 24.9 | 84.0% (82.7% to 85.3%) | 31.2% | 0.1% | 38.1% | 39 | 83 | - |
| tranche, K = 0.70 | a | 25 | 73.8% (72.2% to 75.3%) | 38.1% | 0.1% | 32.4% | 33 | 78 | - |
| tranche, K = 0.70 | b | 48.3 | 84.4% (83.1% to 85.7%) | 7.2% | 0.0% | 2.2% | 21 | 43 | 45 |
| tranche, K = 0.70 | b | 50 | 73.3% (71.7% to 74.9%) | 12.7% | 0.0% | 3.2% | 16 | 37 | 41 |
| tranche, K = 0.70 | b | 55 | 70.7% (69.1% to 72.3%) | 14.1% | 0.0% | 3.5% | 16 | 36 | 40 |
| tranche, K = 0.80 | a | 25 | 78.6% (77.1% to 80.1%) | 35.2% | 0.1% | 29.1% | 33 | 78 | - |
| tranche, K = 0.80 | a | 26.4 | 77.1% (75.6% to 78.6%) | 36.4% | 0.1% | 26.9% | 33 | 76 | - |
| tranche, K = 0.80 | a | 27 | 76.3% (74.7% to 77.8%) | 36.7% | 0.1% | 27.4% | 33 | 76 | - |
| tranche, K = 0.80 | b | 50 | 76.3% (74.7% to 77.8%) | 11.2% | 0.0% | 2.7% | 16 | 37 | 40 |
| tranche, K = 0.80 | b | 50.8 | 75.9% (74.3% to 77.4%) | 11.4% | 0.0% | 2.8% | 16 | 37 | 40 |
| tranche, K = 0.80 | b | 55 | 74.1% (72.5% to 75.7%) | 12.5% | 0.0% | 2.9% | 16 | 36 | 39 |
| tranche, K = 0.90 | a | 29.3 | 75.7% (74.2% to 77.2%) | 37.4% | 0.1% | 23.4% | 32 | 72 | 91 |
| tranche, K = 0.90 | a | 29.5 | 75.5% (74.0% to 77.0%) | 37.6% | 0.1% | 22.6% | 32 | 71 | 89 |
| tranche, K = 0.90 | a | 30 | 75.0% (73.5% to 76.5%) | 37.8% | 0.1% | 23.0% | 32 | 71 | 89 |
| tranche, K = 0.90 | b | 55 | 76.4% (74.8% to 77.9%) | 10.8% | 0.0% | 2.3% | 16 | 36 | 38 |
| tranche, K = 0.90 | b | 57.7 | 75.6% (74.0% to 77.1%) | 11.4% | 0.0% | 2.3% | 16 | 35 | 37 |
| tranche, K = 0.90 | b | 60 | 75.0% (73.4% to 76.5%) | 11.9% | 0.0% | 2.3% | 16 | 34 | 36 |
| constant 2.82% of GDP (268c) | a | 22 | 81.8% (80.3% to 83.1%) | 0.0% | 0.1% | 54.0% | 40 | 88 | - |
| constant 2.82% of GDP (268c) | a | 23 | 77.9% (76.4% to 79.3%) | 0.1% | 0.0% | 47.7% | 39 | 85 | - |
| constant 2.82% of GDP (268c) | a | 25 | 62.0% (60.2% to 63.7%) | 0.9% | 0.1% | 41.3% | 33 | 76 | - |
| constant 2.82% of GDP (268c) | b | 45.5 | 81.4% (79.9% to 82.7%) | 0.0% | 0.0% | 3.4% | 21 | 44 | 46 |
| constant 2.82% of GDP (268c) | b | 47.4 | 80.7% (79.3% to 82.1%) | 0.0% | 0.0% | 3.8% | 21 | 44 | 47 |
| constant 2.82% of GDP (268c) | b | 50 | 66.7% (65.0% to 68.3%) | 0.1% | 0.0% | 4.7% | 16 | 37 | 46 |

## The 75% boundary at 1,000 paths by three seeds

| case | K | x* a (stage 1) | x* a (stage 2) | x* b (stage 1) | x* b (stage 2) | status a / b |
|---|---|---|---|---|---|---|
| constant 2.82% of GDP (268c) | - | 23.30 | 23.36 | 48.37 | 48.46 | bracketed / bracketed |
| tranche, K = 0.00 | 0.00 | 16.94 | - | 35.55 | - | above_run / above_run |
| tranche, K = 0.02 | 0.02 | 16.67 | 16.70 | 35.98 | - | bracketed / above_run |
| tranche, K = 0.04 | 0.04 | 17.04 | 17.04 | 36.59 | - | bracketed / above_run |
| tranche, K = 0.07 | 0.07 | 16.60 | 16.69 | 37.79 | 38.33 | bracketed / bracketed |
| tranche, K = 0.10 | 0.10 | 17.33 | - | 38.59 | 39.00 | above_run / bracketed |
| tranche, K = 0.14 | 0.14 | 18.26 | 18.36 | 39.66 | 39.82 | bracketed / bracketed |
| tranche, K = 0.18 | 0.18 | 18.85 | 18.95 | 39.98 | - | bracketed / above_run |
| tranche, K = 0.23 | 0.23 | 19.49 | 19.53 | 41.29 | - | bracketed / above_run |
| tranche, K = 0.28 | 0.28 | 19.89 | 19.90 | 42.81 | - | bracketed / above_run |
| tranche, K = 0.34 | 0.34 | 19.97 | - | 44.42 | - | above_run / above_run |
| tranche, K = 0.40 | 0.40 | 21.37 | - | 44.85 | 44.99 | above_run / bracketed |
| tranche, K = 0.50 | 0.50 | 23.26 | 23.39 | 47.16 | 47.04 | bracketed / bracketed |
| tranche, K = 0.60 | 0.60 | 24.51 | 24.54 | 48.61 | 48.71 | bracketed / bracketed |
| tranche, K = 0.70 | 0.70 | 24.98 | 24.99 | 49.62 | 49.74 | bracketed / bracketed |
| tranche, K = 0.80 | 0.80 | 27.23 | - | 50.34 | 52.94 | above_run / bracketed |
| tranche, K = 0.90 | 0.90 | 29.23 | - | 56.80 | - | above_run / above_run |

# 293c: the five-way sweep (900 feasible cells of 1200; tau_h <= tau_m = 0.9)

Grid: tau_f (4, 8, 15, 30, 70) %, ratio tau_h / tau_f (1, 2, 4, 6), a (0, 25, 50, 75, 100) %, m (63.6, 84.1, 175.3) % of GDP, n (30.0, 41.2, 46.3, 60.0) % (30 and 60 lie outside the ONS range 41.2 to 46.3: a stress). Every cell is in `cases.csv`: levy and drain exact (net = K U, gross = m tau_prov U on the unit profile), pace by interpolation in K from the stage 1 boundary.
What companies pay today: 2.89% of GDP (CT liabilities 2024-25, £87.9bn over 2025 GDP; 19.3% of trading profits, a liabilities-to-trading-profits proxy, not an effective rate; 283r). The corporation tax the levy replaces: 3.37% of GDP (I-D7b). Profit base: gross operating surplus 20.4% of GDP (2015 to 2025 top 23.2%).

## Regions by net levy (calm paths, 100-year mean)

A cell is in the region of target x when its net mean is within 20% of x. K* is the K that gives x exactly (1/U-bar = K; U-bar 6.09). Pace is x* by interpolation of the stage 1 boundary at K*. "Within 1x / 2x" is the gross drain against today's business taxes (2.89% of GDP).

| net target, % of GDP | K* | pace x* a / b | cells in the region | tau_f range | tau_h range | a range | m range | n range | gross, % of GDP: min / median / max | cells with gross within 1x / 2x of today's taxes | smallest gross multiple of today's taxes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 0.082 | 16.9 / 38.6 | 143 | 4 to 30 | 8 to 90 | 0 to 100 | 63.6 to 175.3 | 30 to 60 | 0.45 / 0.60 / 0.85 | 143 / 143 of 143 | 0.16x |
| 1.0 | 0.164 | 18.7 / 39.9 | 137 | 4 to 70 | 15 to 90 | 0 to 100 | 63.6 to 175.3 | 30 to 60 | 0.86 / 1.11 / 1.45 | 137 / 137 of 137 | 0.30x |
| 2.0 | 0.328 | 20.0 / 44.1 | 86 | 4 to 70 | 24 to 90 | 0 to 100 | 63.6 to 175.3 | 30 to 60 | 1.67 / 2.05 / 2.56 | 86 / 86 of 86 | 0.58x |
| 3.0 | 0.493 | 23.2 / 46.9 | 36 | 8 to 70 | 48 to 90 | 0 to 100 | 63.6 to 175.3 | 30 to 60 | 2.49 / 3.00 / 3.71 | 13 / 36 of 36 | 0.86x |

## Net levy and drain by K (the quantities that set the pace)

| K | net, % of GDP (p10 to p90 over paths) | pace a | pace b |
|---|---|---|---|
| 0.02 | 0.12 (0.10 to 0.14) | 16.7 | 36.0 |
| 0.04 | 0.24 (0.20 to 0.29) | 17.0 | 36.6 |
| 0.07 | 0.43 (0.36 to 0.50) | 16.7 | 38.3 |
| 0.10 | 0.61 (0.51 to 0.72) | 17.3 | 39.0 |
| 0.14 | 0.85 (0.71 to 1.00) | 18.4 | 39.8 |
| 0.18 | 1.10 (0.92 to 1.29) | 19.0 | 40.0 |
| 0.23 | 1.40 (1.17 to 1.65) | 19.5 | 41.3 |
| 0.28 | 1.71 (1.43 to 2.01) | 19.9 | 42.8 |
| 0.34 | 2.07 (1.73 to 2.44) | 20.0 | 44.4 |
| 0.40 | 2.44 (2.04 to 2.86) | 21.4 | 45.0 |
| 0.50 | 3.04 (2.55 to 3.58) | 23.4 | 47.0 |
| 0.60 | 3.65 (3.06 to 4.30) | 24.5 | 48.7 |
| 0.70 | 4.26 (3.57 to 5.01) | 25.0 | 49.7 |
| 0.80 | 4.87 (4.08 to 5.73) | 27.2 | 52.9 |
| 0.90 | 5.48 (4.59 to 6.45) | 29.2 | 56.8 |

## Where the drain is smallest at each net target (best cell per target)

| net target | tau_f | tau_h | a | m | n | net | gross | gross over today's taxes | tau_prov |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 15% | 15% | 0% | 63.6% | 30% | 0.41 | 0.45 | 0.16x | 0.117 |
| 1.0 | 15% | 30% | 0% | 63.6% | 30% | 0.81 | 0.86 | 0.30x | 0.222 |
| 2.0 | 15% | 60% | 0% | 63.6% | 30% | 1.63 | 1.67 | 0.58x | 0.432 |
| 3.0 | 15% | 90% | 0% | 63.6% | 30% | 2.44 | 2.49 | 0.86x | 0.642 |

