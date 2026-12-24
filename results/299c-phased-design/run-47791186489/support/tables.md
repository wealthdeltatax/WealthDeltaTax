# 299c: the phased design

Study run: brief 299c, commit `e65c6d37`, stage support (part 1/1), 200 paths, seed 20261118. 268c council, scenario none unless a crash is named, tranche levy, central schedule, decoupled retirement. Base pace (293c stage-1 boundary at K for net 1%, floored to a tenth): {"a": 18.6, "b": 39.8}. Stated reserve: 5% of GDP (the closing stock S + L). Not reported: the beneficiary bloc and the burden by decile (they read the base at launch and ignore the path: 303c). Retirement is decoupled only.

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
| fixed; end £150k, net levy 1%, x 18.6 | 200 | 24.5 / 64.9 / 240.2 | 2.0; 0.0% | 83.0% | 83.0% | 68.0% | 98.5% | 98.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 18.6 | 200 | 9.3 / 22.8 / 77.4 | 3.0; 0.0% | 84.0% | 84.0% | 39.5% | 98.5% | 98.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 18.6 | 200 | 12.5 / 35.0 / 180.2 | 3.0; 0.0% | 84.0% | 84.0% | 53.0% | 98.5% | 98.5% |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 18.6 | 200 | 9.7 / 25.3 / 101.8 | 3.0; 0.0% | 84.0% | 84.0% | 49.5% | 98.5% | 98.5% |

### Payers, net WDT receipts and the levy (medians over paths)

| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |
|---|---|---|---|---|
| fixed; end £150k, net levy 1%, x 18.6 | 50.00 / 50.00 / 50.00 / 60.00 / 100.00 | 4.66 / 5.48 / 9.30 | 18.8 / 13.6 / 14.5 | 46.0; 1.5%; 0.21 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 18.6 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.02 / 1.18 / 17.58 | 52.3 / 43.9 / 46.7 | 50.0; 18.0%; 0.15 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 18.6 | 1.00 / 1.00 / 20.00 / 60.00 / 100.00 | 2.12 / 5.91 / 10.54 | 38.9 / 24.0 / 15.0 | 41.0; 5.0%; 0.27 |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 18.6 | 0.00 / 1.00 / 1.00 / 30.00 / 100.00 | 1.23 / 2.83 / 11.78 | 49.6 / 37.5 / 29.0 | 44.0; 9.0%; 0.20 |

## Situation b

### Fund and refund guarantee

| cell | paths | fund y5 / y10 / y30 (% GDP, median) | years to 5% (median of reached; never) | no unpaid refund or cost yrs 1-5 | by yr 30 | by yr 100 | no unpaid refund alone yrs 1-5 | by yr 30 |
|---|---:|---|---|---:|---:|---:|---:|---:|
| fixed; end £150k, net levy 1%, x 39.8 | 200 | 38.8 / 100.4 / 403.0 | 1.0; 0.0% | 97.5% | 97.5% | 90.0% | 99.5% | 99.5% |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 39.8 | 200 | 12.2 / 28.5 / 50.0 | 3.0; 0.0% | 97.5% | 97.5% | 92.0% | 99.5% | 99.5% |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 39.8 | 200 | 17.6 / 50.7 / 326.8 | 2.0; 0.0% | 97.5% | 97.5% | 93.5% | 99.5% | 99.5% |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 39.8 | 200 | 13.2 / 33.1 / 134.4 | 3.0; 0.0% | 97.5% | 97.5% | 97.5% | 99.5% | 99.5% |

### Payers, net WDT receipts and the levy (medians over paths)

