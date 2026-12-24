# 314c study (ii): the 308c comparator, GDP mode `history` (commit 24124b50)

The tables below are 308c's own (tables.py of results/308c-current-system-comparator) on this leg's output. The `constant` leg repeats 308c; the `history` leg gives both systems the GDP draw.

# 308c: the current tax system under the same draws and shocks as the WDT

Run record: commit 24124b50, 1.6 min, seeds [20261118, 20261119, 20261120], 200 paths each, 32 jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes (model-specs/comparator.md). Gap threshold 0.1% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.

## The identities of spec section 2 (scenario none, zero drift, no response)

Over 12 runs: the current system's revenue minus the pack's shares, largest absolute difference 0.0e+00 (0 differences); WDT revenue minus current revenue minus M1, 1.1e-14; sum of PHI x b minus M1d, 0.0e+00.

## Headline: scenario none, zero drift, nine taxes

R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 13 | 23% | 21% | 14% | 0.20 |
| fixed threshold | R2 | current | 0.0 / 0.8 / 3.1 | 5 / 36 | 75% | 58% | 38% | 0.66 |
| fixed threshold | R2 | WDT | 0.0 / 0.9 / 14.4 | 6 / 34 | 75% | 58% | 40% | 0.59 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 14.6 | 3 / 20 | 57% | 48% | 27% | 0.66 |
| 10m start over 100 years | R2 | current | 0.0 / 0.3 / 1.9 | 2 / 22 | 62% | 39% | 20% | 0.72 |
| 10m start over 100 years | R2 | WDT | 0.0 / 1.6 / 9.1 | 4 / 23 | 79% | 53% | 28% | 0.94 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 19% | 14% | 6% | 0.29 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 2 | 17% | 4% | 0% | 0.92 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 21.8 | 0 / 7 | 31% | 16% | 5% | 0.49 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 58% | 39% | 11% | 0.68 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.85 |
| 10m start over 100 years | R2 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 3% | 0% | 1.02 |

## Shocks (both systems, the same run), response R2, zero drift, nine taxes

A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.

### Situation a

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 1.4 / 4.3 | 12 / 61 | 82% | 68% | 51% | 0.54 |
| fixed threshold | A1 | WDT | 0.0 / 3.5 / 14.8 | 13 / 58 | 84% | 72% | 56% | 0.62 |
| fixed threshold | A2 | current | 0.0 / 1.6 / 4.9 | 11 / 56 | 83% | 71% | 51% | 0.67 |
| fixed threshold | A2 | WDT | 0.0 / 2.5 / 15.6 | 11 / 52 | 83% | 69% | 51% | 0.75 |
| fixed threshold | A3 | current | 0.0 / 1.9 / 4.9 | 21 / 75 | 86% | 75% | 63% | 0.47 |
| fixed threshold | A3 | WDT | 0.2 / 7.3 / 12.3 | 22 / 72 | 90% | 83% | 68% | 1.03 |
| fixed threshold | A4 | current | 0.0 / 1.9 / 5.0 | 13 / 57 | 84% | 71% | 52% | 0.66 |
| fixed threshold | A4 | WDT | 0.0 / 2.8 / 16.3 | 13 / 53 | 83% | 70% | 53% | 0.75 |
| fixed threshold | ng5 | current | 0.0 / 0.3 / 2.1 | 2 / 21 | 65% | 41% | 20% | 0.71 |
| fixed threshold | ng5 | WDT | 0.0 / 0.4 / 12.6 | 2 / 22 | 66% | 44% | 22% | 0.61 |
| fixed threshold | ng10 | current | 0.0 / 0.5 / 2.2 | 3 / 22 | 69% | 49% | 24% | 0.70 |
| fixed threshold | ng10 | WDT | 0.0 / 0.6 / 13.2 | 4 / 23 | 70% | 50% | 27% | 0.63 |
| fixed threshold | ng20 | current | 0.0 / 0.6 / 2.4 | 4 / 25 | 72% | 54% | 30% | 0.70 |
| fixed threshold | ng20 | WDT | 0.0 / 0.7 / 14.1 | 4 / 26 | 73% | 54% | 32% | 0.64 |
| 10m start over 100 years | A1 | current | 0.0 / 0.5 / 3.1 | 3 / 33 | 67% | 49% | 33% | 0.57 |
| 10m start over 100 years | A1 | WDT | 0.0 / 1.9 / 6.4 | 5 / 33 | 82% | 59% | 36% | 0.77 |
| 10m start over 100 years | A2 | current | 0.0 / 0.6 / 3.5 | 4 / 32 | 70% | 50% | 33% | 0.75 |
| 10m start over 100 years | A2 | WDT | 0.1 / 3.5 / 8.9 | 7 / 33 | 87% | 68% | 44% | 1.05 |
| 10m start over 100 years | A3 | current | 0.0 / 0.7 / 3.6 | 4 / 57 | 72% | 53% | 41% | 0.49 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.7 / 5.5 | 7 / 55 | 83% | 62% | 43% | 0.63 |
| 10m start over 100 years | A4 | current | 0.0 / 0.7 / 3.7 | 4 / 37 | 71% | 52% | 37% | 0.73 |
| 10m start over 100 years | A4 | WDT | 0.1 / 4.7 / 10.1 | 10 / 39 | 90% | 72% | 48% | 1.17 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.1 / 1.1 | 1 / 10 | 51% | 27% | 9% | 0.76 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.8 / 8.5 | 2 / 14 | 70% | 42% | 16% | 0.91 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.2 / 1.4 | 1 / 12 | 56% | 32% | 12% | 0.76 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 1.0 / 9.0 | 3 / 15 | 74% | 46% | 18% | 0.93 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.3 / 1.6 | 1 / 15 | 60% | 36% | 16% | 0.76 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 1.0 / 8.8 | 3 / 18 | 74% | 50% | 22% | 0.91 |

