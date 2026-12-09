# 340c: fund targets, situation a (commit e1595068, 200 paths by 3 seeds, 300 years, smoke False)

Fixed threshold, the author's point (reserve 0.5%, government pays the running cost for 20 years, carry on, etb). Medians over the pooled paths. The waterfall as run: s 3.0, l 3.0, w 5, a A2, n_param 3.0, o_param 20.0, cap on False.

## Levy N3, lines persons

x 23.1; paths 600; refund unpaid in 21.8% of paths; political failure in 50.0%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 42).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 52.8% | 2.7% | 101 (2 to 157) | 8.1 |
| L tops S up, after S has first filled | 100.0% | 16.8% | 16 (5 to 33) | 49.8 |
| S empty at the refunds (L backstop at work) | 48.3% | 0.5% | 94 (50 to 155) | 1.4 |
| L pays a refund | 33.8% | 0.2% | 79 (43 to 138) | 0.5 |
| L below L*, after L has first filled | 54.0% | 28.1% | 82 (3 to 143) | 82.6 |
| S below S* at the year end, all years (includes the fill) | 94.3% | 3.3% | 1 (1 to 2) | 9.8 |
| L below L*, all years (includes the fill) | 100.0% | 29.2% | 1 (1 to 2) | 87.5 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 246.1 | 11856.3 |
| largest top-up in a year, multiple of S* | 0.85 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 1.3 | 14.4 |
| largest shortfall of S below S*, multiple of S* | 0.08 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 5.29 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 4.3 |
| 5 | 2,391 | 50.0 | 5.78 | 5.11 | n/a | n/a | 2.2 | 0.44 | 6.6 |
| 10 | 2,584 | 50.0 | 5.89 | 5.14 | n/a | n/a | 1.8 | 0.36 | 8.1 |
| 25 | 3,265 | 60.0 | 6.39 | 5.77 | 2.00 | 1.57 | 1.6 | 0.34 | 7.9 |
| 50 | 4,820 | 70.0 | 8.05 | 7.41 | 2.75 | 1.57 | 2.1 | 0.36 | 7.1 |
| 75 | 7,116 | 80.0 | 10.82 | 10.44 | 2.84 | 1.57 | 10.3 | 0.87 | 8.8 |
| 100 | 10,505 | 100.0 | 14.88 | 14.88 | 2.90 | 1.57 | 2.6 | 0.15 | 9.5 |
| 150 | 22,895 | 100.0 | 35.02 | 35.02 | 3.56 | 1.57 | 14.7 | 0.40 | 10.5 |
| 200 | 49,900 | 100.0 | 89.79 | 89.79 | 3.45 | 1.57 | 0.0 | 0.00 | 8.1 |
| 250 | 108,760 | 100.0 | 234.31 | 234.31 | 3.42 | 1.57 | 0.1 | 0.00 | 23.1 |
| 300 | 237,040 | 100.0 | 594.88 | 594.88 | 3.53 | 1.57 | 2,230.4 | 3.62 | 489.8 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 12.9 | 12.9 | 12.9 | 0.0 | 0.19 | 4.8 | 0.0 | 0.36 | 0.00 |
| 5 | 19.8 | 19.8 | 19.8 | 0.0 | n/a | 19.8 | 15.6 | 1.00 | 0.83 |
| 10 | 24.3 | 24.3 | 24.3 | 0.1 | n/a | 24.3 | 60.6 | 1.00 | 2.45 |
| 25 | 23.8 | 23.8 | 23.8 | 5.3 | 1.41 | 23.8 | 232.9 | 1.00 | 9.09 |
| 50 | 21.3 | 38.9 | 21.3 | 34.0 | 1.62 | 21.3 | 554.8 | 1.00 | 16.30 |
| 75 | 26.5 | 71.3 | 26.5 | 64.8 | 1.62 | 26.5 | 784.8 | 1.00 | 11.69 |
| 100 | 28.6 | 94.4 | 28.6 | 94.4 | 1.62 | 28.6 | 940.1 | 1.00 | 9.71 |
| 150 | 31.4 | 94.4 | 31.4 | 94.4 | 0.00 | 31.4 | 1,119.0 | 1.00 | 11.52 |
| 200 | 24.2 | 94.4 | 24.2 | 94.4 | 0.00 | 24.2 | 1,999.5 | 1.00 | 15.78 |
| 250 | 69.2 | 94.4 | 69.2 | 94.4 | 0.00 | 69.2 | 4,444.0 | 1.00 | 37.02 |
| 300 | 1,469.3 | 1,469.3 | 1,469.3 | 94.4 | 1.62 | 1,469.3 | 23,093.5 | 1.00 | 11.84 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 1.00 | 0.00 | 2.50 |
| 5 | 1.00 | 1.00 | 0.44 | 1.04 |
| 10 | 1.00 | 1.00 | 1.56 | 3.86 |
| 25 | 1.00 | 1.00 | 5.86 | 15.61 |
| 50 | 1.00 | 1.00 | 6.58 | 29.76 |
| 75 | 1.00 | 1.00 | 0.79 | 43.98 |
| 100 | 1.00 | 1.00 | 0.00 | 82.36 |
| 150 | 1.00 | 1.00 | 0.00 | 298.93 |
| 200 | 1.00 | 1.00 | 0.00 | 1,117.48 |
| 250 | 1.00 | 1.00 | 0.00 | 1,724.32 |
| 300 | 1.00 | 1.00 | 0.43 | 273.68 |

