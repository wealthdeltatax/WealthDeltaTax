# 303c: the bloc and the burden follow the threshold path

Study run: brief 303c, commit `ec9e32f7`, situation a, 268c council, scenario none, seed 20261118, 200 paths. Cells are the median over paths. The payer share is the share of households in payer lines in the year (a line is a payer in a year when its start-of-year wealth is at or above the threshold of that year, or it pays WDT); the bloc and the burden are the six retired taxes unless marked nine.

## Checks

| case | launch flag: group cells differing | launch flag: payers statistic cells differing | flag adult share vs the walk: largest gap | year 1 payers (walk / flag, % of adults) |
|---|---:|---:|---:|---|
| fixed | 0 | 0 | 4.44e-16 | 50.00 / 50.00 |
| start 67x, N = 20 | 0 | 0 | 4.44e-16 | 0.00 / 0.00 |
| start 67x, N = 60 | 0 | 0 | 3.89e-16 | 0.00 / 0.00 |
| start 20x, N = 20 | 0 | 0 | 4.44e-16 | 1.00 / 1.00 |
| start 20x, N = 60 | 0 | 0 | 3.89e-16 | 1.00 / 1.00 |

## Payer share, bloc share and burden by year (six retired taxes; percent of households, median over paths)

| year | fixed: payers / bloc / in burden | start 67x, N = 20: payers / bloc / in burden | start 67x, N = 60: payers / bloc / in burden | start 20x, N = 20: payers / bloc / in burden | start 20x, N = 60: payers / bloc / in burden |
|---:|---:|---:|---:|---:|---:|
| 1 | 50.0 / 0.0 / 50.0 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 5 | 50.0 / 0.0 / 50.0 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 10 | 50.0 / 0.0 / 50.0 | 1.0 / 0.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 15 | 50.0 / 50.0 / 49.0 | 10.0 / 90.0 / 10.0 | 1.0 / 99.0 / 1.0 | 20.0 / 80.0 / 20.0 | 1.0 / 99.0 / 1.0 |
| 20 | 60.0 / 51.2 / 48.0 | 50.0 / 62.0 / 38.0 | 1.0 / 99.0 / 1.0 | 50.0 / 61.0 / 39.0 | 1.0 / 99.0 / 1.0 |
| 25 | 60.0 / 54.8 / 44.6 | 60.0 / 62.1 / 37.9 | 1.0 / 99.0 / 1.0 | 60.0 / 62.1 / 37.9 | 1.0 / 99.0 / 1.0 |
| 30 | 60.0 / 66.0 / 34.0 | 60.0 / 78.5 / 21.5 | 1.0 / 99.0 / 1.0 | 60.0 / 78.0 / 22.0 | 10.0 / 90.0 / 1.0 |
| 40 | 65.0 / 84.2 / 15.8 | 65.0 / 90.1 / 9.9 | 20.0 / 99.0 / 1.0 | 65.0 / 90.3 / 9.7 | 30.0 / 82.9 / 10.3 |
| 50 | 70.0 / 82.5 / 17.6 | 70.0 / 86.9 / 13.1 | 50.0 / 90.0 / 10.0 | 70.0 / 87.0 / 13.0 | 50.0 / 81.9 / 18.1 |
| 60 | 70.0 / 88.2 / 11.8 | 70.0 / 86.9 / 13.1 | 70.0 / 84.2 / 15.7 | 70.0 / 87.1 / 12.9 | 70.0 / 83.4 / 16.7 |
| 80 | 95.0 / 87.3 / 12.7 | 95.0 / 86.1 / 13.9 | 95.0 / 80.5 / 19.5 | 95.0 / 86.2 / 13.8 | 95.0 / 82.8 / 17.2 |
| 100 | 100.0 / 83.6 / 16.4 | 100.0 / 82.0 / 18.0 | 100.0 / 76.0 / 24.0 | 100.0 / 82.1 / 17.9 | 100.0 / 76.2 / 23.8 |

## Payer share, bloc share and burden by year (nine retired taxes; percent of households, median over paths)

