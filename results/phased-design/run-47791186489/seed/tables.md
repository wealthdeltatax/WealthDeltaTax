# 299c: the phased design

Study run: brief 299c, commit `e65c6d37`, stage seed (part 1/1), 1000 paths, seed 20261118. 268c council, scenario none unless a crash is named, tranche levy, central schedule, decoupled retirement. Base pace (293c stage-1 boundary at K for net 1%, floored to a tenth): {"a": 18.6, "b": 39.8}. Stated reserve: 5% of GDP (the closing stock S + L). Not reported: the beneficiary bloc and the burden by decile (they read the base at launch and ignore the path: 303c). Retirement is decoupled only.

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

## Seed reserve (S3)

Opening short reserve S0 as a percent of year-1 GDP; 1000 paths. Covered = no unpaid refund or cost in years 1 to 5 (`insolvent_year` 0 or above 5). At 1000 paths 99.9% allows 1 uncovered paths. 'refund' and 'cost' are the shares of paths whose first unpaid item in years 1-5 is a refund or a running cost.

### Situation a, fixed

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 79.9% | 2.2% | 19.6% | 24.2 | 2.0 | 0.02 |
| 0.5 | 68.7% | 0.0% | 31.3% | 24.8 | 2.0 | 0.00 |
| 1 | 70.4% | 0.0% | 29.6% | 25.4 | 2.0 | 0.00 |
| 2 | 71.4% | 0.0% | 28.6% | 26.5 | 1.0 | 0.00 |
| 3 | 72.5% | 0.0% | 27.5% | 27.7 | 1.0 | 0.00 |
| 5 | 73.8% | 0.0% | 26.2% | 30.0 | 1.0 | 0.00 |
| 8 | 76.1% | 0.0% | 23.9% | 33.6 | 1.0 | 0.00 |
| 12 | 79.2% | 0.0% | 20.8% | 38.1 | 1.0 | 0.00 |
| 20 | 80.4% | 0.0% | 19.6% | 47.3 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0.5; for 99.9%: 0.5; per-path smallest grid seed P99 0.5, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 8, P99 nan, never covered 3.2%.

### Situation a, w10m_n100_log_linear

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 80.7% | 2.3% | 18.7% | 9.0 | 3.0 | 0.01 |
| 0.5 | 71.5% | 0.0% | 28.5% | 9.6 | 3.0 | 0.00 |
| 1 | 72.8% | 0.0% | 27.2% | 10.1 | 3.0 | 0.00 |
| 2 | 74.4% | 0.0% | 25.6% | 11.3 | 3.0 | 0.00 |
| 3 | 76.2% | 0.0% | 23.8% | 12.5 | 2.0 | 0.00 |
| 5 | 79.8% | 0.0% | 20.2% | 14.8 | 1.0 | 0.00 |
| 8 | 81.1% | 0.0% | 18.9% | 18.1 | 1.0 | 0.00 |
| 12 | 81.0% | 0.0% | 19.0% | 22.6 | 1.0 | 0.00 |
| 20 | 79.8% | 0.0% | 20.2% | 31.7 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0.5; for 99.9%: 0.5; per-path smallest grid seed P99 0.5, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 3, P99 nan, never covered 2.9%.

### Situation a, w1m_n20_log_linear

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 80.5% | 2.4% | 18.8% | 12.1 | 3.0 | 0.01 |
| 0.5 | 70.9% | 0.0% | 29.1% | 12.7 | 3.0 | 0.00 |
| 1 | 72.3% | 0.0% | 27.7% | 13.3 | 3.0 | 0.00 |
| 2 | 73.5% | 0.0% | 26.5% | 14.5 | 2.0 | 0.00 |
| 3 | 75.2% | 0.0% | 24.8% | 15.6 | 2.0 | 0.00 |
| 5 | 78.0% | 0.0% | 22.0% | 18.0 | 1.0 | 0.00 |
| 8 | 81.0% | 0.0% | 19.0% | 21.4 | 1.0 | 0.00 |
| 12 | 81.1% | 0.0% | 18.9% | 25.7 | 1.0 | 0.00 |
| 20 | 80.2% | 0.0% | 19.8% | 34.9 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0.5; for 99.9%: 0.5; per-path smallest grid seed P99 0.5, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 3, P99 nan, never covered 3.0%.

