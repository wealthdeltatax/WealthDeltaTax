# 308c: the current tax system under the same draws and shocks as the WDT

Run record: commit e2af05c4, 2.1 min, seeds [20261118, 20261119, 20261120], 200 paths each, 32 jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes (model-specs/comparator.md). Gap threshold 0.1% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.

## The identities of spec section 2 (scenario none, zero drift, no response)

Over 12 runs: the current system's revenue minus the pack's shares, largest absolute difference 0.0e+00 (0 differences); WDT revenue minus current revenue minus M1, 1.4e-14; sum of PHI x b minus M1d, 0.0e+00.

## The ranges of this run (378c S2)

Ranges: **real**. Ageing a = [0.0, 1.62, 3.0] pp of GDP a decade, labour-share erosion d = [0.0, 1.48, 3.65] % a decade (low, central, high). With `real` the central ageing is the OBR long-run order of magnitude (inputs-real.csv `ageing`) and the erosion is zero or the ONS labour-share trend over two windows (`erosion`); the ends of ageing are the old judgement sweep. The elasticities to GDP, the window and the wealth response eta are the old judgement rows, kept as sensitivities (inputs-real.csv status column); no response is given a central value the evidence does not support. The starting receipts are the **real** vintage: the real series (OBR October 2026 outturn, National Accounts basis; the nine sum to 30.958% of GDP), with the WDT's relief re-sized to them at the same retirement pace (relief = M1 + sum PHI x B0; the pace is not re-solved). The pack vintage (31.46%) is the sensitivity: run 48979981730.

## Receipts per unit of household wealth (zero drift, no shock): how the base erodes when wealth outgrows income

Index = (receipts as % of GDP in year t / receipts in year 1) / (household wealth over GDP in year t / year 1). It is 1 when receipts keep pace with wealth, and falls toward 1/(wealth multiple) when receipts follow income and not wealth. Median wealth multiple = household wealth over GDP against year 1. R0 = receipts fixed at today's shares of GDP (no response); R2 = GDP and asset response at the old judgement central. P10 / median / P90 across the pooled paths. This measures what the instrument holds, it is not an estimate of UK behaviour: the 0.5 asset response of R2 is a judgement and the draws carry no wage or realisation response.

### Situation a, fixed threshold

| year | wealth multiple (median) | current R0 | current R2 | WDT R0 | WDT R2 | current receipts % GDP, R2 (median) |
|---|---:|---|---|---|---|---:|
| 10 | 1.04 | 0.79 / 0.96 / 1.13 | 0.85 / 0.97 / 1.09 | 0.79 / 0.96 / 1.13 | 0.85 / 0.98 / 1.09 | 31.35 |
| 25 | 1.13 | 0.61 / 0.88 / 1.21 | 0.71 / 0.92 / 1.14 | 0.62 / 0.90 / 1.22 | 0.72 / 0.93 / 1.15 | 32.17 |
| 50 | 1.42 | 0.39 / 0.70 / 1.20 | 0.53 / 0.79 / 1.13 | 0.42 / 0.72 / 1.21 | 0.54 / 0.80 / 1.15 | 34.66 |
| 100 | 2.63 | 0.12 / 0.38 / 0.97 | 0.26 / 0.53 / 0.98 | 0.17 / 0.40 / 0.74 | 0.18 / 0.43 / 0.75 | 42.88 |

### Situation a, 10m start over 100 years

| year | wealth multiple (median) | current R0 | current R2 | WDT R0 | WDT R2 | current receipts % GDP, R2 (median) |
|---|---:|---|---|---|---|---:|
| 10 | 1.10 | 0.72 / 0.91 / 1.08 | 0.80 / 0.94 / 1.06 | 0.72 / 0.91 / 1.08 | 0.80 / 0.94 / 1.06 | 31.91 |
| 25 | 1.31 | 0.51 / 0.76 / 1.09 | 0.63 / 0.83 / 1.06 | 0.51 / 0.77 / 1.09 | 0.63 / 0.83 / 1.06 | 33.71 |
| 50 | 1.82 | 0.28 / 0.55 / 0.98 | 0.44 / 0.67 / 0.98 | 0.29 / 0.55 / 0.98 | 0.42 / 0.66 / 0.99 | 37.62 |
| 100 | 3.34 | 0.11 / 0.30 / 0.77 | 0.24 / 0.45 / 0.83 | 0.13 / 0.30 / 0.71 | 0.14 / 0.39 / 0.78 | 46.82 |