### Situation b

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 0.0 / 0.4 | 0 / 2 | 20% | 6% | 2% | 0.68 |
| fixed threshold | A1 | WDT | 0.0 / 14.8 / 25.0 | 8 / 25 | 83% | 72% | 42% | 3.35 |
| fixed threshold | A2 | current | 0.0 / 0.0 / 0.3 | 0 / 2 | 18% | 4% | 0% | 0.92 |
| fixed threshold | A2 | WDT | 0.0 / 0.7 / 28.4 | 2 / 15 | 56% | 40% | 18% | 0.94 |
| fixed threshold | A3 | current | 0.0 / 0.0 / 1.9 | 0 / 19 | 37% | 25% | 16% | 0.56 |
| fixed threshold | A3 | WDT | 5.6 / 10.9 / 17.7 | 18 / 38 | 96% | 91% | 71% | 2.54 |
| fixed threshold | A4 | current | 0.0 / 0.0 / 0.3 | 0 / 2 | 18% | 4% | 0% | 0.89 |
| fixed threshold | A4 | WDT | 0.0 / 9.3 / 31.5 | 3 / 18 | 59% | 45% | 22% | 2.12 |
| fixed threshold | ng5 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 3% | 0% | 1.01 |
| fixed threshold | ng5 | WDT | 0.0 / 0.0 / 0.6 | 0 / 3 | 22% | 8% | 2% | 0.52 |
| fixed threshold | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 17% | 4% | 0% | 1.00 |
| fixed threshold | ng10 | WDT | 0.0 / 0.0 / 0.7 | 0 / 3 | 22% | 9% | 2% | 0.52 |
| fixed threshold | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 2 | 17% | 4% | 0% | 0.99 |
| fixed threshold | ng20 | WDT | 0.0 / 0.0 / 0.8 | 0 / 3 | 23% | 9% | 2% | 0.51 |
| 10m start over 100 years | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 3% | 0% | 0.68 |
| 10m start over 100 years | A1 | WDT | 0.0 / 1.3 / 5.1 | 2 / 13 | 68% | 36% | 18% | 1.53 |
| 10m start over 100 years | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 1.00 |
| 10m start over 100 years | A2 | WDT | 0.0 / 0.1 / 4.5 | 0 / 3 | 46% | 8% | 1% | 1.58 |
| 10m start over 100 years | A3 | current | 0.0 / 0.0 / 0.4 | 0 / 2 | 19% | 8% | 2% | 0.58 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.6 / 4.6 | 4 / 28 | 81% | 52% | 35% | 1.21 |
| 10m start over 100 years | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.97 |
| 10m start over 100 years | A4 | WDT | 0.0 / 0.0 / 1.2 | 0 / 2 | 28% | 5% | 0% | 1.44 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.0 / 0.1 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 2% | 0% | 0.98 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 16% | 2% | 0% | 0.97 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 0.0 / 0.2 | 0 / 1 | 15% | 3% | 0% | 0.93 |

## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes

Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.

### Situation a, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 14%; 0.0 / 0.0 | 100% / 99%; 3.8 / 1.4 | 100% / 100%; 6.9 / 3.3 |
| 1.5 | 100% / 100%; 15.0 / 13.2 | 100% / 100%; 18.8 / 14.2 | 100% / 100%; 21.9 / 15.0 |
| 3 | 100% / 100%; 30.0 / 28.2 | 100% / 100%; 33.8 / 29.1 | 100% / 100%; 36.9 / 29.9 |

### Situation a, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 38% / 40%; 0.8 / 0.9 | 58% / 55%; 1.9 / 1.6 | 79% / 74%; 3.6 / 2.9 |
| 1.5 | 90% / 94%; 7.9 / 11.0 | 97% / 96%; 11.6 / 12.6 | 100% / 98%; 15.6 / 13.7 |
| 3 | 100% / 100%; 20.4 / 25.8 | 100% / 100%; 25.4 / 27.1 | 100% / 100%; 29.6 / 28.3 |

### Situation a, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 27%; 0.0 / 4.0 | 100% / 100%; 3.8 / 7.1 | 100% / 100%; 6.9 / 9.6 |
| 1.5 | 100% / 100%; 15.0 / 16.1 | 100% / 100%; 18.8 / 19.0 | 100% / 100%; 21.9 / 21.8 |
| 3 | 100% / 100%; 30.0 / 29.9 | 100% / 100%; 33.8 / 33.6 | 100% / 100%; 36.9 / 36.5 |

### Situation a, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 20% / 28%; 0.3 / 1.6 | 40% / 48%; 0.8 / 4.0 | 59% / 63%; 2.0 / 7.1 |
| 1.5 | 78% / 95%; 5.1 / 11.9 | 89% / 98%; 8.6 / 15.3 | 96% / 99%; 13.0 / 18.9 |
| 3 | 97% / 100%; 16.7 / 25.5 | 100% / 100%; 22.2 / 28.3 | 100% / 100%; 27.3 / 31.6 |

### Situation b, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 6%; 0.0 / 0.0 | 100% / 92%; 3.8 / 0.6 | 100% / 100%; 6.9 / 1.6 |
| 1.5 | 100% / 100%; 15.0 / 11.5 | 100% / 100%; 18.8 / 11.5 | 100% / 100%; 21.9 / 11.5 |
| 3 | 100% / 100%; 30.0 / 26.1 | 100% / 100%; 33.8 / 26.1 | 100% / 100%; 36.9 / 26.1 |

### Situation b, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 5%; 0.0 / 0.0 | 2% / 6%; 0.1 / 0.1 | 6% / 11%; 0.1 / 0.2 |
| 1.5 | 19% / 97%; 0.3 / 11.4 | 44% / 98%; 1.1 / 11.5 | 74% / 98%; 4.5 / 11.5 |
| 3 | 81% / 100%; 5.0 / 25.9 | 94% / 100%; 11.2 / 26.0 | 98% / 100%; 17.4 / 26.1 |

### Situation b, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 11%; 0.0 / 3.1 | 100% / 100%; 3.8 / 4.9 | 100% / 100%; 6.9 / 6.3 |
| 1.5 | 100% / 100%; 15.0 / 11.6 | 100% / 100%; 18.8 / 12.5 | 100% / 100%; 21.9 / 14.0 |
| 3 | 100% / 100%; 30.0 / 24.1 | 100% / 100%; 33.8 / 24.4 | 100% / 100%; 36.9 / 25.0 |

### Situation b, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.1 / 0.1 | 1% / 2%; 0.1 / 0.1 |
| 1.5 | 5% / 90%; 0.2 / 9.5 | 10% / 94%; 0.3 / 9.6 | 24% / 98%; 0.5 / 9.8 |
| 3 | 35% / 100%; 0.9 / 23.1 | 60% / 100%; 2.3 / 23.2 | 86% / 100%; 8.9 / 23.2 |

## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)

