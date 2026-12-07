# 294c tables (stage 1: 200 paths, one seed; provisional)

Run record: commit e48b5564, seed 20261118, paths [0, 200], x 10.0, council 268c, levy constant 2.82% (I-D7a), scenario none; 486 cells, 199 ran, 287 did not. Brief 294c; the run id is in the job summary.

## 1. The early check against 286c (run 47648930696)

| cell | lam (286c) | 286c stored M2 / success / fund / nine median | this run, mu route | this run, direct schedule | same |
|---|---:|---|---|---|---|
| a_1.0 | 0.6345 | 1.0062 / 0.985 / 0.000 / 82.000 | 1.0062 / 0.985 / 0.000 / 82.000 | 1.0062 / 0.985 / 0.000 / 82.000 | True |
| a_1.5 | 1.0107 | 1.4980 / 0.995 / 0.000 / 82.000 | 1.4980 / 0.995 / 0.000 / 82.000 | 1.4980 / 0.995 / 0.000 / 82.000 | True |
| b_1.0 | 0.4839 | 1.0066 / 1.000 / 0.000 / 74.000 | 1.0066 / 1.000 / 0.000 / 74.000 | 1.0066 / 1.000 / 0.000 / 74.000 | True |
| b_1.5 | 0.7943 | 1.5145 / 1.000 / 0.000 / 75.000 | 1.5145 / 1.000 / 0.000 / 75.000 | 1.5145 / 1.000 / 0.000 / 75.000 | True |
| mu route = direct build at top rate 0.9 | | | M2 1.484093 | M2 1.484093 | True |

Checks that missed: none.

## 2. What ran, by tau_m: cells built, cells the model could not run, and why

| situation | tau_m | regime | cells | ran | not progressive | I1 fails | other | first other error |
|---|---:|---|---:|---:|---:|---:|---:|---|
| a | 0.7 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| a | 0.9 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| a | 1 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| a | 1.02 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| a | 1.05 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| a | 1.1 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| a | 1.25 | redistribution of wealth | 48 | 1 | 0 | 31 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| a | 1.5 | redistribution of wealth | 48 | 0 | 0 | 32 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| b | 0.7 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| b | 0.9 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| b | 1 | taxation of gains | 48 | 32 | 0 | 0 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| b | 1.02 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| b | 1.05 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| b | 1.1 | redistribution of wealth | 1 | 1 | 0 | 0 | 0 |  |
| b | 1.25 | redistribution of wealth | 48 | 0 | 0 | 32 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |
| b | 1.5 | redistribution of wealth | 48 | 0 | 0 | 32 | 16 | BaseError: a line at or above W_min has no income or liquid assets: no |

## 3. The probe: the central shape (tau_0 0.04, ratio 0.5, k_ln 1) with the top rate raised through 100% of the gain

| situation | tau_m | top rate | M2 | M2 init | political failure at x 10 | ran or error |
|---|---:|---:|---:|---:|---:|---|
| a | 0.7 | 0.7 | 1.273 | 1.522 | 0.000 | ran |
| a | 0.9 | 0.9 | 1.484 | 1.743 | 0.000 | ran |
| a | 1 | 1 | 1.591 | 1.852 | 0.000 | ran |
| a | 1.02 | 1.02 | 1.612 | 1.872 | 0.000 | ran |
| a | 1.05 | 1.05 | 1.643 | 1.901 | 0.000 | ran |
| a | 1.1 | 1.1 | 1.694 | 1.947 | 0.000 | ran |
| a | 1.25 | 1.25 |  |  |  | I1 fails |
| a | 1.5 | 1.5 |  |  |  | I1 fails |
| b | 0.7 | 0.7 | 1.575 | 2.259 | 0.000 | ran |
| b | 0.9 | 0.9 | 1.808 | 2.511 | 0.000 | ran |
| b | 1 | 1 | 1.920 | 2.624 | 0.000 | ran |
| b | 1.02 | 1.02 | 1.942 | 2.643 | 0.000 | ran |
| b | 1.05 | 1.05 | 1.973 | 2.670 | 0.000 | ran |
| b | 1.1 | 1.1 | 2.025 | 2.713 | 0.000 | ran |
| b | 1.25 | 1.25 |  |  |  | I1 fails |
| b | 1.5 | 1.5 |  |  |  | I1 fails |

## 4. The ceiling per tau_m: the largest M2 among the cells that ran, and the arithmetic bound

Bound = tau_m x 4.3% a year (the mean real return). Share = M2 over the bound.