### Situation b, fixed threshold

| year | wealth multiple (median) | current R0 | current R2 | WDT R0 | WDT R2 | current receipts % GDP, R2 (median) |
|---|---:|---|---|---|---|---:|
| 10 | 1.26 | 0.66 / 0.79 / 0.91 | 0.76 / 0.85 / 0.94 | 0.67 / 0.80 / 0.92 | 0.76 / 0.86 / 0.94 | 33.31 |
| 25 | 1.78 | 0.42 / 0.56 / 0.71 | 0.56 / 0.68 / 0.79 | 0.43 / 0.57 / 0.72 | 0.56 / 0.68 / 0.79 | 37.36 |
| 50 | 3.00 | 0.21 / 0.33 / 0.46 | 0.37 / 0.48 / 0.59 | 0.24 / 0.35 / 0.46 | 0.26 / 0.37 / 0.51 | 44.98 |
| 100 | 7.30 | 0.04 / 0.14 / 0.23 | 0.15 / 0.28 / 0.38 | 0.07 / 0.15 / 0.24 | 0.07 / 0.15 / 0.25 | 63.54 |

### Situation b, 10m start over 100 years

| year | wealth multiple (median) | current R0 | current R2 | WDT R0 | WDT R2 | current receipts % GDP, R2 (median) |
|---|---:|---|---|---|---|---:|
| 10 | 1.38 | 0.59 / 0.73 / 0.85 | 0.70 / 0.80 / 0.90 | 0.60 / 0.73 / 0.85 | 0.70 / 0.81 / 0.90 | 34.26 |
| 25 | 2.24 | 0.32 / 0.45 / 0.58 | 0.47 / 0.58 / 0.69 | 0.32 / 0.45 / 0.58 | 0.46 / 0.57 / 0.68 | 40.45 |
| 50 | 4.69 | 0.14 / 0.21 / 0.29 | 0.28 / 0.37 / 0.45 | 0.13 / 0.21 / 0.29 | 0.20 / 0.34 / 0.43 | 53.26 |
| 100 | 10.91 | 0.04 / 0.09 / 0.13 | 0.14 / 0.22 / 0.27 | 0.07 / 0.11 / 0.15 | 0.07 / 0.11 / 0.15 | 75.05 |

## The two vintages of the starting receipts (computed from inputs-real.csv)

The run uses the real vintage; the other is the sensitivity (a separate run, never mixed into a line). Income tax and NICs are the two taxes eroded by a falling labour share.

| | pack vintage (cash basis, forecast) | real series (National Accounts, 2025-26 outturn) | shift |
|---|---:|---:|---:|
| nine taxes, % of GDP | 31.460 | 30.958 | -0.502 |
| six taxes of phase 1 | 8.110 | 7.701 | -0.409 |
| income tax and NICs | 17.130 | 17.384 | +0.254 |
| erodable share of the nine (income tax and NICs) | 54.5% | 56.2% | +1.7 pp |
| income tax and NICs as a share of household net worth (net worth 10.8 tn, ONS National Balance Sheet 2025, over GDP 3.07 tn; labelled mix of vintages) | 4.87% | 4.94% | |

Receipts lost to erosion after t years, % of GDP, at each vintage (erodable receipts times the fall 1 - (1 - d/100)^(t/10)):

| d, % a decade | year 50, pack | year 50, real | year 100, pack | year 100, real |
|---|---:|---:|---:|---:|
| 0.0 | 0.00 | 0.00 | 0.00 | 0.00 |
| 1.48 | 1.23 | 1.25 | 2.37 | 2.41 |
| 3.65 | 2.91 | 2.95 | 5.32 | 5.40 |

## Headline: scenario none, zero drift, nine taxes

R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.

### Situation a

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 27% | 23% | 16% | 0.26 |
| fixed threshold | R2 | current | 0.0 / 1.1 / 3.4 | 8 / 43 | 79% | 65% | 44% | 0.71 |
| fixed threshold | R2 | WDT | 0.0 / 1.2 / 14.7 | 8 / 40 | 78% | 64% | 45% | 0.68 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.4 / 2.1 | 3 / 23 | 67% | 45% | 24% | 0.77 |
| 10m start over 100 years | R2 | WDT | 0.0 / 2.1 / 8.9 | 5 / 28 | 82% | 60% | 34% | 0.99 |

### Situation b

