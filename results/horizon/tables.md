# 295c tables (run output in out; every figure carries brief 295c and the run id of the commit that wrote it)

## 0. Where the 300-year runs stop (the household arm's I1 check; ladder units: 50 paths, situation a, scenario none)

| unit | horizon | status | year | family-value failing lines | pension failing lines | abs diff / tolerance (family) | pension abs diff | largest pension |
|---|---:|---|---:|---:|---:|---|---:|---:|
| ladder_101 | 101 | ok |  |  |  |  /  |  |  |
| ladder_110 | 110 | ok |  |  |  |  /  |  |  |
| ladder_130 | 130 | ok |  |  |  |  /  |  |  |
| ladder_160 | 160 | ok |  |  |  |  /  |  |  |
| ladder_200 | 200 | ok |  |  |  |  /  |  |  |
| ladder_250 | 250 | ok |  |  |  |  /  |  |  |
| study_a_300_none | 300 | ok |  |  |  |  /  |  |  |
| scale_300_50 | 300 | ok |  |  |  |  /  |  |  |

## 1. Neutral check: horizon 100 through the option against 268c (first 1,000 paths, x_used, scenario none)

| situation | x | political failures | stored | fund failures | stored | differences |
|---|---:|---:|---:|---:|---:|---:|
| a | 23.7 | 236 | 236 | 2 | 2 | 0 |
| b | 49.4 | 193 | 193 | 0 | 0 | 0 |

## 2. The first 90 years of the 300-year run against the 100-year run (200 paths, scenario none, decade values at years 10 to 90)

| situation | measure | equal | largest difference |
|---|---|---|---:|
| a | L_pct_gdp | True | 0 |
| a | L_over_Lstar | True | 0 |
| a | replaced_six | True | 0 |
| a | replaced_nine | True | 0 |
| a | D_pct_gdp | True | 0 |
| a | receipts_pct_gdp | True | 0 |
| a | calendar_year_six, paths done by year 99 in the 100-year run (n=200) | True | extra finishers in the 300-year run by year 99: 0 |
| a | calendar_year_nine, paths done by year 99 in the 100-year run (n=103) | True | extra finishers in the 300-year run by year 99: 0 |
| b | L_pct_gdp | True | 0 |
| b | L_over_Lstar | True | 0 |
| b | replaced_six | True | 0 |
| b | replaced_nine | True | 0 |
| b | D_pct_gdp | True | 0 |
| b | receipts_pct_gdp | True | 0 |
| b | calendar_year_six, paths done by year 99 in the 100-year run (n=200) | True | extra finishers in the 300-year run by year 99: 0 |
| b | calendar_year_nine, paths done by year 99 in the 100-year run (n=193) | True | extra finishers in the 300-year run by year 99: 0 |

## 3. Finished by calendar year, share of all 200 paths (the six taxes / the nine), and never within the horizon

| situation | scenario | horizon | by 100 | by 150 | by 200 | by 250 | by 300 | never |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| a | none | 100 | 100 / 53% |  |  |  |  | 0 / 47% |
| a | none | 300 | 100 / 53% | 100 / 70% | 100 / 72% | 100 / 76% | 100 / 80% | 0 / 20% |
| a | A1 | 100 | 100 / 12% |  |  |  |  | 0 / 88% |
| a | A1 | 300 | 100 / 12% | 100 / 52% | 100 / 54% | 100 / 58% | 100 / 66% | 0 / 34% |
| a | A2 | 100 | 100 / 43% |  |  |  |  | 0 / 57% |
| a | A2 | 300 | 100 / 42% | 100 / 55% | 100 / 60% | 100 / 65% | 100 / 69% | 0 / 31% |
| a | A3 | 100 | 100 / 0% |  |  |  |  | 0 / 100% |
| a | A3 | 300 | 100 / 0% | 100 / 52% | 100 / 55% | 100 / 57% | 100 / 64% | 0 / 36% |
| a | A4 | 100 | 100 / 40% |  |  |  |  | 0 / 60% |
| a | A4 | 300 | 100 / 40% | 100 / 53% | 100 / 59% | 100 / 64% | 100 / 70% | 0 / 30% |
| b | none | 100 | 100 / 96% |  |  |  |  | 0 / 4% |
| b | none | 300 | 100 / 96% | 100 / 100% | 100 / 100% | 100 / 100% | 100 / 100% | 0 / 0% |
| b | A1 | 100 | 100 / 40% |  |  |  |  | 0 / 60% |
| b | A1 | 300 | 100 / 40% | 100 / 84% | 100 / 93% | 100 / 96% | 100 / 98% | 0 / 2% |
| b | A2 | 100 | 100 / 74% |  |  |  |  | 0 / 26% |
| b | A2 | 300 | 100 / 76% | 100 / 100% | 100 / 100% | 100 / 100% | 100 / 100% | 0 / 0% |
| b | A3 | 100 | 100 / 14% |  |  |  |  | 0 / 86% |
| b | A3 | 300 | 100 / 14% | 100 / 68% | 100 / 82% | 100 / 89% | 100 / 96% | 0 / 4% |
| b | A4 | 100 | 100 / 76% |  |  |  |  | 0 / 24% |
| b | A4 | 300 | 100 / 76% | 100 / 100% | 100 / 100% | 100 / 100% | 100 / 100% | 0 / 0% |

