# 340c: fund targets, situation b (commit e1595068, 200 paths by 3 seeds, 300 years, smoke False)

Fixed threshold, the author's point (reserve 0.5%, government pays the running cost for 20 years, carry on, etb). Medians over the pooled paths. The waterfall as run: s 3.0, l 3.0, w 5, a A2, n_param 3.0, o_param 20.0, cap on False.

## Levy N3, lines persons

x 46.9; paths 600; refund unpaid in 0.0% of paths; political failure in 33.5%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 23).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 21.0% | 0.1% | 79 (3 to 247) | 0.4 |
| L tops S up, after S has first filled | 100.0% | 16.6% | 26 (10 to 55) | 49.2 |
| S empty at the refunds (L backstop at work) | 5.5% | 0.0% | 65 (42 to 98) | 0.1 |
| L pays a refund | 5.5% | 0.0% | 65 (42 to 98) | 0.1 |
| L below L*, after L has first filled | 44.2% | 5.9% | 50 (36 to 96) | 17.5 |
| S below S* at the year end, all years (includes the fill) | 99.3% | 0.8% | 1 (1 to 1) | 2.5 |
| L below L*, all years (includes the fill) | 100.0% | 7.6% | 1 (1 to 1) | 22.8 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 2514.3 | 28877.0 |
| largest top-up in a year, multiple of S* | 0.70 | 0.91 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 4.2 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.11 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 6.7 |
| 5 | 2,391 | 50.0 | 6.32 | 5.89 | n/a | n/a | 5.0 | 0.86 | 9.1 |
| 10 | 2,584 | 60.0 | 7.13 | 6.58 | n/a | n/a | 4.8 | 0.76 | 11.5 |
| 25 | 3,265 | 70.0 | 10.06 | 9.48 | 3.80 | 1.57 | 6.1 | 0.69 | 14.6 |
| 50 | 4,820 | 100.0 | 16.96 | 16.96 | 3.77 | 1.57 | 10.9 | 0.67 | 18.3 |
| 75 | 7,116 | 100.0 | 26.87 | 26.87 | 3.54 | 1.57 | 46.0 | 1.75 | 28.3 |
| 100 | 10,505 | 100.0 | 41.26 | 41.26 | 3.46 | 1.57 | 1.4 | 0.04 | 25.7 |
| 150 | 22,895 | 100.0 | 138.51 | 138.51 | 4.12 | 1.57 | 60.5 | 0.34 | 26.4 |
| 200 | 49,900 | 100.0 | 517.20 | 517.20 | 4.01 | 1.57 | 0.0 | 0.00 | 25.1 |
| 250 | 108,760 | 100.0 | 1,745.95 | 1,745.95 | 4.04 | 1.57 | 0.1 | 0.00 | 169.0 |
| 300 | 237,040 | 100.0 | 5,862.25 | 5,862.25 | 4.14 | 1.57 | 25,170.0 | 4.10 | 5,339.6 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20.2 | 20.2 | 20.2 | 0.0 | 0.38 | 7.3 | 0.0 | 0.36 | 0.00 |
| 5 | 27.3 | 27.3 | 27.3 | 0.0 | n/a | 27.3 | 21.9 | 1.00 | 0.84 |
| 10 | 34.4 | 34.4 | 34.4 | 0.3 | n/a | 34.4 | 86.5 | 1.00 | 2.47 |
| 25 | 43.8 | 43.9 | 43.8 | 27.6 | 3.29 | 43.8 | 316.6 | 1.00 | 6.82 |
| 50 | 54.8 | 94.4 | 54.8 | 94.4 | 0.00 | 54.8 | 514.6 | 1.00 | 5.17 |
| 75 | 84.8 | 94.4 | 84.8 | 94.4 | 0.00 | 84.8 | 860.0 | 1.00 | 7.05 |
| 100 | 77.0 | 94.4 | 77.0 | 94.4 | 0.00 | 76.9 | 1,840.5 | 1.00 | 14.90 |
| 150 | 79.2 | 94.4 | 79.2 | 94.4 | 0.00 | 79.2 | 6,517.7 | 1.00 | 60.95 |
| 200 | 75.3 | 94.4 | 75.3 | 94.4 | 0.00 | 75.3 | 26,358.5 | 1.00 | 206.79 |
| 250 | 506.9 | 506.9 | 506.9 | 94.4 | 0.00 | 506.9 | 111,875.0 | 1.00 | 178.97 |
| 300 | 16,019.0 | 16,019.0 | 16,019.0 | 94.4 | n/a | 16,019.0 | 445,145.0 | 1.00 | 29.01 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.47 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.58 | 1.05 |
| 10 | 1.00 | 1.00 | 1.71 | 3.49 |
| 25 | 1.00 | 1.00 | 3.85 | 10.72 |
| 50 | 1.00 | 1.00 | 0.43 | 17.74 |
| 75 | 1.00 | 1.00 | 0.07 | 47.88 |
| 100 | 1.00 | 1.00 | 0.83 | 112.80 |
| 150 | 1.00 | 1.00 | 6.76 | 320.93 |
| 200 | 1.00 | 1.00 | 25.25 | 851.10 |
| 250 | 1.00 | 1.00 | 31.17 | 673.55 |
| 300 | 1.00 | 1.00 | 9.17 | 64.08 |

