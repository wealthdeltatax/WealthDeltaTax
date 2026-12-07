# 299c: the phased design

Study run: brief 299c, commit `e65c6d37`, stage oat (part 1/1), 200 paths, seed 20261118. 268c council, scenario none unless a crash is named, tranche levy, central schedule, decoupled retirement. Base pace (293c stage-1 boundary at K for net 1%, floored to a tenth): {"a": 18.6, "b": 39.8}. Stated reserve: 5% of GDP (the closing stock S + L). Not reported: the beneficiary bloc and the burden by decile (they read the base at launch and ignore the path: 303c). Retirement is decoupled only.

## Early checks

| check | cells differing |
|---|---:|
| unset (268c core, constant levy, 200 paths) vs unset | 0 |
| fixed (268c core, constant levy, 200 paths) vs unset | 0 |
| degenerate (268c core, constant levy, 200 paths) vs unset | 0 |
| 268c stored D5 row at x 3 (200 paths), largest absolute difference | 0.00e+00 |
| base_a_degenerate_vs_fixed (40 paths) | 0 (fund 0) |
| base_a_seed0_vs_unset (40 paths) | 0 (fund 0) |
| base_a_fixed_setting_vs_unset (40 paths) | 0 (fund 0) |
| base_b_degenerate_vs_fixed (40 paths) | 0 (fund 0) |
| base_b_seed0_vs_unset (40 paths) | 0 (fund 0) |
| base_b_fixed_setting_vs_unset (40 paths) | 0 (fund 0) |

## Situation a

### Fund and refund guarantee

| cell | paths | fund y5 / y10 / y30 (% GDP, median) | years to 5% (median of reached; never) | no unpaid refund or cost yrs 1-5 | by yr 30 | by yr 100 | no unpaid refund alone yrs 1-5 | by yr 30 |
|---|---:|---|---|---:|---:|---:|---:|---:|
| start 10m, N 100, log_linear; end £150k, net levy 0.5%, x 18.6 | 200 | 6.9 / 17.3 / 55.4 | 4.0; 0.0% | 84.0% | 84.0% | 32.5% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 0%, x 18.6 | 200 | 4.5 / 11.6 / 34.4 | 6.0; 0.0% | 82.5% | 82.5% | 24.5% | 95.0% | 95.0% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 10 | 200 | 9.3 / 22.9 / 86.1 | 3.0; 0.0% | 84.0% | 84.0% | 82.0% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 18.6 | 200 | 9.3 / 22.8 / 77.4 | 3.0; 0.0% | 84.0% | 84.0% | 39.5% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 20 | 200 | 9.3 / 22.8 / 75.5 | 3.0; 0.0% | 84.0% | 84.0% | 29.0% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 5 | 200 | 9.3 / 22.9 / 88.3 | 3.0; 0.0% | 84.0% | 84.0% | 84.0% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 2%, x 18.6 | 200 | 14.3 / 33.8 / 121.0 | 3.0; 0.0% | 84.0% | 84.0% | 57.5% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £300k, net levy 1%, x 18.6 | 200 | 9.0 / 22.1 / 79.8 | 3.0; 0.0% | 84.0% | 84.0% | 59.5% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £600k, net levy 1%, x 18.6 | 200 | 8.5 / 21.0 / 77.1 | 3.0; 0.0% | 84.0% | 84.0% | 80.5% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £75k, net levy 1%, x 18.6 | 200 | 9.5 / 24.4 / 81.0 | 3.0; 0.0% | 84.0% | 84.0% | 51.5% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 0.5%, x 18.6 | 200 | 9.9 / 29.3 / 157.6 | 3.0; 0.0% | 84.0% | 84.0% | 52.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 0%, x 18.6 | 200 | 7.7 / 23.7 / 136.8 | 3.0; 0.0% | 82.5% | 82.5% | 48.0% | 95.0% | 95.0% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 10 | 200 | 12.5 / 35.0 / 194.2 | 3.0; 0.0% | 84.0% | 84.0% | 82.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 18.6 | 200 | 12.5 / 35.0 / 180.2 | 3.0; 0.0% | 84.0% | 84.0% | 53.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 20 | 200 | 12.5 / 35.0 / 175.6 | 3.0; 0.0% | 84.0% | 84.0% | 44.5% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 5 | 200 | 12.5 / 35.1 / 200.8 | 3.0; 0.0% | 84.0% | 84.0% | 84.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 2%, x 18.6 | 200 | 17.3 / 46.1 / 223.3 | 2.0; 0.0% | 84.0% | 84.0% | 61.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £300k, net levy 1%, x 18.6 | 200 | 11.2 / 29.1 / 132.0 | 3.0; 0.0% | 84.0% | 84.0% | 42.5% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £600k, net levy 1%, x 18.6 | 200 | 10.4 / 26.4 / 105.3 | 3.0; 0.0% | 84.0% | 84.0% | 43.0% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £75k, net levy 1%, x 18.6 | 200 | 16.2 / 46.5 / 246.1 | 3.0; 0.0% | 84.0% | 84.0% | 69.0% | 98.5% | 98.5% |