### Situation b, fixed

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 95.5% | 0.2% | 4.4% | 38.3 | 1.0 | 0.00 |
| 0.5 | 93.4% | 0.0% | 6.6% | 38.9 | 1.0 | 0.00 |
| 1 | 93.9% | 0.0% | 6.1% | 39.5 | 1.0 | 0.00 |
| 2 | 94.5% | 0.0% | 5.5% | 40.6 | 1.0 | 0.00 |
| 3 | 94.7% | 0.0% | 5.3% | 41.7 | 1.0 | 0.00 |
| 5 | 95.0% | 0.0% | 5.0% | 44.0 | 1.0 | 0.00 |
| 8 | 95.6% | 0.0% | 4.4% | 47.5 | 1.0 | 0.00 |
| 12 | 96.0% | 0.0% | 4.0% | 52.1 | 1.0 | 0.00 |
| 20 | 96.7% | 0.0% | 3.3% | 61.3 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0; for 99.9%: 0.5; per-path smallest grid seed P99 0, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 0, P99 12, never covered 0.1%.

### Situation b, w10m_n100_log_linear

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 96.0% | 0.1% | 4.0% | 11.8 | 3.0 | 0.00 |
| 0.5 | 94.6% | 0.0% | 5.4% | 12.4 | 3.0 | 0.00 |
| 1 | 94.9% | 0.0% | 5.1% | 13.0 | 3.0 | 0.00 |
| 2 | 95.5% | 0.0% | 4.5% | 14.2 | 2.0 | 0.00 |
| 3 | 96.2% | 0.0% | 3.8% | 15.3 | 2.0 | 0.00 |
| 5 | 96.8% | 0.0% | 3.2% | 17.6 | 1.0 | 0.00 |
| 8 | 97.2% | 0.0% | 2.8% | 20.9 | 1.0 | 0.00 |
| 12 | 96.9% | 0.0% | 3.1% | 25.2 | 1.0 | 0.00 |
| 20 | 96.7% | 0.0% | 3.3% | 34.3 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0; for 99.9%: 0; per-path smallest grid seed P99 0, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 0, P99 3.02, never covered 0.0%.

### Situation b, w1m_n20_log_linear

| S0 % GDP | covered | refund unpaid | cost unpaid | fund y5 % GDP (median) | years to reserve (median of reached) | max unpaid y1-5 % GDP (P99) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 95.7% | 0.2% | 4.2% | 17.2 | 3.0 | 0.00 |
| 0.5 | 94.2% | 0.0% | 5.8% | 17.8 | 2.0 | 0.00 |
| 1 | 94.6% | 0.0% | 5.4% | 18.4 | 2.0 | 0.00 |
| 2 | 95.2% | 0.0% | 4.8% | 19.5 | 2.0 | 0.00 |
| 3 | 95.5% | 0.0% | 4.5% | 20.7 | 1.0 | 0.00 |
| 5 | 96.4% | 0.0% | 3.6% | 23.0 | 1.0 | 0.00 |
| 8 | 97.0% | 0.0% | 3.0% | 26.5 | 1.0 | 0.00 |
| 12 | 96.9% | 0.0% | 3.1% | 31.0 | 1.0 | 0.00 |
| 20 | 96.7% | 0.0% | 3.3% | 39.8 | 1.0 | 0.00 |

REFUND ONLY (no unpaid refund in years 1-5; the refund guarantee itself): smallest grid S0 for 99%: 0; for 99.9%: 0.5; per-path smallest grid seed P99 0, never covered 0.0%.

REFUND OR COST (the brief's measure): smallest grid S0 for 99%: not reached by 20; for 99.9%: not reached by 20. Per-path smallest grid seed: median 0, P90 0, P99 5, never covered 0.1%.

Limits: the payer set is a step function of the base lines (14 steps), so cells with different start or N can coincide; the first years of a high start have 0% payers until the threshold passes the first line.