## Levy N3, lines cohort

x 46.9; paths 600; refund unpaid in 1.3% of paths; political failure in 40.8%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 23).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 31.8% | 0.3% | 84 (53 to 229) | 1.0 |
| L tops S up, after S has first filled | 100.0% | 15.6% | 25 (8 to 52) | 46.4 |
| S empty at the refunds (L backstop at work) | 8.7% | 0.0% | 70 (43 to 123) | 0.1 |
| L pays a refund | 7.5% | 0.0% | 68 (42 to 121) | 0.1 |
| L below L*, after L has first filled | 49.3% | 9.6% | 50 (36 to 112) | 28.3 |
| S below S* at the year end, all years (includes the fill) | 98.7% | 1.0% | 1 (1 to 1) | 3.0 |
| L below L*, all years (includes the fill) | 100.0% | 11.2% | 1 (1 to 1) | 33.6 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 1744.3 | 23859.1 |
| largest top-up in a year, multiple of S* | 0.67 | 0.92 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 9.8 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.23 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 6.7 |
| 5 | 2,391 | 50.0 | 6.24 | 5.78 | n/a | n/a | 5.0 | 0.86 | 9.0 |
| 10 | 2,584 | 60.0 | 6.94 | 6.51 | n/a | n/a | 4.7 | 0.76 | 11.4 |
| 25 | 3,265 | 70.0 | 9.51 | 9.21 | 3.60 | 1.57 | 5.8 | 0.70 | 14.1 |
| 50 | 4,820 | 80.0 | 15.45 | 15.24 | 3.66 | 1.57 | 10.1 | 0.69 | 17.1 |
| 75 | 7,116 | 80.0 | 23.62 | 23.40 | 3.45 | 1.57 | 41.7 | 1.76 | 25.7 |
| 100 | 10,505 | 90.0 | 34.99 | 34.88 | 3.31 | 1.57 | 2.8 | 0.07 | 23.6 |
| 150 | 22,895 | 100.0 | 116.25 | 116.25 | 4.01 | 1.57 | 52.4 | 0.37 | 23.6 |
| 200 | 49,900 | 100.0 | 405.12 | 405.12 | 3.97 | 1.57 | 0.0 | 0.00 | 21.6 |
| 250 | 108,760 | 100.0 | 1,422.95 | 1,422.95 | 4.01 | 1.57 | 0.1 | 0.00 | 140.0 |
| 300 | 237,040 | 100.0 | 4,518.25 | 4,518.25 | 4.14 | 1.57 | 19,215.0 | 4.08 | 4,230.2 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20.2 | 20.2 | 20.2 | 0.0 | 0.38 | 7.2 | 0.0 | 0.36 | 0.00 |
| 5 | 27.1 | 27.1 | 27.1 | 0.0 | n/a | 27.1 | 21.7 | 1.00 | 0.83 |
| 10 | 34.1 | 34.1 | 34.1 | 0.3 | n/a | 34.1 | 85.0 | 1.00 | 2.47 |
| 25 | 42.3 | 42.3 | 42.3 | 27.6 | 3.29 | 42.3 | 306.0 | 1.00 | 6.77 |
| 50 | 51.4 | 94.4 | 51.4 | 94.4 | 0.00 | 51.4 | 445.4 | 1.00 | 4.79 |
| 75 | 77.2 | 94.4 | 77.2 | 94.4 | 0.00 | 77.2 | 676.8 | 1.00 | 5.83 |
| 100 | 70.7 | 94.4 | 70.7 | 94.4 | 0.00 | 70.7 | 1,373.1 | 1.00 | 11.50 |
| 150 | 70.8 | 94.4 | 70.8 | 94.4 | 0.00 | 70.8 | 4,556.1 | 1.00 | 43.68 |
| 200 | 64.8 | 94.4 | 64.8 | 94.4 | 0.00 | 64.8 | 18,595.5 | 1.00 | 153.39 |
| 250 | 420.0 | 420.0 | 420.0 | 94.4 | 0.00 | 420.0 | 78,607.5 | 1.00 | 147.34 |
| 300 | 12,690.5 | 12,690.5 | 12,690.5 | 94.4 | 31.46 | 12,690.5 | 302,000.0 | 1.00 | 26.64 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.44 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.56 | 1.05 |
| 10 | 1.00 | 1.00 | 1.69 | 3.51 |
| 25 | 1.00 | 1.00 | 3.82 | 10.84 |
| 50 | 1.00 | 1.00 | 0.28 | 17.24 |
| 75 | 1.00 | 1.00 | 0.00 | 44.33 |
| 100 | 1.00 | 1.00 | 0.35 | 103.36 |
| 150 | 1.00 | 1.00 | 2.60 | 294.32 |
| 200 | 1.00 | 1.00 | 3.16 | 800.55 |
| 250 | 1.00 | 1.00 | 9.63 | 647.12 |
| 300 | 1.00 | 1.00 | 3.56 | 64.31 |

