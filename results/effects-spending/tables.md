# 321c: spending that does not grow with GDP

run commit e53ddae7, brief 321c, 200 paths x 3 seeds (every cell pooled over three seeds, 600 paths), 300 years, `fund_cost: government` ({'share': 1.0, 'years': 10, 'floor': 0.0, 'cooperates': True}). **e is assumed, none is estimated.** The gap is payers' wealth growth minus the replaced revenue's growth, points a year, median over paths: positive means payers' wealth outgrows the revenue to replace. The 310c severity marks are merged and are not in this run.

## 0. Checks

| situation | every 311c lever at 0 | e = 1 | e = 1 leaves the base untouched (F None) | e = 0.5 changes M1d (live) | base reproduces 268c (political, fund) | stored |
|---|---|---|---|---|---|---|
| a | 0 differences | 0 differences | True | True | 236, 2 (True) | [236, 2] |
| b | 0 differences | 0 differences | True | True | 193, 0 (True) | [193, 0] |

## 1. Situation a, constant levy: e from 0.5 to 1.5

| e | six median / P90 | six never | nine median | nine never | fund failure | political failure | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 40 / 54 | 0.0% | 91 | 0.0% | 0.5% | 11.5% | 70.5% | 1.01 | 1.35 | 1.77 |
| 0.6 | 40 / 54 | 0.0% | 91 | 0.7% | 1.3% | 16.2% | 70.5% | 0.92 | 1.23 | 1.63 |
| 0.7 | 40 / 54 | 0.0% | 92 | 2.0% | 3.0% | 24.8% | 70.5% | 0.82 | 1.10 | 1.49 |
| 0.8 | 40 / 54 | 0.0% | 92 | 6.7% | 4.7% | 31.7% | 70.5% | 0.73 | 0.97 | 1.35 |
| 0.9 | 40 / 54 | 0.0% | 92.5 | 13.3% | 6.2% | 41.0% | 70.5% | 0.63 | 0.84 | 1.20 |
| 1 | 40 / 54 | 0.0% | 93 | 19.5% | 8.8% | 50.5% | 70.5% | 0.54 | 0.72 | 1.06 |
| 1.1 | 40 / 54 | 0.0% | 96 | 27.2% | 10.8% | 59.5% | 70.5% | 0.44 | 0.59 | 0.92 |
| 1.25 | 40 / 54 | 0.0% | 101 | 38.8% | 13.5% | 71.3% | 70.5% | 0.30 | 0.40 | 0.70 |
| 1.5 | 40 / 54 | 0.2% | never | 58.0% | 16.8% | 85.2% | 70.5% | 0.06 | 0.08 | 0.34 |

## 1. Situation a, N3 levy: e from 0.5 to 1.5

| e | six median / P90 | six never | nine median | nine never | fund failure | political failure | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 40 / 55 | 0.0% | 92.5 | 0.0% | 5.8% | 12.3% | 69.1% | 1.01 | 1.35 | 1.77 |
| 0.6 | 40 / 55 | 0.0% | 93 | 0.2% | 8.8% | 16.8% | 69.1% | 0.92 | 1.23 | 1.63 |
| 0.7 | 40 / 55 | 0.0% | 93 | 1.8% | 12.7% | 25.0% | 69.1% | 0.82 | 1.10 | 1.49 |
| 0.8 | 40 / 55 | 0.0% | 94 | 5.8% | 15.8% | 32.2% | 69.1% | 0.73 | 0.97 | 1.35 |
| 0.9 | 40 / 55 | 0.0% | 94 | 13.0% | 19.7% | 39.7% | 69.1% | 0.63 | 0.84 | 1.20 |
| 1 | 40 / 55 | 0.0% | 95 | 18.3% | 23.7% | 48.7% | 69.1% | 0.54 | 0.72 | 1.06 |
| 1.1 | 40 / 55 | 0.0% | 96 | 26.7% | 27.8% | 58.0% | 69.1% | 0.44 | 0.59 | 0.92 |
| 1.25 | 40 / 55 | 0.0% | 103 | 39.7% | 30.8% | 69.3% | 69.1% | 0.30 | 0.40 | 0.70 |
| 1.5 | 40 / 55 | 0.3% | never | 56.7% | 37.0% | 83.2% | 69.1% | 0.06 | 0.08 | 0.34 |

