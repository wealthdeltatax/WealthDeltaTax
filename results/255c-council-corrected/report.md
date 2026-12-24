# 255c, the council at the corrected reinvestment shares (1.1% and 2.1% growth)

Household arm, E0, n 3, p 0.75, o 20 bp. Reinvestment on net financial and pension at the corrected s: 68.64% for 1.1% growth (code 1), 98.17% for 2.1% (code 2); code 0 is the s = 0 reference (P0 and G1 only). Council rules from 253c: P0 (passive), G1 (pace governor on the forecast), G2 k 3 (slope rule), G3 (n and p raised when L is projected short). Scenarios none, A1 (zero growth years 30 to 49), A2 (30% valuation fall in year 40). Stage 1: x 2, 3, 4, 5, 6, 8 at 200 paths, seed 20261118. Stage 2: 1,000 paths for P0 and G1 at the three x nearest the boundary. Commit `8341a09e`; study run 47201458905, read run 47283796922 (tables taken from its log). Data: `table_all.csv` (every run), `boundary.csv`, `tables.md`, `results.json`.

Checks: with the council neutral the rules equal P0 at x 5 (0 differences for G1, G2, G3 at both codes). The P0 s = 0 run differs from the stored 217c run in four fields (dL_S, dL_repl, cost_paid, D_over_3A_max), one each; the 247c s = 0 run differed from 217c for the 241c floor change; the same cause is likely here, not checked.

"Success" is the political line: at least 75% of paths with the failure share at most 25%. Replacement `phi6` is the delivered replacement of the six taxes. No pace is recommended.

## Boundary x at the 75% line

| case | P0, none | G1, none | G2 k 3 | G3 |
|---|--:|--:|--:|--:|
| s = 0 (stage 1, 200 paths) | 2.24 | 2.49 | | |
| 1.1% (stage 1) | 3.17 | 3.80 | 3.26 | 3.17 |
| 2.1% (stage 1) | 4.94 | 6.50 | 5.19 | 5.00 |

Stage-1 boundaries rest on 200 paths and are rough (the 1,000-path points below give a different picture for P0 at 2.1%). From the 1,000-path points, by linear interpolation of success: P0 at 1.1% crosses 75% at about 3.4 (x 3: 79.8%, x 4: 67.7%); P0 at 2.1% at about 5.5 (x 5: 78.9%, x 6: 71.4%). G1 is not bracketed: at 1.1% x 4 is still 76.2% (73.5 to 78.7), at 2.1% x 6 is still 81.1% (78.6 to 83.4); so G1's boundary is above 4 and above 6. The 3-seed headline boundaries without council (`255c-headline-corrected/report.md`) are 3.27 (3.17 to 3.38) and 5.34 (5.13 to 5.56). G2 moves the stage-1 boundary by +0.09 (1.1%) and +0.25 (2.1%), G3 by 0 and +0.06; neither was run at 1,000 paths.

## Stage 2: success (Wilson 95%) and fund failure, 1,000 paths

Success % and fund failure %; delivered replacement `phi6` at years 30 / 50 / 100 and years to complete the six, which do not depend on the scenario.

### 1.1% growth (s = 68.64%)

| x | rule | phi6 y30 / y50 / y100, years to complete | none | A1 | A2 |
|--:|---|---|---|---|---|
| 2 | P0 | 0.49 / 0.89 / 0.99, 50 | 91.4 (89.5 to 93.0), ff 0.0 | 68.1 (65.2 to 70.9), ff 0.0 | 81.5 (79.0 to 83.8), ff 0.1 |
| 2 | G1 | 0.42 / 0.82 / 0.99, 54 | 95.1 (93.6 to 96.3), ff 0.0 | 75.2 (72.4 to 77.8), ff 0.0 | 86.1 (83.8 to 88.1), ff 0.0 |
| 3 | P0 | 0.74 / 1.00 / 1.00, 34 | 79.8 (77.2 to 82.2), ff 0.0 | 42.5 (39.5 to 45.6), ff 0.6 | 64.7 (61.7 to 67.6), ff 0.2 |
| 3 | G1 | 0.63 / 0.99 / 0.99, 37 | 86.1 (83.8 to 88.1), ff 0.0 | 52.0 (48.9 to 55.1), ff 0.2 | 71.0 (68.1 to 73.7), ff 0.0 |
| 4 | P0 | 0.98 / 1.00 / 1.00, 25 | 67.7 (64.7 to 70.5), ff 0.3 | 27.1 (24.4 to 29.9), ff 1.6 | 49.5 (46.4 to 52.6), ff 0.8 |
| 4 | G1 | 0.84 / 1.00 / 1.00, 29 | 76.2 (73.5 to 78.7), ff 0.0 | 35.1 (32.2 to 38.1), ff 0.8 | 59.6 (56.5 to 62.6), ff 0.3 |

### 2.1% growth (s = 98.17%)

