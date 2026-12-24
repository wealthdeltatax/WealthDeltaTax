# 314c study (ii): the 308c comparator, GDP mode `constant` (commit 24124b50)

The tables below are 308c's own (tables.py of results/308c-current-system-comparator) on this leg's output. The `constant` leg repeats 308c; the `history` leg gives both systems the GDP draw.

# 308c: the current tax system under the same draws and shocks as the WDT

Run record: commit 24124b50, 1.9 min, seeds [20261118, 20261119, 20261120], 200 paths each, 32 jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes (model-specs/comparator.md). Gap threshold 0.1% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.

## The identities of spec section 2 (scenario none, zero drift, no response)

Over 12 runs: the current system's revenue minus the pack's shares, largest absolute difference 0.0e+00 (0 differences); WDT revenue minus current revenue minus M1, 1.1e-14; sum of PHI x b minus M1d, 0.0e+00.

## Headline: scenario none, zero drift, nine taxes

R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 27% | 23% | 16% | 0.26 |
| fixed threshold | R2 | current | 0.0 / 1.0 / 3.4 | 8 / 43 | 79% | 65% | 44% | 0.70 |
| fixed threshold | R2 | WDT | 0.0 / 1.2 / 14.7 | 8 / 40 | 78% | 64% | 45% | 0.67 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.4 / 2.1 | 3 / 23 | 67% | 45% | 24% | 0.75 |
| 10m start over 100 years | R2 | WDT | 0.0 / 2.1 / 8.9 | 5 / 28 | 82% | 60% | 34% | 0.99 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.97 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 23.6 | 0 / 6 | 36% | 18% | 4% | 0.54 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.86 |
| 10m start over 100 years | R2 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 1% | 0% | 1.02 |

## Shocks (both systems, the same run), response R2, zero drift, nine taxes

A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.

### Situation a

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 1.8 / 4.4 | 16 / 67 | 85% | 72% | 57% | 0.55 |
| fixed threshold | A1 | WDT | 0.0 / 2.0 / 12.7 | 13 / 61 | 83% | 71% | 56% | 0.55 |
| fixed threshold | A2 | current | 0.0 / 2.2 / 5.2 | 14 / 60 | 85% | 74% | 56% | 0.70 |
| fixed threshold | A2 | WDT | 0.0 / 2.5 / 15.6 | 13 / 60 | 83% | 72% | 55% | 0.75 |
| fixed threshold | A3 | current | 0.1 / 1.9 / 4.3 | 32 / 76 | 89% | 80% | 71% | 0.46 |
| fixed threshold | A3 | WDT | 0.0 / 1.8 / 7.9 | 24 / 73 | 87% | 77% | 63% | 0.44 |
| fixed threshold | A4 | current | 0.0 / 2.3 / 5.3 | 17 / 70 | 86% | 76% | 57% | 0.68 |
| fixed threshold | A4 | WDT | 0.0 / 3.1 / 16.7 | 16 / 65 | 85% | 74% | 57% | 0.73 |
| fixed threshold | ng5 | current | 0.0 / 0.5 / 2.3 | 4 / 25 | 69% | 50% | 25% | 0.75 |
| fixed threshold | ng5 | WDT | 0.0 / 0.5 / 13.5 | 3 / 25 | 69% | 49% | 23% | 0.67 |
| fixed threshold | ng10 | current | 0.0 / 0.7 / 2.4 | 5 / 26 | 74% | 56% | 29% | 0.75 |
| fixed threshold | ng10 | WDT | 0.0 / 0.6 / 14.2 | 4 / 26 | 73% | 54% | 29% | 0.68 |
| fixed threshold | ng20 | current | 0.0 / 0.8 / 2.6 | 6 / 30 | 75% | 60% | 36% | 0.74 |
| fixed threshold | ng20 | WDT | 0.0 / 0.8 / 14.9 | 6 / 30 | 74% | 60% | 37% | 0.69 |
| 10m start over 100 years | A1 | current | 0.0 / 0.6 / 2.9 | 4 / 47 | 70% | 54% | 37% | 0.59 |
| 10m start over 100 years | A1 | WDT | 0.0 / 2.0 / 6.4 | 7 / 45 | 86% | 64% | 40% | 0.73 |
| 10m start over 100 years | A2 | current | 0.0 / 0.9 / 3.8 | 6 / 39 | 75% | 58% | 39% | 0.78 |
| 10m start over 100 years | A2 | WDT | 0.0 / 4.0 / 8.6 | 10 / 40 | 88% | 72% | 48% | 1.03 |
| 10m start over 100 years | A3 | current | 0.0 / 0.6 / 2.8 | 5 / 59 | 72% | 55% | 38% | 0.48 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.5 / 5.3 | 6 / 59 | 81% | 61% | 40% | 0.53 |
| 10m start over 100 years | A4 | current | 0.0 / 1.1 / 3.9 | 7 / 45 | 76% | 60% | 42% | 0.76 |
| 10m start over 100 years | A4 | WDT | 0.2 / 5.2 / 9.8 | 13 / 45 | 91% | 76% | 54% | 1.13 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.1 / 1.2 | 1 / 9 | 53% | 29% | 8% | 0.81 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 1.2 / 8.8 | 3 / 16 | 76% | 47% | 18% | 0.98 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.2 / 1.4 | 1 / 13 | 57% | 33% | 14% | 0.80 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 1.3 / 8.8 | 4 / 17 | 78% | 50% | 23% | 0.96 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.3 / 1.7 | 2 / 16 | 63% | 39% | 18% | 0.80 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 1.3 / 8.8 | 4 / 20 | 79% | 54% | 27% | 0.95 |