## Levy N3, lines cohort

x 23.1; paths 600; refund unpaid in 21.5% of paths; political failure in 51.8%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 42).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 53.3% | 2.9% | 101 (70 to 160) | 8.7 |
| L tops S up, after S has first filled | 100.0% | 16.6% | 15 (5 to 31) | 49.3 |
| S empty at the refunds (L backstop at work) | 48.0% | 0.4% | 93 (48 to 150) | 1.3 |
| L pays a refund | 33.0% | 0.2% | 75 (42 to 126) | 0.5 |
| L below L*, after L has first filled | 54.8% | 30.4% | 83 (7 to 146) | 89.2 |
| S below S* at the year end, all years (includes the fill) | 94.2% | 3.5% | 1 (1 to 2) | 10.4 |
| L below L*, all years (includes the fill) | 100.0% | 31.5% | 1 (1 to 2) | 94.3 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 171.6 | 10514.7 |
| largest top-up in a year, multiple of S* | 0.83 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 2.4 | 13.0 |
| largest shortfall of S below S*, multiple of S* | 0.12 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 5.02 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 4.3 |
| 5 | 2,391 | 50.0 | 5.72 | 5.10 | n/a | n/a | 2.2 | 0.44 | 6.5 |
| 10 | 2,584 | 50.0 | 5.75 | 5.09 | n/a | n/a | 1.8 | 0.36 | 8.0 |
| 25 | 3,265 | 60.0 | 6.06 | 5.65 | 1.82 | 1.57 | 1.6 | 0.34 | 7.7 |
| 50 | 4,820 | 61.0 | 7.40 | 6.94 | 2.62 | 1.57 | 1.9 | 0.35 | 6.8 |
| 75 | 7,116 | 70.0 | 9.50 | 9.12 | 2.71 | 1.57 | 9.2 | 0.89 | 8.3 |
| 100 | 10,505 | 80.0 | 12.87 | 12.65 | 2.81 | 1.57 | 2.3 | 0.14 | 8.8 |
| 150 | 22,895 | 90.0 | 29.86 | 29.77 | 3.56 | 1.57 | 12.4 | 0.41 | 9.5 |
| 200 | 49,900 | 90.0 | 76.72 | 76.47 | 3.44 | 1.57 | 0.6 | 0.00 | 8.3 |
| 250 | 108,760 | 100.0 | 201.57 | 201.57 | 3.41 | 1.57 | 0.3 | 0.00 | 21.9 |
| 300 | 237,040 | 100.0 | 500.84 | 500.84 | 3.54 | 1.57 | 1,877.5 | 3.62 | 404.3 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 12.9 | 12.9 | 12.9 | 0.0 | 0.19 | 4.8 | 0.0 | 0.36 | 0.00 |
| 5 | 19.6 | 19.6 | 19.6 | 0.0 | n/a | 19.6 | 15.3 | 1.00 | 0.83 |
| 10 | 23.9 | 23.9 | 23.9 | 0.1 | n/a | 23.9 | 59.4 | 1.00 | 2.45 |
| 25 | 23.2 | 23.2 | 23.2 | 4.7 | 1.41 | 23.2 | 225.5 | 1.00 | 9.15 |
| 50 | 20.3 | 38.9 | 20.3 | 32.4 | 1.62 | 20.3 | 522.8 | 1.00 | 16.32 |
| 75 | 24.8 | 71.0 | 24.8 | 64.8 | 1.62 | 24.8 | 727.1 | 1.00 | 11.36 |
| 100 | 26.4 | 94.4 | 26.4 | 93.9 | 1.62 | 26.3 | 904.8 | 1.00 | 9.03 |
| 150 | 28.5 | 94.4 | 28.5 | 94.4 | 0.00 | 28.5 | 655.8 | 1.00 | 6.49 |
| 200 | 25.0 | 94.4 | 25.0 | 94.4 | 0.00 | 25.0 | 398.8 | 1.00 | 4.25 |
| 250 | 65.8 | 94.4 | 65.8 | 94.4 | 1.62 | 65.6 | 1,803.2 | 1.00 | 9.59 |
| 300 | 1,212.9 | 1,212.9 | 1,212.9 | 94.4 | 1.62 | 1,212.9 | 12,979.5 | 1.00 | 5.45 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.65 | 0.00 | 2.56 |
| 5 | 1.00 | 1.00 | 0.41 | 1.04 |
| 10 | 1.00 | 1.00 | 1.54 | 3.89 |
| 25 | 1.00 | 1.00 | 5.81 | 16.06 |
| 50 | 1.00 | 1.00 | 6.42 | 29.07 |
| 75 | 1.00 | 1.00 | 0.64 | 42.89 |
| 100 | 1.00 | 1.00 | 0.00 | 78.37 |
| 150 | 1.00 | 1.00 | 0.00 | 277.04 |
| 200 | 1.00 | 1.00 | 0.00 | 1,048.92 |
| 250 | 1.00 | 1.00 | 0.00 | 1,697.08 |
| 300 | 1.00 | 1.00 | 0.35 | 288.97 |

