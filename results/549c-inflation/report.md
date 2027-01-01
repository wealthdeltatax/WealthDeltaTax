# 549c: what taxing inflation would do

Run 53043001401 (brief 549c, commit da818e4c, main with 554c's defaults): 508c's area and end-point arms on the two central scenarios, inflation_tax p = 0, 2 and 4% a year, 3 seeds, 36 cell-seeds, none failed. Artifact sha256 by group: 0 `be1cb20ec6ef20f970eb5df49b3c7ef82085daa8d7363f5b73e6758a55fd1296`, 1 `86bb6edd45f4bbf749d7be4726d613589b098f497192b7582e084896436b2934`, 2 `a3226e262204a415ea0a8ffb0b19318cd343dcb616c555e5650fed77e82f88c1`. Rows: `rows.csv`; every changed measure: `tables.md`; yearly series: `series.csv.gz`. Figures are means over seeds of the model's path medians unless named otherwise. They are model results under named scenarios, not forecasts. The model does not choose whether to tax inflation.

## What moves
- Receipts in years 1 to 30 rise with p in all four cases.
- Refunds summed over the 300 years (bn, median path) fall steeply.
- Summed tax in billions over the 300 years also falls, although early receipts rise. The run does not trace why.
- The taxes are retired earlier (median year).
- Paths reaching tier 1 fall. Paths with a management failure stay at 0.4% or less; differences that small are within seed noise.
- Effective rates in life rise in every decile group shown.

## Receipts and refunds
| measure | rule, scenario | p = 0 | 2% | 4% |
|---|---|---|---|---|
| receipts, % of GDP, years 1 to 30 | area, W0-a | 3.74 | 4.32 | 4.88 |
| receipts, % of GDP, years 1 to 30 | area, W0-b | 5.37 | 6.26 | 7.06 |
| receipts, % of GDP, years 1 to 30 | end-point, W0-a | 4.14 | 4.69 | 5.24 |
| receipts, % of GDP, years 1 to 30 | end-point, W0-b | 5.94 | 6.79 | 7.55 |
| tax summed over 300 years, bn | area, W0-a | 258419 | 193748 | 173392 |
| tax summed over 300 years, bn | area, W0-b | 1083053 | 585226 | 371358 |
| tax summed over 300 years, bn | end-point, W0-a | 190904 | 154836 | 145886 |
| tax summed over 300 years, bn | end-point, W0-b | 755162 | 449409 | 298095 |
| refunds summed over 300 years, bn (negative) | area, W0-a | -33024 | -8855 | -2983 |
| refunds summed over 300 years, bn (negative) | area, W0-b | -13745 | -1362 | -213 |
| refunds summed over 300 years, bn (negative) | end-point, W0-a | -15242 | -4279 | -1567 |
| refunds summed over 300 years, bn (negative) | end-point, W0-b | -6394 | -739 | -118 |

## Retirement pace and fund
| measure | rule, scenario | p = 0 | 2% | 4% |
|---|---|---|---|---|
| retirement year, median | area, W0-a | 87.3 | 82.3 | 79.3 |
| retirement year, median | area, W0-b | 67.3 | 64.3 | 61.3 |
| retirement year, median | end-point, W0-a | 84.0 | 80.7 | 78.0 |
| retirement year, median | end-point, W0-b | 65.7 | 62.7 | 60.7 |
| retirement year, 90th percentile | area, W0-a | 132.7 | 128.0 | 125.0 |
| retirement year, 90th percentile | area, W0-b | 91.7 | 88.3 | 85.7 |
| retirement year, 90th percentile | end-point, W0-a | 128.7 | 126.3 | 123.0 |
| retirement year, 90th percentile | end-point, W0-b | 89.3 | 87.7 | 84.7 |
| paths reaching tier 1, % | area, W0-a | 30.43 | 7.10 | 1.10 |
| paths reaching tier 1, % | area, W0-b | 0.13 | 0.00 | 0.00 |
| paths reaching tier 1, % | end-point, W0-a | 16.60 | 3.87 | 0.37 |
| paths reaching tier 1, % | end-point, W0-b | 0.00 | 0.00 | 0.00 |
| management failure paths, % | area, W0-a | 0.20 | 0.40 | 0.23 |
| management failure paths, % | area, W0-b | 0.13 | 0.23 | 0.40 |
| management failure paths, % | end-point, W0-a | 0.20 | 0.40 | 0.33 |
| management failure paths, % | end-point, W0-b | 0.20 | 0.27 | 0.27 |
| fund, % of GDP, year 100 | area, W0-a | 1405 | 1464 | 1510 |
| fund, % of GDP, year 100 | area, W0-b | 1718 | 1731 | 1731 |
| fund, % of GDP, year 100 | end-point, W0-a | 1450 | 1501 | 1526 |
| fund, % of GDP, year 100 | end-point, W0-b | 1731 | 1737 | 1734 |
| fund, % of GDP, year 300 | area, W0-a | 101083 | 108055 | 113175 |
| fund, % of GDP, year 300 | area, W0-b | 199514 | 186120 | 179521 |
| fund, % of GDP, year 300 | end-point, W0-a | 105917 | 110914 | 116104 |
| fund, % of GDP, year 300 | end-point, W0-b | 195092 | 182098 | 180975 |

## By decile group
| measure | rule, scenario | p = 0 | 2% | 4% |
|---|---|---|---|---|
| effective rate in life, %, D4-5, years 31 to 100 | area, W0-a | 0.06 | 0.09 | 0.11 |
| effective rate in life, %, D4-5, years 31 to 100 | area, W0-b | 0.25 | 0.35 | 0.44 |
| effective rate in life, %, D4-5, years 31 to 100 | end-point, W0-a | 0.07 | 0.10 | 0.12 |
| effective rate in life, %, D4-5, years 31 to 100 | end-point, W0-b | 0.25 | 0.35 | 0.44 |
| effective rate in life, %, D6-7, years 31 to 100 | area, W0-a | 0.16 | 0.26 | 0.35 |
| effective rate in life, %, D6-7, years 31 to 100 | area, W0-b | 0.41 | 0.57 | 0.70 |
| effective rate in life, %, D6-7, years 31 to 100 | end-point, W0-a | 0.18 | 0.27 | 0.35 |
| effective rate in life, %, D6-7, years 31 to 100 | end-point, W0-b | 0.41 | 0.57 | 0.70 |
| effective rate in life, %, D8-9, years 31 to 100 | area, W0-a | 0.37 | 0.53 | 0.62 |
| effective rate in life, %, D8-9, years 31 to 100 | area, W0-b | 0.65 | 0.86 | 1.01 |
| effective rate in life, %, D8-9, years 31 to 100 | end-point, W0-a | 0.40 | 0.54 | 0.63 |
| effective rate in life, %, D8-9, years 31 to 100 | end-point, W0-b | 0.65 | 0.86 | 1.00 |
| effective rate in life, %, D10, years 31 to 100 | area, W0-a | 0.64 | 0.81 | 0.89 |
| effective rate in life, %, D10, years 31 to 100 | area, W0-b | 0.92 | 1.17 | 1.32 |
| effective rate in life, %, D10, years 31 to 100 | end-point, W0-a | 0.64 | 0.78 | 0.85 |
| effective rate in life, %, D10, years 31 to 100 | end-point, W0-b | 0.87 | 1.09 | 1.24 |

## Limits
- The run records no count of payers. `paying_nothing_y1_pct` is 100 in every cell, so it says nothing about p.
- Identity I3 does not hold at p > 0 by construction (`list.md`).
- Rates are constant; bands stay indexed; no other scenario was run.