| x | rule | phi6 y30 / y50 / y100, years to complete | none | A1 | A2 |
|--:|---|---|---|---|---|
| 4 | P0 | 0.98 / 1.00 / 1.00, 25 | 85.9 (83.6 to 87.9), ff 0.1 | 48.5 (45.4 to 51.6), ff 0.9 | 71.7 (68.8 to 74.4), ff 0.1 |
| 4 | G1 | 0.84 / 1.00 / 1.00, 29 | 89.6 (87.6 to 91.3), ff 0.0 | 59.0 (55.9 to 62.0), ff 0.4 | 79.1 (76.5 to 81.5), ff 0.0 |
| 5 | P0 | 1.00 / 1.00 / 1.00, 20 | 78.9 (76.3 to 81.3), ff 0.2 | 35.5 (32.6 to 38.5), ff 1.3 | 63.2 (60.2 to 66.1), ff 0.6 |
| 5 | G1 | 0.99 / 1.00 / 1.00, 24 | 85.7 (83.4 to 87.7), ff 0.1 | 46.9 (43.8 to 50.0), ff 0.8 | 72.0 (69.1 to 74.7), ff 0.3 |
| 6 | P0 | 1.00 / 1.00 / 1.00, 17 | 71.4 (68.5 to 74.1), ff 0.7 | 26.4 (23.8 to 29.2), ff 2.6 | 55.1 (52.0 to 58.2), ff 1.2 |
| 6 | G1 | 1.00 / 1.00 / 1.00, 21 | 81.1 (78.6 to 83.4), ff 0.2 | 36.1 (33.2 to 39.1), ff 1.2 | 66.2 (63.2 to 69.1), ff 0.5 |

(ff = fund failure %.)

Stage-1 rows for G2 k 3 and G3 (200 paths, x 3 and 4 at 1.1%; x 5 and 6 at 2.1%) are in `table_all.csv`. They are within 2.5 points of P0 in every scenario at every x run: G2 is 0 to 2.5 points above P0 and G3 within 1 point of it, against 5 to 10 points for G1.

## What the council does to the slowdown

Every figure below is at the 1,000-path x nearest the boundary (1.1% x 3, 2.1% x 5), P0 against G1, for none / A1 / A2. Full rows, including L over L* recovery, in `table_all.csv`.

| measure | 1.1% P0 | 1.1% G1 | 2.1% P0 | 2.1% G1 |
|---|---|---|---|---|
| fund failure % | 0.0 / 0.6 / 0.2 | 0.0 / 0.2 / 0.0 | 0.2 / 1.3 / 0.6 | 0.1 / 0.8 / 0.3 |
| share of paths with deferred or paused commitments | 0.21 / 0.61 / 0.37 | 1.00 / 1.00 / 1.00 | 0.25 / 0.69 / 0.40 | 1.00 / 1.00 / 1.00 |
| reversals per path | 0.26 / 0.73 / 0.44 | 0.26 / 0.69 / 0.42 | 0.45 / 0.97 / 0.62 | 0.34 / 0.89 / 0.52 |
| P14a, unmet years on failing paths (median) | 25 / 30 / 30 | 23 / 26 / 27.5 | 19 / 24 / 23 | 19 / 22 / 21 |
| P14b, unmet share on failing paths (median) | 0.22 / 0.23 / 0.25 | 0.22 / 0.21 / 0.23 | 0.11 / 0.15 / 0.14 | 0.12 / 0.14 / 0.14 |
| never unmet share | 0.80 / 0.43 / 0.65 | 0.86 / 0.52 / 0.71 | 0.79 / 0.36 / 0.63 | 0.86 / 0.47 / 0.72 |
| L over L* at the lowest point (median) | 7.2 / 0.0 / 4.2 | 8.6 / 0.4 / 5.9 | 5.1 / 0.0 / 2.8 | 6.5 / 0.0 / 4.4 |
| share of paths below target at the lowest point | 0.22 / 0.61 / 0.37 | 0.17 / 0.53 / 0.31 | 0.26 / 0.71 / 0.41 | 0.18 / 0.61 / 0.32 |
| share with L at zero from year 30 | 0.20 / 0.58 / 0.35 | 0.14 / 0.48 / 0.29 | 0.21 / 0.65 / 0.37 | 0.14 / 0.53 / 0.28 |
| recovered share; median years to recover | 0.16 / 0.25 / 0.16; 18 / 24 / 29 | 0.14 / 0.21 / 0.15; 9.5 / 23 / 24 | 0.60 / 0.56 / 0.55; 20 / 28.5 / 25 | 0.54 / 0.53 / 0.49; 15.5 / 25 / 25 |

Recovered share and years to recover are as defined in `tables.py`. Growth in the run: 1.10% none, 0.69% A1, 0.80% A2 (1.1% case); 2.10%, 1.37%, 1.76% (2.1% case).