| path | response | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| fixed threshold | R0 | WDT | 0.0 / 0.0 / 25.0 | 0 / 7 | 25% | 18% | 6% | 0.34 |
| fixed threshold | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.98 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 23.6 | 0 / 6 | 36% | 18% | 4% | 0.54 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 3.5 / 10.9 | 2 / 11 | 60% | 46% | 11% | 0.70 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.87 |
| 10m start over 100 years | R2 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 1% | 0% | 1.03 |

## Shocks (both systems, the same run), response R2, zero drift, nine taxes

A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.

### Situation a

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 1.8 / 4.5 | 16 / 67 | 85% | 72% | 57% | 0.56 |
| fixed threshold | A1 | WDT | 0.0 / 2.0 / 12.7 | 13 / 61 | 83% | 71% | 56% | 0.56 |
| fixed threshold | A2 | current | 0.0 / 2.2 / 5.3 | 14 / 60 | 85% | 74% | 56% | 0.71 |
| fixed threshold | A2 | WDT | 0.0 / 2.5 / 15.7 | 13 / 60 | 83% | 72% | 55% | 0.76 |
| fixed threshold | A3 | current | 0.1 / 1.9 / 4.4 | 32 / 76 | 89% | 80% | 71% | 0.47 |
| fixed threshold | A3 | WDT | 0.0 / 1.8 / 7.9 | 25 / 73 | 87% | 77% | 63% | 0.45 |
| fixed threshold | A4 | current | 0.0 / 2.4 / 5.4 | 17 / 70 | 86% | 76% | 57% | 0.69 |
| fixed threshold | A4 | WDT | 0.0 / 3.2 / 16.7 | 16 / 65 | 85% | 74% | 57% | 0.74 |
| fixed threshold | ng5 | current | 0.0 / 0.5 / 2.4 | 4 / 25 | 70% | 50% | 25% | 0.76 |
| fixed threshold | ng5 | WDT | 0.0 / 0.5 / 13.5 | 3 / 25 | 69% | 49% | 24% | 0.68 |
| fixed threshold | ng10 | current | 0.0 / 0.7 / 2.4 | 5 / 27 | 74% | 56% | 29% | 0.76 |
| fixed threshold | ng10 | WDT | 0.0 / 0.6 / 14.2 | 4 / 26 | 73% | 55% | 30% | 0.69 |
| fixed threshold | ng20 | current | 0.0 / 0.8 / 2.6 | 6 / 30 | 75% | 60% | 36% | 0.76 |
| fixed threshold | ng20 | WDT | 0.0 / 0.8 / 14.9 | 6 / 30 | 74% | 60% | 37% | 0.70 |
| 10m start over 100 years | A1 | current | 0.0 / 0.7 / 2.9 | 4 / 47 | 70% | 54% | 37% | 0.60 |
| 10m start over 100 years | A1 | WDT | 0.0 / 2.0 / 6.4 | 7 / 45 | 85% | 64% | 40% | 0.74 |
| 10m start over 100 years | A2 | current | 0.0 / 0.9 / 3.9 | 6 / 39 | 75% | 58% | 39% | 0.80 |
| 10m start over 100 years | A2 | WDT | 0.0 / 4.0 / 8.5 | 10 / 40 | 88% | 71% | 48% | 1.04 |
| 10m start over 100 years | A3 | current | 0.0 / 0.6 / 2.8 | 5 / 59 | 72% | 55% | 38% | 0.49 |
| 10m start over 100 years | A3 | WDT | 0.0 / 1.6 / 5.3 | 6 / 59 | 81% | 61% | 40% | 0.54 |
| 10m start over 100 years | A4 | current | 0.0 / 1.1 / 4.0 | 7 / 45 | 76% | 60% | 42% | 0.77 |
| 10m start over 100 years | A4 | WDT | 0.1 / 5.2 / 9.8 | 13 / 45 | 91% | 76% | 54% | 1.14 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.2 / 1.2 | 1 / 9 | 53% | 29% | 8% | 0.82 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 1.2 / 8.7 | 3 / 16 | 76% | 46% | 18% | 0.99 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.2 / 1.5 | 1 / 13 | 57% | 34% | 14% | 0.82 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 1.3 / 8.7 | 4 / 17 | 78% | 50% | 23% | 0.97 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.3 / 1.7 | 2 / 16 | 63% | 39% | 18% | 0.82 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 1.3 / 8.7 | 4 / 20 | 79% | 54% | 27% | 0.96 |

### Situation b

