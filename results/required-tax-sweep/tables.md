# 410c: required taxes that fall as a share of GDP

run commit f9c3d5ce, brief 410c, 200 paths x 3 seeds (pooled, 600 paths a cell), 300 years. **Every size is an assumed effect; none is estimated.** R is a percent of the required tax D; N years ramp, then held. Channel weights c: single (interest or health, one run) 1, pensions and NI 0.785 (NI counted once), all three 2.785.

## 0. Checks

| situation | every 311c lever at 0 | R 0, adm 0, paydown 0 equal the base | R 10 changes M1d | paydown 0.25 changes the fund | base reproduces 268c |
|---|---|---|---|---|---|
| a | 0 | 0 differences | True | True | False |
| b | 0 | 0 differences | True | True | False |

## 1. Situation a: R by channel and N (unreactive council, constant levy)

| channel | R % | N | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|---|
| base | 0 | - | 40 / 54 | 17.7% | 48.8% | 8.2% | 48.8% | 93 | 2.00 | 52,093 |
| single | 1 | 10 | 40 / 54 | 17.5% | 48.0% | 8.2% | 48.0% | 93 | 2.00 | 52,093 |
| single | 1 | 20 | 40 / 54 | 17.5% | 48.0% | 8.2% | 48.0% | 93 | 2.00 | 52,093 |
| single | 1 | 30 | 40 / 54 | 17.5% | 48.0% | 8.2% | 48.0% | 93 | 2.00 | 52,093 |
| single | 2 | 10 | 40 / 54 | 17.3% | 47.0% | 7.5% | 47.0% | 93 | 2.00 | 52,093 |
| single | 2 | 20 | 40 / 54 | 17.3% | 47.0% | 7.5% | 47.0% | 93 | 2.00 | 52,093 |
| single | 2 | 30 | 40 / 54 | 17.3% | 47.0% | 7.7% | 47.0% | 93 | 2.00 | 52,093 |
| single | 5 | 10 | 40 / 54 | 16.7% | 45.0% | 6.8% | 45.0% | 92.5 | 2.00 | 52,093 |
| single | 5 | 20 | 40 / 54 | 16.7% | 45.0% | 6.8% | 45.0% | 92.5 | 2.00 | 52,093 |
| single | 5 | 30 | 40 / 54 | 16.7% | 45.0% | 6.8% | 45.0% | 92.5 | 2.00 | 52,093 |
| single | 10 | 10 | 40 / 54 | 15.0% | 40.8% | 6.8% | 40.8% | 92 | 2.00 | 52,093 |
| single | 10 | 20 | 40 / 54 | 15.0% | 40.8% | 6.8% | 40.8% | 92 | 2.00 | 52,093 |
| single | 10 | 30 | 40 / 54 | 15.2% | 40.8% | 6.8% | 40.8% | 92 | 2.00 | 52,093 |
| pension | 1 | 20 | 40 / 54 | 17.7% | 48.2% | 8.2% | 48.2% | 93 | 2.00 | 52,093 |
| pension | 2 | 20 | 40 / 54 | 17.3% | 47.3% | 8.0% | 47.3% | 93 | 2.00 | 52,093 |
| pension | 5 | 20 | 40 / 54 | 17.0% | 45.8% | 7.2% | 45.8% | 92.5 | 2.00 | 52,093 |
| pension | 10 | 20 | 40 / 54 | 16.2% | 43.0% | 6.8% | 43.0% | 92.5 | 2.00 | 52,093 |
| all | 1 | 10 | 40 / 54 | 17.3% | 46.8% | 7.3% | 46.8% | 93 | 2.00 | 52,093 |
| all | 1 | 20 | 40 / 54 | 17.3% | 46.8% | 7.3% | 46.8% | 93 | 2.00 | 52,093 |
| all | 1 | 30 | 40 / 54 | 17.3% | 46.8% | 7.3% | 46.8% | 93 | 2.00 | 52,093 |
| all | 2 | 10 | 40 / 54 | 16.5% | 44.3% | 7.0% | 44.3% | 92.5 | 2.00 | 52,093 |
| all | 2 | 20 | 40 / 54 | 16.5% | 44.3% | 7.0% | 44.3% | 92.5 | 2.00 | 52,093 |
| all | 2 | 30 | 40 / 54 | 16.5% | 44.7% | 7.0% | 44.7% | 92.5 | 2.00 | 52,093 |
| all | 5 | 10 | 40 / 54 | 13.2% | 38.2% | 6.3% | 38.2% | 92 | 2.00 | 52,093 |
| all | 5 | 20 | 40 / 54 | 13.2% | 38.3% | 6.3% | 38.3% | 92 | 2.00 | 52,093 |
| all | 5 | 30 | 40 / 54 | 13.2% | 38.3% | 6.3% | 38.3% | 92 | 2.00 | 52,093 |
| all | 10 | 10 | 40 / 54 | 6.5% | 26.3% | 4.3% | 26.3% | 91 | 2.00 | 52,093 |
| all | 10 | 20 | 40 / 54 | 6.5% | 26.3% | 4.3% | 26.3% | 91 | 2.00 | 52,093 |
| all | 10 | 30 | 40 / 54 | 6.5% | 26.5% | 4.3% | 26.5% | 91 | 2.00 | 52,093 |