## Levy N2, lines persons

x 44.1; paths 600; refund unpaid in 0.0% of paths; political failure in 35.2%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 24).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 24.8% | 0.2% | 82 (38 to 268) | 0.6 |
| L tops S up, after S has first filled | 100.0% | 16.0% | 26 (10 to 55) | 47.6 |
| S empty at the refunds (L backstop at work) | 6.0% | 0.0% | 66 (42 to 98) | 0.1 |
| L pays a refund | 6.0% | 0.0% | 66 (42 to 98) | 0.1 |
| L below L*, after L has first filled | 45.5% | 6.8% | 51 (37 to 100) | 19.8 |
| S below S* at the year end, all years (includes the fill) | 99.3% | 0.9% | 1 (1 to 1) | 2.6 |
| L below L*, all years (includes the fill) | 100.0% | 8.4% | 1 (1 to 1) | 25.1 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 2210.1 | 26412.4 |
| largest top-up in a year, multiple of S* | 0.69 | 0.92 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 5.5 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.14 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 6.0 |
| 5 | 2,391 | 50.0 | 6.32 | 5.89 | n/a | n/a | 5.0 | 0.86 | 8.2 |
| 10 | 2,584 | 60.0 | 7.13 | 6.58 | n/a | n/a | 4.8 | 0.76 | 10.6 |
| 25 | 3,265 | 70.0 | 10.06 | 9.48 | 3.80 | 1.57 | 6.1 | 0.69 | 13.7 |
| 50 | 4,820 | 100.0 | 16.96 | 16.96 | 3.77 | 1.57 | 10.9 | 0.67 | 17.3 |
| 75 | 7,116 | 100.0 | 26.87 | 26.87 | 3.54 | 1.57 | 46.0 | 1.75 | 27.1 |
| 100 | 10,505 | 100.0 | 41.26 | 41.26 | 3.46 | 1.57 | 1.4 | 0.04 | 24.9 |
| 150 | 22,895 | 100.0 | 138.51 | 138.51 | 4.12 | 1.57 | 60.5 | 0.34 | 25.5 |
| 200 | 49,900 | 100.0 | 517.20 | 517.20 | 4.01 | 1.57 | 0.0 | 0.00 | 24.0 |
| 250 | 108,760 | 100.0 | 1,745.95 | 1,745.95 | 4.04 | 1.57 | 0.1 | 0.00 | 168.4 |
| 300 | 237,040 | 100.0 | 5,862.25 | 5,862.25 | 4.14 | 1.57 | 25,170.0 | 4.10 | 5,339.1 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 18.0 | 18.0 | 18.0 | 0.0 | 0.36 | 6.5 | 0.0 | 0.36 | 0.00 |
| 5 | 24.6 | 24.6 | 24.6 | 0.0 | n/a | 24.6 | 19.9 | 1.00 | 0.84 |
| 10 | 31.9 | 31.9 | 31.9 | 0.3 | n/a | 31.9 | 78.7 | 1.00 | 2.43 |
| 25 | 41.1 | 41.1 | 41.1 | 24.3 | 3.09 | 41.1 | 293.5 | 1.00 | 6.74 |
| 50 | 52.0 | 94.4 | 52.0 | 94.4 | 0.00 | 52.0 | 467.4 | 1.00 | 4.91 |
| 75 | 81.2 | 94.4 | 81.2 | 94.4 | 0.00 | 81.2 | 771.5 | 1.00 | 6.35 |
| 100 | 74.8 | 94.4 | 74.8 | 94.4 | 0.00 | 74.5 | 1,588.0 | 1.00 | 13.67 |
| 150 | 76.4 | 94.4 | 76.4 | 94.4 | 0.00 | 76.4 | 5,770.9 | 1.00 | 54.04 |
| 200 | 72.0 | 94.4 | 72.0 | 94.4 | 0.00 | 72.0 | 23,403.0 | 1.00 | 183.03 |
| 250 | 505.2 | 505.2 | 505.2 | 94.4 | 0.00 | 505.2 | 101,130.0 | 1.00 | 163.07 |
| 300 | 16,017.0 | 16,017.0 | 16,017.0 | 94.4 | n/a | 16,017.0 | 415,830.0 | 1.00 | 26.79 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.47 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.58 | 1.06 |
| 10 | 1.00 | 1.00 | 1.73 | 3.38 |
| 25 | 1.00 | 1.00 | 3.99 | 10.36 |
| 50 | 1.00 | 1.00 | 0.56 | 17.11 |
| 75 | 1.00 | 1.00 | 0.04 | 45.07 |
| 100 | 1.00 | 1.00 | 0.77 | 104.70 |
| 150 | 1.00 | 1.00 | 5.85 | 295.41 |
| 200 | 1.00 | 1.00 | 16.26 | 778.97 |
| 250 | 1.00 | 1.00 | 23.42 | 619.25 |
| 300 | 1.00 | 1.00 | 6.20 | 59.63 |