### Situation b

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.68 |
| fixed threshold | A1 | WDT | 0.0 / 13.9 / 23.3 | 9 / 23 | 83% | 73% | 45% | 3.21 |
| fixed threshold | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.94 |
| fixed threshold | A2 | WDT | 0.0 / 7.9 / 28.6 | 2 / 16 | 59% | 46% | 20% | 1.84 |
| fixed threshold | A3 | current | 0.0 / 0.0 / 0.5 | 0 / 4 | 27% | 12% | 4% | 0.55 |
| fixed threshold | A3 | WDT | 0.0 / 8.0 / 11.0 | 10 / 27 | 88% | 70% | 47% | 1.82 |
| fixed threshold | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.92 |
| fixed threshold | A4 | WDT | 0.0 / 9.7 / 31.4 | 3 / 20 | 62% | 46% | 22% | 2.37 |
| fixed threshold | ng5 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 15% | 2% | 0% | 1.07 |
| fixed threshold | ng5 | WDT | 0.0 / 0.0 / 7.3 | 0 / 3 | 25% | 9% | 1% | 0.54 |
| fixed threshold | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.07 |
| fixed threshold | ng10 | WDT | 0.0 / 0.0 / 7.2 | 0 / 3 | 26% | 10% | 1% | 0.54 |
| fixed threshold | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.06 |
| fixed threshold | ng20 | WDT | 0.0 / 0.0 / 5.4 | 0 / 3 | 25% | 10% | 1% | 0.53 |
| 10m start over 100 years | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.67 |
| 10m start over 100 years | A1 | WDT | 0.0 / 0.8 / 4.8 | 1 / 9 | 66% | 29% | 7% | 1.45 |
| 10m start over 100 years | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.99 |
| 10m start over 100 years | A2 | WDT | 0.0 / 0.0 / 4.7 | 0 / 3 | 45% | 9% | 1% | 1.55 |
| 10m start over 100 years | A3 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.55 |
| 10m start over 100 years | A3 | WDT | 0.5 / 1.6 / 3.0 | 4 / 14 | 98% | 57% | 19% | 1.14 |
| 10m start over 100 years | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.96 |
| 10m start over 100 years | A4 | WDT | 0.0 / 0.0 / 1.3 | 0 / 2 | 30% | 4% | 0% | 1.45 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.0 / 0.1 | 0 / 1 | 13% | 1% | 0% | 0.92 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 16% | 2% | 0% | 1.00 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.92 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 1.00 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.93 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 0.96 |

## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes

Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.

### Situation a, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 16%; 0.0 / 0.0 | 100% / 98%; 3.8 / 1.4 | 100% / 100%; 6.9 / 3.4 |
| 1.5 | 100% / 100%; 15.0 / 13.1 | 100% / 100%; 18.8 / 14.1 | 100% / 100%; 21.9 / 15.1 |
| 3 | 100% / 100%; 30.0 / 28.0 | 100% / 100%; 33.8 / 29.0 | 100% / 100%; 36.9 / 29.8 |

