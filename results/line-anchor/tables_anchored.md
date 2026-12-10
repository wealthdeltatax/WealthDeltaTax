# 341c S2 anchored: the arm's aggregate wealth growth under line_anchor external (n = 200, seed 20261118, commit 9f83b840)

Points a year unless stated. Untaxed mean-path walk of the lines, weighted by adults and opening wealth. Under `external` the row `255c reinvested yield` is the walk residual: 255c yield, less what the anchor takes out of the saving, the accrual and the class returns.

## All lines, mean of years 1 to 100

| | a | b |
|---|---:|---:|
| class returns, year-1 weights | 1.14 | 4.66 |
| drift of the class weights | -0.04 | 0.09 |
| debt rule | 0.00 | 0.00 |
| saving (1% of income) | 0.10 | 0.07 |
| pension accrual (5%) | 0.49 | 0.34 |
| 255c reinvested yield | 0.98 | -1.49 |
| **sum of the parts (mean of the yearly growth)** | 2.67 | 3.67 |
| aggregate, 100-year rate | 2.67 | 3.67 |
| GDP per head (the index) | 1.57 | 1.57 |
| **aggregate over the index** | 1.10 | 2.10 |
| anchor over the index | 1.10 | 2.10 |
| **excess over the anchor** | 0.00 | 0.00 |
| identity residual, largest year (points) | 0.00 | 0.00 |

## By year (aggregate, points a year)

### a

| year | total | class returns, year-1 weights | drift of the class weights | debt rule | saving (1% of income) | pension accrual (5%) | 255c reinvested yield |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2.67 | 1.15 | 0.00 | 0.00 | 0.16 | 0.79 | 0.57 |
| 5 | 2.67 | 1.14 | 0.00 | 0.00 | 0.16 | 0.76 | 0.61 |
| 10 | 2.67 | 1.14 | 0.01 | 0.00 | 0.15 | 0.72 | 0.66 |
| 25 | 2.67 | 1.13 | 0.00 | 0.00 | 0.13 | 0.61 | 0.80 |
| 50 | 2.67 | 1.13 | -0.03 | 0.00 | 0.10 | 0.47 | 1.01 |
| 75 | 2.67 | 1.14 | -0.08 | 0.00 | 0.07 | 0.36 | 1.17 |
| 100 | 2.67 | 1.15 | -0.12 | 0.00 | 0.06 | 0.27 | 1.30 |

### b

| year | total | class returns, year-1 weights | drift of the class weights | debt rule | saving (1% of income) | pension accrual (5%) | 255c reinvested yield |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.67 | 4.66 | 0.00 | 0.01 | 0.16 | 0.79 | -1.95 |
| 5 | 3.67 | 4.66 | 0.01 | 0.00 | 0.15 | 0.73 | -1.88 |
| 10 | 3.67 | 4.66 | 0.02 | 0.00 | 0.14 | 0.66 | -1.80 |
| 25 | 3.67 | 4.66 | 0.05 | 0.00 | 0.10 | 0.48 | -1.62 |
| 50 | 3.67 | 4.66 | 0.09 | 0.00 | 0.06 | 0.29 | -1.43 |
| 75 | 3.67 | 4.66 | 0.13 | 0.00 | 0.04 | 0.17 | -1.33 |
| 100 | 3.67 | 4.66 | 0.16 | 0.00 | 0.02 | 0.10 | -1.28 |

## By line group: wealth share and contribution to the aggregate (mean of years 1 to 100)

### a

| group | wealth share, y1 | wealth share, y100 | own growth, 100-yr | contribution | of which flows (saving + accrual) | of which returns, drift, yield |
|---|---:|---:|---:|---:|---:|---:|
| D1-D5 | 10.49% | 6.67% | 2.20 | 0.22 | 0.23 | -0.01 |
| D6-D9 | 46.52% | 41.86% | 2.56 | 1.13 | 0.28 | 0.85 |
| D10a | 21.35% | 28.27% | 2.96 | 0.73 | 0.07 | 0.66 |
| tail | 21.63% | 23.21% | 2.74 | 0.59 | 0.01 | 0.59 |

### b

| group | wealth share, y1 | wealth share, y100 | own growth, 100-yr | contribution | of which flows (saving + accrual) | of which returns, drift, yield |
|---|---:|---:|---:|---:|---:|---:|
| D1-D5 | 10.49% | 9.16% | 3.53 | 0.35 | 0.16 | 0.18 |
| D6-D9 | 46.52% | 46.53% | 3.67 | 1.71 | 0.20 | 1.51 |
| D10a | 21.35% | 21.10% | 3.66 | 0.78 | 0.05 | 0.73 |
| tail | 21.63% | 23.21% | 3.74 | 0.84 | 0.01 | 0.83 |

## The kernel run (taxed): the 237c measure, 255c calibration

| | a | b |
|---|---:|---:|
| payer wealth over GDP, growth a year (237c measure) | 0.31 | 1.09 |
| all lines wealth over GDP, same measure | 0.28 | 1.00 |
| payer wealth over GDP, median, years 1 / 10 / 50 / 100 | 5.06 / 5.09 / 5.85 / 7.01 | 5.06 / 5.81 / 9.27 / 15.04 |
| all lines wealth over GDP, median, years 1 / 10 / 50 / 100 | 5.65 / 5.79 / 6.54 / 7.69 | 5.65 / 6.22 / 9.55 / 15.20 |
| payers, share of adults, year 1 | 50.00 | 50.00 |

## Splitting the excess: the same measure (growth of wealth over GDP a year) four ways

| | a | b |
|---|---:|---:|
| 1. mean-path walk, untaxed, all lines, over the index (log) | 1.08 | 2.05 |
| 2. untaxed, every path on its own returns, mean path of the ratio, all lines | 1.17 | 2.09 |
| 3. untaxed, median over paths (the 237c measure), all lines | 0.90 | 1.95 |
| 3b. the same, lines D6 and above | 0.93 | 1.97 |
| 4. taxed kernel run, median (the 237c measure), all lines | 0.28 | 1.00 |
| 4b. taxed kernel run, median, payer wealth (255c calibrates this) | 0.31 | 1.09 |
| anchor | 1.10 | 2.10 |
| volatility (1 less 3 on the same lines, approximately) | 0.18 | 0.09 |
| tax (3 less 4) | 0.62 | 0.95 |