### Situation a, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 69% / 24% / 0.5 | 70% / 27% / 0.6 |
| eps_business_rates_high | 71% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_business_rates_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_corporation_tax_high | 76% / 25% / 0.5 | 75% / 26% / 0.6 |
| eps_corporation_tax_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_council_tax_high | 72% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_council_tax_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_income_tax_high | 80% / 26% / 0.5 | 80% / 28% / 0.6 |
| eps_income_tax_low | 69% / 24% / 0.5 | 70% / 26% / 0.5 |
| eps_nics_high | 72% / 25% / 0.5 | 72% / 27% / 0.6 |
| eps_nics_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_vat_high | 72% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_vat_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| window_high | 70% / 25% / 0.5 | 70% / 27% / 0.6 |
| window_low | 70% / 24% / 0.5 | 70% / 26% / 0.6 |

### Situation b, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_business_rates_high | 18% / 0% / 0.0 | 23% / 2% / 0.0 |
| eps_business_rates_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_corporation_tax_high | 25% / 0% / 0.0 | 31% / 2% / 0.0 |
| eps_corporation_tax_low | 18% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_council_tax_high | 18% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_council_tax_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_income_tax_high | 34% / 0% / 0.0 | 39% / 2% / 0.1 |
| eps_income_tax_low | 19% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_nics_high | 19% / 0% / 0.0 | 25% / 2% / 0.0 |
| eps_nics_low | 18% / 0% / 0.0 | 23% / 2% / 0.0 |
| eps_vat_high | 18% / 0% / 0.0 | 25% / 2% / 0.0 |
| eps_vat_low | 17% / 0% / 0.0 | 23% / 2% / 0.0 |
| window_high | 16% / 0% / 0.0 | 22% / 2% / 0.0 |
| window_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |

## The six taxes of phase 1 as the unit (scenario none, zero drift)

Spending to be funded is the six taxes' share today (8.11% of GDP); the WDT arm's relief is net of the retired receipts of taxes 7 to 9.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 13 | 23% | 21% | 14% | 0.20 |
| fixed threshold | R2 | current | 0.0 / 0.1 / 0.3 | 0 / 20 | 47% | 37% | 18% | 0.06 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 15.1 | 0 / 15 | 34% | 27% | 15% | 0.20 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 14.6 | 3 / 20 | 57% | 48% | 27% | 0.66 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 9 | 30% | 18% | 8% | 0.07 |
| 10m start over 100 years | R2 | WDT | 0.0 / 4.1 / 14.6 | 4 / 21 | 65% | 52% | 30% | 0.67 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 19% | 14% | 6% | 0.29 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.1 | 0 / 0 | 3% | 1% | 0% | 0.09 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 20% | 14% | 6% | 0.29 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 58% | 39% | 11% | 0.68 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 2% | 0% | 0% | 0.08 |
| 10m start over 100 years | R2 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 66% | 43% | 12% | 0.68 |

## The WDT's marks of these runs beside the current system's equivalents (scenario none, response R2, zero drift)

Marks: political success; fund failure (`insolvent_year > 0`, the 301c definition, an unpaid running cost counts); unpaid refund / unpaid cost in years 1 to 5; years to replace the six and the nine (median, share not finished in 100 years). Equivalent for the current system: the share of paths with a gap run over 3 years and over 10 years.

| sit | path | success | fund failure | unpaid refund y1-5 | unpaid cost y1-5 | six: median / never | nine: median / never | current: gap run >3 / >10 | WDT: gap run >3 / >10 |
|---|---|---:|---:|---:|---:|---|---|---|---|
| a | fixed threshold | 77.2% | 30.8% | 1.8% | 16.5% | 45 / 1% | 93 / 93% | 58% / 38% | 58% / 40% |
| a | 10m start over 100 years | 42.5% | 56.8% | 2.2% | 15.8% | 49 / 18% | 93 / 97% | 39% / 20% | 53% / 28% |
| b | fixed threshold | 81.3% | 11.2% | 0.2% | 2.3% | 22 / 0% | 49 / 7% | 4% / 0% | 16% / 5% |
| b | 10m start over 100 years | 42.3% | 12.3% | 0.2% | 2.3% | 23 / 0% | 79 / 4% | 2% / 0% | 3% / 0% |


# 308c: the current tax system under the same draws and shocks as the WDT

Run record: commit 24124b50, 1.6 min, seeds [20261118, 20261119, 20261120], 200 paths each, 32 jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes (model-specs/comparator.md). Gap threshold 0.1% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.