### Situation a, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 44% / 45%; 1.0 / 1.2 | 64% / 60%; 2.4 / 2.1 | 80% / 75%; 4.0 / 3.3 |
| 1.5 | 92% / 95%; 8.3 / 11.0 | 97% / 97%; 12.0 / 12.5 | 99% / 98%; 15.6 / 13.6 |
| 3 | 100% / 100%; 20.4 / 25.6 | 100% / 100%; 25.6 / 27.1 | 100% / 100%; 30.1 / 28.3 |

### Situation a, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 26%; 0.0 / 4.0 | 100% / 100%; 3.8 / 7.3 | 100% / 100%; 6.9 / 10.0 |
| 1.5 | 100% / 100%; 15.0 / 16.4 | 100% / 100%; 18.8 / 19.5 | 100% / 100%; 21.9 / 22.1 |
| 3 | 100% / 100%; 30.0 / 29.9 | 100% / 100%; 33.8 / 33.6 | 100% / 100%; 36.9 / 36.6 |

### Situation a, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 24% / 34%; 0.4 / 2.1 | 45% / 51%; 1.1 / 5.1 | 63% / 67%; 2.5 / 8.0 |
| 1.5 | 78% / 95%; 5.4 / 12.9 | 90% / 98%; 9.2 / 16.7 | 97% / 98%; 13.2 / 19.6 |
| 3 | 97% / 100%; 16.9 / 25.8 | 98% / 100%; 22.6 / 28.9 | 100% / 100%; 27.4 / 32.3 |

### Situation b, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 6%; 0.0 / 0.0 | 100% / 90%; 3.8 / 0.6 | 100% / 100%; 6.9 / 1.7 |
| 1.5 | 100% / 100%; 15.0 / 11.7 | 100% / 100%; 18.8 / 11.8 | 100% / 100%; 21.9 / 11.8 |
| 3 | 100% / 100%; 30.0 / 26.4 | 100% / 100%; 33.8 / 26.4 | 100% / 100%; 36.9 / 26.4 |

### Situation b, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 4%; 0.0 / 0.0 | 0% / 5%; 0.0 / 0.0 | 2% / 6%; 0.1 / 0.2 |
| 1.5 | 17% / 96%; 0.3 / 11.6 | 52% / 97%; 1.7 / 11.7 | 80% / 97%; 5.0 / 11.7 |
| 3 | 85% / 100%; 5.9 / 26.3 | 95% / 100%; 11.7 / 26.3 | 98% / 100%; 18.1 / 26.4 |

### Situation b, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 11%; 0.0 / 3.5 | 100% / 100%; 3.8 / 5.1 | 100% / 100%; 6.9 / 6.7 |
| 1.5 | 100% / 100%; 15.0 / 11.7 | 100% / 100%; 18.8 / 12.6 | 100% / 100%; 21.9 / 14.3 |
| 3 | 100% / 100%; 30.0 / 24.2 | 100% / 100%; 33.8 / 24.7 | 100% / 100%; 36.9 / 25.2 |

### Situation b, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.1 / 0.1 |
| 1.5 | 3% / 91%; 0.1 / 10.0 | 10% / 94%; 0.2 / 10.0 | 22% / 97%; 0.5 / 10.2 |
| 3 | 38% / 100%; 1.0 / 23.6 | 67% / 100%; 3.0 / 23.8 | 90% / 100%; 9.7 / 23.8 |

## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)

### Situation a, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_business_rates_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_business_rates_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_corporation_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_corporation_tax_low | 73% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_council_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_council_tax_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_income_tax_high | 74% / 31% / 0.7 | 73% / 31% / 0.7 |
| eps_income_tax_low | 73% / 29% / 0.6 | 72% / 29% / 0.6 |
| eps_nics_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_nics_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_vat_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_vat_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |
| window_high | 74% / 30% / 0.7 | 73% / 29% / 0.6 |
| window_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |

### Situation b, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_business_rates_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_business_rates_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_corporation_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_corporation_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_council_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_council_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_income_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_income_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_nics_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_nics_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_vat_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_vat_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| window_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| window_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |

## The six taxes of phase 1 as the unit (scenario none, zero drift)

Spending to be funded is the six taxes' share today (8.11% of GDP); the WDT arm's relief is net of the retired receipts of taxes 7 to 9.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 27% | 23% | 16% | 0.26 |
| fixed threshold | R2 | current | 0.0 / 0.1 / 0.3 | 0 / 27 | 49% | 42% | 27% | 0.06 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 35% | 29% | 18% | 0.26 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 11 | 27% | 18% | 10% | 0.07 |
| 10m start over 100 years | R2 | WDT | 0.0 / 4.0 / 13.9 | 4 / 21 | 65% | 55% | 28% | 0.71 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.09 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.08 |
| 10m start over 100 years | R2 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |

## The WDT's marks of these runs beside the current system's equivalents (scenario none, response R2, zero drift)

Marks: political success; fund failure (`insolvent_year > 0`, the 301c definition, an unpaid running cost counts); unpaid refund / unpaid cost in years 1 to 5; years to replace the six and the nine (median, share not finished in 100 years). Equivalent for the current system: the share of paths with a gap run over 3 years and over 10 years.

| sit | path | success | fund failure | unpaid refund y1-5 | unpaid cost y1-5 | six: median / never | nine: median / never | current: gap run >3 / >10 | WDT: gap run >3 / >10 |
|---|---|---:|---:|---:|---:|---|---|---|---|
| a | fixed threshold | 73.2% | 33.8% | 2.2% | 16.5% | 46 / 2% | 93 / 94% | 65% / 44% | 64% / 45% |
| a | 10m start over 100 years | 41.5% | 59.0% | 2.2% | 15.8% | 50 / 20% | 94 / 98% | 45% / 24% | 60% / 34% |
| b | fixed threshold | 75.3% | 9.0% | 0.2% | 2.3% | 22 / 0% | 49 / 10% | 4% / 0% | 18% / 4% |
| b | 10m start over 100 years | 40.0% | 10.0% | 0.2% | 2.3% | 23 / 0% | 81 / 1% | 1% / 0% | 1% / 0% |


# 308c: the current tax system under the same draws and shocks as the WDT

Run record: commit 24124b50, 1.9 min, seeds [20261118, 20261119, 20261120], 200 paths each, 32 jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes (model-specs/comparator.md). Gap threshold 0.1% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.

## The identities of spec section 2 (scenario none, zero drift, no response)

Over 12 runs: the current system's revenue minus the pack's shares, largest absolute difference 0.0e+00 (0 differences); WDT revenue minus current revenue minus M1, 1.1e-14; sum of PHI x b minus M1d, 0.0e+00.

## Headline: scenario none, zero drift, nine taxes

R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 27% | 23% | 16% | 0.26 |
| fixed threshold | R2 | current | 0.0 / 1.0 / 3.4 | 8 / 43 | 79% | 65% | 44% | 0.70 |
| fixed threshold | R2 | WDT | 0.0 / 1.2 / 14.7 | 8 / 40 | 78% | 64% | 45% | 0.67 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.4 / 2.1 | 3 / 23 | 67% | 45% | 24% | 0.75 |
| 10m start over 100 years | R2 | WDT | 0.0 / 2.1 / 8.9 | 5 / 28 | 82% | 60% | 34% | 0.99 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.97 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 23.6 | 0 / 6 | 36% | 18% | 4% | 0.54 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.86 |
| 10m start over 100 years | R2 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 1% | 0% | 1.02 |

## Shocks (both systems, the same run), response R2, zero drift, nine taxes

A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.