## Levy N2, lines persons

x 19.9; paths 600; refund unpaid in 23.0% of paths; political failure in 49.3%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 47).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 52.2% | 2.8% | 103 (2 to 160) | 8.2 |
| L tops S up, after S has first filled | 100.0% | 17.3% | 15 (5 to 32) | 51.2 |
| S empty at the refunds (L backstop at work) | 51.8% | 0.5% | 92 (50 to 153) | 1.6 |
| L pays a refund | 38.0% | 0.2% | 78 (45 to 127) | 0.7 |
| L below L*, after L has first filled | 53.7% | 27.0% | 86 (3 to 145) | 79.4 |
| S below S* at the year end, all years (includes the fill) | 94.3% | 3.3% | 1 (1 to 2) | 9.9 |
| L below L*, all years (includes the fill) | 100.0% | 28.1% | 1 (1 to 2) | 84.3 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 256.1 | 12122.6 |
| largest top-up in a year, multiple of S* | 0.88 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 1.3 | 13.7 |
| largest shortfall of S below S*, multiple of S* | 0.08 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 5.92 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 3.6 |
| 5 | 2,391 | 50.0 | 5.78 | 5.11 | n/a | n/a | 2.2 | 0.44 | 5.7 |
| 10 | 2,584 | 50.0 | 5.89 | 5.14 | n/a | n/a | 1.8 | 0.36 | 7.2 |
| 25 | 3,265 | 60.0 | 6.39 | 5.77 | 2.00 | 1.57 | 1.6 | 0.34 | 7.1 |
| 50 | 4,820 | 70.0 | 8.05 | 7.41 | 2.75 | 1.57 | 2.1 | 0.36 | 6.0 |
| 75 | 7,116 | 80.0 | 10.82 | 10.44 | 2.84 | 1.57 | 10.3 | 0.87 | 8.0 |
| 100 | 10,505 | 100.0 | 14.88 | 14.88 | 2.90 | 1.57 | 2.6 | 0.15 | 8.7 |
| 150 | 22,895 | 100.0 | 35.02 | 35.02 | 3.56 | 1.57 | 14.7 | 0.40 | 9.5 |
| 200 | 49,900 | 100.0 | 89.79 | 89.79 | 3.45 | 1.57 | 0.0 | 0.00 | 6.9 |
| 250 | 108,760 | 100.0 | 234.31 | 234.31 | 3.42 | 1.57 | 0.1 | 0.00 | 22.3 |
| 300 | 237,040 | 100.0 | 594.88 | 594.88 | 3.53 | 1.57 | 2,230.4 | 3.62 | 489.4 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10.8 | 10.8 | 10.8 | 0.0 | 0.16 | 4.1 | 0.0 | 0.37 | 0.00 |
| 5 | 17.2 | 17.2 | 17.2 | 0.0 | n/a | 17.2 | 13.5 | 1.00 | 0.83 |
| 10 | 21.5 | 21.5 | 21.5 | 0.1 | n/a | 21.5 | 53.0 | 1.00 | 2.38 |
| 25 | 21.2 | 21.2 | 21.2 | 4.2 | 0.77 | 21.2 | 205.1 | 1.00 | 8.93 |
| 50 | 18.1 | 32.7 | 18.1 | 27.1 | 1.39 | 18.1 | 510.7 | 1.00 | 17.94 |
| 75 | 23.9 | 59.2 | 23.9 | 54.3 | 1.39 | 23.9 | 768.6 | 1.00 | 13.52 |
| 100 | 26.0 | 87.1 | 26.0 | 81.5 | 1.39 | 26.0 | 1,078.4 | 1.00 | 11.32 |
| 150 | 28.4 | 94.4 | 28.4 | 94.4 | 0.00 | 28.4 | 1,287.2 | 1.00 | 12.30 |
| 200 | 20.8 | 94.4 | 20.8 | 94.4 | 0.00 | 20.8 | 2,090.3 | 1.00 | 19.60 |
| 250 | 67.0 | 94.4 | 67.0 | 94.4 | 1.39 | 67.0 | 4,759.4 | 1.00 | 35.97 |
| 300 | 1,468.3 | 1,468.3 | 1,468.3 | 94.4 | 1.39 | 1,468.3 | 23,208.0 | 1.00 | 18.57 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 1.00 | 0.00 | 2.90 |
| 5 | 1.00 | 1.00 | 0.42 | 1.05 |
| 10 | 1.00 | 1.00 | 1.57 | 3.66 |
| 25 | 1.00 | 1.00 | 5.95 | 14.76 |
| 50 | 1.00 | 1.00 | 7.67 | 31.45 |
| 75 | 1.00 | 1.00 | 1.31 | 49.05 |
| 100 | 1.00 | 1.00 | 0.00 | 80.77 |
| 150 | 1.00 | 1.00 | 0.00 | 285.76 |
| 200 | 1.00 | 1.00 | 0.00 | 1,061.45 |
| 250 | 1.00 | 1.00 | 0.00 | 1,624.42 |
| 300 | 1.00 | 1.00 | 0.45 | 253.21 |