| situation | tau_m | regime | ceiling M2 | M2 init | shape | bound | share of bound | D8-9 | D10 | median payer | political failure x 10 | fund failure | nine median yr | payers' wealth/GDP, 30 yr % |
|---|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 0.7 | taxation of gains | 3.339 | 3.669 | tau_0 0.2, ratio 0.25, k_ln 4 | 3.01 | 1.11 | 3.54 | 3.37 | 1.93 | 0.000 | 0.000 |  | -20.8 |
| a | 0.9 | taxation of gains | 4.106 | 4.441 | tau_0 0.2, ratio 0.25, k_ln 4 | 3.87 | 1.06 | 4.38 | 4.19 | 1.91 | 0.000 | 0.000 |  | -26.4 |
| a | 1 | taxation of gains | 4.626 | 4.963 | tau_0 0.2, ratio 0.25, k_ln 4 | 4.30 | 1.08 | 4.98 | 4.78 | 1.83 | 0.000 | 0.005 |  | -28.3 |
| a | 1.25 | redistribution of wealth | 1.216 | 1.379 | tau_0 0.04, ratio 0.5, k_ln 0.5 | 5.38 | 0.23 | 0.37 | 1.63 | 0.20 | 0.005 | 0.000 |  | 30.5 |
| a | 1.5 | redistribution of wealth | none ran | | | 6.45 | | | | | | | | |
| b | 0.7 | taxation of gains | 3.849 | 4.880 | tau_0 0.2, ratio 0.25, k_ln 4 | 3.01 | 1.28 | 4.04 | 3.74 | 2.59 | 0.000 | 0.000 |  | 24.1 |
| b | 0.9 | taxation of gains | 4.638 | 5.598 | tau_0 0.2, ratio 0.25, k_ln 4 | 3.87 | 1.20 | 4.90 | 4.60 | 2.69 | 0.000 | 0.000 |  | 16.2 |
| b | 1 | taxation of gains | 5.108 | 6.014 | tau_0 0.2, ratio 0.25, k_ln 4 | 4.30 | 1.19 | 5.42 | 5.17 | 2.63 | 0.000 | 0.000 |  | 13.8 |
| b | 1.25 | redistribution of wealth | none ran | | | 5.38 | | | | | | | | |
| b | 1.5 | redistribution of wealth | none ran | | | 6.45 | | | | | | | | |

## 5. The take M2 (% of wealth a year) by shape; "I1" or "np" where the model could not run the cell (I1 fails; not progressive)

### Situation a (1.1% growth, net financial and pension)

| tau_m | tau_0 | r 0.5 k 0.5 | r 0.5 k 1 | r 0.5 k 2 | r 0.5 k 4 | r 0.25 k 0.5 | r 0.25 k 1 | r 0.25 k 2 | r 0.25 k 4 | r 0.1 k 0.5 | r 0.1 k 1 | r 0.1 k 2 | r 0.1 k 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.7 | 0.04 | 0.82 | 1.27 | 2.01 | 2.87 | 0.88 | 1.52 | 2.54 | 3.21 | err | err | err | err |
| 0.7 | 0.08 | 1.03 | 1.56 | 2.30 | 3.00 | 1.18 | 1.90 | 2.80 | 3.27 | err | err | err | err |
| 0.7 | 0.12 | 1.27 | 1.80 | 2.50 | 3.06 | 1.45 | 2.17 | 2.94 | 3.30 | err | err | err | err |
| 0.7 | 0.2 | 1.70 | 2.19 | 2.75 | 3.15 | 1.93 | 2.54 | 3.10 | 3.34 | err | err | err | err |
| 0.9 | 0.04 | 0.96 | 1.48 | 2.37 | 3.46 | 1.01 | 1.74 | 3.00 | 3.93 | err | err | err | err |
| 0.9 | 0.08 | 1.16 | 1.79 | 2.71 | 3.63 | 1.31 | 2.18 | 3.33 | 4.01 | err | err | err | err |
| 0.9 | 0.12 | 1.40 | 2.05 | 2.94 | 3.72 | 1.61 | 2.50 | 3.51 | 4.05 | err | err | err | err |
| 0.9 | 0.2 | 1.85 | 2.48 | 3.24 | 3.83 | 2.12 | 2.93 | 3.72 | 4.11 | err | err | err | err |
| 1 | 0.04 | 1.03 | 1.59 | 2.57 | 3.77 | 1.07 | 1.86 | 3.24 | 4.38 | err | err | err | err |
| 1 | 0.08 | 1.22 | 1.90 | 2.92 | 3.98 | 1.37 | 2.31 | 3.61 | 4.49 | err | err | err | err |
| 1 | 0.12 | 1.46 | 2.18 | 3.16 | 4.09 | 1.67 | 2.65 | 3.81 | 4.55 | err | err | err | err |
| 1 | 0.2 | 1.92 | 2.62 | 3.49 | 4.24 | 2.21 | 3.11 | 4.05 | 4.63 | err | err | err | err |
| 1.25 | 0.04 | 1.22 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.08 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.12 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.2 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.04 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.08 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.12 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.2 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |

### Situation b (2.1% growth, all four classes)

| tau_m | tau_0 | r 0.5 k 0.5 | r 0.5 k 1 | r 0.5 k 2 | r 0.5 k 4 | r 0.25 k 0.5 | r 0.25 k 1 | r 0.25 k 2 | r 0.25 k 4 | r 0.1 k 0.5 | r 0.1 k 1 | r 0.1 k 2 | r 0.1 k 4 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.7 | 0.04 | 1.02 | 1.57 | 2.43 | 3.31 | 1.11 | 1.87 | 3.01 | 3.69 | err | err | err | err |
| 0.7 | 0.08 | 1.29 | 1.91 | 2.75 | 3.44 | 1.47 | 2.31 | 3.28 | 3.76 | err | err | err | err |
| 0.7 | 0.12 | 1.56 | 2.19 | 2.95 | 3.52 | 1.80 | 2.61 | 3.42 | 3.80 | err | err | err | err |
| 0.7 | 0.2 | 2.06 | 2.61 | 3.22 | 3.62 | 2.33 | 3.01 | 3.59 | 3.85 | err | err | err | err |
| 0.9 | 0.04 | 1.18 | 1.81 | 2.83 | 3.91 | 1.25 | 2.14 | 3.52 | 4.44 | err | err | err | err |
| 0.9 | 0.08 | 1.43 | 2.17 | 3.19 | 4.08 | 1.63 | 2.64 | 3.86 | 4.53 | err | err | err | err |
| 0.9 | 0.12 | 1.72 | 2.48 | 3.43 | 4.18 | 1.98 | 2.99 | 4.05 | 4.58 | err | err | err | err |
| 0.9 | 0.2 | 2.24 | 2.95 | 3.74 | 4.31 | 2.56 | 3.46 | 4.26 | 4.64 | err | err | err | err |
| 1 | 0.04 | 1.25 | 1.92 | 3.03 | 4.22 | 1.32 | 2.26 | 3.77 | 4.86 | err | err | err | err |
| 1 | 0.08 | 1.50 | 2.29 | 3.42 | 4.43 | 1.69 | 2.78 | 4.15 | 4.97 | err | err | err | err |
| 1 | 0.12 | 1.78 | 2.61 | 3.66 | 4.53 | 2.06 | 3.16 | 4.35 | 5.03 | err | err | err | err |
| 1 | 0.2 | 2.32 | 3.10 | 3.99 | 4.68 | 2.67 | 3.66 | 4.60 | 5.11 | err | err | err | err |
| 1.25 | 0.04 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.08 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.12 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.25 | 0.2 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.04 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.08 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.12 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |
| 1.5 | 0.2 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | I1 | err | err | err | err |

## 6. Cells the model could not run (the first line of each error, one per class and tau_m)

| situation | tau_m | class | count | example shape | error |
|---|---:|---|---:|---|---|
| a | 0.7 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| a | 0.9 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| a | 1 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| a | 1.25 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| a | 1.25 | I1 fails | 31 | tau_0 0.04, ratio 0.5, k_ln 1 | ValueError: I1 fails: the book's family value is not the class total, or its pension is no |
| a | 1.5 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| a | 1.5 | I1 fails | 32 | tau_0 0.04, ratio 0.5, k_ln 0.5 | ValueError: I1 fails: the book's family value is not the class total, or its pension is no |
| b | 0.7 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| b | 0.9 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| b | 1 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| b | 1.25 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| b | 1.25 | I1 fails | 32 | tau_0 0.04, ratio 0.5, k_ln 1 | ValueError: I1 fails: the book's family value is not the class total, or its pension is no |
| b | 1.5 | BaseError: a line at or above W_min has no income  | 16 | tau_0 0.04, ratio 0.1, k_ln 0.5 | BaseError: a line at or above W_min has no income or liquid assets: no source gives them |
| b | 1.5 | I1 fails | 32 | tau_0 0.04, ratio 0.5, k_ln 0.5 | ValueError: I1 fails: the book's family value is not the class total, or its pension is no |