### Situation a

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 1.8 / 4.4 | 16 / 67 | 85% | 72% | 57% | 0.55 |
| fixed threshold | A1 | WDT | 0.0 / 2.0 / 12.7 | 13 / 61 | 83% | 71% | 56% | 0.55 |
| fixed threshold | A2 | current | 0.0 / 2.2 / 5.2 | 14 / 60 | 85% | 74% | 56% | 0.70 |
| fixed threshold | A2 | WDT | 0.0 / 2.5 / 15.6 | 13 / 60 | 83% | 72% | 55% | 0.75 |
| fixed threshold | A3 | current | 0.1 / 1.9 / 4.3 | 32 / 76 | 89% | 80% | 71% | 0.46 |
| fixed threshold | A3 | WDT | 0.0 / 1.8 / 7.9 | 24 / 73 | 87% | 77% | 63% | 0.44 |
| fixed threshold | A4 | current | 0.0 / 2.3 / 5.3 | 17 / 70 | 86% | 76% | 57% | 0.68 |
| fixed threshold | A4 | WDT | 0.0 / 3.1 / 16.7 | 16 / 65 | 85% | 74% | 57% | 0.73 |
| fixed threshold | ng5 | current | 0.0 / 0.5 / 2.3 | 4 / 25 | 69% | 50% | 25% | 0.75 |
| fixed threshold | ng5 | WDT | 0.0 / 0.5 / 13.5 | 3 / 25 | 69% | 49% | 23% | 0.67 |
| fixed threshold | ng10 | current | 0.0 / 0.7 / 2.4 | 5 / 26 | 74% | 56% | 29% | 0.75 |
| fixed threshold | ng10 | WDT | 0.0 / 0.6 / 14.2 | 4 / 26 | 73% | 54% | 29% | 0.68 |
| fixed threshold | ng20 | current | 0.0 / 0.8 / 2.6 | 6 / 30 | 75% | 60% | 36% | 0.74 |
| fixed threshold | ng20 | WDT | 0.0 / 0.8 / 14.9 | 6 / 30 | 74% | 60% | 37% | 0.69 |
| 10m start over 100 years | A1 | current | 0.0 / 0.6 / 2.9 | 4 / 47 | 70% | 54% | 37% | 0.59 |
| 10m start over 100 years | A1 | WDT | 0.0 / 2.0 / 6.4 | 7 / 45 | 86% | 64% | 40% | 0.73 |
| 10m start over 100 years | A2 | current | 0.0 / 0.9 / 3.8 | 6 / 39 | 75% | 58% | 39% | 0.78 |
| 10m start over 100 years | A2 | WDT | 0.0 / 4.0 / 8.6 | 10 / 40 | 88% | 72% | 48% | 1.03 |
| 10m start over 100 years | A3 | current | 0.0 / 0.6 / 2.8 | 5 / 59 | 72% | 55% | 38% | 0.48 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.5 / 5.3 | 6 / 59 | 81% | 61% | 40% | 0.53 |
| 10m start over 100 years | A4 | current | 0.0 / 1.1 / 3.9 | 7 / 45 | 76% | 60% | 42% | 0.76 |
| 10m start over 100 years | A4 | WDT | 0.2 / 5.2 / 9.8 | 13 / 45 | 91% | 76% | 54% | 1.13 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.1 / 1.2 | 1 / 9 | 53% | 29% | 8% | 0.81 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 1.2 / 8.8 | 3 / 16 | 76% | 47% | 18% | 0.98 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.2 / 1.4 | 1 / 13 | 57% | 33% | 14% | 0.80 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 1.3 / 8.8 | 4 / 17 | 78% | 50% | 23% | 0.96 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.3 / 1.7 | 2 / 16 | 63% | 39% | 18% | 0.80 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 1.3 / 8.8 | 4 / 20 | 79% | 54% | 27% | 0.95 |