## 1. Situation b, constant levy: e from 0.5 to 1.5

| e | six median / P90 | six never | nine median | nine never | fund failure | political failure | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 1.8% | 69.8% | 3.17 | 3.15 | 2.87 |
| 0.6 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 3.3% | 69.8% | 3.07 | 3.02 | 2.73 |
| 0.7 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 6.3% | 69.8% | 2.98 | 2.89 | 2.59 |
| 0.8 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 10.5% | 69.8% | 2.88 | 2.77 | 2.44 |
| 0.9 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 17.5% | 69.8% | 2.79 | 2.64 | 2.30 |
| 1 | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 25.7% | 69.8% | 2.69 | 2.51 | 2.16 |
| 1.1 | 21 / 23 | 0.0% | 43 | 0.0% | 0.0% | 39.5% | 69.8% | 2.60 | 2.38 | 2.02 |
| 1.25 | 21 / 23 | 0.0% | 43 | 0.5% | 0.3% | 58.3% | 69.8% | 2.45 | 2.19 | 1.80 |
| 1.5 | 21 / 23 | 0.0% | 43 | 8.3% | 0.5% | 81.3% | 69.8% | 2.21 | 1.87 | 1.44 |

## 1. Situation b, N3 levy: e from 0.5 to 1.5

| e | six median / P90 | six never | nine median | nine never | fund failure | political failure | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 2.3% | 69.8% | 3.17 | 3.15 | 2.87 |
| 0.6 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 4.2% | 69.8% | 3.07 | 3.02 | 2.73 |
| 0.7 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 6.7% | 69.8% | 2.98 | 2.89 | 2.59 |
| 0.8 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 11.0% | 69.8% | 2.88 | 2.77 | 2.44 |
| 0.9 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 17.3% | 69.8% | 2.79 | 2.64 | 2.30 |
| 1 | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 24.5% | 69.8% | 2.69 | 2.51 | 2.16 |
| 1.1 | 21 / 23 | 0.0% | 44 | 0.0% | 1.0% | 37.0% | 69.8% | 2.60 | 2.38 | 2.02 |
| 1.25 | 21 / 23 | 0.0% | 44 | 0.5% | 2.0% | 56.8% | 69.8% | 2.45 | 2.19 | 1.80 |
| 1.5 | 21 / 23 | 0.0% | 45 | 7.7% | 3.0% | 79.3% | 69.8% | 2.21 | 1.87 | 1.44 |

## 2. Break-evens (311c targets, linear interpolation on the e grid, never extrapolated)

e below 1: the e at which the six's median saves 5 and 10 years against e = 1, the nine's never-finish share falls to 10% and 5% (situation a, base 19.5% on the constant levy), and the six are within 25 years in 90% of paths. e above 1: the e at which the nine's never share reaches 40% (a), and whether the six keep finishing in every path (their never share at each e in section 1).

| situation | levy | six saves 5 years | six saves 10 years | nine never to 10% | nine never to 5% | six within 25 years, 90% | e above 1: nine never reaches 40% |
|---|---|---|---|---|---|---|---|
| a | constant | not reached in range | not reached in range | 0.85 | 0.764 | not reached in range | 1.27 |
| a | N3 | not reached in range | not reached in range | 0.858 | 0.779 | not reached in range | 1.25 |
| b | constant | not reached in range | not reached in range | at base (e = 1) | at base (e = 1) | at base (e = 1) | not reached in range |
| b | N3 | not reached in range | not reached in range | at base (e = 1) | at base (e = 1) | at base (e = 1) | not reached in range |

## 3. The spending package: e at the break-even that saves 5 years on the six, with S1 0.2 and the debt inflow 0.5% of GDP, and with T1 0.75

e* is the e that saves 5 years on the six (section 2); where it is not reached in range e* = 0.5 and the row is marked `at max`. Each package has three cells (e alone, the package alone, both) so the sum of the two single effects can be set against the joint one. S1 and e both lower the replaced revenue: they overlap, so the joint effect is expected to be less than the sum.