## Levy N2, lines cohort

x 44.1; paths 600; refund unpaid in 1.5% of paths; political failure in 43.3%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 24).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 34.5% | 0.4% | 90 (54 to 213) | 1.3 |
| L tops S up, after S has first filled | 100.0% | 14.9% | 25 (9 to 52) | 44.3 |
| S empty at the refunds (L backstop at work) | 9.2% | 0.0% | 72 (42 to 131) | 0.1 |
| L pays a refund | 7.8% | 0.0% | 66 (42 to 120) | 0.1 |
| L below L*, after L has first filled | 51.8% | 10.8% | 51 (37 to 114) | 31.7 |
| S below S* at the year end, all years (includes the fill) | 98.8% | 1.1% | 1 (1 to 1) | 3.3 |
| L below L*, all years (includes the fill) | 100.0% | 12.3% | 1 (1 to 1) | 37.0 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 1546.5 | 19302.9 |
| largest top-up in a year, multiple of S* | 0.66 | 0.92 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 11.7 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.26 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 6.0 |
| 5 | 2,391 | 50.0 | 6.24 | 5.78 | n/a | n/a | 5.0 | 0.86 | 8.1 |
| 10 | 2,584 | 60.0 | 6.94 | 6.51 | n/a | n/a | 4.7 | 0.76 | 10.5 |
| 25 | 3,265 | 70.0 | 9.51 | 9.21 | 3.60 | 1.57 | 5.8 | 0.70 | 13.2 |
| 50 | 4,820 | 80.0 | 15.45 | 15.24 | 3.66 | 1.57 | 10.1 | 0.69 | 16.2 |
| 75 | 7,116 | 80.0 | 23.62 | 23.40 | 3.45 | 1.57 | 41.7 | 1.76 | 24.7 |
| 100 | 10,505 | 90.0 | 34.99 | 34.88 | 3.31 | 1.57 | 2.8 | 0.07 | 22.8 |
| 150 | 22,895 | 100.0 | 116.25 | 116.25 | 4.01 | 1.57 | 52.4 | 0.37 | 22.6 |
| 200 | 49,900 | 100.0 | 405.12 | 405.12 | 3.97 | 1.57 | 0.0 | 0.00 | 20.4 |
| 250 | 108,760 | 100.0 | 1,422.95 | 1,422.95 | 4.01 | 1.57 | 0.1 | 0.00 | 138.8 |
| 300 | 237,040 | 100.0 | 4,518.25 | 4,518.25 | 4.14 | 1.57 | 19,215.0 | 4.08 | 4,229.8 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 18.0 | 18.0 | 18.0 | 0.0 | 0.36 | 6.5 | 0.0 | 0.36 | 0.00 |
| 5 | 24.4 | 24.4 | 24.4 | 0.0 | n/a | 24.4 | 19.6 | 1.00 | 0.84 |
| 10 | 31.4 | 31.4 | 31.4 | 0.3 | n/a | 31.4 | 77.0 | 1.00 | 2.43 |
| 25 | 39.6 | 39.7 | 39.6 | 24.3 | 3.09 | 39.6 | 282.3 | 1.00 | 6.79 |
| 50 | 48.7 | 94.4 | 48.7 | 94.4 | 0.00 | 48.7 | 414.6 | 1.00 | 4.55 |
| 75 | 74.2 | 94.4 | 74.2 | 94.4 | 0.00 | 74.2 | 582.6 | 1.00 | 5.10 |
| 100 | 68.4 | 94.4 | 68.4 | 94.4 | 0.00 | 68.4 | 1,195.8 | 1.00 | 10.59 |
| 150 | 67.7 | 94.4 | 67.7 | 94.4 | 0.00 | 67.7 | 4,021.6 | 1.00 | 35.84 |
| 200 | 61.3 | 94.4 | 61.3 | 94.4 | 0.00 | 61.3 | 15,905.0 | 1.00 | 133.91 |
| 250 | 416.5 | 416.5 | 416.5 | 94.4 | 0.00 | 416.5 | 71,184.5 | 1.00 | 133.49 |
| 300 | 12,689.5 | 12,689.5 | 12,689.5 | 94.4 | 31.46 | 12,689.5 | 259,570.0 | 1.00 | 24.40 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.44 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.56 | 1.06 |
| 10 | 1.00 | 1.00 | 1.72 | 3.40 |
| 25 | 1.00 | 1.00 | 3.91 | 10.52 |
| 50 | 1.00 | 1.00 | 0.31 | 16.40 |
| 75 | 1.00 | 1.00 | 0.00 | 41.30 |
| 100 | 1.00 | 1.00 | 0.31 | 95.48 |
| 150 | 1.00 | 1.00 | 1.28 | 264.23 |
| 200 | 1.00 | 1.00 | 0.22 | 728.93 |
| 250 | 1.00 | 1.00 | 4.51 | 597.26 |
| 300 | 1.00 | 1.00 | 2.57 | 61.03 |