## The identities of spec section 2 (scenario none, zero drift, no response)

Over 12 runs: the current system's revenue minus the pack's shares, largest absolute difference 0.0e+00 (0 differences); WDT revenue minus current revenue minus M1, 1.1e-14; sum of PHI x b minus M1d, 0.0e+00.

## Headline: scenario none, zero drift, nine taxes

R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 13 | 23% | 21% | 14% | 0.20 |
| fixed threshold | R2 | current | 0.0 / 0.8 / 3.1 | 5 / 36 | 75% | 58% | 38% | 0.66 |
| fixed threshold | R2 | WDT | 0.0 / 0.9 / 14.4 | 6 / 34 | 75% | 58% | 40% | 0.59 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 14.6 | 3 / 20 | 57% | 48% | 27% | 0.66 |
| 10m start over 100 years | R2 | current | 0.0 / 0.3 / 1.9 | 2 / 22 | 62% | 39% | 20% | 0.72 |
| 10m start over 100 years | R2 | WDT | 0.0 / 1.6 / 9.1 | 4 / 23 | 79% | 53% | 28% | 0.94 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 19% | 14% | 6% | 0.29 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 2 | 17% | 4% | 0% | 0.92 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 21.8 | 0 / 7 | 31% | 16% | 5% | 0.49 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 58% | 39% | 11% | 0.68 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.85 |
| 10m start over 100 years | R2 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 3% | 0% | 1.02 |

## Shocks (both systems, the same run), response R2, zero drift, nine taxes

A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.

### Situation a

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 1.4 / 4.3 | 12 / 61 | 82% | 68% | 51% | 0.54 |
| fixed threshold | A1 | WDT | 0.0 / 3.5 / 14.8 | 13 / 58 | 84% | 72% | 56% | 0.62 |
| fixed threshold | A2 | current | 0.0 / 1.6 / 4.9 | 11 / 56 | 83% | 71% | 51% | 0.67 |
| fixed threshold | A2 | WDT | 0.0 / 2.5 / 15.6 | 11 / 52 | 83% | 69% | 51% | 0.75 |
| fixed threshold | A3 | current | 0.0 / 1.9 / 4.9 | 21 / 75 | 86% | 75% | 63% | 0.47 |
| fixed threshold | A3 | WDT | 0.2 / 7.3 / 12.3 | 22 / 72 | 90% | 83% | 68% | 1.03 |
| fixed threshold | A4 | current | 0.0 / 1.9 / 5.0 | 13 / 57 | 84% | 71% | 52% | 0.66 |
| fixed threshold | A4 | WDT | 0.0 / 2.8 / 16.3 | 13 / 53 | 83% | 70% | 53% | 0.75 |
| fixed threshold | ng5 | current | 0.0 / 0.3 / 2.1 | 2 / 21 | 65% | 41% | 20% | 0.71 |
| fixed threshold | ng5 | WDT | 0.0 / 0.4 / 12.6 | 2 / 22 | 66% | 44% | 22% | 0.61 |
| fixed threshold | ng10 | current | 0.0 / 0.5 / 2.2 | 3 / 22 | 69% | 49% | 24% | 0.70 |
| fixed threshold | ng10 | WDT | 0.0 / 0.6 / 13.2 | 4 / 23 | 70% | 50% | 27% | 0.63 |
| fixed threshold | ng20 | current | 0.0 / 0.6 / 2.4 | 4 / 25 | 72% | 54% | 30% | 0.70 |
| fixed threshold | ng20 | WDT | 0.0 / 0.7 / 14.1 | 4 / 26 | 73% | 54% | 32% | 0.64 |
| 10m start over 100 years | A1 | current | 0.0 / 0.5 / 3.1 | 3 / 33 | 67% | 49% | 33% | 0.57 |
| 10m start over 100 years | A1 | WDT | 0.0 / 1.9 / 6.4 | 5 / 33 | 82% | 59% | 36% | 0.77 |
| 10m start over 100 years | A2 | current | 0.0 / 0.6 / 3.5 | 4 / 32 | 70% | 50% | 33% | 0.75 |
| 10m start over 100 years | A2 | WDT | 0.1 / 3.5 / 8.9 | 7 / 33 | 87% | 68% | 44% | 1.05 |
| 10m start over 100 years | A3 | current | 0.0 / 0.7 / 3.6 | 4 / 57 | 72% | 53% | 41% | 0.49 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.7 / 5.5 | 7 / 55 | 83% | 62% | 43% | 0.63 |
| 10m start over 100 years | A4 | current | 0.0 / 0.7 / 3.7 | 4 / 37 | 71% | 52% | 37% | 0.73 |
| 10m start over 100 years | A4 | WDT | 0.1 / 4.7 / 10.1 | 10 / 39 | 90% | 72% | 48% | 1.17 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.1 / 1.1 | 1 / 10 | 51% | 27% | 9% | 0.76 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.8 / 8.5 | 2 / 14 | 70% | 42% | 16% | 0.91 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.2 / 1.4 | 1 / 12 | 56% | 32% | 12% | 0.76 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 1.0 / 9.0 | 3 / 15 | 74% | 46% | 18% | 0.93 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.3 / 1.6 | 1 / 15 | 60% | 36% | 16% | 0.76 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 1.0 / 8.8 | 3 / 18 | 74% | 50% | 22% | 0.91 |