| cell | payers % adults y1 / y5 / y10 / y30 / y100 | net WDT % GDP, decade means 1-10 / 21-30 / 91-100 | levy share of inflow y1-5 / 6-10 / 11-30 (%) | six: median yrs; never; replaced y30 |
|---|---|---|---|---|
| fixed; end £150k, net levy 1%, x 39.8 | 50.00 / 50.00 / 60.00 / 70.00 / 100.00 | 7.85 / 13.40 / 46.92 | 12.8 / 9.3 / 7.3 | 22.0; 0.0%; 1.00 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 39.8 | 0.00 / 0.00 / 0.00 / 1.00 / 100.00 | 1.54 / 2.56 / 159.03 | 40.9 / 35.9 / 30.9 | 23.0; 0.0%; 1.00 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 39.8 | 1.00 / 1.00 / 20.00 / 70.00 / 100.00 | 3.60 / 15.64 / 50.98 | 28.0 / 16.5 / 7.1 | 23.0; 0.0%; 1.00 |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 39.8 | 0.00 / 1.00 / 1.00 / 50.00 / 100.00 | 1.96 / 8.55 / 62.13 | 37.7 / 29.0 / 13.8 | 22.0; 0.0%; 1.00 |

## Beneficiary bloc and transition burden (path-aware, 303c)

Bloc: share of households with a position above zero; half: households saving at least half their old tax bill; payer: share of households in payer lines; burden: share in burden (mean over income deciles); peak: the largest yearly burden of the payer households that are ever in burden, pounds. Medians over paths at the years shown.

### Situation a

| cell | bloc % y1 / y10 / y30 / y60 / y100 | half % y10 / y30 / y60 | payer households % y1 / y10 / y30 | burden % y1 / y10 / y30 | peak burden £ (median) | never in the bloc % (payers) |
|---|---|---|---|---|---:|---:|
| fixed; end £150k, net levy 1%, x 18.6 | 0.0 / 0.0 / 56.0 / 87.2 / 83.6 | 0.0 / 0.0 / 0.0 | 50.0 / 50.0 / 60.0 | 50.0 / 50.0 / 43.6 | 29890.6 | 0.0 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 18.6 | 0.0 / 0.0 / 99.0 / 99.0 / 66.9 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 1.0 | 0.0 / 0.0 / 1.0 | 46709.5 | 0.0 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 18.6 | 0.0 / 0.0 / 62.2 / 87.0 / 82.4 | 0.0 / 0.0 / 0.0 | 1.0 / 20.0 / 60.0 | 1.0 / 20.0 / 37.8 | 33019.9 | 0.0 |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 18.6 | 0.0 / 0.0 / 80.0 / 85.7 / 79.9 | 0.0 / 0.0 / 0.0 | 0.0 / 1.0 / 30.0 | 0.0 / 1.0 / 20.0 | 35733.5 | 0.0 |

### Situation b

| cell | bloc % y1 / y10 / y30 / y60 / y100 | half % y10 / y30 / y60 | payer households % y1 / y10 / y30 | burden % y1 / y10 / y30 | peak burden £ (median) | never in the bloc % (payers) |
|---|---|---|---|---|---:|---:|
| fixed; end £150k, net levy 1%, x 39.8 | 0.0 / 0.0 / 64.0 / 45.8 / 79.5 | 0.0 / 0.0 / 0.0 | 50.0 / 60.0 / 80.0 | 50.0 / 60.0 / 36.1 | 67699.4 | 0.0 |
| start 10m, N 100, log_linear; end £150k, net levy 1%, x 39.8 | 0.0 / 0.0 / 99.0 / 55.0 / 22.9 | 0.0 / 0.0 / 0.0 | 0.0 / 0.0 / 1.0 | 0.0 / 0.0 / 1.0 | 176210.3 | 0.0 |
| start 1m, N 20, log_linear; end £150k, net levy 1%, x 39.8 | 0.0 / 0.0 / 61.9 / 44.0 / 74.9 | 0.0 / 0.0 / 0.0 | 1.0 / 30.0 / 80.0 | 1.0 / 30.0 / 38.1 | 75128.3 | 0.0 |
| start 5m, N 40, log_linear; end £150k, net levy 1%, x 39.8 | 0.0 / 0.0 / 74.2 / 37.9 / 63.7 | 0.0 / 0.0 / 0.0 | 0.0 / 1.0 / 50.0 | 0.0 / 1.0 / 25.8 | 96242.2 | 0.0 |

Limits: the payer set is a step function of the base lines (14 steps), so cells with different start or N can coincide; the first years of a high start have 0% payers until the threshold passes the first line.