## 2. Situation a: the other arms (unreactive council, N 20 where a ramp applies)

| arm | setting | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|
| administration | D lower by 0.5% every year | 40 / 54 | 17.7% | 48.2% | 8.3% | 48.2% | 93 | 2.00 | 52,093 |
| administration | D lower by 1.0% every year | 40 / 54 | 17.5% | 48.0% | 8.2% | 48.0% | 93 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.1 (interest saved 0.78% of GDP a year on average) | 39.5 / 54 | 20.8% | 56.0% | 8.2% | 56.0% | 94 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.25 (interest saved 0.88% of GDP a year on average) | 39.5 / 54 | 25.0% | 62.5% | 9.3% | 62.5% | 97 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.5 (interest saved 0.97% of GDP a year on average) | 40 / 54 | 27.8% | 67.2% | 8.7% | 67.2% | 100 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.1 (interest saved 0.90% of GDP a year on average) | 40 / 54 | 17.0% | 43.8% | 7.2% | 43.8% | 92 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.25 (interest saved 1.08% of GDP a year on average) | 40 / 54 | 15.0% | 40.0% | 7.0% | 40.0% | 92 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.5 (interest saved 1.18% of GDP a year on average) | 40 / 54 | 12.8% | 37.8% | 6.7% | 37.8% | 92 | 2.00 | 52,093 |
| line_growth cohort | R 0% (single) | 40 / 54 | 21.3% | 51.5% | 6.5% | 51.5% | 95 | 1.60 | 41,674 |
| line_growth cohort | R 5% (single) | 40 / 54 | 19.5% | 48.3% | 6.0% | 48.3% | 94 | 1.60 | 41,674 |
| E3 productivity 5% | capital share 0.34 | 40 / 54 | 19.7% | 50.8% | 9.2% | 50.8% | 95 | 2.00 | 52,093 |
| E3 productivity 5% | capital share 0.4 | 40 / 54 | 19.8% | 50.7% | 9.2% | 50.7% | 95 | 2.00 | 52,093 |
| E3 productivity 5% | capital share 0.45 | 40 / 54 | 19.8% | 50.7% | 8.8% | 50.7% | 95 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 0% (single) | 39.5 / 54 | 41.7% | 98.3% | 14.3% | 98.3% | 272 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 2% (single) | 39.5 / 54 | 41.3% | 98.3% | 14.0% | 98.3% | 267.5 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 5% (single) | 39.5 / 54 | 39.0% | 97.5% | 13.5% | 97.5% | 257.5 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 10% (single) | 39.5 / 54 | 36.8% | 96.7% | 12.5% | 96.7% | 242 | 2.00 | 52,093 |

## 3. Situation a: the proactive council (364c control, 5 levels, lag 1; N 20)

| channel | R % | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|
| single | 0 | 40 / 54 | 11.5% | 0.0% | 0.0% | 0.0% | 98 | 2.00 | 52,093 |
| single | 1 | 40 / 54 | 11.8% | 0.0% | 0.0% | 0.0% | 97 | 2.00 | 52,093 |
| single | 2 | 40 / 54 | 11.5% | 0.0% | 0.0% | 0.0% | 97 | 2.00 | 52,093 |
| single | 5 | 40 / 54 | 9.7% | 0.0% | 0.0% | 0.0% | 96 | 2.00 | 52,093 |
| single | 10 | 40 / 54 | 8.7% | 0.0% | 0.0% | 0.0% | 94.5 | 2.00 | 52,093 |
| all | 1 | 40 / 54 | 11.2% | 0.0% | 0.0% | 0.0% | 96 | 2.00 | 52,093 |
| all | 2 | 40 / 54 | 10.0% | 0.0% | 0.0% | 0.0% | 95.5 | 2.00 | 52,093 |
| all | 5 | 40 / 54 | 8.2% | 0.0% | 0.0% | 0.0% | 93 | 2.00 | 52,093 |
| all | 10 | 40 / 54 | 4.3% | 0.0% | 0.0% | 0.0% | 92 | 2.00 | 52,093 |