## Levy N1, lines persons

x 39.8; paths 600; refund unpaid in 0.0% of paths; political failure in 33.7%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 26).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 23.8% | 0.2% | 100 (4 to 266) | 0.7 |
| L tops S up, after S has first filled | 100.0% | 16.2% | 25 (10 to 53) | 48.0 |
| S empty at the refunds (L backstop at work) | 6.5% | 0.0% | 66 (42 to 100) | 0.1 |
| L pays a refund | 6.5% | 0.0% | 66 (42 to 100) | 0.1 |
| L below L*, after L has first filled | 44.2% | 6.7% | 56 (40 to 126) | 19.6 |
| S below S* at the year end, all years (includes the fill) | 99.2% | 0.9% | 1 (1 to 1) | 2.7 |
| L below L*, all years (includes the fill) | 100.0% | 8.3% | 1 (1 to 1) | 24.9 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 2150.8 | 23499.9 |
| largest top-up in a year, multiple of S* | 0.70 | 0.92 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 4.3 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.12 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 5.3 |
| 5 | 2,391 | 50.0 | 6.32 | 5.89 | n/a | n/a | 5.0 | 0.86 | 7.3 |
| 10 | 2,584 | 60.0 | 7.13 | 6.58 | n/a | n/a | 4.8 | 0.76 | 9.7 |
| 25 | 3,265 | 70.0 | 10.06 | 9.48 | 3.80 | 1.57 | 6.1 | 0.69 | 12.8 |
| 50 | 4,820 | 100.0 | 16.96 | 16.96 | 3.77 | 1.57 | 10.9 | 0.67 | 16.5 |
| 75 | 7,116 | 100.0 | 26.87 | 26.87 | 3.54 | 1.57 | 46.0 | 1.75 | 26.1 |
| 100 | 10,505 | 100.0 | 41.26 | 41.26 | 3.46 | 1.57 | 1.4 | 0.04 | 24.1 |
| 150 | 22,895 | 100.0 | 138.51 | 138.51 | 4.12 | 1.57 | 60.5 | 0.34 | 24.6 |
| 200 | 49,900 | 100.0 | 517.20 | 517.20 | 4.01 | 1.57 | 0.0 | 0.00 | 23.0 |
| 250 | 108,760 | 100.0 | 1,745.95 | 1,745.95 | 4.04 | 1.57 | 0.1 | 0.00 | 167.8 |
| 300 | 237,040 | 100.0 | 5,862.25 | 5,862.25 | 4.14 | 1.57 | 25,170.0 | 4.10 | 5,338.4 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 15.9 | 15.9 | 15.9 | 0.0 | 0.32 | 5.8 | 0.0 | 0.36 | 0.00 |
| 5 | 21.9 | 21.9 | 21.9 | 0.0 | n/a | 21.9 | 17.8 | 1.00 | 0.84 |
| 10 | 29.1 | 29.1 | 29.1 | 0.2 | n/a | 29.1 | 70.5 | 1.00 | 2.40 |
| 25 | 38.3 | 38.3 | 38.3 | 20.2 | 4.02 | 38.3 | 274.6 | 1.00 | 6.76 |
| 50 | 49.5 | 91.2 | 49.5 | 85.7 | 2.79 | 49.5 | 496.2 | 1.00 | 5.78 |
| 75 | 78.4 | 94.4 | 78.4 | 94.4 | 0.00 | 78.4 | 805.8 | 1.00 | 6.55 |
| 100 | 72.2 | 94.4 | 72.2 | 94.4 | 0.00 | 72.1 | 1,649.8 | 1.00 | 13.81 |
| 150 | 73.8 | 94.4 | 73.8 | 94.4 | 0.00 | 73.8 | 5,521.0 | 1.00 | 52.31 |
| 200 | 69.1 | 94.4 | 69.1 | 94.4 | 0.00 | 69.1 | 21,800.0 | 1.00 | 175.00 |
| 250 | 503.4 | 503.4 | 503.4 | 94.4 | 0.00 | 503.4 | 96,827.0 | 1.00 | 155.44 |
| 300 | 16,015.0 | 16,015.0 | 16,015.0 | 94.4 | n/a | 16,015.0 | 389,995.0 | 1.00 | 25.51 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.47 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.58 | 1.06 |
| 10 | 1.00 | 1.00 | 1.75 | 3.24 |
| 25 | 1.00 | 1.00 | 4.17 | 10.06 |
| 50 | 1.00 | 1.00 | 0.82 | 17.32 |
| 75 | 1.00 | 1.00 | 0.12 | 44.95 |
| 100 | 1.00 | 1.00 | 0.82 | 100.50 |
| 150 | 1.00 | 1.00 | 5.23 | 279.86 |
| 200 | 1.00 | 1.00 | 14.10 | 744.78 |
| 250 | 1.00 | 1.00 | 21.47 | 609.39 |
| 300 | 1.00 | 1.00 | 5.89 | 56.78 |

