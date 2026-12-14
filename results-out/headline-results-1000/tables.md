# 288c: the headline run: tables

Labels (370c): a completion not reached by the horizon is "not by year 300", not "never"; the failure flags at 1e-9 of GDP are "numerical, not material" (the tiers above 0.01% and 0.1% of GDP are in section 2c).

Run `headline`, brief 288c, commit `fae72ed4`, mode full, 10000 paths in chunks of 1000, 300 years, point seed 20261118; ribbons and cube pooled over seeds [20261118, 20261125, 20261201]. Gaps (lever not merged): {'line_growth': False, 'promise_regime': False}. Cells that failed: {'part 0 arm 1092': "ValueError('the account does not close: dNW minus its flows is [ 0.00000000e+00 -9.76996262e-15  7.10542736e-15 ... -2.76486389e-10\\n -4.94765118e-10 -6.98491931e-09]')", 'part 3 arm 1083': "ValueError('the account does not close: dNW minus its flows is [ 0.00000000e+00 -9.76996262e-15  7.10542736e-15 ... -2.76486389e-10\\n -4.94765118e-10 -6.98491931e-09]')"}. Ribbons are a range across the grid, not a probability.

## Situation a

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 100 | by 150 | by 200 | by 25 | by 300 | by 50 | by 75 | median | P10 | P90 | not by year 300, % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| the six | 61.7 | 98.7 | 99.3 | 0.0 | 99.5 | 0.0 | 5.9 | 95.0 | 78.0 | 120.0 | 0.5 |
| the nine | 0.0 | 0.0 | 13.2 | 0.0 | 85.6 | 0.0 | 0.0 | 223.0 | 196.0 | 255.0 | 14.4 |

Completion time, two counts: **calendar years from launch** (the table above) and years from the start of replacement (the count of 359c and 366c); first replacement year, median: 8.0; started 100.0% of paths.

| | from launch, median | from the start of replacement: median (P10 to P90) | not by year 300, % |
|---|---:|---|---:|
| the six | 95.0 | 87.0 (70.0 to 112.0) | 0.5 |
| the nine | 223.0 | 215.0 (188.0 to 247.0) | 14.4 |

### 2. The three axes of failure

Breach: the replaced revenue not raised above 0.01% of GDP in a year; censored at 300 years. Paths with a breach 15.2%; never in breach 84.8%.

| Severity: maximum gap, % of GDP | under 5 | 5 to 10 | 10 to 20 | 20 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.2 | 1.9 | 7.5 | 5.6 |

| Persistence: years in breach | 1 to 9 | 10 to 49 | 50 to 99 | 100 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.2 | 1.3 | 4.8 | 9.0 |

| Lowest runway from year 50: years (L over the structural gap) | 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |
|---|---:|---:|---:|---:|---:|
| share of all paths % | 82.6 | 1.5 | 0.5 | 0.1 | 15.3 |

Reference point read from `paths.csv` (10000 paths, x 10, levy N1): the same as `axes` of `headline.json`. Among paths with a breach: median first breach year 179, median years in breach 109. The columns for the retired flags in `paths.csv` are numerical diagnostics, not read here.

Breach: the replaced revenue not raised above 0.01% of GDP in a year; censored at 300 years. Paths with a breach 15.2%; never in breach 84.8%.

| Severity: maximum gap, % of GDP | under 5 | 5 to 10 | 10 to 20 | 20 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.2 | 1.9 | 7.5 | 5.6 |

| Persistence: years in breach | 1 to 9 | 10 to 49 | 50 to 99 | 100 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.2 | 1.3 | 4.8 | 9.0 |

| Lowest runway from year 50: years (L over the structural gap) | 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |
|---|---:|---:|---:|---:|---:|
| share of all paths % | 82.6 | 1.5 | 0.5 | 0.1 | 15.3 |



### 2b. The marks: the retired flags are numerical diagnostics (the axes above are the reading)

Paths with an unpaid refund (any year above 1e-9, numerical, not material): 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure (any year above 1e-9 of GDP, numerical, not material; the materiality tiers are in section 2c): 15.8%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.502 | 4.58 | 0.102 | 0.004 | 0.004 |
| 100 | 0.572 | 2.90 | 0.872 | 0.052 | 0.052 |
| 110 | 0.576 | 2.76 | 0.900 | 0.087 | 0.087 |
| 120 | 0.579 | 3.00 | 0.922 | 0.160 | 0.160 |
| 130 | 0.583 | 2.40 | 0.937 | 0.269 | 0.269 |
| 140 | 0.589 | 2.33 | 0.948 | 0.400 | 0.400 |
| 150 | 0.595 | 2.61 | 0.956 | 0.535 | 0.535 |
| 160 | 0.601 | 2.14 | 0.964 | 0.653 | 0.653 |
| 170 | 0.609 | 2.13 | 0.969 | 0.741 | 0.741 |
| 180 | 0.616 | 2.47 | 0.973 | 0.803 | 0.803 |
| 190 | 0.623 | 2.06 | 0.977 | 0.845 | 0.845 |
| 20 | 0.522 | 4.37 | 0.145 | 0.009 | 0.009 |
| 200 | 0.630 | 2.09 | 0.979 | 0.869 | 0.869 |
| 210 | 0.638 | 2.51 | 0.980 | 0.884 | 0.884 |
| 220 | 0.646 | 2.19 | 0.981 | 0.892 | 0.892 |
| 230 | 0.655 | 2.24 | 0.981 | 0.898 | 0.898 |
| 240 | 0.664 | 2.72 | 0.981 | 0.900 | 0.900 |
| 250 | 0.672 | 2.43 | 0.981 | 0.901 | 0.901 |
| 260 | 0.680 | 2.53 | 0.980 | 0.901 | 0.901 |
| 270 | 0.688 | 3.10 | 0.980 | 0.901 | 0.901 |
| 280 | 0.697 | 2.76 | 0.979 | 0.900 | 0.900 |
| 290 | 0.705 | 2.86 | 0.978 | 0.900 | 0.900 |
| 30 | 0.535 | 5.07 | 0.390 | 0.012 | 0.012 |
| 300 | 0.714 | 4.78 | 0.977 | 0.900 | 0.900 |
| 40 | 0.544 | 3.61 | 0.569 | 0.015 | 0.015 |
| 50 | 0.551 | 3.75 | 0.646 | 0.018 | 0.018 |
| 60 | 0.557 | 4.45 | 0.697 | 0.022 | 0.022 |
| 70 | 0.561 | 3.39 | 0.745 | 0.026 | 0.026 |
| 80 | 0.565 | 3.31 | 0.795 | 0.032 | 0.032 |
| 90 | 0.568 | 3.68 | 0.837 | 0.039 | 0.039 |

## Situation b

### 1. Replaced: share of paths by year (%), and time from the start year (years)

| | by 100 | by 150 | by 200 | by 25 | by 300 | by 50 | by 75 | median | P10 | P90 | not by year 300, % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| the six | 99.2 | 100.0 | 100.0 | 0.0 | 100.0 | 0.0 | 33.3 | 78.0 | 72.0 | 89.0 | 0.0 |
| the nine | 0.0 | 0.0 | 65.0 | 0.0 | 100.0 | 0.0 | 0.0 | 195.0 | 180.0 | 217.0 | 0.0 |

Completion time, two counts: **calendar years from launch** (the table above) and years from the start of replacement (the count of 359c and 366c); first replacement year, median: 8.0; started 100.0% of paths.

| | from launch, median | from the start of replacement: median (P10 to P90) | not by year 300, % |
|---|---:|---|---:|
| the six | 78.0 | 71.0 (64.0 to 81.0) | 0.0 |
| the nine | 195.0 | 187.0 (172.0 to 209.0) | 0.0 |

### 2. The three axes of failure

Breach: the replaced revenue not raised above 0.01% of GDP in a year; censored at 300 years. Paths with a breach 0.7%; never in breach 99.3%.

| Severity: maximum gap, % of GDP | under 5 | 5 to 10 | 10 to 20 | 20 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.0 | 0.1 | 0.3 | 0.3 |

| Persistence: years in breach | 1 to 9 | 10 to 49 | 50 to 99 | 100 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.5 | 0.1 | 0.0 | 0.0 |

| Lowest runway from year 50: years (L over the structural gap) | 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |
|---|---:|---:|---:|---:|---:|
| share of all paths % | 93.8 | 2.5 | 1.9 | 0.7 | 1.1 |

Reference point read from `paths.csv` (10000 paths, x 10, levy N1): the same as `axes` of `headline.json`. Among paths with a breach: median first breach year 175, median years in breach 5. The columns for the retired flags in `paths.csv` are numerical diagnostics, not read here.

Breach: the replaced revenue not raised above 0.01% of GDP in a year; censored at 300 years. Paths with a breach 0.7%; never in breach 99.3%.

| Severity: maximum gap, % of GDP | under 5 | 5 to 10 | 10 to 20 | 20 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.0 | 0.1 | 0.3 | 0.3 |

| Persistence: years in breach | 1 to 9 | 10 to 49 | 50 to 99 | 100 or more |
|---|---:|---:|---:|---:|
| share of all paths % | 0.5 | 0.1 | 0.0 | 0.0 |

| Lowest runway from year 50: years (L over the structural gap) | 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |
|---|---:|---:|---:|---:|---:|
| share of all paths % | 93.8 | 2.5 | 1.9 | 0.7 | 1.1 |



### 2b. The marks: the retired flags are numerical diagnostics (the axes above are the reading)

Paths with an unpaid refund (any year above 1e-9, numerical, not material): 0.0%; total to date at the end, median 0.000% of GDP; peak median 0.000, maximum 0.000; paths with political failure (any year above 1e-9 of GDP, numerical, not material; the materiality tiers are in section 2c): 1.0%.

### 3. Payers, net WDT and the bloc by decade (mean over paths)

| decade ending | payers | net WDT % GDP | bloc | half | maj50 |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.521 | 5.86 | 0.051 | 0.001 | 0.001 |
| 100 | 0.767 | 10.89 | 0.746 | 0.081 | 0.081 |
| 110 | 0.785 | 11.26 | 0.772 | 0.172 | 0.172 |
| 120 | 0.800 | 13.51 | 0.795 | 0.312 | 0.312 |
| 130 | 0.810 | 11.53 | 0.815 | 0.443 | 0.443 |
| 140 | 0.815 | 11.72 | 0.833 | 0.546 | 0.546 |
| 150 | 0.820 | 13.92 | 0.850 | 0.626 | 0.626 |
| 160 | 0.825 | 11.51 | 0.868 | 0.687 | 0.687 |
| 170 | 0.831 | 11.47 | 0.882 | 0.733 | 0.733 |
| 180 | 0.837 | 13.52 | 0.895 | 0.772 | 0.772 |
| 190 | 0.844 | 10.91 | 0.909 | 0.805 | 0.805 |
| 20 | 0.578 | 6.17 | 0.071 | 0.003 | 0.003 |
| 200 | 0.851 | 10.76 | 0.917 | 0.827 | 0.827 |
| 210 | 0.860 | 12.68 | 0.923 | 0.842 | 0.842 |
| 220 | 0.868 | 10.17 | 0.929 | 0.855 | 0.855 |
| 230 | 0.878 | 9.94 | 0.934 | 0.864 | 0.864 |
| 240 | 0.887 | 11.69 | 0.938 | 0.872 | 0.872 |
| 250 | 0.893 | 9.26 | 0.943 | 0.881 | 0.881 |
| 260 | 0.897 | 9.00 | 0.946 | 0.888 | 0.888 |
| 270 | 0.900 | 10.57 | 0.950 | 0.896 | 0.896 |
| 280 | 0.903 | 8.32 | 0.954 | 0.902 | 0.902 |
| 290 | 0.906 | 8.05 | 0.958 | 0.909 | 0.909 |
| 30 | 0.610 | 7.86 | 0.388 | 0.004 | 0.004 |
| 300 | 0.908 | 17.07 | 0.961 | 0.916 | 0.916 |
| 40 | 0.639 | 6.57 | 0.496 | 0.007 | 0.007 |
| 50 | 0.671 | 7.55 | 0.504 | 0.011 | 0.011 |
| 60 | 0.702 | 10.05 | 0.551 | 0.016 | 0.016 |
| 70 | 0.721 | 9.05 | 0.614 | 0.023 | 0.023 |
| 80 | 0.735 | 9.87 | 0.677 | 0.035 | 0.035 |
| 90 | 0.751 | 12.33 | 0.718 | 0.048 | 0.048 |

## 2c. Severity tiers: how bad, beside how often (not the ruled bands; the tiers above 1e-9, 0.01% and 0.1% of GDP; the point run, then the grid)