### Situation b

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 0.0 / 0.4 | 0 / 2 | 20% | 6% | 2% | 0.68 |
| fixed threshold | A1 | WDT | 0.0 / 14.8 / 25.0 | 8 / 25 | 83% | 72% | 42% | 3.35 |
| fixed threshold | A2 | current | 0.0 / 0.0 / 0.3 | 0 / 2 | 18% | 4% | 0% | 0.92 |
| fixed threshold | A2 | WDT | 0.0 / 0.7 / 28.4 | 2 / 15 | 56% | 40% | 18% | 0.94 |
| fixed threshold | A3 | current | 0.0 / 0.0 / 1.9 | 0 / 19 | 37% | 25% | 16% | 0.56 |
| fixed threshold | A3 | WDT | 5.6 / 10.9 / 17.7 | 18 / 38 | 96% | 91% | 71% | 2.54 |
| fixed threshold | A4 | current | 0.0 / 0.0 / 0.3 | 0 / 2 | 18% | 4% | 0% | 0.89 |
| fixed threshold | A4 | WDT | 0.0 / 9.3 / 31.5 | 3 / 18 | 59% | 45% | 22% | 2.12 |
| fixed threshold | ng5 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 3% | 0% | 1.01 |
| fixed threshold | ng5 | WDT | 0.0 / 0.0 / 0.6 | 0 / 3 | 22% | 8% | 2% | 0.52 |
| fixed threshold | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 17% | 4% | 0% | 1.00 |
| fixed threshold | ng10 | WDT | 0.0 / 0.0 / 0.7 | 0 / 3 | 22% | 9% | 2% | 0.52 |
| fixed threshold | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 2 | 17% | 4% | 0% | 0.99 |
| fixed threshold | ng20 | WDT | 0.0 / 0.0 / 0.8 | 0 / 3 | 23% | 9% | 2% | 0.51 |
| 10m start over 100 years | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 3% | 0% | 0.68 |
| 10m start over 100 years | A1 | WDT | 0.0 / 1.3 / 5.1 | 2 / 13 | 68% | 36% | 18% | 1.53 |
| 10m start over 100 years | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 1.00 |
| 10m start over 100 years | A2 | WDT | 0.0 / 0.1 / 4.5 | 0 / 3 | 46% | 8% | 1% | 1.58 |
| 10m start over 100 years | A3 | current | 0.0 / 0.0 / 0.4 | 0 / 2 | 19% | 8% | 2% | 0.58 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.6 / 4.6 | 4 / 28 | 81% | 52% | 35% | 1.21 |
| 10m start over 100 years | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.97 |
| 10m start over 100 years | A4 | WDT | 0.0 / 0.0 / 1.2 | 0 / 2 | 28% | 5% | 0% | 1.44 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.0 / 0.1 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 2% | 0% | 0.98 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 16% | 2% | 0% | 0.97 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 13% | 2% | 0% | 0.91 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 0.0 / 0.2 | 0 / 1 | 15% | 3% | 0% | 0.93 |

## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes

Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.