| year | fixed: payers / bloc / in burden | start 67x, N = 20: payers / bloc / in burden | start 67x, N = 60: payers / bloc / in burden | start 20x, N = 20: payers / bloc / in burden | start 20x, N = 60: payers / bloc / in burden |
|---:|---:|---:|---:|---:|---:|
| 1 | 50.0 / 0.0 / 50.0 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 5 | 50.0 / 0.0 / 50.0 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 10 | 50.0 / 0.0 / 50.0 | 1.0 / 0.0 / 1.0 | 0.0 / 0.0 / 0.0 | 1.0 / 0.0 / 1.0 | 1.0 / 0.0 / 1.0 |
| 15 | 50.0 / 50.0 / 49.0 | 10.0 / 90.0 / 10.0 | 1.0 / 99.0 / 1.0 | 20.0 / 80.0 / 20.0 | 1.0 / 99.0 / 1.0 |
| 20 | 60.0 / 51.2 / 48.0 | 50.0 / 62.0 / 38.0 | 1.0 / 99.0 / 1.0 | 50.0 / 61.0 / 39.0 | 1.0 / 99.0 / 1.0 |
| 25 | 60.0 / 54.8 / 44.6 | 60.0 / 62.1 / 37.9 | 1.0 / 99.0 / 1.0 | 60.0 / 62.1 / 37.9 | 1.0 / 99.0 / 1.0 |
| 30 | 60.0 / 66.0 / 34.0 | 60.0 / 78.5 / 21.5 | 1.0 / 99.0 / 1.0 | 60.0 / 78.0 / 22.0 | 10.0 / 90.0 / 1.0 |
| 40 | 65.0 / 84.2 / 15.8 | 65.0 / 92.4 / 7.6 | 20.0 / 99.0 / 1.0 | 65.0 / 92.5 / 7.5 | 30.0 / 83.0 / 10.0 |
| 50 | 70.0 / 87.4 / 12.6 | 70.0 / 92.7 / 7.3 | 50.0 / 93.0 / 7.0 | 70.0 / 92.7 / 7.3 | 50.0 / 84.4 / 15.6 |
| 60 | 70.0 / 96.2 / 3.8 | 70.0 / 96.6 / 3.4 | 70.0 / 93.4 / 6.6 | 70.0 / 97.0 / 3.0 | 70.0 / 91.2 / 8.8 |
| 80 | 95.0 / 98.9 / 1.1 | 95.0 / 98.2 / 1.8 | 95.0 / 94.4 / 5.6 | 95.0 / 98.2 / 1.8 | 95.0 / 94.9 / 5.1 |
| 100 | 100.0 / 98.5 / 1.5 | 100.0 / 98.1 / 1.9 | 100.0 / 94.9 / 5.1 | 100.0 / 98.1 / 1.9 | 100.0 / 95.8 / 4.2 |

## The years the payer share passes 1%, 10% and 50% of households, and the bloc and the burden in them (six; median over paths, year 0 = never)

| case | mark | year | payer share % | bloc % | in burden % | burden, £ a household a year (all households) |
|---|---:|---:|---:|---:|---:|---:|
| fixed | 1% | 1 | 50.0 | 0.0 | 50.0 | 2108 |
| fixed | 10% | 1 | 50.0 | 0.0 | 50.0 | 2108 |
| fixed | 50% | 12 | 60.0 | 0.0 | 60.0 | 4361 |
| start 67x, N = 20 | 1% | 14 | 10.0 | 90.0 | 10.0 | 768 |
| start 67x, N = 20 | 10% | 16 | 20.0 | 80.0 | 20.0 | 829 |
| start 67x, N = 20 | 50% | 21 | 60.0 | 52.0 | 48.0 | 2955 |
| start 67x, N = 60 | 1% | 35 | 10.0 | 90.9 | 9.1 | 824 |
| start 67x, N = 60 | 10% | 39 | 20.0 | 86.9 | 13.1 | 1055 |
| start 67x, N = 60 | 50% | 53 | 60.0 | 76.2 | 23.8 | 3094 |
| start 20x, N = 20 | 1% | 11 | 10.0 | 0.0 | 10.0 | 783 |
| start 20x, N = 20 | 10% | 13 | 20.0 | 0.0 | 20.0 | 1162 |
| start 20x, N = 20 | 50% | 21 | 60.0 | 50.0 | 50.0 | 3179 |
| start 20x, N = 60 | 1% | 28 | 10.0 | 90.0 | 10.0 | 1010 |
| start 20x, N = 60 | 10% | 32 | 20.0 | 80.0 | 20.0 | 1264 |
| start 20x, N = 60 | 50% | 51 | 60.0 | 75.1 | 24.8 | 2840 |

## The year the non-payer share first falls below 50% (the payer share passes 50%), by income decile

Under independence every decile holds the base payer share, so the year is the same in all ten deciles; the table gives it once per case (median over paths; 0 = never within the horizon).

| case | year | share of paths that get there |
|---|---:|---:|
| fixed | 12 | 0.99 |
| start 67x, N = 20 | 21 | 0.99 |
| start 67x, N = 60 | 53 | 0.99 |
| start 20x, N = 20 | 21 | 0.99 |
| start 20x, N = 60 | 51 | 0.99 |

## Payer group of the path against the payer share of the year (the burden statistics use the first)

| case | share of households ever in a payer line | payer share in year 1 | in year 100 |
|---|---:|---:|---:|
| fixed | 100.0 | 50.0 | 100.0 |
| start 67x, N = 20 | 100.0 | 0.0 | 100.0 |
| start 67x, N = 60 | 100.0 | 0.0 | 100.0 |
| start 20x, N = 20 | 100.0 | 1.0 | 100.0 |
| start 20x, N = 60 | 100.0 | 1.0 | 100.0 |

Limits: the pack has no joint income-by-wealth table (independence); the payer set is a step function of the base lines; a line that falls below the threshold pays and is refunded nothing, so it is a non-payer again from that year.