## Levy N2, lines cohort

x 19.9; paths 600; refund unpaid in 24.0% of paths; political failure in 51.3%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 47).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 53.8% | 3.0% | 103 (67 to 175) | 8.9 |
| L tops S up, after S has first filled | 100.0% | 17.0% | 13 (5 to 31) | 50.6 |
| S empty at the refunds (L backstop at work) | 51.7% | 0.5% | 91 (48 to 144) | 1.6 |
| L pays a refund | 37.3% | 0.2% | 75 (42 to 124) | 0.6 |
| L below L*, after L has first filled | 54.3% | 29.3% | 87 (7 to 149) | 86.0 |
| S below S* at the year end, all years (includes the fill) | 94.5% | 3.5% | 1 (1 to 2) | 10.6 |
| L below L*, all years (includes the fill) | 100.0% | 30.4% | 1 (1 to 2) | 91.1 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 178.0 | 10515.7 |
| largest top-up in a year, multiple of S* | 0.87 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 1.9 | 12.5 |
| largest shortfall of S below S*, multiple of S* | 0.13 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 5.58 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 3.6 |
| 5 | 2,391 | 50.0 | 5.72 | 5.10 | n/a | n/a | 2.2 | 0.44 | 5.7 |
| 10 | 2,584 | 50.0 | 5.75 | 5.09 | n/a | n/a | 1.8 | 0.36 | 7.1 |
| 25 | 3,265 | 60.0 | 6.06 | 5.65 | 1.82 | 1.57 | 1.6 | 0.34 | 6.8 |
| 50 | 4,820 | 61.0 | 7.40 | 6.94 | 2.62 | 1.57 | 1.9 | 0.35 | 5.8 |
| 75 | 7,116 | 70.0 | 9.50 | 9.12 | 2.71 | 1.57 | 9.2 | 0.89 | 7.4 |
| 100 | 10,505 | 80.0 | 12.87 | 12.65 | 2.81 | 1.57 | 2.3 | 0.14 | 7.8 |
| 150 | 22,895 | 90.0 | 29.86 | 29.77 | 3.56 | 1.57 | 12.4 | 0.41 | 8.5 |
| 200 | 49,900 | 90.0 | 76.72 | 76.47 | 3.44 | 1.57 | 0.6 | 0.00 | 7.3 |
| 250 | 108,760 | 100.0 | 201.57 | 201.57 | 3.41 | 1.57 | 0.3 | 0.00 | 20.7 |
| 300 | 237,040 | 100.0 | 500.84 | 500.84 | 3.54 | 1.57 | 1,877.5 | 3.62 | 403.4 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 10.8 | 10.8 | 10.8 | 0.0 | 0.16 | 4.1 | 0.0 | 0.37 | 0.00 |
| 5 | 17.0 | 17.0 | 17.0 | 0.0 | n/a | 17.0 | 13.1 | 1.00 | 0.83 |
| 10 | 21.2 | 21.2 | 21.2 | 0.1 | n/a | 21.2 | 51.4 | 1.00 | 2.39 |
| 25 | 20.5 | 20.5 | 20.5 | 4.2 | 1.17 | 20.5 | 197.5 | 1.00 | 8.97 |
| 50 | 17.3 | 31.3 | 17.3 | 25.7 | 1.39 | 17.3 | 474.7 | 1.00 | 18.19 |
| 75 | 22.3 | 59.2 | 22.3 | 53.6 | 1.39 | 22.3 | 708.6 | 1.00 | 13.11 |
| 100 | 23.3 | 86.3 | 23.3 | 79.4 | 1.39 | 23.3 | 984.5 | 1.00 | 11.02 |
| 150 | 25.5 | 94.4 | 25.5 | 94.4 | 0.00 | 25.5 | 916.2 | 1.00 | 9.07 |
| 200 | 21.8 | 94.4 | 21.8 | 94.4 | 0.00 | 21.8 | 611.1 | 1.00 | 8.61 |
| 250 | 62.2 | 94.4 | 62.2 | 94.4 | 1.39 | 62.1 | 2,061.4 | 1.00 | 11.87 |
| 300 | 1,210.3 | 1,210.3 | 1,210.3 | 94.4 | 1.39 | 1,210.3 | 12,546.5 | 1.00 | 6.03 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.66 | 0.00 | 2.97 |
| 5 | 1.00 | 1.00 | 0.39 | 1.05 |
| 10 | 1.00 | 1.00 | 1.54 | 3.67 |
| 25 | 1.00 | 1.00 | 5.93 | 15.13 |
| 50 | 1.00 | 1.00 | 7.76 | 31.28 |
| 75 | 1.00 | 1.00 | 1.13 | 47.02 |
| 100 | 1.00 | 1.00 | 0.00 | 76.01 |
| 150 | 1.00 | 1.00 | 0.00 | 259.29 |
| 200 | 1.00 | 1.00 | 0.00 | 972.93 |
| 250 | 1.00 | 1.00 | 0.00 | 1,605.60 |
| 300 | 1.00 | 1.00 | 0.38 | 273.34 |