## 4. Political and fund failure over the horizon (share of 200 paths)

| situation | scenario | 100 years: political | fund | 300 years: political | fund |
|---|---|---:|---:|---:|---:|
| a | none | 25.5% | 0.0% | 48.5% | 11.0% |
| a | A1 | 29.5% | 1.5% | 69.5% | 12.5% |
| a | A2 | 38.5% | 1.0% | 63.0% | 17.5% |
| a | A3 | 12.0% | 0.0% | 66.0% | 9.5% |
| a | A4 | 41.5% | 1.0% | 65.5% | 17.0% |
| b | none | 23.0% | 0.0% | 26.5% | 0.0% |
| b | A1 | 80.0% | 2.0% | 89.0% | 4.5% |
| b | A2 | 49.5% | 0.0% | 60.0% | 0.5% |
| b | A3 | 80.0% | 1.5% | 95.5% | 5.0% |
| b | A4 | 55.0% | 4.5% | 64.0% | 5.0% |

## 5. The state of the 300-year run at years 100 to 300 (scenario none; median and p10 to p90 over 200 paths)

| situation | year | fund L, % of GDP | six replaced | nine replaced | M1a, % GDP | M1d, % GDP |
|---|---:|---|---|---|---|---|
| a | 100 | 1.01e+03 (0 to 8.62e+03) | 1 (1 to 1) | 1 (0.608 to 1) | 2.04 (-5.11 to 14.7) | 31.5 (19.1 to 31.5) |
| a | 150 | 1.67e+03 (0 to 3.23e+04) | 1 (1 to 1) | 1 (0.643 to 1) | 15.1 (3.34 to 40.8) | 31.5 (20.2 to 31.5) |
| a | 200 | 2.75e+03 (0 to 1.21e+05) | 1 (1 to 1) | 1 (0.67 to 1) | 0 (-0.737 to 4.48) | 31.5 (21.1 to 31.5) |
| a | 250 | 1.17e+04 (0 to 4.26e+05) | 1 (1 to 1) | 1 (0.715 to 1) | 0.0774 (-0.0667 to 0.648) | 31.5 (22.5 to 31.5) |
| a | 300 | 3.38e+04 (35.5 to 1.91e+06) | 1 (1 to 1) | 1 (0.765 to 1) | 1.83e+03 (122 to 1.81e+04) | 31.5 (24.1 to 31.5) |
| b | 100 | 1.91e+03 (141 to 1.21e+04) | 1 (1 to 1) | 1 (1 to 1) | 0.292 (-2.76 to 44.5) | 31.5 (31.5 to 31.5) |
| b | 150 | 7.55e+03 (1.45e+03 to 4.64e+04) | 1 (1 to 1) | 1 (1 to 1) | 45.2 (13.3 to 164) | 31.5 (31.5 to 31.5) |
| b | 200 | 2.73e+04 (3.46e+03 to 2.04e+05) | 1 (1 to 1) | 1 (1 to 1) | 0 (-0.0689 to 0.157) | 31.5 (31.5 to 31.5) |
| b | 250 | 1.19e+05 (7.79e+03 to 9.46e+05) | 1 (1 to 1) | 1 (1 to 1) | 0.0774 (-0.000614 to 0.0774) | 31.5 (31.5 to 31.5) |
| b | 300 | 3.86e+05 (2.36e+04 to 3.34e+06) | 1 (1 to 1) | 1 (1 to 1) | 2e+04 (2.05e+03 to 1.47e+05) | 31.5 (31.5 to 31.5) |

## 6. What a run costs (one process per unit; seconds are run plus collect; memory is the process peak)

| unit | horizon | paths | seconds | peak MB |
|---|---:|---:|---:|---:|
| study_a_100_none | 100 | 200 | 6.0 | 338.5 |
| scale_100_200 | 100 | 200 | 5.99 | 338.7 |
| neutral_a | 100 | 1000 | 22.32 | 1469.6 |
| scale_100_1000 | 100 | 1000 | 22.69 | 1471.9 |
| ladder_101 | 101 | 50 | 1.55 | 156.7 |
| ladder_110 | 110 | 50 | 1.65 | 166.8 |
| ladder_130 | 130 | 50 | 1.96 | 187.8 |
| ladder_160 | 160 | 50 | 2.38 | 220.5 |
| ladder_200 | 200 | 50 | 3.04 | 265.5 |
| ladder_250 | 250 | 50 | 3.71 | 316.4 |
| scale_300_50 | 300 | 50 | 4.39 | 357.6 |
| scale_300_100 | 300 | 100 | 7.93 | 626.8 |
| study_a_300_none | 300 | 200 | 18.28 | 933.9 |
| scale_300_400 | 300 | 400 | 29.49 | 1781.5 |
| scale_300_1000 | 300 | 1000 | 64.34 | 4321.1 |

| horizon | seconds per path | fixed seconds | MB per path | fixed MB | 10,000 paths: seconds, MB (straight-line fit) |
|---:|---:|---:|---:|---:|---|
| 100 | 0.0206 | 1.9 | 1.415 | 56 | 208 s, 14207 MB |
| 300 | 0.0621 | 3.2 | 4.156 | 150 | 624 s, 41712 MB |