### Payers, net WDT receipts and the levy (medians over paths)

| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |
|---|---|---|---|---|
| start 10m, N 100, log_linear; end £150k, net levy 0.5%, x 18.6 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 35.4 / 28.2 / 30.4 | 48.0; 35.0%; 0.15 |
| start 10m, N 100, log_linear; end £150k, net levy 0%, x 18.6 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 0.0 / 0.0 / 0.0 | 69.5; 42.0%; 0.15 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 10 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 52.3 / 43.9 / 46.7 | 75.0; 14.5%; 0.06 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 18.6 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 52.3 / 43.9 / 46.7 | 50.0; 18.0%; 0.15 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 20 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 52.3 / 43.9 / 46.7 | 43.0; 22.0%; 0.17 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 5 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 52.3 / 43.9 / 46.7 | n/a; 100.0%; 0.02 |
| start 10m, N 100, log_linear; end £150k, net levy 2%, x 18.6 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 68.7 / 61.1 / 63.6 | 50.0; 7.0%; 0.15 |
| start 10m, N 100, log_linear; end £300k, net levy 1%, x 18.6 | 0.00 / 0.00 / 0.00 / 0.00 / 70.00 | 0.96 / 0.88 / 13.50 | 54.1 / 45.3 / 51.4 | 61.0; 16.5%; 0.03 |
| start 10m, N 100, log_linear; end £600k, net levy 1%, x 18.6 | 0.00 / 0.00 / 0.00 / 0.00 / 50.00 | 0.86 / 0.87 / 9.83 | 57.0 / 47.5 / 53.0 | 75.0; 14.5%; 0.03 |
| start 10m, N 100, log_linear; end £75k, net levy 1%, x 18.6 | 0.00 / 0.00 / 1.00 / 1.00 / 100.00 | 1.16 / 1.46 / 22.10 | 50.9 / 39.2 / 40.8 | 48.0; 11.5%; 0.20 |
| start 1m, N 20, log_linear; end £150k, net levy 0.5%, x 18.6 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 24.1 / 13.6 / 8.1 | 41.0; 8.5%; 0.27 |
| start 1m, N 20, log_linear; end £150k, net levy 0%, x 18.6 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 0.0 / 0.0 / 0.0 | 42.0; 12.5%; 0.27 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 10 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 38.9 / 24.0 / 15.0 | 71.0; 7.5%; 0.11 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 18.6 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 38.9 / 24.0 / 15.0 | 41.0; 5.0%; 0.27 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 20 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 38.9 / 24.0 / 15.0 | 35.0; 5.5%; 0.34 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 5 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 38.9 / 24.0 / 15.0 | n/a; 100.0%; 0.03 |
| start 1m, N 20, log_linear; end £150k, net levy 2%, x 18.6 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 56.0 / 38.7 / 26.1 | 41.0; 2.5%; 0.30 |
| start 1m, N 20, log_linear; end £300k, net levy 1%, x 18.6 | 1.00 / 1.00 / 1.00 / 40.00 / 70.00 | 1.57 / 4.10 / 9.47 | 43.3 / 31.7 / 20.4 | 40.0; 12.5%; 0.30 |
| start 1m, N 20, log_linear; end £600k, net levy 1%, x 18.6 | 0.00 / 1.00 / 1.00 / 20.00 / 50.00 | 1.34 / 2.77 / 7.67 | 46.8 / 36.0 / 28.1 | 44.0; 12.0%; 0.20 |
| start 1m, N 20, log_linear; end £75k, net levy 1%, x 18.6 | 10.00 / 20.00 / 40.00 / 70.00 / 100.00 | 3.22 / 7.87 / 8.85 | 29.1 / 17.4 / 11.4 | 44.0; 1.5%; 0.27 |

## Situation b

### Fund and refund guarantee