## Levy N1, lines persons

x 18.6; paths 600; refund unpaid in 28.8% of paths; political failure in 53.5%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 49).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 55.3% | 3.3% | 100 (2 to 160) | 9.7 |
| L tops S up, after S has first filled | 100.0% | 16.2% | 13 (5 to 31) | 48.1 |
| S empty at the refunds (L backstop at work) | 56.8% | 0.7% | 90 (48 to 142) | 2.2 |
| L pays a refund | 42.3% | 0.2% | 76 (45 to 128) | 0.7 |
| L below L*, after L has first filled | 57.5% | 29.0% | 84 (3 to 143) | 85.2 |
| S below S* at the year end, all years (includes the fill) | 95.0% | 3.8% | 1 (1 to 2) | 11.4 |
| L below L*, all years (includes the fill) | 100.0% | 30.1% | 1 (1 to 2) | 90.2 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 160.1 | 10414.9 |
| largest top-up in a year, multiple of S* | 0.89 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 2.8 | 13.8 |
| largest shortfall of S below S*, multiple of S* | 0.17 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 6.55 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 2.9 |
| 5 | 2,391 | 50.0 | 5.78 | 5.11 | n/a | n/a | 2.2 | 0.44 | 4.8 |
| 10 | 2,584 | 50.0 | 5.89 | 5.14 | n/a | n/a | 1.8 | 0.36 | 6.3 |
| 25 | 3,265 | 60.0 | 6.39 | 5.77 | 2.00 | 1.57 | 1.6 | 0.34 | 6.1 |
| 50 | 4,820 | 70.0 | 8.05 | 7.41 | 2.75 | 1.57 | 2.1 | 0.36 | 5.0 |
| 75 | 7,116 | 80.0 | 10.82 | 10.44 | 2.84 | 1.57 | 10.3 | 0.87 | 7.2 |
| 100 | 10,505 | 100.0 | 14.88 | 14.88 | 2.90 | 1.57 | 2.6 | 0.15 | 7.8 |
| 150 | 22,895 | 100.0 | 35.02 | 35.02 | 3.56 | 1.57 | 14.7 | 0.40 | 8.3 |
| 200 | 49,900 | 100.0 | 89.79 | 89.79 | 3.45 | 1.57 | 0.0 | 0.00 | 6.1 |
| 250 | 108,760 | 100.0 | 234.31 | 234.31 | 3.42 | 1.57 | 0.1 | 0.00 | 21.2 |
| 300 | 237,040 | 100.0 | 594.88 | 594.88 | 3.53 | 1.57 | 2,230.4 | 3.62 | 489.1 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8.6 | 8.6 | 8.6 | 0.0 | 0.15 | 3.4 | 0.0 | 0.38 | 0.00 |
| 5 | 14.5 | 14.5 | 14.5 | 0.0 | n/a | 14.5 | 11.2 | 1.00 | 0.84 |
| 10 | 18.8 | 18.8 | 18.8 | 0.1 | n/a | 18.8 | 44.6 | 1.00 | 2.34 |
| 25 | 18.3 | 18.3 | 18.3 | 3.9 | 0.43 | 18.3 | 173.2 | 1.00 | 8.59 |
| 50 | 15.0 | 28.4 | 15.0 | 24.3 | 1.30 | 15.0 | 423.6 | 1.00 | 17.46 |
| 75 | 21.5 | 54.3 | 21.5 | 49.1 | 1.30 | 21.5 | 624.5 | 1.00 | 12.10 |
| 100 | 23.5 | 80.4 | 23.5 | 73.8 | 1.30 | 23.4 | 822.6 | 1.00 | 9.55 |
| 150 | 24.8 | 94.4 | 24.8 | 94.4 | 0.00 | 24.8 | 625.4 | 1.00 | 6.13 |
| 200 | 18.3 | 94.4 | 18.3 | 94.4 | 0.00 | 18.2 | 568.9 | 1.00 | 6.08 |
| 250 | 63.7 | 94.4 | 63.7 | 94.4 | 1.30 | 63.7 | 2,006.0 | 1.00 | 11.74 |
| 300 | 1,467.3 | 1,467.3 | 1,467.3 | 94.4 | 1.30 | 1,467.3 | 12,796.0 | 1.00 | 5.96 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 1.00 | 0.00 | 3.11 |
| 5 | 1.00 | 1.00 | 0.40 | 1.06 |
| 10 | 1.00 | 1.00 | 1.55 | 3.40 |
| 25 | 1.00 | 1.00 | 5.96 | 13.68 |
| 50 | 1.00 | 1.00 | 7.19 | 30.57 |
| 75 | 1.00 | 1.00 | 0.63 | 46.31 |
| 100 | 1.00 | 1.00 | 0.00 | 72.51 |
| 150 | 1.00 | 1.00 | 0.00 | 235.49 |
| 200 | 1.00 | 1.00 | 0.00 | 868.88 |
| 250 | 1.00 | 1.00 | 0.00 | 1,335.27 |
| 300 | 1.00 | 1.00 | 0.47 | 216.89 |