- **Growth.** 1.1% and 2.1% growth are what the passive run delivers in the none scenario. In A1 growth over the run falls to 0.69% and 1.37%; in A2 to 0.80% and 1.76%. At the x nearest each boundary, 2.1% growth lowers the unmet share on failing paths (0.11 to 0.15 against 0.22 to 0.25 at 1.1%), but neither growth keeps L above target in A1: the median lowest L over L* is 0.0 under P0 in A1 at both (0.4 under G1 at 1.1%, 0.0 at 2.1%).
- **Does G1 keep fund failure at zero in A1 and A2?** Not exactly. G1 fund failure in A1 is 0.2% at 1.1% x 3 and 0.8% at 2.1% x 5 (0.8% and 1.2% at the next x up), and 0.0 to 0.5% in A2. It is about half of P0's in A1, and zero in none at 1.1% (0.1% at 2.1%).
- **What G1 costs.** G1 defers or pauses commitments in every path (share 1.00) in every scenario, where P0 does so in 21 to 69%. It delivers replacement later: phi6 at year 30 is 0.63 against 0.74 at 1.1% (x 3), and 0.99 against 1.00 at 2.1% (x 5); the six complete in 37 against 34 years at 1.1% and 24 against 20 at 2.1%. At the lower x the delay is larger (1.1% x 2: year 30 0.42, 54 years against 50). Reversals per path are about the same as P0's (a little lower) in every scenario.

## The two-by-two: growth against passive or G1, at the boundary x

The 1,000-path points bracket P0's boundary at both growths, so the table is at the x of the grid nearest it: x 3 at 1.1% (P0 boundary about 3.4, headline 3.27 with 95% 3.17 to 3.38), x 5 at 2.1% (P0 boundary about 5.5; headline 5.34, 5.13 to 5.56). Success % with Wilson 95%, scenario none.

| | passive (P0) | G1 |
|---|---|---|
| **1.1%**, x 3 | 79.8 (77.2 to 82.2) | 86.1 (83.8 to 88.1) |
| **2.1%**, x 5 | 78.9 (76.3 to 81.3) | 85.7 (83.4 to 87.7) |

What fails under each adverse scenario, at the same x:

| | A1 (zero growth, years 30 to 49) | A2 (30% valuation fall, year 40) |
|---|---|---|
| 1.1% passive | success 42.5; L over L* lowest median 0.0, 58% of paths at L zero from year 30; fund failure 0.6% | 64.7; 4.2; 35%; 0.2% |
| 1.1% G1 | 52.0; 0.4; 48%; 0.2% | 71.0; 5.9; 29%; 0.0% |
| 2.1% passive | 35.5; 0.0; 65%; 1.3% | 63.2; 2.8; 37%; 0.6% |
| 2.1% G1 | 46.9; 0.0; 53%; 0.8% | 72.0; 4.4; 28%; 0.3% |

Under A1 what fails is the political line (success falls 34 to 43 points from none) and L (48 to 65% of paths have L at zero from year 30), with fund failure small (0.2 to 1.3%). Under A2 success falls 14 to 16 points and L at zero from year 30 is 28 to 37% of paths.

## The hypothesis (OA-20261203-01)

**Hypothesis (from the author, to test, not established):** under either headline case a sufficiently proactive council can keep WDT sustainable indefinitely.

**At 1.1% growth.** What the council changes: G1 raises success at the boundary x by about 6 to 7 points in the none scenario (79.8 to 86.1 at x 3), moves the boundary above 4 (P0 about 3.4), and roughly halves fund failure in A1. What it costs: every path defers or pauses commitments, and the six taxes are replaced about three years later at x 3 (37 against 34 years) and four years later at x 4 (29 against 25). What is still not shown: G1 holds the 75% line in A1 only at x 2 (75.2%, 72.4 to 77.8, with replacement taking 54 years), not at x 3 (52.0%) or x 4 (35.1%); in A1 the median L over L* lowest point is 0.4 and about half the paths have L at zero from year 30; fund failure is not zero in A1 (0.2 to 0.8%). G2 and G3 do no better than P0 at the boundary.

**At 2.1% growth.** What the council changes: G1 raises success by about 7 points at x 5 (78.9 to 85.7) and by about 10 at x 6 (71.4 to 81.1); its boundary is above 6 against P0's about 5.5. What it costs: every path defers or pauses; the six taxes complete in 24 years against 20 at x 5 and 21 against 17 at x 6. What is still not shown: the same A1 result (46.9% at x 5, 36.1% at x 6, below the line), fund failure 0.8 to 1.2% in A1 against 1.3 to 2.6% under P0. The run covers 100 years, so it shows nothing about "indefinitely".

**Across both.** G1 raises success over P0 at every x and scenario run at 1,000 paths (all 18 pairs, by 3.7 to 11.4 points). In A1 it holds the line only at 1.1% x 2; in A2 only at 1.1% x 2 and 2.1% x 4 (79.1%), not at x 3 or x 5. So at the boundary x the line is held in none and not in A1 or A2, at either growth. The hypothesis is not shown for A1 or A2, and the study does not test a council tuned to them.

Not run: G5; seeds other than 20261118 for the council; G2 and G3 at 1,000 paths; the 'high' reading of 254c.

## Sources of the numbers

`table_all.csv` (columns: success with Wilson interval, fund failure, deferral share, reversals, P14a to P14d, `never_unmet_share`, phi6 at years 30, 50 and 100, `years_to_complete_six_med`, L over L*, share below target, share with L at zero from year 30, recovered share, years to recover, growth); `boundary.csv`; `results.json`.