## 1. Situation b: R by channel and N (unreactive council, constant levy)

| channel | R % | N | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|---|
| base | 0 | - | 21 / 23 | 0.0% | 23.0% | 0.0% | 23.0% | 42 | 2.00 | 52,093 |
| single | 1 | 10 | 21 / 23 | 0.0% | 22.5% | 0.0% | 22.5% | 42 | 2.00 | 52,093 |
| single | 1 | 20 | 21 / 23 | 0.0% | 22.5% | 0.0% | 22.5% | 42 | 2.00 | 52,093 |
| single | 1 | 30 | 21 / 23 | 0.0% | 22.5% | 0.0% | 22.5% | 42 | 2.00 | 52,093 |
| single | 2 | 10 | 21 / 23 | 0.0% | 21.5% | 0.0% | 21.5% | 42 | 2.00 | 52,093 |
| single | 2 | 20 | 21 / 23 | 0.0% | 21.3% | 0.0% | 21.3% | 42 | 2.00 | 52,093 |
| single | 2 | 30 | 21 / 23 | 0.0% | 21.3% | 0.0% | 21.3% | 42 | 2.00 | 52,093 |
| single | 5 | 10 | 21 / 23 | 0.0% | 18.3% | 0.0% | 18.3% | 42 | 2.00 | 52,093 |
| single | 5 | 20 | 21 / 23 | 0.0% | 18.3% | 0.0% | 18.3% | 42 | 2.00 | 52,093 |
| single | 5 | 30 | 21 / 23 | 0.0% | 18.3% | 0.0% | 18.3% | 42 | 2.00 | 52,093 |
| single | 10 | 10 | 21 / 23 | 0.0% | 13.0% | 0.0% | 13.0% | 42 | 2.00 | 52,093 |
| single | 10 | 20 | 21 / 23 | 0.0% | 13.0% | 0.0% | 13.0% | 42 | 2.00 | 52,093 |
| single | 10 | 30 | 21 / 23 | 0.0% | 13.2% | 0.0% | 13.2% | 42 | 2.00 | 52,093 |
| pension | 1 | 20 | 21 / 23 | 0.0% | 22.7% | 0.0% | 22.7% | 42 | 2.00 | 52,093 |
| pension | 2 | 20 | 21 / 23 | 0.0% | 21.8% | 0.0% | 21.8% | 42 | 2.00 | 52,093 |
| pension | 5 | 20 | 21 / 23 | 0.0% | 19.5% | 0.0% | 19.5% | 42 | 2.00 | 52,093 |
| pension | 10 | 20 | 21 / 23 | 0.0% | 15.3% | 0.0% | 15.3% | 42 | 2.00 | 52,093 |
| all | 1 | 10 | 21 / 23 | 0.0% | 20.2% | 0.0% | 20.2% | 42 | 2.00 | 52,093 |
| all | 1 | 20 | 21 / 23 | 0.0% | 20.2% | 0.0% | 20.2% | 42 | 2.00 | 52,093 |
| all | 1 | 30 | 21 / 23 | 0.0% | 20.2% | 0.0% | 20.2% | 42 | 2.00 | 52,093 |
| all | 2 | 10 | 21 / 23 | 0.0% | 16.8% | 0.0% | 16.8% | 42 | 2.00 | 52,093 |
| all | 2 | 20 | 21 / 23 | 0.0% | 16.8% | 0.0% | 16.8% | 42 | 2.00 | 52,093 |
| all | 2 | 30 | 21 / 23 | 0.0% | 17.3% | 0.0% | 17.3% | 42 | 2.00 | 52,093 |
| all | 5 | 10 | 21 / 23 | 0.0% | 8.3% | 0.0% | 8.3% | 42 | 2.00 | 52,093 |
| all | 5 | 20 | 21 / 23 | 0.0% | 8.3% | 0.0% | 8.3% | 42 | 2.00 | 52,093 |
| all | 5 | 30 | 21 / 23 | 0.0% | 8.7% | 0.0% | 8.7% | 42 | 2.00 | 52,093 |
| all | 10 | 10 | 21 / 23 | 0.0% | 2.0% | 0.0% | 2.0% | 42 | 2.00 | 52,093 |
| all | 10 | 20 | 21 / 23 | 0.0% | 1.8% | 0.0% | 1.8% | 42 | 2.00 | 52,093 |
| all | 10 | 30 | 21 / 23 | 0.0% | 1.8% | 0.0% | 1.8% | 42 | 2.00 | 52,093 |