## Levy N1, lines cohort

x 39.8; paths 600; refund unpaid in 1.5% of paths; political failure in 42.2%; both reserves filled in 100% of paths (median year 6); the six replaced in 100% of paths (median year 26).

**How often S is short** (live years: A above 0; amounts count the years after S first filled)

| Event | paths ever | path-years | first year, median (P10 to P90) | years per path |
|---|---:|---:|---|---:|
| S below S* at the year end, after S has first filled | 32.0% | 0.5% | 90 (55 to 196) | 1.4 |
| L tops S up, after S has first filled | 100.0% | 15.0% | 25 (8 to 52) | 44.4 |
| S empty at the refunds (L backstop at work) | 9.7% | 0.0% | 74 (43 to 133) | 0.1 |
| L pays a refund | 8.2% | 0.0% | 68 (42 to 120) | 0.1 |
| L below L*, after L has first filled | 50.7% | 10.7% | 55 (39 to 126) | 31.4 |
| S below S* at the year end, all years (includes the fill) | 98.7% | 1.1% | 1 (1 to 1) | 3.4 |
| L below L*, all years (includes the fill) | 100.0% | 12.2% | 1 (1 to 1) | 36.7 |

| Amount | median path | P90 path |
|---|---:|---:|
| L's top-ups of S, total over the horizon, % of GDP | 1405.9 | 18309.4 |
| largest top-up in a year, multiple of S* | 0.68 | 0.93 |
| largest shortfall of S below S* (year end), % of GDP | 0.0 | 11.3 |
| largest shortfall of S below S*, multiple of S* | 0.00 | 0.27 |
| L paid to refunds, total, % of GDP | 0.00 | 0.00 |