| path | scenario | system | largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |
|---|---|---|---|---|---:|---:|---:|---:|
| fixed threshold | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.69 |
| fixed threshold | A1 | WDT | 0.0 / 13.8 / 23.3 | 9 / 23 | 83% | 72% | 45% | 3.21 |
| fixed threshold | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.95 |
| fixed threshold | A2 | WDT | 0.0 / 7.8 / 28.6 | 2 / 16 | 59% | 46% | 20% | 1.84 |
| fixed threshold | A3 | current | 0.0 / 0.0 / 0.5 | 0 / 4 | 27% | 12% | 4% | 0.55 |
| fixed threshold | A3 | WDT | 0.0 / 7.9 / 11.0 | 10 / 27 | 88% | 70% | 47% | 1.82 |
| fixed threshold | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 0.94 |
| fixed threshold | A4 | WDT | 0.0 / 9.6 / 31.4 | 3 / 20 | 62% | 46% | 22% | 2.37 |
| fixed threshold | ng5 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 15% | 2% | 0% | 1.09 |
| fixed threshold | ng5 | WDT | 0.0 / 0.0 / 7.2 | 0 / 3 | 25% | 9% | 1% | 0.54 |
| fixed threshold | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.09 |
| fixed threshold | ng10 | WDT | 0.0 / 0.0 / 7.1 | 0 / 3 | 26% | 10% | 1% | 0.54 |
| fixed threshold | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 16% | 4% | 0% | 1.08 |
| fixed threshold | ng20 | WDT | 0.0 / 0.0 / 5.4 | 0 / 3 | 25% | 10% | 1% | 0.53 |
| 10m start over 100 years | A1 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.68 |
| 10m start over 100 years | A1 | WDT | 0.0 / 0.8 / 4.6 | 1 / 9 | 65% | 27% | 6% | 1.46 |
| 10m start over 100 years | A2 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 1.01 |
| 10m start over 100 years | A2 | WDT | 0.0 / 0.0 / 4.6 | 0 / 3 | 44% | 8% | 1% | 1.55 |
| 10m start over 100 years | A3 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.55 |
| 10m start over 100 years | A3 | WDT | 0.5 / 1.5 / 2.9 | 4 / 13 | 97% | 54% | 17% | 1.15 |
| 10m start over 100 years | A4 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.98 |
| 10m start over 100 years | A4 | WDT | 0.0 / 0.0 / 1.2 | 0 / 2 | 29% | 4% | 0% | 1.46 |
| 10m start over 100 years | ng5 | current | 0.0 / 0.0 / 0.1 | 0 / 1 | 13% | 1% | 0% | 0.94 |
| 10m start over 100 years | ng5 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 1.01 |
| 10m start over 100 years | ng10 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.94 |
| 10m start over 100 years | ng10 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 1.01 |
| 10m start over 100 years | ng20 | current | 0.0 / 0.0 / 0.2 | 0 / 1 | 14% | 1% | 0% | 0.94 |
| 10m start over 100 years | ng20 | WDT | 0.0 / 0.0 / 0.3 | 0 / 1 | 17% | 2% | 0% | 0.97 |

## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes

Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.

### Situation a, fixed threshold, response R0

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 16%; 0.0 / 0.0 | 100% / 83%; 2.4 / 0.7 | 100% / 100%; 5.4 / 2.4 |
| 1.62 | 100% / 100%; 16.2 / 14.2 | 100% / 100%; 18.6 / 14.9 | 100% / 100%; 21.6 / 15.7 |
| 3 | 100% / 100%; 30.0 / 28.0 | 100% / 100%; 32.4 / 28.6 | 100% / 100%; 35.4 / 29.4 |

### Situation a, fixed threshold, response R2

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 44% / 45%; 1.1 / 1.2 | 57% / 54%; 1.8 / 1.8 | 71% / 67%; 3.1 / 2.7 |
| 1.62 | 93% / 96%; 9.2 / 12.1 | 96% / 97%; 11.4 / 13.0 | 98% / 98%; 14.6 / 14.1 |
| 3 | 100% / 99%; 20.2 / 25.6 | 100% / 100%; 23.6 / 26.5 | 100% / 100%; 27.7 / 27.6 |

### Situation a, 10m start over 100 years, response R0

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 26%; 0.0 / 4.0 | 100% / 100%; 2.4 / 6.0 | 100% / 100%; 5.4 / 8.6 |
| 1.62 | 100% / 100%; 16.2 / 17.5 | 100% / 100%; 18.6 / 19.3 | 100% / 100%; 21.6 / 21.8 |
| 3 | 100% / 100%; 30.0 / 29.9 | 100% / 100%; 32.4 / 32.2 | 100% / 100%; 35.4 / 35.1 |