## Levy N1, lines cohort

x 18.6; paths 600; refund unpaid in 28.7% of paths; political failure in 57.0%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 50).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 58.5% | 3.6% | 101 (5 to 172) | 10.5 |
| L tops S up, after S has first filled | 100.0% | 15.8% | 13 (5 to 31) | 46.8 |
| S empty at the refunds (L backstop at work) | 57.2% | 0.7% | 87 (47 to 138) | 2.2 |
| L pays a refund | 42.7% | 0.2% | 75 (42 to 122) | 0.7 |
| L below L*, after L has first filled | 59.0% | 31.9% | 86 (7 to 146) | 93.7 |
| S below S* at the year end, all years (includes the fill) | 95.2% | 4.1% | 1 (1 to 2) | 12.2 |
| L below L*, all years (includes the fill) | 100.0% | 33.0% | 1 (1 to 2) | 98.8 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 126.5 | 8914.1 |
| largest top-up in a year, multiple of S* | 0.87 | 1.00 |
| largest shortfall of S below S* (year end), % of GDP | 3.5 | 12.8 |
| largest shortfall of S below S*, multiple of S* | 0.21 | 1.00 |
| L paid to refunds, total, % of GDP | 0.00 | 6.15 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 2.1 | 0.42 | 2.9 |
| 5 | 2,391 | 50.0 | 5.72 | 5.10 | n/a | n/a | 2.2 | 0.44 | 4.8 |
| 10 | 2,584 | 50.0 | 5.75 | 5.09 | n/a | n/a | 1.8 | 0.36 | 6.1 |
| 25 | 3,265 | 60.0 | 6.06 | 5.65 | 1.82 | 1.57 | 1.6 | 0.34 | 5.9 |
| 50 | 4,820 | 61.0 | 7.40 | 6.94 | 2.62 | 1.57 | 1.9 | 0.35 | 4.7 |
| 75 | 7,116 | 70.0 | 9.50 | 9.12 | 2.71 | 1.57 | 9.2 | 0.89 | 6.6 |
| 100 | 10,505 | 80.0 | 12.87 | 12.65 | 2.81 | 1.57 | 2.3 | 0.14 | 6.9 |
| 150 | 22,895 | 90.0 | 29.86 | 29.77 | 3.56 | 1.57 | 12.4 | 0.41 | 7.5 |
| 200 | 49,900 | 90.0 | 76.72 | 76.47 | 3.44 | 1.57 | 0.6 | 0.00 | 6.2 |
| 250 | 108,760 | 100.0 | 201.57 | 201.57 | 3.41 | 1.57 | 0.3 | 0.00 | 19.5 |
| 300 | 237,040 | 100.0 | 500.84 | 500.84 | 3.54 | 1.57 | 1,877.5 | 3.62 | 402.6 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 8.6 | 8.6 | 8.6 | 0.0 | 0.15 | 3.4 | 0.0 | 0.38 | 0.00 |
| 5 | 14.4 | 14.4 | 14.4 | 0.0 | n/a | 14.4 | 11.1 | 1.00 | 0.84 |
| 10 | 18.4 | 18.4 | 18.4 | 0.1 | n/a | 18.4 | 43.3 | 1.00 | 2.34 |
| 25 | 17.6 | 17.6 | 17.6 | 3.9 | 0.43 | 17.6 | 166.6 | 1.00 | 8.66 |
| 50 | 14.2 | 27.7 | 14.2 | 23.8 | 1.30 | 14.2 | 397.2 | 1.00 | 17.67 |
| 75 | 19.9 | 54.3 | 19.9 | 49.1 | 1.30 | 19.9 | 563.2 | 1.00 | 11.59 |
| 100 | 20.7 | 79.1 | 20.7 | 72.5 | 1.30 | 20.7 | 702.3 | 1.00 | 8.76 |
| 150 | 22.6 | 94.4 | 22.6 | 94.4 | 0.76 | 22.5 | 281.4 | 1.00 | 3.64 |
| 200 | 18.7 | 94.4 | 18.7 | 94.4 | 1.30 | 18.7 | 77.7 | 1.00 | 1.09 |
| 250 | 58.4 | 94.4 | 58.4 | 94.4 | 1.30 | 58.4 | 473.6 | 1.00 | 3.36 |
| 300 | 1,207.8 | 1,207.8 | 1,207.8 | 94.4 | 1.30 | 1,207.8 | 8,339.2 | 1.00 | 2.84 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.66 | 0.00 | 3.17 |
| 5 | 1.00 | 1.00 | 0.37 | 1.06 |
| 10 | 1.00 | 1.00 | 1.51 | 3.44 |
| 25 | 1.00 | 1.00 | 5.92 | 13.92 |
| 50 | 1.00 | 1.00 | 7.15 | 29.66 |
| 75 | 1.00 | 1.00 | 0.42 | 43.36 |
| 100 | 1.00 | 1.00 | 0.00 | 67.40 |
| 150 | 1.00 | 1.00 | 0.00 | 210.35 |
| 200 | 1.00 | 1.00 | 0.00 | 804.36 |
| 250 | 1.00 | 1.00 | 0.00 | 1,285.11 |
| 300 | 1.00 | 1.00 | 0.40 | 221.95 |

## persons against cohort (levy N3): the ratio cohort / persons of the medians

| Year | wealth / GDP | A % GDP | L* % GDP | S* % GDP | L % GDP |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.00 | 1.00 | 1.00 | 1.00 | n/a |
| 5 | 0.99 | 0.99 | 0.99 | 0.99 | 0.98 |
| 10 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 |
| 25 | 0.95 | 0.98 | 0.98 | 0.98 | 0.97 |
| 50 | 0.92 | 0.95 | 1.00 | 0.95 | 0.94 |
| 75 | 0.88 | 0.94 | 1.00 | 0.94 | 0.93 |
| 100 | 0.86 | 0.92 | 1.00 | 0.92 | 0.96 |
| 150 | 0.85 | 0.91 | 1.00 | 0.91 | 0.59 |
| 200 | 0.85 | 1.03 | 1.00 | 1.03 | 0.20 |
| 250 | 0.86 | 0.95 | 1.00 | 0.95 | 0.41 |
| 300 | 0.84 | 0.83 | 0.83 | 0.83 | 0.56 |