### Situation b

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.68 |
| fixed threshold | A1 | WDT | 0.0 / 13.9 / 23.3 | 9 / 23 | 83% | 73% | 45% | 3.21 |
| fixed threshold | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.94 |
| fixed threshold | A2 | WDT | 0.0 / 7.9 / 28.6 | 2 / 16 | 59% | 46% | 20% | 1.84 |
| fixed threshold | A3 | current | 0.0 / 0.0 / 0.5 | 0 / 4 | 27% | 12% | 4% | 0.55 |
| fixed threshold | A3 | WDT | 0.0 / 8.0 / 11.0 | 10 / 27 | 88% | 70% | 47% | 1.82 |
| fixed threshold | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.92 |
| fixed threshold | A4 | WDT | 0.0 / 9.7 / 31.4 | 3 / 20 | 62% | 46% | 22% | 2.37 |
| fixed threshold | ng5 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 15% | 2% | 0% | 1.07 |
| fixed threshold | ng5 | WDT | 0.0 / 0.0 / 7.3 | 0 / 3 | 25% | 9% | 1% | 0.54 |
| fixed threshold | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.07 |
| fixed threshold | ng10 | WDT | 0.0 / 0.0 / 7.2 | 0 / 3 | 26% | 10% | 1% | 0.54 |
| fixed threshold | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.06 |
| fixed threshold | ng20 | WDT | 0.0 / 0.0 / 5.4 | 0 / 3 | 25% | 10% | 1% | 0.53 |
| 10m start over 100 years | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.67 |
| 10m start over 100 years | A1 | WDT | 0.0 / 0.8 / 4.8 | 1 / 9 | 66% | 29% | 7% | 1.45 |
| 10m start over 100 years | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.99 |
| 10m start over 100 years | A2 | WDT | 0.0 / 0.0 / 4.7 | 0 / 3 | 45% | 9% | 1% | 1.55 |
| 10m start over 100 years | A3 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.55 |
| 10m start over 100 years | A3 | WDT | 0.5 / 1.6 / 3.0 | 4 / 14 | 98% | 57% | 19% | 1.14 |
| 10m start over 100 years | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.96 |
| 10m start over 100 years | A4 | WDT | 0.0 / 0.0 / 1.3 | 0 / 2 | 30% | 4% | 0% | 1.45 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.0 / 0.1 | 0 / 1 | 13% | 1% | 0% | 0.92 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 16% | 2% | 0% | 1.00 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.92 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 1.00 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.93 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 0.96 |

## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes

Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.

### Situation a, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 16%; 0.0 / 0.0 | 100% / 98%; 3.8 / 1.4 | 100% / 100%; 6.9 / 3.4 |
| 1.5 | 100% / 100%; 15.0 / 13.1 | 100% / 100%; 18.8 / 14.1 | 100% / 100%; 21.9 / 15.1 |
| 3 | 100% / 100%; 30.0 / 28.0 | 100% / 100%; 33.8 / 29.0 | 100% / 100%; 36.9 / 29.8 |

### Situation a, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 44% / 45%; 1.0 / 1.2 | 64% / 60%; 2.4 / 2.1 | 80% / 75%; 4.0 / 3.3 |
| 1.5 | 92% / 95%; 8.3 / 11.0 | 97% / 97%; 12.0 / 12.5 | 99% / 98%; 15.6 / 13.6 |
| 3 | 100% / 100%; 20.4 / 25.6 | 100% / 100%; 25.6 / 27.1 | 100% / 100%; 30.1 / 28.3 |

### Situation a, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 26%; 0.0 / 4.0 | 100% / 100%; 3.8 / 7.3 | 100% / 100%; 6.9 / 10.0 |
| 1.5 | 100% / 100%; 15.0 / 16.4 | 100% / 100%; 18.8 / 19.5 | 100% / 100%; 21.9 / 22.1 |
| 3 | 100% / 100%; 30.0 / 29.9 | 100% / 100%; 33.8 / 33.6 | 100% / 100%; 36.9 / 36.6 |

### Situation a, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 24% / 34%; 0.4 / 2.1 | 45% / 51%; 1.1 / 5.1 | 63% / 67%; 2.5 / 8.0 |
| 1.5 | 78% / 95%; 5.4 / 12.9 | 90% / 98%; 9.2 / 16.7 | 97% / 98%; 13.2 / 19.6 |
| 3 | 97% / 100%; 16.9 / 25.8 | 98% / 100%; 22.6 / 28.9 | 100% / 100%; 27.4 / 32.3 |

### Situation b, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 6%; 0.0 / 0.0 | 100% / 90%; 3.8 / 0.6 | 100% / 100%; 6.9 / 1.7 |
| 1.5 | 100% / 100%; 15.0 / 11.7 | 100% / 100%; 18.8 / 11.8 | 100% / 100%; 21.9 / 11.8 |
| 3 | 100% / 100%; 30.0 / 26.4 | 100% / 100%; 33.8 / 26.4 | 100% / 100%; 36.9 / 26.4 |