**The base and the receipts**

| Year | GDP, bn | payers % | all wealth / GDP | payers' wealth / GDP | wealth growth, 10-yr % a year | GDP growth, 10-yr % a year | gross receipts % GDP | receipts / payers' wealth % | A % GDP |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2,246 | 50.0 | 5.65 | 5.06 | n/a | n/a | 4.6 | 0.90 | 5.3 |
| 5 | 2,391 | 50.0 | 6.24 | 5.78 | n/a | n/a | 5.0 | 0.86 | 7.2 |
| 10 | 2,584 | 60.0 | 6.94 | 6.51 | n/a | n/a | 4.7 | 0.76 | 9.6 |
| 25 | 3,265 | 70.0 | 9.51 | 9.21 | 3.60 | 1.57 | 5.8 | 0.70 | 12.4 |
| 50 | 4,820 | 80.0 | 15.45 | 15.24 | 3.66 | 1.57 | 10.1 | 0.69 | 15.2 |
| 75 | 7,116 | 80.0 | 23.62 | 23.40 | 3.45 | 1.57 | 41.7 | 1.76 | 23.7 |
| 100 | 10,505 | 90.0 | 34.99 | 34.88 | 3.31 | 1.57 | 2.8 | 0.07 | 22.0 |
| 150 | 22,895 | 100.0 | 116.25 | 116.25 | 4.01 | 1.57 | 52.4 | 0.37 | 21.7 |
| 200 | 49,900 | 100.0 | 405.12 | 405.12 | 3.97 | 1.57 | 0.0 | 0.00 | 19.3 |
| 250 | 108,760 | 100.0 | 1,422.95 | 1,422.95 | 4.01 | 1.57 | 0.1 | 0.00 | 137.7 |
| 300 | 237,040 | 100.0 | 4,518.25 | 4,518.25 | 4.14 | 1.57 | 19,215.0 | 4.08 | 4,229.4 |