Gap in % of GDP unless the column says pounds (the run's own GDP path, real pounds a year). Tiers: paths whose maximum is above 1e-9 ("numerical, not material"), above 0.01% of GDP, above 0.1% of GDP. A path with no breach has its first-breach year at the horizon (censored, never "never"). Gap-years and spell: among affected paths only (median / P90). Maximum: median / P90 / P95 across paths. Expected shortfall: mean of the maximum over the worst 5% of paths.

| case | measure | paths with a breach % | first breach year, median (P10 to P90) | maximum gap % GDP (P50 / P90 / P95) | maximum gap, pounds (P50 / P90 / P95) | expected shortfall 5% | gap-years | longest spell | cumulative % GDP-years (P50 / P90) | tiers % (1e-9 / 0.01% / 0.1%) |
|---|---|---:|---|---|---|---:|---|---|---|---|
| point, situation a | annual shortfall (replaced revenue not raised) | 15.8 | 300.0 (193.0 to 300.0), 84.2% censored at 300 | 0.000 / 13.980 / 20.966 | 0.000 / 30382.102 / 47478.892 | 26.249 | 107.0 / 156.0 | 84.0 / 143.0 | 0.000 / 1200.450 | 15.2 / 15.2 / 15.8 |
| point, situation a | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| point, situation b | annual shortfall (replaced revenue not raised) | 1.0 | 300.0 (300.0 to 300.0), 99.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 2.616 | 5.0 / 13.4 | 2.0 / 5.0 | 0.000 / 0.000 | 0.7 / 0.7 / 1.0 |
| point, situation b | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / N1 | annual shortfall (replaced revenue not raised) | 15.8 | 300.0 (193.0 to 300.0), 84.2% censored at 300 | 0.000 / 13.980 / 20.966 | 0.000 / 30382.102 / 47478.892 | 26.249 | 107.0 / 156.0 | 84.0 / 143.0 | 0.000 / 1200.450 | 15.2 / 15.2 / 15.8 |
| a / 10 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / N2 | annual shortfall (replaced revenue not raised) | 9.2 | 300.0 (300.0 to 300.0), 90.8% censored at 300 | 0.000 / 0.000 / 16.771 | 0.000 / 0.000 / 37474.682 | 23.717 | 94.0 / 143.0 | 68.0 / 124.0 | 0.000 / 0.000 | 8.4 / 8.4 / 9.2 |
| a / 10 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / N3 | annual shortfall (replaced revenue not raised) | 5.5 | 300.0 (300.0 to 300.0), 94.5% censored at 300 | 0.000 / 0.000 / 0.007 | 0.000 / 0.000 / 0.171 | 19.373 | 82.0 / 127.0 | 49.5 / 98.0 | 0.000 / 0.000 | 4.7 / 4.7 / 5.5 |
| a / 10 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 10 / constant | annual shortfall (replaced revenue not raised) | 4.0 | 300.0 (300.0 to 300.0), 96.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 16.872 | 88.0 / 134.4 | 79.0 / 130.0 | 0.000 / 0.000 | 4.0 / 4.0 / 4.0 |
| a / 10 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 20 / N1 | annual shortfall (replaced revenue not raised) | 62.8 | 136.0 (84.0 to 300.0), 37.2% censored at 300 | 14.213 / 30.958 / 30.958 | 29697.175 / 71129.836 / 73381.406 | 30.958 | 179.0 / 210.0 | 140.0 / 201.0 | 1782.182 / 4256.881 | 62.8 / 62.7 / 62.8 |
| a / 20 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 20 / N2 | annual shortfall (replaced revenue not raised) | 51.0 | 240.0 (95.0 to 300.0), 49.0% censored at 300 | 8.864 / 30.958 / 30.958 | 9047.725 / 70073.766 / 73381.406 | 30.958 | 168.0 / 200.0 | 124.0 / 188.0 | 582.449 / 3952.425 | 51.0 / 50.9 / 51.0 |
| a / 20 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 20 / N3 | annual shortfall (replaced revenue not raised) | 40.6 | 300.0 (107.0 to 300.0), 59.4% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 69798.187 / 73117.931 | 30.958 | 158.0 / 191.0 | 106.0 / 175.0 | 0.000 / 3587.442 | 40.6 / 40.5 / 40.6 |
| a / 20 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 20 / constant | annual shortfall (replaced revenue not raised) | 40.8 | 300.0 (109.0 to 300.0), 59.2% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 67360.947 / 70520.007 | 30.958 | 163.0 / 196.0 | 141.0 / 190.0 | 0.000 / 3714.868 | 40.8 / 40.8 / 40.8 |
| a / 20 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / N1 | annual shortfall (replaced revenue not raised) | 83.0 | 83.0 (60.0 to 300.0), 17.0% censored at 300 | 18.952 / 30.958 / 30.958 | 43061.383 / 72830.133 / 73381.406 | 30.958 | 208.0 / 232.0 | 165.0 / 225.0 | 3022.674 / 5420.100 | 83.0 / 83.0 / 83.0 |
| a / 30 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / N2 | annual shortfall (replaced revenue not raised) | 75.0 | 96.0 (67.0 to 300.0), 25.0% censored at 300 | 20.260 / 30.958 / 30.958 | 44946.277 / 72830.133 / 73381.406 | 30.958 | 199.0 / 226.0 | 146.0 / 216.0 | 2897.052 / 5158.664 | 75.0 / 75.0 / 75.0 |
| a / 30 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / N3 | annual shortfall (replaced revenue not raised) | 66.2 | 113.0 (73.0 to 300.0), 33.8% censored at 300 | 20.260 / 30.958 / 30.958 | 43888.293 / 72830.133 / 73381.406 | 30.958 | 190.0 / 218.0 | 126.0 / 205.0 | 2508.440 / 4868.755 | 66.2 / 66.2 / 66.2 |
| a / 30 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 30 / constant | annual shortfall (replaced revenue not raised) | 68.3 | 110.0 (73.0 to 300.0), 31.7% censored at 300 | 20.957 / 30.958 / 30.958 | 44730.889 / 70134.223 / 73346.854 | 30.958 | 198.0 / 224.0 | 172.0 / 219.0 | 2838.767 / 4990.649 | 68.3 / 68.3 / 68.3 |
| a / 30 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 40 / N1 | annual shortfall (replaced revenue not raised) | 91.4 | 64.0 (48.0 to 150.1), 8.6% censored at 300 | 20.725 / 30.958 / 30.958 | 46787.064 / 72939.792 / 73381.406 | 30.958 | 224.0 / 245.0 | 175.0 / 238.0 | 3461.666 / 5973.820 | 91.4 / 91.4 / 91.4 |
| a / 40 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 40 / N2 | annual shortfall (replaced revenue not raised) | 86.4 | 72.0 (53.0 to 300.0), 13.6% censored at 300 | 22.585 / 30.958 / 30.958 | 51330.480 / 73381.406 / 73381.406 | 30.958 | 216.0 / 239.0 | 160.0 / 231.0 | 3580.881 / 5761.902 | 86.4 / 86.4 / 86.4 |
| a / 40 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 40 / N3 | annual shortfall (replaced revenue not raised) | 80.2 | 81.0 (57.0 to 300.0), 19.8% censored at 300 | 24.446 / 30.958 / 30.958 | 53535.574 / 73381.406 / 73381.406 | 30.958 | 208.0 / 234.0 | 137.0 / 221.0 | 3439.190 / 5486.108 | 80.2 / 80.2 / 80.2 |
| a / 40 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 40 / constant | annual shortfall (replaced revenue not raised) | 82.6 | 78.0 (57.0 to 300.0), 17.4% censored at 300 | 24.446 / 30.958 / 30.958 | 53195.004 / 70923.034 / 73381.406 | 30.958 | 217.0 / 240.0 | 188.0 / 235.0 | 3734.379 / 5600.322 | 82.6 / 82.6 / 82.6 |
| a / 40 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 50 / N1 | annual shortfall (replaced revenue not raised) | 95.4 | 52.0 (40.0 to 87.0), 4.6% censored at 300 | 20.492 / 30.958 / 30.958 | 46662.137 / 72684.973 / 73381.406 | 30.958 | 235.0 / 254.0 | 181.0 / 247.0 | 3683.039 / 6277.530 | 95.4 / 95.4 / 95.4 |
| a / 50 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 50 / N2 | annual shortfall (replaced revenue not raised) | 92.0 | 58.0 (43.0 to 125.0), 8.0% censored at 300 | 22.818 / 30.958 / 30.958 | 52156.840 / 73381.406 / 73381.406 | 30.958 | 229.0 / 249.0 | 166.0 / 241.0 | 3905.763 / 6095.795 | 92.0 / 92.0 / 92.0 |
| a / 50 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 50 / N3 | annual shortfall (replaced revenue not raised) | 88.1 | 63.0 (46.0 to 300.0), 11.9% censored at 300 | 25.144 / 30.958 / 30.958 | 56843.211 / 73381.406 / 73381.406 | 30.958 | 221.0 / 245.0 | 142.0 / 232.0 | 3967.012 / 5860.354 | 88.1 / 88.1 / 88.1 |
| a / 50 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 50 / constant | annual shortfall (replaced revenue not raised) | 90.2 | 61.0 (46.0 to 224.1), 9.8% censored at 300 | 25.144 / 30.958 / 30.958 | 54618.010 / 70625.039 / 73381.406 | 30.958 | 231.0 / 250.0 | 199.0 / 247.0 | 4149.789 / 5955.990 | 90.2 / 90.2 / 90.2 |
| a / 50 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 5 / N1 | annual shortfall (replaced revenue not raised) | 1.4 | 300.0 (300.0 to 300.0), 98.6% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 1.070 | 5.0 / 81.0 | 5.0 / 65.8 | 0.000 / 0.000 | 0.6 / 0.6 / 1.4 |
| a / 5 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 5 / N2 | annual shortfall (replaced revenue not raised) | 1.0 | 300.0 (300.0 to 300.0), 99.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.250 | 5.0 / 22.4 | 5.0 / 20.0 | 0.000 / 0.000 | 0.1 / 0.1 / 1.0 |
| a / 5 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 5 / N3 | annual shortfall (replaced revenue not raised) | 0.9 | 300.0 (300.0 to 300.0), 99.1% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.132 | 5.0 / 6.1 | 5.0 / 6.1 | 0.000 / 0.000 | 0.1 / 0.1 / 0.9 |
| a / 5 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 5 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.038 | 54.0 / 58.0 | 54.0 / 58.0 | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 5 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 70 / N1 | annual shortfall (replaced revenue not raised) | 97.7 | 45.0 (35.0 to 69.0), 2.3% censored at 300 | 20.725 / 30.958 / 30.958 | 47618.070 / 72328.318 / 73381.406 | 30.958 | 242.0 / 260.0 | 183.0 / 255.0 | 3829.591 / 6532.726 | 97.7 / 97.7 / 97.7 |
| a / 70 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 70 / N2 | annual shortfall (replaced revenue not raised) | 95.6 | 48.0 (37.0 to 83.0), 4.4% censored at 300 | 23.981 / 30.958 / 30.958 | 53928.785 / 73381.406 / 73381.406 | 30.958 | 237.0 / 257.0 | 171.0 / 249.0 | 4203.680 / 6371.998 | 95.6 / 95.6 / 95.6 |
| a / 70 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 70 / N3 | annual shortfall (replaced revenue not raised) | 92.6 | 52.0 (39.0 to 113.0), 7.4% censored at 300 | 26.423 / 30.958 / 30.958 | 59457.680 / 73381.406 / 73381.406 | 30.958 | 231.0 / 253.0 | 149.0 / 240.0 | 4392.282 / 6141.387 | 92.6 / 92.6 / 92.6 |
| a / 70 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| a / 70 / constant | annual shortfall (replaced revenue not raised) | 94.7 | 51.0 (39.0 to 93.0), 5.3% censored at 300 | 25.609 / 30.958 / 30.958 | 56821.248 / 70832.674 / 73381.406 | 30.958 | 241.0 / 258.0 | 205.0 / 255.0 | 4490.808 / 6220.824 | 94.7 / 94.7 / 94.7 |
| a / 70 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / N1 | annual shortfall (replaced revenue not raised) | 1.0 | 300.0 (300.0 to 300.0), 99.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 2.616 | 5.0 / 13.4 | 2.0 / 5.0 | 0.000 / 0.000 | 0.7 / 0.7 / 1.0 |
| b / 10 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / N2 | annual shortfall (replaced revenue not raised) | 0.7 | 300.0 (300.0 to 300.0), 99.3% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 1.305 | 5.0 / 14.0 | 4.0 / 5.0 | 0.000 / 0.000 | 0.4 / 0.4 / 0.7 |
| b / 10 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / N3 | annual shortfall (replaced revenue not raised) | 0.5 | 300.0 (300.0 to 300.0), 99.5% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.755 | 5.0 / 6.9 | 4.0 / 5.0 | 0.000 / 0.000 | 0.2 / 0.2 / 0.5 |
| b / 10 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 10 / constant | annual shortfall (replaced revenue not raised) | 0.1 | 300.0 (300.0 to 300.0), 99.9% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.523 | 2.5 / 14.4 | 1.5 / 2.0 | 0.000 / 0.000 | 0.1 / 0.1 / 0.1 |
| b / 10 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 20 / N1 | annual shortfall (replaced revenue not raised) | 41.0 | 300.0 (89.0 to 300.0), 59.0% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 73381.406 / 73381.406 | 30.958 | 61.0 / 122.0 | 13.0 / 50.0 | 0.000 / 1874.346 | 41.0 / 41.0 / 41.0 |
| b / 20 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 20 / N2 | annual shortfall (replaced revenue not raised) | 31.1 | 300.0 (98.0 to 300.0), 68.9% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 48937.457 / 73381.406 | 30.958 | 48.0 / 100.0 | 10.0 / 31.0 | 0.000 / 1126.280 | 31.1 / 31.1 / 31.1 |
| b / 20 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 20 / N3 | annual shortfall (replaced revenue not raised) | 23.3 | 300.0 (108.0 to 300.0), 76.7% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 13851.802 / 43221.132 | 30.958 | 37.0 / 76.0 | 8.0 / 20.0 | 0.000 / 655.909 | 23.3 / 23.3 / 23.3 |
| b / 20 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 20 / constant | annual shortfall (replaced revenue not raised) | 22.3 | 300.0 (112.0 to 300.0), 77.7% censored at 300 | 0.000 / 30.958 / 30.958 | 0.000 / 14205.903 / 51810.039 | 30.958 | 40.0 / 83.0 | 8.0 / 20.0 | 0.000 / 653.019 | 22.3 / 22.3 / 22.3 |
| b / 20 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / N1 | annual shortfall (replaced revenue not raised) | 69.4 | 90.0 (61.0 to 300.0), 30.6% censored at 300 | 25.144 / 30.958 / 30.958 | 10002.069 / 73381.406 / 73381.406 | 30.958 | 113.0 / 176.0 | 30.0 / 104.0 | 912.766 / 3718.853 | 69.4 / 69.4 / 69.4 |
| b / 30 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / N2 | annual shortfall (replaced revenue not raised) | 60.4 | 112.0 (66.0 to 300.0), 39.6% censored at 300 | 22.353 / 30.958 / 30.958 | 4308.331 / 73381.406 / 73381.406 | 30.958 | 93.0 / 159.0 | 23.0 / 80.0 | 512.481 / 3067.402 | 60.4 / 60.4 / 60.4 |
| b / 30 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / N3 | annual shortfall (replaced revenue not raised) | 52.1 | 188.0 (70.0 to 300.0), 47.9% censored at 300 | 16.074 / 30.958 / 30.958 | 1681.404 / 73381.406 / 73381.406 | 30.958 | 76.0 / 140.0 | 17.0 / 55.0 | 149.138 / 2387.946 | 52.1 / 52.1 / 52.1 |
| b / 30 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 30 / constant | annual shortfall (replaced revenue not raised) | 52.8 | 178.0 (72.0 to 300.0), 47.2% censored at 300 | 18.167 / 30.958 / 30.958 | 2095.417 / 73381.406 / 73381.406 | 30.958 | 84.0 / 149.0 | 20.0 / 72.0 | 216.747 / 2573.112 | 52.8 / 52.8 / 52.8 |
| b / 30 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 40 / N1 | annual shortfall (replaced revenue not raised) | 83.7 | 65.0 (48.0 to 300.0), 16.4% censored at 300 | 29.330 / 30.958 / 30.958 | 60150.852 / 73381.406 / 73381.406 | 30.958 | 139.0 / 199.0 | 41.0 / 132.0 | 1996.310 / 4483.552 | 83.7 / 83.7 / 83.7 |
| b / 40 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 40 / N2 | annual shortfall (replaced revenue not raised) | 76.6 | 72.0 (52.0 to 300.0), 23.4% censored at 300 | 29.097 / 30.958 / 30.958 | 20883.426 / 73381.406 / 73381.406 | 30.958 | 123.0 / 186.0 | 34.0 / 110.1 | 1453.400 / 3964.699 | 76.6 / 76.6 / 76.6 |
| b / 40 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 40 / N3 | annual shortfall (replaced revenue not raised) | 69.0 | 82.0 (54.0 to 300.0), 31.0% censored at 300 | 28.167 / 30.958 / 30.958 | 7907.261 / 73381.406 / 73381.406 | 30.958 | 104.0 / 170.0 | 26.0 / 86.0 | 952.473 / 3410.587 | 69.0 / 69.0 / 69.0 |
| b / 40 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 40 / constant | annual shortfall (replaced revenue not raised) | 71.1 | 80.0 (56.0 to 300.0), 28.9% censored at 300 | 29.097 / 30.958 / 30.958 | 11489.499 / 73381.406 / 73381.406 | 30.958 | 117.0 / 181.0 | 32.0 / 106.0 | 1200.446 / 3592.411 | 71.1 / 71.1 / 71.1 |
| b / 40 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 50 / N1 | annual shortfall (replaced revenue not raised) | 91.0 | 52.0 (41.0 to 167.0), 9.0% censored at 300 | 30.958 / 30.958 / 30.958 | 65112.309 / 73381.406 / 73381.406 | 30.958 | 152.0 / 213.0 | 47.0 / 147.0 | 2572.954 / 4939.310 | 91.0 / 91.0 / 91.0 |
| b / 50 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 50 / N2 | annual shortfall (replaced revenue not raised) | 86.6 | 56.0 (43.0 to 300.0), 13.5% censored at 300 | 30.958 / 30.958 / 30.958 | 61666.852 / 73381.406 / 73381.406 | 30.958 | 139.0 / 202.0 | 41.0 / 127.0 | 2174.946 / 4480.026 | 86.6 / 86.6 / 86.6 |
| b / 50 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 50 / N3 | annual shortfall (replaced revenue not raised) | 80.7 | 61.0 (45.0 to 300.0), 19.3% censored at 300 | 30.958 / 30.958 / 30.958 | 25434.500 / 73381.406 / 73381.406 | 30.958 | 123.0 / 189.0 | 32.0 / 107.0 | 1662.236 / 3980.447 | 80.7 / 80.7 / 80.7 |
| b / 50 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 50 / constant | annual shortfall (replaced revenue not raised) | 83.5 | 60.0 (46.0 to 300.0), 16.5% censored at 300 | 30.958 / 30.958 / 30.958 | 56843.211 / 73381.406 / 73381.406 | 30.958 | 138.0 / 200.0 | 41.0 / 127.4 | 2002.937 / 4208.844 | 83.5 / 83.5 / 83.5 |
| b / 50 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 5 / N1 | annual shortfall (replaced revenue not raised) | 0.3 | 300.0 (300.0 to 300.0), 99.7% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | 5.0 / 5.0 | 5.0 / 5.0 | 0.000 / 0.000 | 0.0 / 0.0 / 0.3 |
| b / 5 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 5 / N2 | annual shortfall (replaced revenue not raised) | 0.3 | 300.0 (300.0 to 300.0), 99.7% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | 5.0 / 5.0 | 5.0 / 5.0 | 0.000 / 0.000 | 0.0 / 0.0 / 0.3 |
| b / 5 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 5 / N3 | annual shortfall (replaced revenue not raised) | 0.3 | 300.0 (300.0 to 300.0), 99.7% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | 5.0 / 5.0 | 5.0 / 5.0 | 0.000 / 0.000 | 0.0 / 0.0 / 0.3 |
| b / 5 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 5 / constant | annual shortfall (replaced revenue not raised) | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 5 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 70 / N1 | annual shortfall (replaced revenue not raised) | 94.9 | 45.0 (36.0 to 84.0), 5.1% censored at 300 | 30.958 / 30.958 / 30.958 | 67455.430 / 73381.406 / 73381.406 | 30.958 | 160.0 / 222.0 | 52.0 / 157.0 | 2850.421 / 5247.543 | 94.9 / 94.9 / 94.9 |
| b / 70 / N1 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 70 / N2 | annual shortfall (replaced revenue not raised) | 91.8 | 47.0 (37.0 to 133.0), 8.2% censored at 300 | 30.958 / 30.958 / 30.958 | 65460.650 / 73381.406 / 73381.406 | 30.958 | 151.0 / 213.0 | 46.0 / 142.0 | 2613.874 / 4814.016 | 91.8 / 91.8 / 91.8 |
| b / 70 / N2 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 70 / N3 | annual shortfall (replaced revenue not raised) | 87.6 | 51.0 (39.0 to 300.0), 12.4% censored at 300 | 30.958 / 30.958 / 30.958 | 59673.596 / 73381.406 / 73381.406 | 30.958 | 137.0 / 202.0 | 38.0 / 121.0 | 2222.887 / 4358.347 | 87.6 / 87.6 / 87.6 |
| b / 70 / N3 | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |
| b / 70 / constant | annual shortfall (replaced revenue not raised) | 90.2 | 49.0 (39.0 to 224.0), 9.8% censored at 300 | 30.958 / 30.958 / 30.958 | 63904.707 / 73381.406 / 73381.406 | 30.958 | 153.0 / 213.0 | 49.0 / 142.0 | 2488.867 / 4582.818 | 90.2 / 90.2 / 90.2 |
| b / 70 / constant | unpaid refund stock | 0.0 | 300.0 (300.0 to 300.0), 100.0% censored at 300 | 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 | 0.000 | n/a / n/a | n/a / n/a | 0.000 / 0.000 | 0.0 / 0.0 / 0.0 |

Cumulative event shares (% of paths) by year 30, 50, 100, 300, the point run:

| situation | year | unpaid refund (1e-9, numerical, not material) | political failure (1e-9, numerical, not material) | government draw | six not done | nine not done |
|---|---:|---:|---:|---:|---:|---:|
| a | 100 | 0.0 | 0.8 | 0.0 | 38.3 | 100.0 |
| a | 30 | 0.0 | 0.8 | 0.0 | 100.0 | 100.0 |
| a | 300 | 0.0 | 15.8 | 0.9 | 0.5 | 14.4 |
| a | 50 | 0.0 | 0.8 | 0.0 | 100.0 | 100.0 |
| b | 100 | 0.0 | 0.3 | 0.1 | 0.8 | 100.0 |
| b | 30 | 0.0 | 0.3 | 0.1 | 100.0 | 100.0 |
| b | 300 | 0.0 | 1.0 | 0.1 | 0.0 | 0.0 |
| b | 50 | 0.0 | 0.3 | 0.1 | 100.0 | 100.0 |

The completion curves (share of paths with the six and the nine replaced, by year; the horizon is censoring) are in `completion.csv`; the fan of the annual shortfall (P10, P25, median, P75, P90, P95) in `shortfall_fan.csv`.

## 0. The x by levy grid (every case a point run): the six's median time (years), share of the six and the nine not complete by the horizon, refund failure, borrowing

| situation | x | levy | six median, calendar years from launch (P10 to P90) | six not by year 300, % | nine not by year 300, % | paths with an unpaid refund % (1e-9, numerical, not material) | paths with a borrowing draw % | peak draw, median % GDP | peak claim, median % GDP |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|
| a | 10 | N1 | 95.0 (78.0 to 120.0) | 0.5 | 14.4 | 0.0 | 0.9 | 0.367 | 0.383 |
| a | 10 | N2 | 95.0 (78.0 to 120.0) | 0.1 | 8.0 | 0.0 | 0.2 | 0.370 | 0.370 |
| a | 10 | N3 | 95.0 (78.0 to 120.0) | 0.0 | 4.6 | 0.0 | 0.1 | 0.200 | 0.200 |
| a | 10 | constant | 95.0 (78.0 to 119.0) | 0.0 | 4.0 | 0.0 | 0.0 | n/a | n/a |
| a | 20 | N1 | 54.0 (42.0 to 74.0) | 1.0 | 47.0 | 0.0 | 16.2 | 0.585 | 0.705 |
| a | 20 | N2 | 54.0 (42.0 to 74.0) | 0.3 | 35.1 | 0.0 | 9.2 | 0.520 | 0.625 |
| a | 20 | N3 | 54.0 (42.0 to 74.0) | 0.1 | 25.0 | 0.0 | 5.6 | 0.454 | 0.522 |
| a | 20 | constant | 53.0 (42.0 to 73.0) | 0.0 | 24.4 | 0.0 | 0.1 | 1.550 | 1.550 |
| a | 30 | N1 | 41.0 (33.0 to 60.0) | 1.1 | 60.7 | 0.0 | 28.8 | 0.785 | 0.965 |
| a | 30 | N2 | 41.0 (32.0 to 60.0) | 0.3 | 49.1 | 0.0 | 19.7 | 0.660 | 0.840 |
| a | 30 | N3 | 41.0 (32.0 to 60.0) | 0.0 | 38.0 | 0.0 | 14.0 | 0.605 | 0.710 |
| a | 30 | constant | 40.0 (32.0 to 59.0) | 0.1 | 39.4 | 0.0 | 0.2 | 1.825 | 1.825 |
| a | 40 | N1 | 34.0 (27.0 to 52.0) | 1.2 | 67.0 | 0.0 | 35.3 | 0.856 | 1.067 |
| a | 40 | N2 | 34.0 (27.0 to 52.0) | 0.4 | 55.2 | 0.0 | 26.1 | 0.776 | 0.958 |
| a | 40 | N3 | 34.0 (27.0 to 52.0) | 0.1 | 44.1 | 0.0 | 20.2 | 0.679 | 0.841 |
| a | 40 | constant | 33.0 (27.0 to 51.0) | 0.1 | 47.1 | 0.0 | 0.6 | 1.381 | 1.471 |
| a | 50 | N1 | 28.0 (23.0 to 45.0) | 0.7 | 71.8 | 0.0 | 38.5 | 0.920 | 1.141 |
| a | 50 | N2 | 28.0 (23.0 to 45.0) | 0.2 | 60.9 | 0.0 | 30.0 | 0.839 | 1.021 |
| a | 50 | N3 | 28.0 (22.0 to 45.0) | 0.0 | 49.1 | 0.0 | 24.5 | 0.748 | 0.893 |
| a | 50 | constant | 27.0 (23.0 to 43.0) | 0.1 | 53.5 | 0.0 | 0.8 | 1.198 | 1.297 |
| a | 5 | N1 | 175.0 (150.0 to 206.0) | 0.2 | 100.0 | 0.0 | 0.0 | 0.038 | 0.038 |
| a | 5 | N2 | 175.0 (150.0 to 206.0) | 0.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 5 | N3 | 175.0 (149.0 to 206.0) | 0.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 5 | constant | 174.0 (149.0 to 206.0) | 0.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| a | 70 | N1 | 25.0 (21.0 to 42.0) | 1.1 | 75.3 | 0.0 | 40.2 | 0.943 | 1.171 |
| a | 70 | N2 | 25.0 (20.0 to 41.0) | 0.4 | 64.3 | 0.0 | 32.4 | 0.885 | 1.078 |
| a | 70 | N3 | 25.0 (20.0 to 41.0) | 0.1 | 53.2 | 0.0 | 27.4 | 0.800 | 0.959 |
| a | 70 | constant | 23.0 (21.0 to 39.0) | 0.1 | 58.5 | 0.0 | 1.1 | 1.452 | 1.497 |
| b | 10 | N1 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 | 0.0 | 0.1 | 0.042 | 0.042 |
| b | 10 | N2 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 | 0.0 | 0.0 | 0.027 | 0.027 |
| b | 10 | N3 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 | 0.0 | 0.0 | 0.032 | 0.032 |
| b | 10 | constant | 78.0 (72.0 to 89.0) | 0.0 | 0.0 | 0.0 | 0.0 | n/a | n/a |
| b | 20 | N1 | 45.0 (41.0 to 53.0) | 0.0 | 3.0 | 0.0 | 0.3 | 0.787 | 0.787 |
| b | 20 | N2 | 45.0 (41.0 to 53.0) | 0.0 | 1.0 | 0.0 | 0.1 | 0.513 | 0.513 |
| b | 20 | N3 | 45.0 (41.0 to 53.0) | 0.0 | 0.3 | 0.0 | 0.0 | 0.032 | 0.032 |
| b | 20 | constant | 44.0 (41.0 to 53.0) | 0.0 | 0.4 | 0.0 | 0.0 | n/a | n/a |
| b | 30 | N1 | 34.0 (32.0 to 43.0) | 0.0 | 8.8 | 0.0 | 2.0 | 0.676 | 0.731 |
| b | 30 | N2 | 34.0 (31.0 to 43.0) | 0.0 | 4.4 | 0.0 | 1.1 | 0.661 | 0.688 |
| b | 30 | N3 | 34.0 (31.0 to 43.0) | 0.0 | 1.9 | 0.0 | 0.5 | 0.895 | 0.902 |
| b | 30 | constant | 33.0 (32.0 to 42.0) | 0.0 | 2.9 | 0.0 | 0.0 | 1.667 | 1.667 |
| b | 40 | N1 | 28.0 (26.0 to 37.0) | 0.0 | 13.6 | 0.0 | 3.6 | 0.564 | 0.651 |
| b | 40 | N2 | 29.0 (26.0 to 36.0) | 0.0 | 7.4 | 0.0 | 2.2 | 0.749 | 0.785 |
| b | 40 | N3 | 29.0 (26.0 to 36.0) | 0.0 | 3.2 | 0.0 | 1.4 | 0.823 | 0.842 |
| b | 40 | constant | 28.0 (27.0 to 36.0) | 0.0 | 4.6 | 0.0 | 0.1 | 1.066 | 1.066 |
| b | 50 | N1 | 24.0 (22.0 to 31.0) | 0.0 | 16.1 | 0.0 | 4.7 | 0.545 | 0.599 |
| b | 50 | N2 | 24.0 (22.0 to 31.0) | 0.0 | 9.8 | 0.0 | 3.5 | 0.640 | 0.666 |
| b | 50 | N3 | 24.0 (22.0 to 31.0) | 0.0 | 5.1 | 0.0 | 2.4 | 0.693 | 0.720 |
| b | 50 | constant | 24.0 (23.0 to 30.0) | 0.0 | 7.9 | 0.0 | 0.1 | 1.339 | 1.339 |
| b | 5 | N1 | 147.0 (136.0 to 164.0) | 0.0 | 100.0 | 0.0 | 0.1 | 0.042 | 0.042 |
| b | 5 | N2 | 147.0 (136.0 to 164.0) | 0.0 | 100.0 | 0.0 | 0.0 | 0.027 | 0.027 |
| b | 5 | N3 | 147.0 (136.0 to 164.0) | 0.0 | 100.0 | 0.0 | 0.0 | 0.032 | 0.032 |
| b | 5 | constant | 147.0 (136.0 to 163.0) | 0.0 | 100.0 | 0.0 | 0.0 | n/a | n/a |
| b | 70 | N1 | 22.0 (20.0 to 28.0) | 0.0 | 18.8 | 0.0 | 5.6 | 0.522 | 0.571 |
| b | 70 | N2 | 22.0 (20.0 to 28.0) | 0.0 | 12.1 | 0.0 | 4.2 | 0.549 | 0.614 |
| b | 70 | N3 | 22.0 (20.0 to 28.0) | 0.0 | 6.9 | 0.0 | 3.1 | 0.639 | 0.663 |
| b | 70 | constant | 22.0 (21.0 to 28.0) | 0.0 | 10.6 | 0.0 | 0.1 | 1.002 | 1.002 |

Labels. Every completion time above is **calendar years from launch**; the years from the start of replacement are in `headline.json` (`from_start`) and in the point tables, with the first replacement year. The borrowing draw share is for the headline fund (A2, s 6, cap flag off, a labelled choice, not a result); the 359c rows (a 6.7%, b 2.8% at x 10, N1) are the base fund A2 s 3, and 361c has 5.5% for the base against 0.7% for A2 s 6 (a). Severity (section 2b) covers the 32 grid and point cases, not the ribbon and cube cells.

### Accepted limits (the run record)

- one seed for the point (10,000 paths), against three seeds for the ribbons and cube cells (author, first run)
- M5 and M8 are read in life, with the with-death reading beside (m2_reading.csv); never shown unlabelled
- the L/GDP explosion is reported plainly as a stress of the rule, not smoothed
- (b) year-300 wealth/GDP is a mechanical extrapolation of the model, not a forecast
- the replace and replace_safe fund_cap ribbon rows read "cap fails at every setting tested (361c)"
- the council is unreactive in this baseline (364c is the reactive council)
- severity covers the 32 grid and point cases; the ribbon and cube cells keep their contract columns
- completion times are calendar years from launch; years from the start of replacement (359c, 366c count) are beside them in headline.json from_start
- the government draw share is for the headline fund (A2 s 6, cap off, a labelled choice); 359c rows are the base fund A2 s 3 (361c: 5.5% base against 0.7% at A2 s 6, x 10, N1, a)

## 0a. The three axes of failure, every case (shares of all paths %; severity and persistence are among paths with a breach; breach above 0.01% of GDP, censored at the horizon)

| situation | x | levy | breach | sev under 5 | 5 to 10 | 10 to 20 | 20 or more | pers 1 to 9 | 10 to 49 | 50 to 99 | 100 or more | runway 30 or more | 20 to 30 | 10 to 20 | 5 to 10 | under 5 |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| a | 10 | N1 | 15.2 | 0.2 | 1.9 | 7.5 | 5.6 | 0.2 | 1.3 | 4.8 | 9.0 | 82.6 | 1.5 | 0.5 | 0.1 | 15.3 |
| a | 10 | N2 | 8.4 | 0.0 | 0.6 | 4.2 | 3.6 | 0.2 | 1.1 | 3.0 | 4.1 | 89.8 | 1.2 | 0.4 | 0.1 | 8.5 |
| a | 10 | N3 | 4.7 | 0.0 | 0.2 | 2.1 | 2.4 | 0.1 | 0.8 | 2.0 | 1.8 | 93.9 | 0.9 | 0.4 | 0.1 | 4.7 |
| a | 10 | constant | 4.0 | 0.0 | 0.1 | 1.7 | 2.1 | 0.1 | 0.8 | 1.5 | 1.6 | 95.2 | 0.6 | 0.2 | 0.0 | 4.0 |
| a | 20 | N1 | 62.8 | 0.3 | 3.5 | 24.4 | 34.6 | 0.1 | 0.7 | 2.9 | 59.1 | 31.7 | 4.1 | 1.4 | 0.1 | 62.8 |
| a | 20 | N2 | 51.0 | 0.1 | 1.6 | 16.1 | 33.2 | 0.2 | 0.8 | 3.3 | 46.7 | 42.2 | 5.0 | 1.8 | 0.1 | 50.9 |
| a | 20 | N3 | 40.6 | 0.1 | 0.5 | 10.1 | 29.9 | 0.2 | 0.8 | 3.6 | 36.0 | 52.5 | 4.8 | 2.0 | 0.1 | 40.6 |
| a | 20 | constant | 40.8 | 0.0 | 0.5 | 9.3 | 31.1 | 0.1 | 0.7 | 3.1 | 36.9 | 53.2 | 4.5 | 1.3 | 0.0 | 40.9 |
| a | 30 | N1 | 83.0 | 0.2 | 5.1 | 30.4 | 47.3 | 0.0 | 0.2 | 1.4 | 81.3 | 11.5 | 3.6 | 1.8 | 0.1 | 83.0 |
| a | 30 | N2 | 75.0 | 0.0 | 2.2 | 21.6 | 51.2 | 0.1 | 0.4 | 1.7 | 72.9 | 17.6 | 4.8 | 2.3 | 0.2 | 75.1 |
| a | 30 | N3 | 66.2 | 0.0 | 0.9 | 14.2 | 51.1 | 0.1 | 0.5 | 2.4 | 63.3 | 25.1 | 5.8 | 2.8 | 0.1 | 66.3 |
| a | 30 | constant | 68.3 | 0.0 | 0.8 | 14.1 | 53.4 | 0.1 | 0.4 | 1.7 | 66.2 | 23.2 | 6.3 | 2.1 | 0.1 | 68.3 |
| a | 40 | N1 | 91.4 | 0.2 | 5.0 | 35.3 | 50.9 | 0.0 | 0.2 | 0.9 | 90.2 | 4.9 | 2.1 | 1.5 | 0.1 | 91.4 |
| a | 40 | N2 | 86.4 | 0.0 | 2.1 | 26.0 | 58.3 | 0.1 | 0.2 | 1.1 | 85.1 | 8.1 | 3.2 | 2.2 | 0.1 | 86.5 |
| a | 40 | N3 | 80.2 | 0.0 | 0.7 | 18.0 | 61.5 | 0.0 | 0.3 | 1.5 | 78.3 | 12.1 | 4.5 | 3.0 | 0.2 | 80.2 |
| a | 40 | constant | 82.6 | 0.0 | 0.8 | 18.7 | 63.1 | 0.0 | 0.2 | 0.9 | 81.5 | 10.4 | 4.4 | 2.5 | 0.1 | 82.6 |
| a | 50 | N1 | 95.4 | 0.3 | 3.7 | 38.7 | 52.7 | 0.0 | 0.1 | 0.6 | 94.6 | 2.2 | 1.4 | 1.0 | 0.1 | 95.4 |
| a | 50 | N2 | 92.0 | 0.0 | 1.6 | 27.9 | 62.5 | 0.0 | 0.2 | 0.8 | 91.1 | 4.2 | 2.0 | 1.7 | 0.1 | 92.0 |
| a | 50 | N3 | 88.1 | 0.0 | 0.5 | 19.8 | 67.9 | 0.1 | 0.2 | 1.2 | 86.7 | 6.5 | 2.8 | 2.4 | 0.2 | 88.1 |
| a | 50 | constant | 90.2 | 0.0 | 0.7 | 21.1 | 68.4 | 0.0 | 0.1 | 0.6 | 89.4 | 4.8 | 2.8 | 2.0 | 0.1 | 90.2 |
| a | 5 | N1 | 0.6 | 0.1 | 0.2 | 0.3 | 0.0 | 0.0 | 0.2 | 0.3 | 0.0 | 99.2 | 0.1 | 0.1 | 0.0 | 0.6 |
| a | 5 | N2 | 0.1 | 0.0 | 0.1 | 0.1 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 | 99.7 | 0.1 | 0.0 | 0.0 | 0.1 |
| a | 5 | N3 | 0.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 99.9 | 0.0 | 0.0 | 0.0 | 0.1 |
| a | 5 | constant | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| a | 70 | N1 | 97.7 | 0.2 | 5.3 | 38.3 | 53.9 | 0.0 | 0.1 | 0.3 | 97.3 | 1.1 | 0.6 | 0.6 | 0.1 | 97.7 |
| a | 70 | N2 | 95.6 | 0.0 | 2.1 | 27.9 | 65.5 | 0.0 | 0.1 | 0.5 | 94.9 | 2.2 | 1.3 | 0.9 | 0.1 | 95.6 |
| a | 70 | N3 | 92.6 | 0.0 | 0.8 | 19.0 | 72.8 | 0.0 | 0.2 | 0.8 | 91.6 | 3.8 | 1.9 | 1.6 | 0.1 | 92.6 |
| a | 70 | constant | 94.7 | 0.0 | 1.1 | 21.2 | 72.3 | 0.0 | 0.1 | 0.4 | 94.1 | 2.5 | 1.4 | 1.4 | 0.1 | 94.7 |
| b | 10 | N1 | 0.7 | 0.0 | 0.1 | 0.3 | 0.3 | 0.5 | 0.1 | 0.0 | 0.0 | 93.8 | 2.5 | 1.9 | 0.7 | 1.1 |
| b | 10 | N2 | 0.4 | 0.0 | 0.0 | 0.2 | 0.1 | 0.3 | 0.1 | 0.0 | 0.0 | 95.5 | 2.2 | 1.4 | 0.3 | 0.6 |
| b | 10 | N3 | 0.2 | 0.0 | 0.0 | 0.1 | 0.1 | 0.2 | 0.1 | 0.0 | 0.0 | 96.9 | 1.6 | 0.8 | 0.2 | 0.4 |
| b | 10 | constant | 0.1 | 0.0 | 0.0 | 0.0 | 0.1 | 0.1 | 0.0 | 0.0 | 0.0 | 97.8 | 1.2 | 0.6 | 0.2 | 0.3 |
| b | 20 | N1 | 41.0 | 0.0 | 0.4 | 6.8 | 33.8 | 1.1 | 15.3 | 15.2 | 9.5 | 42.8 | 8.3 | 6.0 | 1.4 | 41.5 |
| b | 20 | N2 | 31.1 | 0.1 | 0.2 | 4.3 | 26.6 | 1.2 | 15.0 | 11.7 | 3.2 | 50.5 | 8.9 | 7.1 | 1.6 | 31.9 |
| b | 20 | N3 | 23.3 | 0.1 | 0.2 | 3.0 | 20.0 | 1.3 | 14.4 | 7.0 | 0.6 | 58.0 | 9.1 | 7.0 | 1.8 | 24.1 |
| b | 20 | constant | 22.3 | 0.1 | 0.1 | 2.5 | 19.6 | 1.0 | 13.4 | 6.9 | 0.9 | 59.9 | 9.2 | 6.6 | 1.5 | 22.8 |
| b | 30 | N1 | 69.4 | 0.1 | 0.6 | 9.8 | 59.0 | 0.8 | 12.3 | 17.9 | 38.4 | 17.0 | 6.7 | 5.7 | 1.0 | 69.7 |
| b | 30 | N2 | 60.4 | 0.0 | 0.4 | 6.9 | 53.1 | 0.8 | 12.7 | 18.9 | 28.0 | 22.9 | 8.3 | 6.7 | 1.3 | 60.8 |
| b | 30 | N3 | 52.1 | 0.1 | 0.2 | 4.8 | 47.0 | 0.9 | 13.8 | 20.2 | 17.3 | 29.4 | 8.9 | 7.4 | 1.8 | 52.6 |
| b | 30 | constant | 52.8 | 0.1 | 0.2 | 4.2 | 48.3 | 0.6 | 11.4 | 19.5 | 21.3 | 28.8 | 9.5 | 7.3 | 1.3 | 53.1 |
| b | 40 | N1 | 83.7 | 0.0 | 0.7 | 11.8 | 71.2 | 0.6 | 10.7 | 18.1 | 54.3 | 7.4 | 3.8 | 4.1 | 0.8 | 83.9 |
| b | 40 | N2 | 76.6 | 0.0 | 0.3 | 9.1 | 67.2 | 0.6 | 11.1 | 18.9 | 45.9 | 10.8 | 5.3 | 5.7 | 1.3 | 76.9 |
| b | 40 | N3 | 69.0 | 0.0 | 0.2 | 6.5 | 62.2 | 0.8 | 12.0 | 19.9 | 36.2 | 15.1 | 7.0 | 7.0 | 1.5 | 69.4 |
| b | 40 | constant | 71.1 | 0.1 | 0.2 | 5.8 | 65.1 | 0.5 | 9.6 | 19.3 | 41.7 | 13.6 | 6.9 | 6.7 | 1.3 | 71.5 |
| b | 50 | N1 | 91.0 | 0.0 | 0.5 | 12.1 | 78.4 | 0.5 | 9.0 | 18.8 | 62.7 | 4.0 | 2.1 | 2.2 | 0.5 | 91.3 |
| b | 50 | N2 | 86.6 | 0.0 | 0.3 | 9.7 | 76.5 | 0.6 | 10.0 | 19.2 | 56.8 | 6.3 | 2.8 | 3.3 | 0.9 | 86.8 |
| b | 50 | N3 | 80.7 | 0.0 | 0.2 | 7.4 | 73.0 | 0.8 | 10.9 | 20.1 | 48.9 | 9.0 | 4.0 | 4.5 | 1.5 | 81.1 |
| b | 50 | constant | 83.5 | 0.0 | 0.2 | 7.2 | 76.0 | 0.5 | 8.5 | 19.1 | 55.3 | 7.3 | 3.7 | 4.5 | 0.9 | 83.7 |
| b | 5 | N1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| b | 5 | N2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| b | 5 | N3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| b | 5 | constant | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| b | 70 | N1 | 94.9 | 0.1 | 0.5 | 11.8 | 82.4 | 0.5 | 8.5 | 17.6 | 68.2 | 2.2 | 1.3 | 1.2 | 0.3 | 95.0 |
| b | 70 | N2 | 91.8 | 0.0 | 0.3 | 10.1 | 81.3 | 0.5 | 9.5 | 18.2 | 63.5 | 3.8 | 1.7 | 2.1 | 0.5 | 91.9 |
| b | 70 | N3 | 87.6 | 0.0 | 0.2 | 7.8 | 79.5 | 0.6 | 10.1 | 19.5 | 57.5 | 5.7 | 2.5 | 2.9 | 1.1 | 87.9 |
| b | 70 | constant | 90.2 | 0.1 | 0.2 | 7.8 | 82.2 | 0.4 | 7.8 | 18.2 | 63.7 | 4.3 | 2.1 | 2.6 | 0.7 | 90.4 |

## 0b. Acceptance checks of the run

```
{
 "parts": 4,
 "cases_expected": 56,
 "cases_found": 56,
 "arm_rows_expected": 456,
 "arm_rows_found": 450,
 "flow_identities_failed": {},
 "flow_identity_cases": 56,
 "second_point_read_back": true,
 "contract_files_read_back": [
  "cube.csv",
  "fan.csv",
  "levers.csv",
  "point.json",
  "ribbons.csv"
 ],
 "extra_files_rows": {
  "m17.csv": 3360,
  "m2_reading.csv": 3360,
  "flows.csv": 268800,
  "completion.csv": 16800,
  "shortfall_fan.csv": 33600,
  "paths.csv": 20000
 },
 "identities": {
  "a|10|N1": {
   "cost": 4.1608762363290166e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 6.924235619407772e-08,
   "planned_negative": 6.924235619407772e-08,
   "refund": 1.346035577366237e-15,
   "stock": 1.2631389321218817e-07
  },
  "a|20|N1": {
   "cost": 2.43122865642539e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 1.250098077079612e-07,
   "planned_negative": 1.250098077079612e-07,
   "refund": 1.5004250298623216e-15,
   "stock": 1.250098077079612e-07
  },
  "a|30|N1": {
   "cost": 3.2936564132787294e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 6.927353530843957e-08,
   "planned_negative": 6.927353530843957e-08,
   "refund": 1.3775304859446549e-15,
   "stock": 6.927353530843957e-08
  },
  "a|40|N1": {
   "cost": 9.25715476642174e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 3.378466349902053e-08,
   "planned_negative": 3.378466349902053e-08,
   "refund": 1.346035577366237e-15,
   "stock": 6.678643452759906e-08
  },
  "a|50|N1": {
   "cost": 6.368939388123075e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 5.3090185498460834e-08,
   "planned_negative": 5.3090185498460834e-08,
   "refund": 1.346035577366237e-15,
   "stock": 5.3090185498460834e-08
  },
  "a|5|N1": {
   "cost": 3.970850138905044e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 8.508516357347134e-08,
   "planned_negative": 1.6847745022605345e-08,
   "refund": 1.346035577366237e-15,
   "stock": 8.521474532001826e-08
  },
  "a|70|N1": {
   "cost": 2.6841758047013766e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.497202527569243e-15,
   "planned_below_recorded": 3.3852477742634926e-08,
   "planned_negative": 3.3852477742634926e-08,
   "refund": 1.0158389248850138e-15,
   "stock": 3.3852477742634926e-08
  },
  "b|10|N1": {
   "cost": 1.3347453378317928e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 5.357563187484051e-08,
   "planned_negative": 5.357563187484051e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 9.605256470475501e-08
  },
  "b|20|N1": {
   "cost": 1.5962984656107226e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 8.750341302118681e-08,
   "planned_negative": 8.750341302118681e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 1.2816652459098334e-07
  },
  "b|30|N1": {
   "cost": 1.2540937720752145e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 6.593412004607762e-08,
   "planned_negative": 6.593412004607762e-08,
   "refund": 3.3215165367015862e-15,
   "stock": 1.0056587798606277e-07
  },
  "b|40|N1": {
   "cost": 3.311775139025214e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 9.169091229867889e-08,
   "planned_negative": 9.169091229867889e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 1.1309138652372735e-07
  },
  "b|50|N1": {
   "cost": 5.580238142314163e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 8.204846849762129e-08,
   "planned_negative": 8.204846849762129e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 8.204846849762129e-08
  },
  "b|5|N1": {
   "cost": 1.5716180058400508e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 1.5395861265102548e-07,
   "planned_negative": 1.851518647197126e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 2.2579798477396158e-07
  },
  "b|70|N1": {
   "cost": 2.6005476477056354e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 4.107825191113079e-15,
   "planned_below_recorded": 4.2025001470227824e-08,
   "planned_negative": 4.2025001470227824e-08,
   "refund": 1.7271503494950332e-15,
   "stock": 4.2025001470227824e-08
  },
  "a|10|N2": {
   "cost": 2.0804381181645083e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 1.0738012419834925e-07,
   "planned_negative": 1.0738012419834925e-07,
   "refund": 2.216173465190044e-15,
   "stock": 1.0738012419834925e-07
  },
  "a|20|N2": {
   "cost": 1.9547283015172358e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 5.1845239744253306e-08,
   "planned_negative": 5.1845239744253306e-08,
   "refund": 2.216173465190044e-15,
   "stock": 9.230776806450868e-08
  },
  "a|30|N2": {
   "cost": 3.1925969312214453e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 7.600934773852017e-08,
   "planned_negative": 7.600934773852017e-08,
   "refund": 2.216173465190044e-15,
   "stock": 7.600934773852017e-08
  },
  "a|40|N2": {
   "cost": 3.970850138905044e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 5.7142904039933944e-08,
   "planned_negative": 5.7142904039933944e-08,
   "refund": 2.216173465190044e-15,
   "stock": 6.402743393903358e-08
  },
  "a|50|N2": {
   "cost": 5.939106795913713e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 4.648116681030223e-08,
   "planned_negative": 4.648116681030223e-08,
   "refund": 2.216173465190044e-15,
   "stock": 4.947574440743504e-08
  },
  "a|5|N2": {
   "cost": 2.6282175311682096e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 8.808652237339583e-08,
   "planned_negative": 1.8765391694565463e-08,
   "refund": 2.216173465190044e-15,
   "stock": 9.541607180610905e-08
  },
  "a|70|N2": {
   "cost": 4.0861163237725027e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.384581669432009e-15,
   "planned_below_recorded": 4.478063631724239e-08,
   "planned_negative": 4.478063631724239e-08,
   "refund": 2.216173465190044e-15,
   "stock": 4.478063631724239e-08
  },
  "b|10|N2": {
   "cost": 4.498008790921273e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 1.0067668245745783e-07,
   "planned_negative": 1.0067668245745783e-07,
   "refund": 1.2451481772158701e-15,
   "stock": 1.0299755763073357e-07
  },
  "b|20|N2": {
   "cost": 3.1925969312214453e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 1.5101502368618675e-07,
   "planned_negative": 1.5101502368618675e-07,
   "refund": 1.2451481772158701e-15,
   "stock": 1.5101502368618675e-07
  },
  "b|30|N2": {
   "cost": 1.1071162064191652e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 9.228695891933635e-08,
   "planned_negative": 9.228695891933635e-08,
   "refund": 1.2451481772158701e-15,
   "stock": 1.1711469335085792e-07
  },
  "b|40|N2": {
   "cost": 1.2572944046720406e-11,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 8.750341302118681e-08,
   "planned_negative": 8.750341302118681e-08,
   "refund": 3.3215165367015862e-15,
   "stock": 1.0593710304377783e-07
  },
  "b|50|N2": {
   "cost": 1.0565545073559223e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 9.844133964883517e-08,
   "planned_negative": 9.844133964883517e-08,
   "refund": 3.3215165367015862e-15,
   "stock": 9.844133964883517e-08
  },
  "b|5|N2": {
   "cost": 3.2936564132787294e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 1.6841761912473705e-07,
   "planned_negative": 2.871683928772512e-08,
   "refund": 1.2451481772158701e-15,
   "stock": 1.6737103114994207e-07
  },
  "b|70|N2": {
   "cost": 1.0899990208911237e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.329070518200751e-15,
   "planned_below_recorded": 7.57327264984239e-08,
   "planned_negative": 7.57327264984239e-08,
   "refund": 1.2451481772158701e-15,
   "stock": 7.857794148738391e-08
  },
  "a|10|N3": {
   "cost": 2.43122865642539e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 1.1583313199664182e-07,
   "planned_negative": 1.1583313199664182e-07,
   "refund": 1.4104504706040012e-15,
   "stock": 1.1583313199664182e-07
  },
  "a|20|N3": {
   "cost": 3.4791176445881475e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 9.088059250472701e-08,
   "planned_negative": 9.088059250472701e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 9.088059250472701e-08
  },
  "a|30|N3": {
   "cost": 3.67322892172688e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 8.845451975085117e-08,
   "planned_negative": 8.845451975085117e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 8.906738415015692e-08
  },
  "a|40|N3": {
   "cost": 2.2320952569256652e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 6.823013047776166e-08,
   "planned_negative": 6.823013047776166e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 8.735454983957699e-08
  },
  "a|50|N3": {
   "cost": 1.9547283015172358e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 7.094499427219755e-08,
   "planned_negative": 7.094499427219755e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 7.094499427219755e-08
  },
  "a|5|N3": {
   "cost": 7.34645784345376e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 1.1020690614043206e-07,
   "planned_negative": 1.7042949064003652e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 1.8296277686532248e-07
  },
  "a|70|N3": {
   "cost": 1.6213665037192783e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.828670879282072e-15,
   "planned_below_recorded": 3.941388570677642e-08,
   "planned_negative": 3.941388570677642e-08,
   "refund": 1.4104504706040012e-15,
   "stock": 4.276583605148085e-08
  },
  "b|10|N3": {
   "cost": 2.2490043954606367e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 1.3364340262519772e-07,
   "planned_negative": 1.3364340262519772e-07,
   "refund": 1.2451481772158701e-15,
   "stock": 1.3364340262519772e-07
  },
  "b|20|N3": {
   "cost": 1.9400316776621216e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 1.5871617935225153e-07,
   "planned_negative": 1.5871617935225153e-07,
   "refund": 1.2451481772158701e-15,
   "stock": 1.5871617935225153e-07
  },
  "b|30|N3": {
   "cost": 1.0402190590822541e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 1.0883395155582961e-07,
   "planned_negative": 1.0883395155582961e-07,
   "refund": 1.2451481772158701e-15,
   "stock": 1.0883395155582961e-07
  },
  "b|40|N3": {
   "cost": 1.5716180058400508e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 8.842758563911156e-08,
   "planned_negative": 8.842758563911156e-08,
   "refund": 3.3215165367015862e-15,
   "stock": 1.2093365074273372e-07
  },
  "b|50|N3": {
   "cost": 1.2937912565330157e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 7.550751184309337e-08,
   "planned_negative": 7.550751184309337e-08,
   "refund": 1.488417541252682e-15,
   "stock": 1.0843524473295836e-07
  },
  "b|5|N3": {
   "cost": 2.2843224322227318e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 9.92689795127837e-08,
   "planned_negative": 3.8825251216272614e-08,
   "refund": 1.2451481772158701e-15,
   "stock": 1.9024906028117892e-07
  },
  "b|70|N3": {
   "cost": 4.4865584309232184e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 5.440092820663267e-15,
   "planned_below_recorded": 4.749505493388525e-08,
   "planned_negative": 4.749505493388525e-08,
   "refund": 1.488417541252682e-15,
   "stock": 9.547393479689504e-08
  },
  "a|10|constant": {
   "cost": 1.084564787038359e-11,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 9.375735578097089e-08,
   "planned_negative": 9.375735578097089e-08,
   "refund": 6.083399832984233e-16,
   "stock": 9.375735578097089e-08
  },
  "a|20|constant": {
   "cost": 4.226218029423689e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 7.143417583312069e-08,
   "planned_negative": 7.143417583312069e-08,
   "refund": 6.083399832984233e-16,
   "stock": 9.02732739803598e-08
  },
  "a|30|constant": {
   "cost": 1.5716180058400508e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.1161589973925106e-07,
   "planned_negative": 1.1161589973925106e-07,
   "refund": 6.083399832984233e-16,
   "stock": 1.1161589973925106e-07
  },
  "a|40|constant": {
   "cost": 3.2936564132787294e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 7.192282366655672e-08,
   "planned_negative": 7.192282366655672e-08,
   "refund": 6.083399832984233e-16,
   "stock": 9.495087344083252e-08
  },
  "a|50|constant": {
   "cost": 2.146292970249923e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 6.593412004607762e-08,
   "planned_negative": 6.593412004607762e-08,
   "refund": 6.083399832984233e-16,
   "stock": 6.593412004607762e-08
  },
  "a|5|constant": {
   "cost": 1.084564787038359e-11,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.0895266431309352e-07,
   "planned_negative": 2.1922577086783222e-08,
   "refund": 6.083399832984233e-16,
   "stock": 1.0715126374968102e-07
  },
  "a|70|constant": {
   "cost": 5.891577758618257e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 5.27472960368621e-08,
   "planned_negative": 5.27472960368621e-08,
   "refund": 8.90911058906286e-16,
   "stock": 5.27472960368621e-08
  },
  "b|10|constant": {
   "cost": 2.0804381181645083e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.2816275835350192e-07,
   "planned_negative": 1.2816275835350192e-07,
   "refund": 1.455097319892351e-15,
   "stock": 1.2816275835350192e-07
  },
  "b|20|constant": {
   "cost": 2.0804381181645083e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 8.351655205836499e-08,
   "planned_negative": 8.351655205836499e-08,
   "refund": 1.455097319892351e-15,
   "stock": 8.351655205836499e-08
  },
  "b|30|constant": {
   "cost": 2.3566311034473027e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.054945920737242e-07,
   "planned_negative": 1.054945920737242e-07,
   "refund": 1.455097319892351e-15,
   "stock": 1.054945920737242e-07
  },
  "b|40|constant": {
   "cost": 9.473756205467801e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.1428580807986789e-07,
   "planned_negative": 1.1428580807986789e-07,
   "refund": 3.3215165367015862e-15,
   "stock": 1.1428580807986789e-07
  },
  "b|50|constant": {
   "cost": 4.663640965712427e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.4065945609829894e-07,
   "planned_negative": 1.4065945609829894e-07,
   "refund": 1.455097319892351e-15,
   "stock": 1.4065945609829894e-07
  },
  "b|5|constant": {
   "cost": 1.808218462062406e-12,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 1.0961716548572473e-07,
   "planned_negative": 3.281377988294506e-08,
   "refund": 1.455097319892351e-15,
   "stock": 1.3946346118391744e-07
  },
  "b|70|constant": {
   "cost": 9.473756205467801e-13,
   "debt": 0.0,
   "opening_reserve_vs_seed": 3.1086244689504383e-15,
   "planned_below_recorded": 5.7142904039933944e-08,
   "planned_negative": 5.7142904039933944e-08,
   "refund": 1.455097319892351e-15,
   "stock": 5.7142904039933944e-08
  }
 },
 "axes_x_and_levy_in_fan_ribbons_cube": true,
 "paths_csv_matches_headline_axes": {
  "a": true,
  "b": true
 },
 "ribbon_share_columns_read_back": true,
 "ribbon_rows_read_back": 9756,
 "dry_equals_direct_max_abs_diff": "not run in the full mode",
 "dry_equals_direct": null
}
```

## 4. One lever at a time: the six's median time (years) and the share not complete by the horizon, the nine's share

| situation | lever | value | six median (P10 to P90) | six not by year 300 | nine not by year 300 |
|---|---|---|---|---|---|
| a | pace x (council parameter) | 5.0 | 175.0 (150.0 to 206.0) | 0.1 | 100.0 |
| a | pace x (council parameter) | 20.0 | 54.0 (42.0 to 74.0) | 0.6 | 46.5 |
| a | pace x (council parameter) | 30.0 | 41.0 (33.0 to 60.0) | 0.8 | 61.3 |
| a | pace x (council parameter) | old x 268c (23.7 a, 49.4 b) | 49.0 (38.0 to 68.0) | 0.7 | 53.1 |
| a | corporate levy (tranche net % of GDP, or constant 2.82) | N2 | 96.0 (79.0 to 119.0) | 0.1 | 7.3 |
| a | corporate levy (tranche net % of GDP, or constant 2.82) | N3 | 96.0 (79.0 to 119.0) | 0.1 | 4.4 |
| a | corporate levy (tranche net % of GDP, or constant 2.82) | constant | 95.0 (78.0 to 118.0) | 0.0 | 3.7 |
| a | end threshold, GBP an adult | 75000.0 | 102.0 (81.0 to 130.0) | 0.2 | 6.7 |
| a | end threshold, GBP an adult | 300000.0 | 91.0 (76.0 to 114.0) | 1.0 | 24.0 |
| a | end threshold, GBP an adult | 600000.0 | 90.0 (74.0 to 126.0) | 1.5 | 32.0 |
| a | threshold path | descent 10m over 40 years | 85.0 (73.0 to 106.0) | 2.1 | 33.4 |
| a | threshold path | descent 10m over 100 years | 90.0 (77.0 to 113.0) | 1.7 | 36.8 |
| a | threshold path | descent 10m over 200 years | 108.0 (88.0 to 138.0) | 1.5 | 29.6 |
| a | threshold path | coupled (milestone 1, floor 0, dwell 5) | 136.0 (94.0 to 188.0) | 0.4 | 31.3 |
| a | fund cost rule (government grant, years) | own | 96.0 (79.0 to 119.0) | 0.5 | 14.1 |
| a | fund cost rule (government grant, years) | g50 20 years, cooperation on | 96.0 (79.0 to 119.0) | 0.5 | 13.9 |
| a | fund cost rule (government grant, years) | g100 10 years, cooperation on | 96.0 (79.0 to 119.0) | 0.5 | 14.1 |
| a | opening short reserve, % of year-1 GDP | 0.0 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | opening short reserve, % of year-1 GDP | 0.25 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | opening short reserve, % of year-1 GDP | 1.0 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | opening short reserve, % of year-1 GDP | 2.0 | 96.0 (78.0 to 118.0) | 0.5 | 13.8 |
| a | pace_carry | off | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 1.0 | 11.0 (8.0 to 32.0) | 1.7 | 78.9 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 2.0 | 11.0 (10.0 to 35.0) | 2.0 | 75.7 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 3.0 | 14.0 (11.0 to 26.0) | 2.4 | 71.6 |
| a | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 5.0 | 17.0 (14.0 to 26.0) | 1.7 | 64.6 |
| a | fund_cap (multiple of L*, release rebated to payers) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| a | fund_cap (multiple of L*, release rebated to payers) | 2.0 | 194.0 (128.0 to 275.0) | 62.2 | 100.0 |
| a | fund_cap (multiple of L*, release rebated to payers) | 3.0 | 121.0 (87.3 to 241.0) | 29.2 | 99.7 |
| a | fund_cap (multiple of L*, release rebated to payers) | 5.0 | 99.0 (79.0 to 209.0) | 20.1 | 98.9 |
| a | l_bound (L* bound, multiple of GDP) | 1.0 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | l_bound (L* bound, multiple of GDP) | 2.0 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | l_bound (L* bound, multiple of GDP) | 3.0 | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | fund size s (S target, A2) | 3.0 | 93.0 (76.0 to 116.0) | 0.6 | 15.9 |
| a | fund cap flag | on | 11.0 (8.0 to 32.0) | 1.7 | 78.7 |
| a | fund running cost o, basis points | 5.0 | 96.0 (79.0 to 119.0) | 0.5 | 9.8 |
| a | fund running cost o, basis points | 55.0 | 96.0 (79.0 to 118.0) | 1.1 | 23.8 |
| a | promise regime | rule | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | promise regime | capped q 1, levy form, deferred | 96.0 (79.0 to 118.0) | 0.5 | 13.5 |
| a | line_growth | persons | 93.0 (77.0 to 115.0) | 0.3 | 12.4 |
| a | line_anchor | arm | 86.0 (74.0 to 104.0) | 0.1 | 11.6 |
| a | incidence_scope | six | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | crash scenario | A1 | 111.0 (95.0 to 134.0) | 1.5 | 22.9 |
| a | crash scenario | A2 | 99.0 (82.0 to 122.0) | 1.3 | 23.3 |
| a | crash scenario | A3 | 127.0 (112.0 to 149.0) | 1.7 | 24.8 |
| a | crash scenario | A4 | 102.0 (84.0 to 126.0) | 1.8 | 25.2 |
| a | incidence of the retired taxes | etb | 96.0 (79.0 to 119.0) | 0.5 | 13.8 |
| a | E1 output level, % | -10.0 | 97.0 (79.0 to 120.0) | 0.3 | 10.8 |
| a | E1 output level, % | -1.0 | 96.0 (79.0 to 119.0) | 0.6 | 13.4 |
| a | E1 output level, % | 1.0 | 96.0 (79.0 to 119.0) | 0.6 | 13.9 |
| a | E1 output level, % | 10.0 | 94.0 (78.0 to 118.0) | 0.9 | 16.7 |
| a | E2 extra growth, points a year | -1.0 | 84.0 (74.0 to 100.0) | 0.0 | 1.6 |
| a | E2 extra growth, points a year | -0.1 | 95.0 (78.0 to 117.0) | 0.4 | 12.3 |
| a | E2 extra growth, points a year | 0.1 | 97.0 (79.0 to 121.0) | 0.8 | 15.0 |
| a | E2 extra growth, points a year | 1.0 | 106.0 (84.0 to 135.0) | 1.6 | 21.8 |
| a | E3 productivity, % | -10.0 | 94.0 (78.0 to 118.0) | 0.4 | 11.6 |
| a | E3 productivity, % | -1.0 | 96.0 (79.0 to 118.0) | 0.6 | 13.5 |
| a | E3 productivity, % | 1.0 | 96.0 (79.0 to 119.0) | 0.6 | 13.9 |
| a | E3 productivity, % | 10.0 | 97.0 (80.0 to 120.0) | 0.9 | 15.2 |
| a | E4 efficiency, % | -10.0 | 95.0 (78.0 to 118.0) | 0.4 | 12.2 |
| a | E4 efficiency, % | -1.0 | 96.0 (79.0 to 118.0) | 0.6 | 13.5 |
| a | E4 efficiency, % | 1.0 | 96.0 (79.0 to 119.0) | 0.6 | 13.9 |
| a | E4 efficiency, % | 10.0 | 96.0 (79.0 to 120.0) | 0.8 | 14.9 |
| a | B1 base growth, points a year | -2.0 | 126.0 (97.0 to 160.0) | 0.6 | 43.2 |
| a | B1 base growth, points a year | -0.5 | 101.0 (82.0 to 129.0) | 0.7 | 14.3 |
| a | B1 base growth, points a year | 0.5 | 90.0 (76.0 to 111.0) | 0.4 | 12.9 |
| a | B1 base growth, points a year | 2.0 | 80.0 (72.0 to 95.0) | 0.0 | 7.4 |
| a | M1 inbound investment, % a year | -2.0 | 96.0 (79.0 to 119.0) | 0.7 | 16.0 |
| a | M1 inbound investment, % a year | -0.5 | 96.0 (79.0 to 119.0) | 0.6 | 14.3 |
| a | M1 inbound investment, % a year | 0.5 | 96.0 (79.0 to 118.0) | 0.5 | 13.3 |
| a | M1 inbound investment, % a year | 2.0 | 95.0 (78.0 to 118.0) | 0.5 | 11.6 |
| a | T1 shock dampening, share | -1.0 | 104.0 (84.0 to 132.0) | 1.2 | 22.1 |
| a | T1 shock dampening, share | -0.25 | 98.0 (80.0 to 123.0) | 1.0 | 15.4 |
| a | T1 shock dampening, share | 0.25 | 93.0 (77.0 to 115.0) | 0.3 | 11.8 |
| a | T1 shock dampening, share | 1.0 | 84.0 (73.0 to 101.1) | 0.0 | 6.9 |
| a | S1 spending share | -0.5 | 96.0 (79.0 to 118.0) | 2.4 | 28.3 |
| a | S1 spending share | -0.1 | 96.0 (79.0 to 118.0) | 0.9 | 16.7 |
| a | S1 spending share | 0.1 | 96.0 (79.0 to 119.0) | 0.4 | 10.3 |
| a | S1 spending share | 0.5 | 96.0 (79.0 to 119.0) | 0.0 | 2.6 |
| a | S1d debt-service inflow, % of GDP | -1.0 | 96.0 (79.0 to 118.0) | 2.2 | 23.6 |
| a | S1d debt-service inflow, % of GDP | -0.25 | 96.0 (79.0 to 118.0) | 0.9 | 16.0 |
| a | S1d debt-service inflow, % of GDP | 0.25 | 96.0 (79.0 to 119.0) | 0.5 | 11.6 |
| a | S1d debt-service inflow, % of GDP | 1.0 | 96.0 (79.0 to 119.0) | 0.1 | 6.9 |
| a | spending-growth scalar e | 0.5 | 96.0 (79.0 to 119.0) | 0.0 | 1.2 |
| a | spending-growth scalar e | 0.75 | 96.0 (79.0 to 119.0) | 0.0 | 4.2 |
| a | spending-growth scalar e | 1.25 | 96.0 (79.0 to 117.0) | 2.1 | 30.6 |
| a | spending-growth scalar e | 1.5 | 95.0 (78.0 to 116.0) | 6.0 | 52.2 |
| b | pace x (council parameter) | 5.0 | 147.0 (136.0 to 163.0) | 0.0 | 100.0 |
| b | pace x (council parameter) | 20.0 | 45.0 (41.0 to 53.0) | 0.0 | 3.3 |
| b | pace x (council parameter) | 30.0 | 34.0 (32.0 to 42.0) | 0.0 | 10.1 |
| b | pace x (council parameter) | old x 268c (23.7 a, 49.4 b) | 25.0 (23.0 to 32.0) | 0.0 | 16.8 |
| b | corporate levy (tranche net % of GDP, or constant 2.82) | N2 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | corporate levy (tranche net % of GDP, or constant 2.82) | N3 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | corporate levy (tranche net % of GDP, or constant 2.82) | constant | 78.0 (72.0 to 88.1) | 0.0 | 0.0 |
| b | end threshold, GBP an adult | 75000.0 | 85.0 (74.0 to 100.0) | 0.0 | 0.8 |
| b | end threshold, GBP an adult | 300000.0 | 75.0 (71.0 to 83.0) | 0.0 | 0.0 |
| b | end threshold, GBP an adult | 600000.0 | 74.0 (71.0 to 81.0) | 0.0 | 0.0 |
| b | threshold path | descent 10m over 40 years | 76.0 (71.0 to 86.0) | 0.0 | 0.0 |
| b | threshold path | descent 10m over 100 years | 77.0 (71.0 to 84.0) | 0.0 | 0.3 |
| b | threshold path | descent 10m over 200 years | 86.0 (79.0 to 93.0) | 0.0 | 5.2 |
| b | threshold path | coupled (milestone 1, floor 0, dwell 5) | 95.0 (82.0 to 107.0) | 0.0 | 6.0 |
| b | fund cost rule (government grant, years) | own | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | fund cost rule (government grant, years) | g50 20 years, cooperation on | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | fund cost rule (government grant, years) | g100 10 years, cooperation on | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | opening short reserve, % of year-1 GDP | 0.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | opening short reserve, % of year-1 GDP | 0.25 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | opening short reserve, % of year-1 GDP | 1.0 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | opening short reserve, % of year-1 GDP | 2.0 | 78.0 (72.0 to 88.0) | 0.0 | 0.0 |
| b | pace_carry | off | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 1.0 | 11.0 (8.0 to 14.0) | 0.0 | 11.9 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 2.0 | 11.0 (10.0 to 17.0) | 0.0 | 17.2 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 3.0 | 14.0 (11.0 to 20.0) | 0.0 | 18.8 |
| b | fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)] | 5.0 | 17.0 (14.0 to 23.0) | 0.0 | 18.2 |
| b | fund_cap (multiple of L*, release rebated to payers) | 1.0 | n/a (n/a to n/a) | 100.0 | 100.0 |
| b | fund_cap (multiple of L*, release rebated to payers) | 2.0 | 145.0 (114.0 to 200.0) | 7.8 | 100.0 |
| b | fund_cap (multiple of L*, release rebated to payers) | 3.0 | 85.0 (74.0 to 101.0) | 0.0 | 77.4 |
| b | fund_cap (multiple of L*, release rebated to payers) | 5.0 | 79.0 (72.0 to 90.0) | 0.0 | 63.1 |
| b | l_bound (L* bound, multiple of GDP) | 1.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | l_bound (L* bound, multiple of GDP) | 2.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | l_bound (L* bound, multiple of GDP) | 3.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | fund size s (S target, A2) | 3.0 | 76.0 (69.0 to 86.0) | 0.0 | 0.0 |
| b | fund cap flag | on | 11.0 (8.0 to 14.0) | 0.0 | 11.8 |
| b | fund running cost o, basis points | 5.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | fund running cost o, basis points | 55.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | promise regime | rule | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | promise regime | capped q 1, levy form, deferred | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | line_growth | persons | 77.0 (72.0 to 86.0) | 0.0 | 0.0 |
| b | line_anchor | arm | 75.0 (71.0 to 81.0) | 0.0 | 0.0 |
| b | incidence_scope | six | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | crash scenario | A1 | 96.0 (88.0 to 107.0) | 0.0 | 1.4 |
| b | crash scenario | A2 | 81.0 (73.0 to 92.0) | 0.0 | 0.4 |
| b | crash scenario | A3 | 115.0 (107.0 to 126.0) | 0.0 | 6.3 |
| b | crash scenario | A4 | 83.0 (75.0 to 94.0) | 0.0 | 0.7 |
| b | incidence of the retired taxes | etb | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E1 output level, % | -10.0 | 79.0 (72.0 to 90.0) | 0.0 | 0.0 |
| b | E1 output level, % | -1.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E1 output level, % | 1.0 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E1 output level, % | 10.0 | 78.0 (72.0 to 88.0) | 0.0 | 0.1 |
| b | E2 extra growth, points a year | -1.0 | 73.0 (71.0 to 78.0) | 0.0 | 0.0 |
| b | E2 extra growth, points a year | -0.1 | 78.0 (72.0 to 87.0) | 0.0 | 0.0 |
| b | E2 extra growth, points a year | 0.1 | 80.0 (72.0 to 91.0) | 0.0 | 0.2 |
| b | E2 extra growth, points a year | 1.0 | 92.0 (76.0 to 113.0) | 0.0 | 11.4 |
| b | E3 productivity, % | -10.0 | 78.0 (72.0 to 88.0) | 0.0 | 0.0 |
| b | E3 productivity, % | -1.0 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E3 productivity, % | 1.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E3 productivity, % | 10.0 | 79.5 (72.0 to 90.0) | 0.0 | 0.0 |
| b | E4 efficiency, % | -10.0 | 78.0 (72.0 to 88.0) | 0.0 | 0.0 |
| b | E4 efficiency, % | -1.0 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E4 efficiency, % | 1.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | E4 efficiency, % | 10.0 | 79.0 (72.0 to 90.0) | 0.0 | 0.1 |
| b | B1 base growth, points a year | -2.0 | 83.0 (75.0 to 93.0) | 0.0 | 0.0 |
| b | B1 base growth, points a year | -0.5 | 80.0 (72.0 to 90.0) | 0.0 | 0.0 |
| b | B1 base growth, points a year | 0.5 | 77.0 (72.0 to 87.0) | 0.0 | 0.3 |
| b | B1 base growth, points a year | 2.0 | 74.0 (71.0 to 82.0) | 0.0 | 0.7 |
| b | M1 inbound investment, % a year | -2.0 | 78.0 (72.0 to 88.0) | 0.0 | 0.0 |
| b | M1 inbound investment, % a year | -0.5 | 79.0 (72.0 to 88.0) | 0.0 | 0.0 |
| b | M1 inbound investment, % a year | 0.5 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | M1 inbound investment, % a year | 2.0 | 79.0 (72.0 to 90.0) | 0.0 | 0.1 |
| b | T1 shock dampening, share | -1.0 | 81.0 (73.0 to 91.0) | 0.0 | 0.0 |
| b | T1 shock dampening, share | -0.25 | 80.0 (72.0 to 90.0) | 0.0 | 0.0 |
| b | T1 shock dampening, share | 0.25 | 77.0 (72.0 to 87.0) | 0.0 | 0.2 |
| b | T1 shock dampening, share | 1.0 | 73.0 (71.0 to 80.0) | 0.0 | 0.5 |
| b | S1 spending share | -0.5 | 79.0 (72.0 to 89.0) | 0.0 | 3.9 |
| b | S1 spending share | -0.1 | 79.0 (72.0 to 89.0) | 0.0 | 0.1 |
| b | S1 spending share | 0.1 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | S1 spending share | 0.5 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | S1d debt-service inflow, % of GDP | -1.0 | 78.0 (72.0 to 89.0) | 0.0 | 0.1 |
| b | S1d debt-service inflow, % of GDP | -0.25 | 78.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | S1d debt-service inflow, % of GDP | 0.25 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | S1d debt-service inflow, % of GDP | 1.0 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | spending-growth scalar e | 0.5 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | spending-growth scalar e | 0.75 | 79.0 (72.0 to 89.0) | 0.0 | 0.0 |
| b | spending-growth scalar e | 1.25 | 79.0 (72.0 to 89.0) | 0.0 | 10.6 |
| b | spending-growth scalar e | 1.5 | 79.0 (72.0 to 89.0) | 0.0 | 32.8 |
| a | rate ceiling tau_m | 0.5 | skipped: schedule levers rebuild the tranche rows and the solved x (294c); the council core takes x as given, so these need the stored 294c solves wired per cell: skipped, ledger row to add | | |
| a | steepness k_ln | 0.5 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| a | anchor tau_0 | 0.08 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| a | route shares and lien rate r_def | I-D13 scenario range | skipped: the kernel reads them from the pack; no study driver sets them: skipped, ledger row to add | | |
| a | GDP draw | history | skipped: 314c sets it in its own driver (the 146r draw); not imported here: skipped, ledger row to add | | |
| a | fund reserves n, p | unranked | skipped: n and p are unranked (320c, parked): skipped | | |
| b | rate ceiling tau_m | 0.5 | skipped: schedule levers rebuild the tranche rows and the solved x (294c); the council core takes x as given, so these need the stored 294c solves wired per cell: skipped, ledger row to add | | |
| b | steepness k_ln | 0.5 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| b | anchor tau_0 | 0.08 | skipped: schedule lever, as the rate ceiling (294c): skipped, ledger row to add | | |
| b | route shares and lien rate r_def | I-D13 scenario range | skipped: the kernel reads them from the pack; no study driver sets them: skipped, ledger row to add | | |
| b | GDP draw | history | skipped: 314c sets it in its own driver (the 146r draw); not imported here: skipped, ledger row to add | | |
| b | fund reserves n, p | unranked | skipped: n and p are unranked (320c, parked): skipped | | |