### Situation b, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 4%; 0.0 / 0.0 | 0% / 5%; 0.0 / 0.0 | 2% / 6%; 0.1 / 0.2 |
| 1.5 | 17% / 96%; 0.3 / 11.6 | 52% / 97%; 1.7 / 11.7 | 80% / 97%; 5.0 / 11.7 |
| 3 | 85% / 100%; 5.9 / 26.3 | 95% / 100%; 11.7 / 26.3 | 98% / 100%; 18.1 / 26.4 |

### Situation b, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 11%; 0.0 / 3.5 | 100% / 100%; 3.8 / 5.1 | 100% / 100%; 6.9 / 6.7 |
| 1.5 | 100% / 100%; 15.0 / 11.7 | 100% / 100%; 18.8 / 12.6 | 100% / 100%; 21.9 / 14.3 |
| 3 | 100% / 100%; 30.0 / 24.2 | 100% / 100%; 33.8 / 24.7 | 100% / 100%; 36.9 / 25.2 |

### Situation b, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.1 / 0.1 |
| 1.5 | 3% / 91%; 0.1 / 10.0 | 10% / 94%; 0.2 / 10.0 | 22% / 97%; 0.5 / 10.2 |
| 3 | 38% / 100%; 1.0 / 23.6 | 67% / 100%; 3.0 / 23.8 | 90% / 100%; 9.7 / 23.8 |

## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)

### Situation a, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_business_rates_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_business_rates_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_corporation_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_corporation_tax_low | 73% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_council_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_council_tax_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_income_tax_high | 74% / 31% / 0.7 | 73% / 31% / 0.7 |
| eps_income_tax_low | 73% / 29% / 0.6 | 72% / 29% / 0.6 |
| eps_nics_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_nics_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_vat_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_vat_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |
| window_high | 74% / 30% / 0.7 | 73% / 29% / 0.6 |
| window_low | 74% / 29% / 0.6 | 73% / 29% / 0.6 |

### Situation b, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_business_rates_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_business_rates_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_corporation_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_corporation_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_council_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_council_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_income_tax_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_income_tax_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_nics_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_nics_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_vat_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| eps_vat_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| window_high | 16% / 0% / 0.0 | 26% / 1% / 0.0 |
| window_low | 16% / 0% / 0.0 | 26% / 1% / 0.0 |

## The six taxes of phase 1 as the unit (scenario none, zero drift)

Spending to be funded is the six taxes' share today (8.11% of GDP); the WDT arm's relief is net of the retired receipts of taxes 7 to 9.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 27% | 23% | 16% | 0.26 |
| fixed threshold | R2 | current | 0.0 / 0.1 / 0.3 | 0 / 27 | 49% | 42% | 27% | 0.06 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 35% | 29% | 18% | 0.26 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 11 | 27% | 18% | 10% | 0.07 |
| 10m start over 100 years | R2 | WDT | 0.0 / 4.0 / 13.9 | 4 / 21 | 65% | 55% | 28% | 0.71 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.09 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.08 |
| 10m start over 100 years | R2 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |

## The WDT's marks of these runs beside the current system's equivalents (scenario none, response R2, zero drift)

Marks: political success; fund failure (`insolvent_year > 0`, the 301c definition, an unpaid running cost counts); unpaid refund / unpaid cost in years 1 to 5; years to replace the six and the nine (median, share not finished in 100 years). Equivalent for the current system: the share of paths with a gap run over 3 years and over 10 years.

| sit | path | success | fund failure | unpaid refund y1-5 | unpaid cost y1-5 | six: median / never | nine: median / never | current: gap run >3 / >10 | WDT: gap run >3 / >10 |
|---|---|---:|---:|---:|---:|---|---|---|---|
| a | fixed threshold | 73.2% | 33.8% | 2.2% | 16.5% | 46 / 2% | 93 / 94% | 65% / 44% | 64% / 45% |
| a | 10m start over 100 years | 41.5% | 59.0% | 2.2% | 15.8% | 50 / 20% | 94 / 98% | 45% / 24% | 60% / 34% |
| b | fixed threshold | 75.3% | 9.0% | 0.2% | 2.3% | 22 / 0% | 49 / 10% | 4% / 0% | 18% / 4% |
| b | 10m start over 100 years | 40.0% | 10.0% | 0.2% | 2.3% | 23 / 0% | 81 / 1% | 1% / 0% | 1% / 0% |