**The targets and the fund**

| Year | S* % GDP | L* % GDP | l A % GDP | n D % GDP | n Delta in L* % GDP (when L* = n(D+Delta)) | S % GDP | L % GDP | S / S* | L / L* |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 15.8 | 15.8 | 15.8 | 0.0 | 0.32 | 5.8 | 0.0 | 0.36 | 0.00 |
| 5 | 21.7 | 21.7 | 21.7 | 0.0 | n/a | 21.7 | 17.5 | 1.00 | 0.84 |
| 10 | 28.7 | 28.7 | 28.7 | 0.2 | n/a | 28.7 | 69.3 | 1.00 | 2.40 |
| 25 | 37.1 | 37.1 | 37.1 | 20.2 | 4.02 | 37.1 | 265.2 | 1.00 | 6.80 |
| 50 | 45.6 | 88.5 | 45.6 | 82.9 | 2.79 | 45.6 | 445.1 | 1.00 | 5.18 |
| 75 | 71.0 | 94.4 | 71.0 | 94.4 | 0.00 | 71.0 | 619.4 | 1.00 | 5.29 |
| 100 | 65.9 | 94.4 | 65.9 | 94.4 | 0.00 | 65.4 | 1,195.4 | 1.00 | 10.54 |
| 150 | 65.2 | 94.4 | 65.2 | 94.4 | 0.00 | 65.2 | 3,949.6 | 1.00 | 34.40 |
| 200 | 57.9 | 94.4 | 57.9 | 94.4 | 0.00 | 57.9 | 14,839.0 | 1.00 | 125.48 |
| 250 | 413.1 | 413.1 | 413.1 | 94.4 | 0.00 | 413.1 | 66,665.0 | 1.00 | 126.59 |
| 300 | 12,688.0 | 12,688.0 | 12,688.0 | 94.4 | 31.46 | 12,688.0 | 251,250.0 | 1.00 | 22.91 |

| Year | S / S* P10 | P90 | L / L* P10 | P90 |
|---:|---:|---:|---:|---:|
| 1 | 0.35 | 0.44 | 0.00 | 0.00 |
| 5 | 1.00 | 1.00 | 0.56 | 1.06 |
| 10 | 1.00 | 1.00 | 1.74 | 3.27 |
| 25 | 1.00 | 1.00 | 4.24 | 10.21 |
| 50 | 1.00 | 1.00 | 0.62 | 16.47 |
| 75 | 1.00 | 1.00 | 0.00 | 40.86 |
| 100 | 1.00 | 1.00 | 0.36 | 89.63 |
| 150 | 1.00 | 1.00 | 0.79 | 249.19 |
| 200 | 1.00 | 1.00 | 0.21 | 700.07 |
| 250 | 1.00 | 1.00 | 3.90 | 574.26 |
| 300 | 1.00 | 1.00 | 2.51 | 58.13 |

## persons against cohort (levy N3): the ratio cohort / persons of the medians

| Year | wealth / GDP | A % GDP | L* % GDP | S* % GDP | L % GDP |
|---:|---:|---:|---:|---:|---:|
| 1 | 1.00 | 1.00 | 1.00 | 1.00 | n/a |
| 5 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 |
| 10 | 0.97 | 0.99 | 0.99 | 0.99 | 0.98 |
| 25 | 0.95 | 0.97 | 0.96 | 0.97 | 0.97 |
| 50 | 0.91 | 0.94 | 1.00 | 0.94 | 0.87 |
| 75 | 0.88 | 0.91 | 1.00 | 0.91 | 0.79 |
| 100 | 0.85 | 0.92 | 1.00 | 0.92 | 0.75 |
| 150 | 0.84 | 0.89 | 1.00 | 0.89 | 0.70 |
| 200 | 0.78 | 0.86 | 1.00 | 0.86 | 0.71 |
| 250 | 0.82 | 0.83 | 0.83 | 0.83 | 0.70 |
| 300 | 0.77 | 0.79 | 0.79 | 0.79 | 0.68 |