| situation | levy | e* | cell | six median / P90 | six never | nine median | nine never | fund failure | political failure | bloc, six, yr 30 | gap yr 25 | gap yr 50 | gap yr 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a | constant | 0.5 (at max) | S1 0.2 + debt 0.5: e and package | 40 / 54 | 0.0% | 91 | 0.0% | 0.0% | 3.2% | 70.5% | 1.01 | 1.35 | 1.77 |
| a | constant | 0.5 (at max) | S1 0.2 + debt 0.5: package alone | 40 / 54 | 0.0% | 91 | 8.7% | 3.7% | 30.5% | 70.5% | 0.54 | 0.72 | 1.06 |
| a | constant | 0.5 (at max) | T1 0.75: e and package | 35 / 47 | 0.0% | 83 | 0.0% | 0.0% | 3.8% | 69.1% | 1.61 | 2.18 | 2.73 |
| a | constant | 0.5 (at max) | T1 0.75: package alone | 35 / 47 | 0.0% | 84 | 0.7% | 0.0% | 34.5% | 69.1% | 1.14 | 1.55 | 2.01 |
| a | constant | 0.5 (at max) | e alone: e | 40 / 54 | 0.0% | 91 | 0.0% | 0.5% | 11.5% | 70.5% | 1.01 | 1.35 | 1.77 |
| a | N3 | 0.5 (at max) | S1 0.2 + debt 0.5: e and package | 40 / 55 | 0.0% | 92 | 0.0% | 0.8% | 3.7% | 69.1% | 1.01 | 1.35 | 1.77 |
| a | N3 | 0.5 (at max) | S1 0.2 + debt 0.5: package alone | 40 / 55 | 0.0% | 93 | 9.3% | 12.7% | 30.5% | 69.1% | 0.54 | 0.72 | 1.06 |
| a | N3 | 0.5 (at max) | T1 0.75: e and package | 36 / 47 | 0.0% | 84 | 0.0% | 0.8% | 5.2% | 68.2% | 1.61 | 2.18 | 2.73 |
| a | N3 | 0.5 (at max) | T1 0.75: package alone | 36 / 47 | 0.0% | 85 | 0.7% | 1.7% | 34.7% | 68.2% | 1.14 | 1.55 | 2.01 |
| a | N3 | 0.5 (at max) | e alone: e | 40 / 55 | 0.0% | 92.5 | 0.0% | 5.8% | 12.3% | 69.1% | 1.01 | 1.35 | 1.77 |
| b | constant | 0.5 (at max) | S1 0.2 + debt 0.5: e and package | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 0.2% | 69.8% | 3.17 | 3.15 | 2.87 |
| b | constant | 0.5 (at max) | S1 0.2 + debt 0.5: package alone | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 5.2% | 69.8% | 2.69 | 2.51 | 2.16 |
| b | constant | 0.5 (at max) | T1 0.75: e and package | 21 / 22 | 0.0% | 42 | 0.0% | 0.0% | 0.2% | 66.0% | 3.66 | 3.65 | 3.77 |
| b | constant | 0.5 (at max) | T1 0.75: package alone | 21 / 22 | 0.0% | 42 | 0.0% | 0.0% | 15.5% | 66.0% | 3.18 | 3.02 | 3.06 |
| b | constant | 0.5 (at max) | e alone: e | 21 / 23 | 0.0% | 42 | 0.0% | 0.0% | 1.8% | 69.8% | 3.17 | 3.15 | 2.87 |
| b | N3 | 0.5 (at max) | S1 0.2 + debt 0.5: e and package | 21 / 23 | 0.0% | 44 | 0.0% | 0.3% | 0.2% | 69.8% | 3.17 | 3.15 | 2.87 |
| b | N3 | 0.5 (at max) | S1 0.2 + debt 0.5: package alone | 21 / 23 | 0.0% | 44 | 0.0% | 0.3% | 6.0% | 69.8% | 2.69 | 2.51 | 2.16 |
| b | N3 | 0.5 (at max) | T1 0.75: e and package | 21 / 23 | 0.0% | 43 | 0.0% | 0.0% | 0.5% | 66.0% | 3.66 | 3.65 | 3.77 |
| b | N3 | 0.5 (at max) | T1 0.75: package alone | 21 / 23 | 0.0% | 43 | 0.0% | 0.0% | 16.7% | 66.0% | 3.18 | 3.02 | 3.06 |
| b | N3 | 0.5 (at max) | e alone: e | 21 / 23 | 0.0% | 44 | 0.0% | 0.7% | 2.3% | 69.8% | 3.17 | 3.15 | 2.87 |