## 2. Situation b: the other arms (unreactive council, N 20 where a ramp applies)

| arm | setting | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|
| administration | D lower by 0.5% every year | 21 / 23 | 0.0% | 22.8% | 0.0% | 22.8% | 42 | 2.00 | 52,093 |
| administration | D lower by 1.0% every year | 21 / 23 | 0.0% | 22.5% | 0.0% | 22.5% | 42 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.1 (interest saved 1.23% of GDP a year on average) | 21 / 23 | 0.0% | 26.2% | 0.0% | 26.2% | 42 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.25 (interest saved 1.34% of GDP a year on average) | 21 / 22 | 0.0% | 30.3% | 0.0% | 30.3% | 42 | 2.00 | 52,093 |
| endogenous interest, moved | paydown share 0.5 (interest saved 1.40% of GDP a year on average) | 21 / 23 | 0.0% | 33.7% | 0.0% | 33.7% | 43 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.1 (interest saved 1.26% of GDP a year on average) | 21 / 22 | 0.0% | 20.2% | 0.0% | 20.2% | 42 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.25 (interest saved 1.38% of GDP a year on average) | 21 / 22 | 0.0% | 17.8% | 0.0% | 17.8% | 42 | 2.00 | 52,093 |
| endogenous interest, held | paydown share 0.5 (interest saved 1.43% of GDP a year on average) | 21 / 22 | 0.0% | 16.2% | 0.0% | 16.2% | 42 | 2.00 | 52,093 |
| line_growth cohort | R 0% (single) | 21 / 23 | 0.0% | 32.7% | 0.3% | 32.7% | 43 | 1.80 | 46,883 |
| line_growth cohort | R 5% (single) | 21 / 23 | 0.0% | 26.0% | 0.0% | 26.0% | 42.5 | 1.80 | 46,883 |
| E3 productivity 5% | capital share 0.34 | 21 / 23 | 0.0% | 27.7% | 0.0% | 27.7% | 43 | 2.00 | 52,093 |
| E3 productivity 5% | capital share 0.4 | 21 / 23 | 0.0% | 27.7% | 0.0% | 27.7% | 43 | 2.00 | 52,093 |
| E3 productivity 5% | capital share 0.45 | 21 / 23 | 0.0% | 27.7% | 0.0% | 27.7% | 43 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 0% (single) | 21 / 23 | 0.0% | 83.2% | 0.0% | 83.2% | 43 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 2% (single) | 21 / 23 | 0.0% | 80.5% | 0.0% | 80.5% | 43 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 5% (single) | 21 / 23 | 0.0% | 75.3% | 0.0% | 75.3% | 43 | 2.00 | 52,093 |
| size-dependent return (401c: M 2 x GDP, floor 1%, q 1) | R 10% (single) | 21 / 23 | 0.0% | 64.3% | 0.0% | 64.3% | 42 | 2.00 | 52,093 |

## 3. Situation b: the proactive council (364c control, 5 levels, lag 1; N 20)

| channel | R % | six median / P90 | nine never | political failure | fund failure | any breach | nine median | payers yr 100 / yr 1 (median) | payers yr 100 (median, model count) |
|---|---|---|---|---|---|---|---|---|---|
| single | 0 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| single | 1 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| single | 2 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| single | 5 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| single | 10 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| all | 1 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| all | 2 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| all | 5 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 43 | 2.00 | 52,093 |
| all | 10 | 21 / 23 | 0.0% | 0.0% | 0.0% | 0.0% | 42 | 2.00 | 52,093 |

## 4. Where a channel stops mattering (unreactive, N 20)

| situation | single channel | all three |
|---|---|---|
| a | not reached in range (R 10 at N 20) | not reached in range (R 10 at N 20) |
| b | nine never at most 1% from R 1 | nine never at most 1% from R 1 |

Predictions P1 to P13 are scored against these tables in `report.md`. Not a forecast.