### Situation a, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 14%; 0.0 / 0.0 | 100% / 99%; 3.8 / 1.4 | 100% / 100%; 6.9 / 3.3 |
| 1.5 | 100% / 100%; 15.0 / 13.2 | 100% / 100%; 18.8 / 14.2 | 100% / 100%; 21.9 / 15.0 |
| 3 | 100% / 100%; 30.0 / 28.2 | 100% / 100%; 33.8 / 29.1 | 100% / 100%; 36.9 / 29.9 |

### Situation a, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 38% / 40%; 0.8 / 0.9 | 58% / 55%; 1.9 / 1.6 | 79% / 74%; 3.6 / 2.9 |
| 1.5 | 90% / 94%; 7.9 / 11.0 | 97% / 96%; 11.6 / 12.6 | 100% / 98%; 15.6 / 13.7 |
| 3 | 100% / 100%; 20.4 / 25.8 | 100% / 100%; 25.4 / 27.1 | 100% / 100%; 29.6 / 28.3 |

### Situation a, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 27%; 0.0 / 4.0 | 100% / 100%; 3.8 / 7.1 | 100% / 100%; 6.9 / 9.6 |
| 1.5 | 100% / 100%; 15.0 / 16.1 | 100% / 100%; 18.8 / 19.0 | 100% / 100%; 21.9 / 21.8 |
| 3 | 100% / 100%; 30.0 / 29.9 | 100% / 100%; 33.8 / 33.6 | 100% / 100%; 36.9 / 36.5 |

### Situation a, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 20% / 28%; 0.3 / 1.6 | 40% / 48%; 0.8 / 4.0 | 59% / 63%; 2.0 / 7.1 |
| 1.5 | 78% / 95%; 5.1 / 11.9 | 89% / 98%; 8.6 / 15.3 | 96% / 99%; 13.0 / 18.9 |
| 3 | 97% / 100%; 16.7 / 25.5 | 100% / 100%; 22.2 / 28.3 | 100% / 100%; 27.3 / 31.6 |

### Situation b, fixed threshold, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 6%; 0.0 / 0.0 | 100% / 92%; 3.8 / 0.6 | 100% / 100%; 6.9 / 1.6 |
| 1.5 | 100% / 100%; 15.0 / 11.5 | 100% / 100%; 18.8 / 11.5 | 100% / 100%; 21.9 / 11.5 |
| 3 | 100% / 100%; 30.0 / 26.1 | 100% / 100%; 33.8 / 26.1 | 100% / 100%; 36.9 / 26.1 |

### Situation b, fixed threshold, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 5%; 0.0 / 0.0 | 2% / 6%; 0.1 / 0.1 | 6% / 11%; 0.1 / 0.2 |
| 1.5 | 19% / 97%; 0.3 / 11.4 | 44% / 98%; 1.1 / 11.5 | 74% / 98%; 4.5 / 11.5 |
| 3 | 81% / 100%; 5.0 / 25.9 | 94% / 100%; 11.2 / 26.0 | 98% / 100%; 17.4 / 26.1 |

### Situation b, 10m start over 100 years, response R0

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 11%; 0.0 / 3.1 | 100% / 100%; 3.8 / 4.9 | 100% / 100%; 6.9 / 6.3 |
| 1.5 | 100% / 100%; 15.0 / 11.6 | 100% / 100%; 18.8 / 12.5 | 100% / 100%; 21.9 / 14.0 |
| 3 | 100% / 100%; 30.0 / 24.1 | 100% / 100%; 33.8 / 24.4 | 100% / 100%; 36.9 / 25.0 |

### Situation b, 10m start over 100 years, response R2

| a \ d | 0 | 2.5 | 5 |
|---|---|---|---|
| 0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.1 / 0.1 | 1% / 2%; 0.1 / 0.1 |
| 1.5 | 5% / 90%; 0.2 / 9.5 | 10% / 94%; 0.3 / 9.6 | 24% / 98%; 0.5 / 9.8 |
| 3 | 35% / 100%; 0.9 / 23.1 | 60% / 100%; 2.3 / 23.2 | 86% / 100%; 8.9 / 23.2 |

## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)