### Situation a, 10m start over 100 years, response R2

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 24% / 34%; 0.4 / 2.1 | 38% / 45%; 0.8 / 3.7 | 54% / 58%; 1.7 / 6.5 |
| 1.62 | 81% / 96%; 6.0 / 13.9 | 89% / 98%; 8.4 / 16.0 | 96% / 99%; 11.9 / 19.1 |
| 3 | 97% / 100%; 16.7 / 25.8 | 98% / 100%; 20.2 / 27.5 | 99% / 100%; 24.9 / 30.6 |

### Situation b, fixed threshold, response R0

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 6%; 0.0 / 0.0 | 100% / 48%; 2.4 / 0.2 | 100% / 100%; 5.4 / 1.1 |
| 1.62 | 100% / 100%; 16.2 / 12.9 | 100% / 100%; 18.6 / 12.9 | 100% / 100%; 21.6 / 12.9 |
| 3 | 100% / 100%; 30.0 / 26.4 | 100% / 100%; 32.4 / 26.4 | 100% / 100%; 35.4 / 26.4 |

### Situation b, fixed threshold, response R2

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 4%; 0.0 / 0.0 | 0% / 5%; 0.0 / 0.0 | 1% / 5%; 0.1 / 0.1 |
| 1.62 | 21% / 98%; 0.5 / 12.8 | 44% / 98%; 1.2 / 12.8 | 70% / 98%; 3.5 / 12.8 |
| 3 | 84% / 100%; 5.7 / 26.3 | 92% / 100%; 9.0 / 26.3 | 97% / 100%; 14.2 / 26.4 |

### Situation b, 10m start over 100 years, response R0

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 11%; 0.0 / 3.5 | 100% / 100%; 2.4 / 4.4 | 100% / 100%; 5.4 / 5.9 |
| 1.62 | 100% / 100%; 16.2 / 12.6 | 100% / 100%; 18.6 / 13.1 | 100% / 100%; 21.6 / 14.2 |
| 3 | 100% / 100%; 30.0 / 24.2 | 100% / 100%; 32.4 / 24.5 | 100% / 100%; 35.4 / 24.9 |

### Situation b, 10m start over 100 years, response R2

| a \ d | 0 | 1.48 | 3.65 |
|---|---|---|---|
| 0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.0 / 0.0 | 0% / 0%; 0.1 / 0.1 |
| 1.62 | 4% / 94%; 0.2 / 11.0 | 8% / 95%; 0.2 / 11.0 | 17% / 97%; 0.4 / 11.1 |
| 3 | 36% / 100%; 0.9 / 23.6 | 54% / 100%; 1.5 / 23.7 | 76% / 100%; 4.9 / 23.8 |

## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)

### Situation a, fixed threshold

| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |
|---|---|---|
| central | 74% / 29% / 0.7 | 73% / 30% / 0.6 |
| eps_business_rates_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_business_rates_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_corporation_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_corporation_tax_low | 73% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_council_tax_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_council_tax_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_income_tax_high | 74% / 31% / 0.7 | 74% / 31% / 0.7 |
| eps_income_tax_low | 73% / 29% / 0.6 | 73% / 29% / 0.6 |
| eps_nics_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_nics_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| eps_vat_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| eps_vat_low | 74% / 29% / 0.7 | 73% / 29% / 0.6 |
| window_high | 74% / 30% / 0.7 | 73% / 30% / 0.6 |
| window_low | 74% / 29% / 0.7 | 73% / 30% / 0.6 |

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
| fixed threshold | R2 | current | 0.0 / 0.1 / 0.3 | 0 / 28 | 50% | 43% | 27% | 0.07 |
| fixed threshold | R2 | WDT | 0.0 / 0.0 / 15.1 | 0 / 16 | 36% | 29% | 18% | 0.26 |
| 10m start over 100 years | R0 | current | 0.0 / 0.0 / 0.0 | 0 / 0 | 0% | 0% | 0% | 0.00 |
| 10m start over 100 years | R0 | WDT | 0.0 / 4.0 / 13.9 | 3 / 20 | 58% | 50% | 26% | 0.71 |
| 10m start over 100 years | R2 | current | 0.0 / 0.0 / 0.2 | 0 / 11 | 28% | 19% | 10% | 0.07 |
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