## 5. The cube

| situation | levy | x | end threshold | gap | six median time | nine not by year 300, % | promise severity | fund failure % (1e-9, numerical, not material) |
|---|---|---:|---|---|---:|---:|---:|---:|
| a | N1 | 5.0 | 300000 | a | 169.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 300000 | a | 91.0 | 24.0 | 0.000 | 0.0 |
| a | N1 | 20.0 | 300000 | a | 51.0 | 59.5 | 0.000 | 0.0 |
| a | N1 | 30.0 | 300000 | a | 38.0 | 70.1 | 0.000 | 0.0 |
| a | N1 | 40.0 | 300000 | a | 31.0 | 73.6 | 0.000 | 0.0 |
| a | N1 | 50.0 | 300000 | a | 27.0 | 74.8 | 0.000 | 0.0 |
| a | N1 | 70.0 | 300000 | a | 24.0 | 75.3 | 0.000 | 0.0 |
| a | N1 | 5.0 | 300000 | a+B1 1.0 | 153.5 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 300000 | a+B1 1.0 | 83.0 | 16.4 | 0.000 | 0.0 |
| a | N1 | 20.0 | 300000 | a+B1 1.0 | 47.0 | 38.0 | 0.000 | 0.0 |
| a | N1 | 30.0 | 300000 | a+B1 1.0 | 36.0 | 47.4 | 0.000 | 0.0 |
| a | N1 | 40.0 | 300000 | a+B1 1.0 | 30.0 | 49.4 | 0.000 | 0.0 |
| a | N1 | 50.0 | 300000 | a+B1 1.0 | 25.0 | 50.0 | 0.000 | 0.0 |
| a | N1 | 70.0 | 300000 | a+B1 1.0 | 23.0 | 51.1 | 0.000 | 0.0 |
| a | N1 | 5.0 | 300000 | a+e 0.8 | 169.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 300000 | a+e 0.8 | 91.0 | 11.5 | 0.000 | 0.0 |
| a | N1 | 20.0 | 300000 | a+e 0.8 | 51.0 | 38.2 | 0.000 | 0.0 |
| a | N1 | 30.0 | 300000 | a+e 0.8 | 39.0 | 45.7 | 0.000 | 0.0 |
| a | N1 | 40.0 | 300000 | a+e 0.8 | 32.0 | 48.0 | 0.000 | 0.0 |
| a | N1 | 50.0 | 300000 | a+e 0.8 | 27.0 | 49.2 | 0.000 | 0.0 |
| a | N1 | 70.0 | 300000 | a+e 0.8 | 24.0 | 49.3 | 0.000 | 0.0 |
| a | N1 | 5.0 | 75000 | a | 180.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 75000 | a | 102.0 | 6.7 | 0.000 | 0.0 |
| a | N1 | 20.0 | 75000 | a | 59.0 | 29.0 | 0.000 | 0.0 |
| a | N1 | 30.0 | 75000 | a | 45.0 | 42.9 | 0.000 | 0.0 |
| a | N1 | 40.0 | 75000 | a | 37.5 | 51.1 | 0.000 | 0.0 |
| a | N1 | 50.0 | 75000 | a | 31.0 | 56.9 | 0.000 | 0.0 |
| a | N1 | 70.0 | 75000 | a | 27.0 | 60.5 | 0.000 | 0.0 |
| a | N1 | 5.0 | 75000 | a+B1 1.0 | 159.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 75000 | a+B1 1.0 | 89.0 | 7.0 | 0.000 | 0.0 |
| a | N1 | 20.0 | 75000 | a+B1 1.0 | 52.0 | 25.2 | 0.000 | 0.0 |
| a | N1 | 30.0 | 75000 | a+B1 1.0 | 40.0 | 36.2 | 0.000 | 0.0 |
| a | N1 | 40.0 | 75000 | a+B1 1.0 | 33.0 | 43.0 | 0.000 | 0.0 |
| a | N1 | 50.0 | 75000 | a+B1 1.0 | 27.0 | 48.6 | 0.000 | 0.0 |
| a | N1 | 70.0 | 75000 | a+B1 1.0 | 25.0 | 53.2 | 0.000 | 0.0 |
| a | N1 | 5.0 | 75000 | a+e 0.8 | 180.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | 75000 | a+e 0.8 | 102.0 | 3.1 | 0.000 | 0.0 |
| a | N1 | 20.0 | 75000 | a+e 0.8 | 59.0 | 16.9 | 0.000 | 0.0 |
| a | N1 | 30.0 | 75000 | a+e 0.8 | 45.0 | 28.6 | 0.000 | 0.0 |
| a | N1 | 40.0 | 75000 | a+e 0.8 | 38.0 | 36.1 | 0.000 | 0.0 |
| a | N1 | 50.0 | 75000 | a+e 0.8 | 31.0 | 43.1 | 0.000 | 0.0 |
| a | N1 | 70.0 | 75000 | a+e 0.8 | 27.0 | 47.6 | 0.000 | 0.0 |
| a | N1 | 5.0 | fixed | a | 175.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | fixed | a | 96.0 | 13.8 | 0.000 | 0.0 |
| a | N1 | 20.0 | fixed | a | 54.0 | 46.5 | 0.000 | 0.0 |
| a | N1 | 30.0 | fixed | a | 41.0 | 61.3 | 0.000 | 0.0 |
| a | N1 | 40.0 | fixed | a | 34.0 | 68.1 | 0.000 | 0.0 |
| a | N1 | 50.0 | fixed | a | 28.0 | 72.7 | 0.000 | 0.0 |
| a | N1 | 70.0 | fixed | a | 25.0 | 75.7 | 0.000 | 0.0 |
| a | N1 | 5.0 | fixed | a+B1 1.0 | 157.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | fixed | a+B1 1.0 | 86.0 | 11.0 | 0.000 | 0.0 |
| a | N1 | 20.0 | fixed | a+B1 1.0 | 49.0 | 35.0 | 0.000 | 0.0 |
| a | N1 | 30.0 | fixed | a+B1 1.0 | 38.0 | 47.0 | 0.000 | 0.0 |
| a | N1 | 40.0 | fixed | a+B1 1.0 | 31.0 | 55.3 | 0.000 | 0.0 |
| a | N1 | 50.0 | fixed | a+B1 1.0 | 26.0 | 60.1 | 0.000 | 0.0 |
| a | N1 | 70.0 | fixed | a+B1 1.0 | 24.0 | 62.6 | 0.000 | 0.0 |
| a | N1 | 5.0 | fixed | a+e 0.8 | 175.0 | 100.0 | 0.000 | 0.0 |
| a | N1 | 10.0 | fixed | a+e 0.8 | 96.0 | 5.3 | 0.000 | 0.0 |
| a | N1 | 20.0 | fixed | a+e 0.8 | 54.0 | 29.4 | 0.000 | 0.0 |
| a | N1 | 30.0 | fixed | a+e 0.8 | 42.0 | 42.1 | 0.000 | 0.0 |
| a | N1 | 40.0 | fixed | a+e 0.8 | 34.0 | 50.2 | 0.000 | 0.0 |
| a | N1 | 50.0 | fixed | a+e 0.8 | 28.0 | 54.3 | 0.000 | 0.0 |
| a | N1 | 70.0 | fixed | a+e 0.8 | 25.0 | 57.2 | 0.000 | 0.0 |
| a | N2 | 5.0 | 300000 | a | 169.0 | 100.0 | 0.000 | 0.0 |
| a | N2 | 10.0 | 300000 | a | 91.0 | 13.7 | 0.000 | 0.0 |
| a | N2 | 20.0 | 300000 | a | 51.0 | 46.4 | 0.000 | 0.0 |
| a | N2 | 30.0 | 300000 | a | 39.0 | 59.5 | 0.000 | 0.0 |
| a | N2 | 40.0 | 300000 | a | 32.0 | 64.0 | 0.000 | 0.0 |
| a | N2 | 50.0 | 300000 | a | 26.0 | 66.7 | 0.000 | 0.0 |
| a | N2 | 70.0 | 300000 | a | 24.0 | 68.0 | 0.000 | 0.0 |
| a | N2 | 5.0 | 75000 | a | 180.0 | 100.0 | 0.000 | 0.0 |
| a | N2 | 10.0 | 75000 | a | 102.0 | 4.1 | 0.000 | 0.0 |
| a | N2 | 20.0 | 75000 | a | 59.0 | 21.0 | 0.000 | 0.0 |
| a | N2 | 30.0 | 75000 | a | 45.0 | 33.0 | 0.000 | 0.0 |
| a | N2 | 40.0 | 75000 | a | 37.0 | 39.4 | 0.000 | 0.0 |
| a | N2 | 50.0 | 75000 | a | 31.0 | 45.8 | 0.000 | 0.0 |
| a | N2 | 70.0 | 75000 | a | 27.0 | 49.9 | 0.000 | 0.0 |
| a | N2 | 5.0 | fixed | a | 175.0 | 100.0 | 0.000 | 0.0 |
| a | N2 | 10.0 | fixed | a | 96.0 | 7.3 | 0.000 | 0.0 |
| a | N2 | 20.0 | fixed | a | 54.0 | 35.0 | 0.000 | 0.0 |
| a | N2 | 30.0 | fixed | a | 42.0 | 48.5 | 0.000 | 0.0 |
| a | N2 | 40.0 | fixed | a | 34.0 | 56.3 | 0.000 | 0.0 |
| a | N2 | 50.0 | fixed | a | 28.0 | 62.1 | 0.000 | 0.0 |
| a | N2 | 70.0 | fixed | a | 25.0 | 64.4 | 0.000 | 0.0 |
| a | N3 | 5.0 | 300000 | a | 169.0 | 100.0 | 0.000 | 0.0 |
| a | N3 | 10.0 | 300000 | a | 91.0 | 7.4 | 0.000 | 0.0 |
| a | N3 | 20.0 | 300000 | a | 51.0 | 34.6 | 0.000 | 0.0 |
| a | N3 | 30.0 | 300000 | a | 39.0 | 47.0 | 0.000 | 0.0 |
| a | N3 | 40.0 | 300000 | a | 32.0 | 53.5 | 0.000 | 0.0 |
| a | N3 | 50.0 | 300000 | a | 26.0 | 56.2 | 0.000 | 0.0 |
| a | N3 | 70.0 | 300000 | a | 24.0 | 58.5 | 0.000 | 0.0 |
| a | N3 | 5.0 | 75000 | a | 180.0 | 100.0 | 0.000 | 0.0 |
| a | N3 | 10.0 | 75000 | a | 102.0 | 3.2 | 0.000 | 0.0 |
| a | N3 | 20.0 | 75000 | a | 59.0 | 14.1 | 0.000 | 0.0 |
| a | N3 | 30.0 | 75000 | a | 45.0 | 23.7 | 0.000 | 0.0 |
| a | N3 | 40.0 | 75000 | a | 37.0 | 29.7 | 0.000 | 0.0 |
| a | N3 | 50.0 | 75000 | a | 30.0 | 36.1 | 0.000 | 0.0 |
| a | N3 | 70.0 | 75000 | a | 27.0 | 39.8 | 0.000 | 0.0 |
| a | N3 | 5.0 | fixed | a | 175.0 | 100.0 | 0.000 | 0.0 |
| a | N3 | 10.0 | fixed | a | 96.0 | 4.4 | 0.000 | 0.0 |
| a | N3 | 20.0 | fixed | a | 54.0 | 24.7 | 0.000 | 0.0 |
| a | N3 | 30.0 | fixed | a | 41.0 | 37.2 | 0.000 | 0.0 |
| a | N3 | 40.0 | fixed | a | 34.0 | 44.4 | 0.000 | 0.0 |
| a | N3 | 50.0 | fixed | a | 28.0 | 50.7 | 0.000 | 0.0 |
| a | N3 | 70.0 | fixed | a | 25.0 | 54.1 | 0.000 | 0.0 |
| a | constant | 5.0 | 300000 | a | 168.0 | 100.0 | 0.000 | 0.0 |
| a | constant | 10.0 | 300000 | a | 90.0 | 5.9 | 0.000 | 0.0 |
| a | constant | 20.0 | 300000 | a | 50.0 | 35.3 | 0.000 | 0.0 |
| a | constant | 30.0 | 300000 | a | 38.0 | 50.8 | 0.000 | 0.0 |
| a | constant | 40.0 | 300000 | a | 31.0 | 58.3 | 0.000 | 0.0 |
| a | constant | 50.0 | 300000 | a | 24.0 | 63.3 | 0.000 | 0.0 |
| a | constant | 70.0 | 300000 | a | 22.0 | 66.3 | 0.000 | 0.0 |
| a | constant | 5.0 | 75000 | a | 180.0 | 100.0 | 0.000 | 0.0 |
| a | constant | 10.0 | 75000 | a | 101.0 | 2.8 | 0.000 | 0.0 |
| a | constant | 20.0 | 75000 | a | 59.0 | 13.0 | 0.000 | 0.0 |
| a | constant | 30.0 | 75000 | a | 45.0 | 23.0 | 0.000 | 0.0 |
| a | constant | 40.0 | 75000 | a | 37.0 | 30.4 | 0.000 | 0.0 |
| a | constant | 50.0 | 75000 | a | 30.0 | 37.0 | 0.000 | 0.0 |
| a | constant | 70.0 | 75000 | a | 26.0 | 41.2 | 0.000 | 0.0 |
| a | constant | 5.0 | fixed | a | 174.0 | 100.0 | 0.000 | 0.0 |
| a | constant | 10.0 | fixed | a | 95.0 | 3.7 | 0.000 | 0.0 |
| a | constant | 20.0 | fixed | a | 54.0 | 24.3 | 0.000 | 0.0 |
| a | constant | 30.0 | fixed | a | 41.0 | 38.4 | 0.000 | 0.0 |
| a | constant | 40.0 | fixed | a | 33.0 | 47.8 | 0.000 | 0.0 |
| a | constant | 50.0 | fixed | a | 27.0 | 54.7 | 0.000 | 0.0 |
| a | constant | 70.0 | fixed | a | 23.0 | 58.7 | 0.000 | 0.0 |
| b | N1 | 5.0 | 300000 | b | 141.0 | 100.0 | 0.000 | 0.0 |
| b | N1 | 10.0 | 300000 | b | 75.0 | 0.0 | 0.000 | 0.0 |
| b | N1 | 20.0 | 300000 | b | 43.0 | 0.0 | 0.000 | 0.0 |
| b | N1 | 30.0 | 300000 | b | 33.0 | 0.3 | 0.000 | 0.0 |
| b | N1 | 40.0 | 300000 | b | 28.0 | 0.5 | 0.000 | 0.0 |
| b | N1 | 50.0 | 300000 | b | 24.0 | 0.8 | 0.000 | 0.0 |
| b | N1 | 70.0 | 300000 | b | 22.0 | 0.9 | 0.000 | 0.0 |
| b | N1 | 5.0 | 75000 | b | 156.0 | 100.0 | 0.000 | 0.0 |
| b | N1 | 10.0 | 75000 | b | 85.0 | 0.8 | 0.000 | 0.0 |
| b | N1 | 20.0 | 75000 | b | 48.0 | 10.0 | 0.000 | 0.0 |
| b | N1 | 30.0 | 75000 | b | 37.0 | 20.3 | 0.000 | 0.0 |
| b | N1 | 40.0 | 75000 | b | 30.0 | 27.2 | 0.000 | 0.0 |
| b | N1 | 50.0 | 75000 | b | 25.0 | 34.6 | 0.000 | 0.0 |
| b | N1 | 70.0 | 75000 | b | 23.0 | 39.7 | 0.000 | 0.0 |
| b | N1 | 5.0 | fixed | b | 147.0 | 100.0 | 0.000 | 0.0 |
| b | N1 | 10.0 | fixed | b | 79.0 | 0.0 | 0.000 | 0.0 |
| b | N1 | 20.0 | fixed | b | 45.0 | 3.3 | 0.000 | 0.0 |
| b | N1 | 30.0 | fixed | b | 34.0 | 10.1 | 0.000 | 0.0 |
| b | N1 | 40.0 | fixed | b | 29.0 | 14.0 | 0.000 | 0.0 |
| b | N1 | 50.0 | fixed | b | 24.0 | 16.5 | 0.000 | 0.0 |
| b | N1 | 70.0 | fixed | b | 22.0 | 18.1 | 0.000 | 0.0 |
| b | N2 | 5.0 | 300000 | b | 141.0 | 100.0 | 0.000 | 0.0 |
| b | N2 | 10.0 | 300000 | b | 75.0 | 0.0 | 0.000 | 0.0 |
| b | N2 | 20.0 | 300000 | b | 43.0 | 0.0 | 0.000 | 0.0 |
| b | N2 | 30.0 | 300000 | b | 33.0 | 0.0 | 0.000 | 0.0 |
| b | N2 | 40.0 | 300000 | b | 28.0 | 0.2 | 0.000 | 0.0 |
| b | N2 | 50.0 | 300000 | b | 24.0 | 0.3 | 0.000 | 0.0 |
| b | N2 | 70.0 | 300000 | b | 22.0 | 0.5 | 0.000 | 0.0 |
| b | N2 | 5.0 | 75000 | b | 156.0 | 100.0 | 0.000 | 0.0 |
| b | N2 | 10.0 | 75000 | b | 85.0 | 0.3 | 0.000 | 0.0 |
| b | N2 | 20.0 | 75000 | b | 48.0 | 5.9 | 0.000 | 0.0 |
| b | N2 | 30.0 | 75000 | b | 37.0 | 13.6 | 0.000 | 0.0 |
| b | N2 | 40.0 | 75000 | b | 30.0 | 19.2 | 0.000 | 0.0 |
| b | N2 | 50.0 | 75000 | b | 25.0 | 24.3 | 0.000 | 0.0 |
| b | N2 | 70.0 | 75000 | b | 23.0 | 29.1 | 0.000 | 0.0 |
| b | N2 | 5.0 | fixed | b | 147.0 | 100.0 | 0.000 | 0.0 |
| b | N2 | 10.0 | fixed | b | 79.0 | 0.0 | 0.000 | 0.0 |
| b | N2 | 20.0 | fixed | b | 45.0 | 1.2 | 0.000 | 0.0 |
| b | N2 | 30.0 | fixed | b | 34.0 | 5.4 | 0.000 | 0.0 |
| b | N2 | 40.0 | fixed | b | 29.0 | 8.0 | 0.000 | 0.0 |
| b | N2 | 50.0 | fixed | b | 24.0 | 10.0 | 0.000 | 0.0 |
| b | N2 | 70.0 | fixed | b | 22.0 | 12.3 | 0.000 | 0.0 |
| b | N3 | 5.0 | 300000 | b | 141.0 | 100.0 | 0.000 | 0.0 |
| b | N3 | 10.0 | 300000 | b | 75.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 20.0 | 300000 | b | 43.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 30.0 | 300000 | b | 33.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 40.0 | 300000 | b | 28.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 50.0 | 300000 | b | 24.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 70.0 | 300000 | b | 22.0 | 0.2 | 0.000 | 0.0 |
| b | N3 | 5.0 | 75000 | b | 156.0 | 100.0 | 0.000 | 0.0 |
| b | N3 | 10.0 | 75000 | b | 85.0 | 0.2 | 0.000 | 0.0 |
| b | N3 | 20.0 | 75000 | b | 48.0 | 3.4 | 0.000 | 0.0 |
| b | N3 | 30.0 | 75000 | b | 37.0 | 8.5 | 0.000 | 0.0 |
| b | N3 | 40.0 | 75000 | b | 30.0 | 12.4 | 0.000 | 0.0 |
| b | N3 | 50.0 | 75000 | b | 25.0 | 16.8 | 0.000 | 0.0 |
| b | N3 | 70.0 | 75000 | b | 23.0 | 20.2 | 0.000 | 0.0 |
| b | N3 | 5.0 | fixed | b | 147.0 | 100.0 | 0.000 | 0.0 |
| b | N3 | 10.0 | fixed | b | 78.0 | 0.0 | 0.000 | 0.0 |
| b | N3 | 20.0 | fixed | b | 45.0 | 0.4 | 0.000 | 0.0 |
| b | N3 | 30.0 | fixed | b | 34.0 | 2.2 | 0.000 | 0.0 |
| b | N3 | 40.0 | fixed | b | 29.0 | 3.9 | 0.000 | 0.0 |
| b | N3 | 50.0 | fixed | b | 24.0 | 5.5 | 0.000 | 0.0 |
| b | N3 | 70.0 | fixed | b | 22.0 | 6.7 | 0.000 | 0.0 |
| b | constant | 5.0 | 300000 | b | 140.0 | 100.0 | 0.000 | 0.0 |
| b | constant | 10.0 | 300000 | b | 75.0 | 0.0 | 0.000 | 0.0 |
| b | constant | 20.0 | 300000 | b | 42.0 | 0.0 | 0.000 | 0.0 |
| b | constant | 30.0 | 300000 | b | 33.0 | 0.0 | 0.000 | 0.0 |
| b | constant | 40.0 | 300000 | b | 28.0 | 0.1 | 0.000 | 0.0 |
| b | constant | 50.0 | 300000 | b | 24.0 | 0.2 | 0.000 | 0.0 |
| b | constant | 70.0 | 300000 | b | 22.0 | 0.3 | 0.000 | 0.0 |
| b | constant | 5.0 | 75000 | b | 156.0 | 100.0 | 0.000 | 0.0 |
| b | constant | 10.0 | 75000 | b | 84.0 | 0.2 | 0.000 | 0.0 |
| b | constant | 20.0 | 75000 | b | 48.0 | 3.4 | 0.000 | 0.0 |
| b | constant | 30.0 | 75000 | b | 36.0 | 8.7 | 0.000 | 0.0 |
| b | constant | 40.0 | 75000 | b | 29.0 | 13.1 | 0.000 | 0.0 |
| b | constant | 50.0 | 75000 | b | 24.0 | 18.0 | 0.000 | 0.0 |
| b | constant | 70.0 | 75000 | b | 22.0 | 22.6 | 0.000 | 0.0 |
| b | constant | 5.0 | fixed | b | 147.0 | 100.0 | 0.000 | 0.0 |
| b | constant | 10.0 | fixed | b | 78.0 | 0.0 | 0.000 | 0.0 |
| b | constant | 20.0 | fixed | b | 44.0 | 0.3 | 0.000 | 0.0 |
| b | constant | 30.0 | fixed | b | 33.0 | 3.3 | 0.000 | 0.0 |
| b | constant | 40.0 | fixed | b | 28.0 | 5.5 | 0.000 | 0.0 |
| b | constant | 50.0 | fixed | b | 24.0 | 8.4 | 0.000 | 0.0 |
| b | constant | 70.0 | fixed | b | 22.0 | 10.8 | 0.000 | 0.0 |