### Situation a, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 69% / 24% / 0.5 | 70% / 27% / 0.6 |
| eps_business_rates_high | 71% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_business_rates_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_corporation_tax_high | 76% / 25% / 0.5 | 75% / 26% / 0.6 |
| eps_corporation_tax_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_council_tax_high | 72% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_council_tax_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_income_tax_high | 80% / 26% / 0.5 | 80% / 28% / 0.6 |
| eps_income_tax_low | 69% / 24% / 0.5 | 70% / 26% / 0.5 |
| eps_nics_high | 72% / 25% / 0.5 | 72% / 27% / 0.6 |
| eps_nics_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| eps_vat_high | 72% / 25% / 0.5 | 71% / 27% / 0.6 |
| eps_vat_low | 69% / 24% / 0.5 | 69% / 26% / 0.6 |
| window_high | 70% / 25% / 0.5 | 70% / 27% / 0.6 |
| window_low | 70% / 24% / 0.5 | 70% / 26% / 0.6 |

### Situation b, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_business_rates_high | 18% / 0% / 0.0 | 23% / 2% / 0.0 |
| eps_business_rates_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_corporation_tax_high | 25% / 0% / 0.0 | 31% / 2% / 0.0 |
| eps_corporation_tax_low | 18% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_council_tax_high | 18% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_council_tax_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |
| eps_income_tax_high | 34% / 0% / 0.0 | 39% / 2% / 0.1 |
| eps_income_tax_low | 19% / 0% / 0.0 | 24% / 2% / 0.0 |
| eps_nics_high | 19% / 0% / 0.0 | 25% / 2% / 0.0 |
| eps_nics_low | 18% / 0% / 0.0 | 23% / 2% / 0.0 |
| eps_vat_high | 18% / 0% / 0.0 | 25% / 2% / 0.0 |
| eps_vat_low | 17% / 0% / 0.0 | 23% / 2% / 0.0 |
| window_high | 16% / 0% / 0.0 | 22% / 2% / 0.0 |
| window_low | 17% / 0% / 0.0 | 22% / 2% / 0.0 |

## The six taxes of phase 1 as the unit (scenario none, zero drift)

Spending to be funded is the six taxes' share today (8.11% of GDP); the WDT arm's relief is net of the retired receipts of taxes 7 to 9.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 13 | 23% | 21% | 14% | 0.20 |
| fixed threshold | R2 | current | 0.0 / 0.1 / 0.3 | 0 / 20 | 47% | 37% | 18% | 0.06 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 15.1 | 0 / 15 | 34% | 27% | 15% | 0.20 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 14.6 | 3 / 20 | 57% | 48% | 27% | 0.66 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 9 | 30% | 18% | 8% | 0.07 |
| 10m start over 100 years | R2 | WDT | 0.0 / 4.1 / 14.6 | 4 / 21 | 65% | 52% | 30% | 0.67 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 19% | 14% | 6% | 0.29 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.1 | 0 / 0 | 3% | 1% | 0% | 0.09 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 23.9 | 0 / 6 | 20% | 14% | 6% | 0.29 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 58% | 39% | 11% | 0.68 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 2% | 0% | 0% | 0.08 |
| 10m start over 100 years | R2 | WDT | 0.0 / 3.1 / 10.9 | 2 / 11 | 66% | 43% | 12% | 0.68 |

## The WDT's marks of these runs beside the current system's equivalents (scenario none, response R2, zero drift)

Marks: political success; fund failure (`insolvent_year > 0`, the 301c definition, an unpaid running cost counts); unpaid refund / unpaid cost in years 1 to 5; years to replace the six and the nine (median, share not finished in 100 years). Equivalent for the current system: the share of paths with a gap run over 3 years and over 10 years.

| sit | path | success | fund failure | unpaid refund y1-5 | unpaid cost y1-5 | six: median / never | nine: median / never | current: gap run >3 / >10 | WDT: gap run >3 / >10 |
|---|---|---:|---:|---:|---:|---|---|---|---|
| a | fixed threshold | 77.2% | 30.8% | 1.8% | 16.5% | 45 / 1% | 93 / 93% | 58% / 38% | 58% / 40% |
| a | 10m start over 100 years | 42.5% | 56.8% | 2.2% | 15.8% | 49 / 18% | 93 / 97% | 39% / 20% | 53% / 28% |
| b | fixed threshold | 81.3% | 11.2% | 0.2% | 2.3% | 22 / 0% | 49 / 7% | 4% / 0% | 16% / 5% |
| b | 10m start over 100 years | 42.3% | 12.3% | 0.2% | 2.3% | 23 / 0% | 79 / 4% | 2% / 0% | 3% / 0% |