| cell | paths | fund y5 / y10 / y30 (% GDP, median) | years to 5% (median of reached; never) | no unpaid refund or cost yrs 1-5 | by yr 30 | by yr 100 | no unpaid refund alone yrs 1-5 | by yr 30 |
|---|---:|---|---|---:|---:|---:|---:|---:|
| start 10m, N 100, log_linear; end £150k, net levy 0.5%, x 39.8 | 200 | 9.6 / 22.9 / 35.4 | 3.0; 0.0% | 97.5% | 97.5% | 93.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 0%, x 39.8 | 200 | 7.2 / 17.4 / 23.0 | 3.0; 0.0% | 97.5% | 97.5% | 94.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 10 | 200 | 12.2 / 28.7 / 116.8 | 3.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 20 | 200 | 12.2 / 28.7 / 96.8 | 3.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 39.8 | 200 | 12.2 / 28.5 / 50.0 | 3.0; 0.0% | 97.5% | 97.5% | 92.0% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 5 | 200 | 12.2 / 28.8 / 122.3 | 3.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 2%, x 39.8 | 200 | 17.1 / 39.7 / 90.2 | 2.0; 0.0% | 97.5% | 97.5% | 94.0% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £300k, net levy 1%, x 39.8 | 200 | 11.7 / 27.6 / 90.6 | 3.0; 0.0% | 97.5% | 97.5% | 94.0% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £600k, net levy 1%, x 39.8 | 200 | 11.0 / 26.2 / 87.4 | 3.0; 0.0% | 97.5% | 97.5% | 96.5% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £75k, net levy 1%, x 39.8 | 200 | 12.7 / 32.0 / 68.3 | 3.0; 0.0% | 97.5% | 97.5% | 96.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 0.5%, x 39.8 | 200 | 15.2 / 45.5 / 303.1 | 3.0; 0.0% | 97.5% | 97.5% | 91.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 0%, x 39.8 | 200 | 12.8 / 39.9 / 281.1 | 3.0; 0.0% | 97.5% | 97.5% | 91.0% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 10 | 200 | 17.6 / 50.8 / 396.8 | 2.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 20 | 200 | 17.6 / 50.8 / 375.9 | 2.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 39.8 | 200 | 17.6 / 50.7 / 326.8 | 2.0; 0.0% | 97.5% | 97.5% | 93.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 5 | 200 | 17.6 / 50.9 / 401.5 | 2.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 2%, x 39.8 | 200 | 22.5 / 61.7 / 372.1 | 2.0; 0.0% | 97.5% | 97.5% | 95.5% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £300k, net levy 1%, x 39.8 | 200 | 15.3 / 39.3 / 220.6 | 3.0; 0.0% | 97.5% | 97.5% | 91.0% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £600k, net levy 1%, x 39.8 | 200 | 13.9 / 34.8 / 145.8 | 3.0; 0.0% | 97.5% | 97.5% | 94.0% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £75k, net levy 1%, x 39.8 | 200 | 24.2 / 71.2 / 445.1 | 2.0; 0.0% | 97.5% | 97.5% | 89.0% | 99.5% | 99.5% |

### Payers, net WDT receipts and the levy (medians over paths)

| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |
|---|---|---|---|---|
| start 10m, N 100, log_linear; end £150k, net levy 0.5%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 25.7 / 21.9 / 18.2 | 49.0; 0.0%; 0.75 |
| start 10m, N 100, log_linear; end £150k, net levy 0%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 0.0 / 0.0 / 0.0 | 53.0; 0.0%; 0.58 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 10 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 40.9 / 35.9 / 30.9 | 64.0; 0.0%; 0.12 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 20 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 40.9 / 35.9 / 30.9 | 34.0; 0.0%; 0.41 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 40.9 / 35.9 / 30.9 | 23.0; 0.0%; 1.00 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 5 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 40.9 / 35.9 / 30.9 | n/a; 100.0%; 0.04 |
| start 10m, N 100, log_linear; end £150k, net levy 2%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 58.1 / 52.9 / 47.2 | 23.0; 0.0%; 1.00 |
| start 10m, N 100, log_linear; end £300k, net levy 1%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.46 / 1.93 / 170.35 | 42.6 / 36.9 / 37.2 | 33.0; 0.0%; 0.27 |
| start 10m, N 100, log_linear; end £600k, net levy 1%, x 39.8 | 0.00 / 0.00 / 0.00 / 0.00 / 100.00 | 1.34 / 1.38 / 158.88 | 45.3 / 38.6 / 41.6 | 42.0; 0.0%; 0.10 |
| start 10m, N 100, log_linear; end £75k, net levy 1%, x 39.8 | 0.00 / 1.00 / 1.00 / 1.00 / 100.00 | 1.84 / 3.44 / 129.44 | 39.0 / 30.5 / 25.0 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £150k, net levy 0.5%, x 39.8 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 16.3 / 9.0 / 3.7 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £150k, net levy 0%, x 39.8 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 0.0 / 0.0 / 0.0 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 10 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 28.0 / 16.5 / 7.1 | 66.0; 0.0%; 0.11 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 20 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 28.0 / 16.5 / 7.1 | 35.0; 0.0%; 0.34 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 39.8 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 28.0 / 16.5 / 7.1 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 5 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 28.0 / 16.5 / 7.1 | n/a; 100.0%; 0.03 |
| start 1m, N 20, log_linear; end £150k, net levy 2%, x 39.8 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 43.8 / 28.3 / 13.3 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £300k, net levy 1%, x 39.8 | 1.00 / 1.00 / 1.00 / 60.00 / 100.00 | 2.52 / 11.89 / 71.24 | 32.3 / 23.5 / 9.5 | 22.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £600k, net levy 1%, x 39.8 | 0.00 / 1.00 / 1.00 / 40.00 / 100.00 | 2.11 / 8.36 / 89.20 | 35.5 / 27.7 / 13.5 | 22.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £75k, net levy 1%, x 39.8 | 10.00 / 30.00 / 50.00 / 90.00 / 100.00 | 5.43 / 19.36 / 33.22 | 20.3 / 11.7 / 5.6 | 23.0; 0.0%; 1.00 |

Limits: the payer set is a step function of the base lines (14 steps), so cells with different start or N can coincide; the first years of a high start have 0% payers until the threshold passes the first line.
