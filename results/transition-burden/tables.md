# 300c: the transition burden (M17)

Study run: brief 300c, commit `4b1eebeb`, seeds 20261118,20261119,20261120, 1000 paths a seed (pooled). Payer households: 50.000% of households at the start (W_min 0.1500 million pounds an adult). Base-year GDP a household £81,934. Pounds are base-year pounds a household a year. Cells are P10 / mean / P90 over paths.

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

## Early check: the share in burden against one minus the 296c bloc share

The difference between the two (largest over years and paths) must lie within the share at exactly zero (`near0`, positions within 0.1% of income of zero).

| run | set | largest difference | mean zero band | largest excess over the band | year-paths outside the band |
|---|---|---|---|---|---|
| a_none_20261118 | six | 1.00e+00 | 8.32e-02 | 7.91e-16 | 0 |
| a_none_20261118 | nine | 1.00e+00 | 8.22e-02 | 7.70e-16 | 0 |
| a_A1_20261118 | six | 1.00e+00 | 8.63e-02 | 7.39e-16 | 0 |
| a_A1_20261118 | nine | 1.00e+00 | 8.56e-02 | 7.63e-16 | 0 |
| a_A2_20261118 | six | 1.00e+00 | 8.33e-02 | 6.95e-16 | 0 |
| a_A2_20261118 | nine | 1.00e+00 | 8.24e-02 | 7.77e-16 | 0 |
| a_A3_20261118 | six | 1.00e+00 | 9.99e-02 | 6.67e-16 | 0 |
| a_A3_20261118 | nine | 1.00e+00 | 9.96e-02 | 7.70e-16 | 0 |
| a_A4_20261118 | six | 1.00e+00 | 8.34e-02 | 6.94e-16 | 0 |
| a_A4_20261118 | nine | 1.00e+00 | 8.26e-02 | 8.88e-16 | 0 |
| b_none_20261118 | six | 1.00e+00 | 5.62e-02 | 6.77e-16 | 0 |
| b_none_20261118 | nine | 1.00e+00 | 5.46e-02 | 7.77e-16 | 0 |
| b_A1_20261118 | six | 1.00e+00 | 5.59e-02 | 7.01e-16 | 0 |
| b_A1_20261118 | nine | 1.00e+00 | 5.45e-02 | 8.53e-16 | 0 |
| b_A2_20261118 | six | 1.00e+00 | 5.64e-02 | 6.80e-16 | 0 |
| b_A2_20261118 | nine | 1.00e+00 | 5.46e-02 | 7.91e-16 | 0 |
| b_A3_20261118 | six | 1.00e+00 | 5.55e-02 | 6.89e-16 | 0 |
| b_A3_20261118 | nine | 1.00e+00 | 5.47e-02 | 7.63e-16 | 0 |
| b_A4_20261118 | six | 1.00e+00 | 5.64e-02 | 7.03e-16 | 0 |
| b_A4_20261118 | nine | 1.00e+00 | 5.46e-02 | 7.77e-16 | 0 |
| a_none_20261119 | six | 1.00e+00 | 8.19e-02 | 7.32e-16 | 0 |
| a_none_20261119 | nine | 1.00e+00 | 8.09e-02 | 8.19e-16 | 0 |
| a_A1_20261119 | six | 1.00e+00 | 8.46e-02 | 7.29e-16 | 0 |
| a_A1_20261119 | nine | 1.00e+00 | 8.40e-02 | 7.32e-16 | 0 |
| a_A2_20261119 | six | 1.00e+00 | 8.18e-02 | 6.87e-16 | 0 |
| a_A2_20261119 | nine | 1.00e+00 | 8.09e-02 | 7.74e-16 | 0 |
| a_A3_20261119 | six | 1.00e+00 | 9.85e-02 | 6.94e-16 | 0 |
| a_A3_20261119 | nine | 1.00e+00 | 9.81e-02 | 7.44e-16 | 0 |
| a_A4_20261119 | six | 1.00e+00 | 8.24e-02 | 7.22e-16 | 0 |
| a_A4_20261119 | nine | 1.00e+00 | 8.16e-02 | 7.56e-16 | 0 |
| b_none_20261119 | six | 1.00e+00 | 5.60e-02 | 7.25e-16 | 0 |
| b_none_20261119 | nine | 1.00e+00 | 5.44e-02 | 7.49e-16 | 0 |
| b_A1_20261119 | six | 1.00e+00 | 5.57e-02 | 7.05e-16 | 0 |
| b_A1_20261119 | nine | 1.00e+00 | 5.43e-02 | 7.81e-16 | 0 |
| b_A2_20261119 | six | 1.00e+00 | 5.62e-02 | 6.96e-16 | 0 |
| b_A2_20261119 | nine | 1.00e+00 | 5.44e-02 | 7.77e-16 | 0 |
| b_A3_20261119 | six | 1.00e+00 | 5.54e-02 | 7.01e-16 | 0 |
| b_A3_20261119 | nine | 1.00e+00 | 5.46e-02 | 7.49e-16 | 0 |
| b_A4_20261119 | six | 1.00e+00 | 5.62e-02 | 7.77e-16 | 0 |
| b_A4_20261119 | nine | 1.00e+00 | 5.44e-02 | 7.91e-16 | 0 |
| a_none_20261120 | six | 1.00e+00 | 8.25e-02 | 7.04e-16 | 0 |
| a_none_20261120 | nine | 1.00e+00 | 8.15e-02 | 7.49e-16 | 0 |
| a_A1_20261120 | six | 1.00e+00 | 8.54e-02 | 7.14e-16 | 0 |
| a_A1_20261120 | nine | 1.00e+00 | 8.47e-02 | 7.49e-16 | 0 |
| a_A2_20261120 | six | 1.00e+00 | 8.24e-02 | 7.22e-16 | 0 |
| a_A2_20261120 | nine | 1.00e+00 | 8.15e-02 | 7.77e-16 | 0 |
| a_A3_20261120 | six | 1.00e+00 | 1.00e-01 | 7.39e-16 | 0 |
| a_A3_20261120 | nine | 1.00e+00 | 9.97e-02 | 7.67e-16 | 0 |
| a_A4_20261120 | six | 1.00e+00 | 8.31e-02 | 6.66e-16 | 0 |
| a_A4_20261120 | nine | 1.00e+00 | 8.23e-02 | 7.67e-16 | 0 |
| b_none_20261120 | six | 1.00e+00 | 5.62e-02 | 7.01e-16 | 0 |
| b_none_20261120 | nine | 1.00e+00 | 5.46e-02 | 7.91e-16 | 0 |
| b_A1_20261120 | six | 1.00e+00 | 5.59e-02 | 6.73e-16 | 0 |
| b_A1_20261120 | nine | 1.00e+00 | 5.45e-02 | 8.47e-16 | 0 |
| b_A2_20261120 | six | 1.00e+00 | 5.65e-02 | 7.01e-16 | 0 |
| b_A2_20261120 | nine | 1.00e+00 | 5.46e-02 | 8.05e-16 | 0 |
| b_A3_20261120 | six | 1.00e+00 | 5.56e-02 | 6.87e-16 | 0 |
| b_A3_20261120 | nine | 1.00e+00 | 5.48e-02 | 7.49e-16 | 0 |
| b_A4_20261120 | six | 1.00e+00 | 5.65e-02 | 6.80e-16 | 0 |
| b_A4_20261120 | nine | 1.00e+00 | 5.46e-02 | 7.84e-16 | 0 |

## (a) 1.1% growth, net financial and pension

### scenario none (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 |
| 10 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 |
| 15 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 |
| 20 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 |
| 25 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 |
| 30 | 0.0 / 29.7 / 59.0 | 1800 / 5699 / 17277 | 0.00 / 3.26 / 8.88 | 0.0 / 29.7 / 59.0 | 1800 / 5699 / 17277 | 0.00 / 3.26 / 8.88 |
| 40 | 0.0 / 20.9 / 52.0 | 2394 / 7158 / 24811 | 0.00 / 3.03 / 8.65 | 0.0 / 20.5 / 50.2 | 2394 / 7244 / 25210 | 0.00 / 2.97 / 8.48 |
| 50 | 0.0 / 19.3 / 50.9 | 3139 / 7988 / 26755 | 0.00 / 3.37 / 10.42 | 0.0 / 16.0 / 42.8 | 3448 / 8401 / 28843 | 0.00 / 2.90 / 8.86 |
| 60 | 0.0 / 19.8 / 55.2 | 2939 / 7779 / 24900 | 0.00 / 3.50 / 11.80 | 0.0 / 12.9 / 38.9 | 3746 / 8397 / 28865 | 0.00 / 2.53 / 8.40 |
| 75 | 0.0 / 20.8 / 58.6 | 2410 / 7218 / 21915 | 0.00 / 3.23 / 10.38 | 0.0 / 9.3 / 30.8 | 3067 / 7799 / 28339 | 0.00 / 1.70 / 5.57 |
| 100 | 0.0 / 21.6 / 61.6 | 1853 / 5840 / 16703 | 0.00 / 2.96 / 9.42 | 0.0 / 7.0 / 23.9 | 2565 / 6771 / 19129 | 0.00 / 1.11 / 3.14 |

### scenario none: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 12559 / 31716 / 52371 | 27.46 / 68.47 / 114.73 | 30 / 69 / 93 | 2.85 / 6.85 / 10.25 | 1.0 / 3.5 / 7.2 | 0.0 / 0.0 / 0.0 | 0.0 / 16.1 / 35.4 | 9.31 / 33.32 / 62.96 | 0.85 / 2.60 / 4.42 |
| nine | 11363 / 29491 / 49262 | 25.39 / 66.20 / 108.63 | 25 / 53 / 78 | 2.62 / 6.36 / 9.66 | 1.1 / 4.0 / 8.2 | 0.0 / 0.0 / 0.0 | 11.5 / 27.7 / 40.0 | 8.05 / 26.30 / 50.36 | 0.78 / 2.40 / 4.21 |

### scenario A1 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 |
| 10 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 |
| 15 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 |
| 20 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 |
| 25 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 |
| 30 | 0.1 / 8.2 / 25.3 | 183 / 261 / 406 | 0.00 / 0.02 / 0.07 | 0.1 / 8.2 / 25.3 | 183 / 261 / 406 | 0.00 / 0.02 / 0.07 |
| 40 | 0.0 / 3.0 / 13.8 | 57 / 176 / 316 | 0.00 / 0.01 / 0.03 | 0.0 / 3.0 / 13.8 | 59 / 176 / 317 | 0.00 / 0.01 / 0.03 |
| 50 | 0.0 / 17.3 / 45.1 | 1530 / 4458 / 14945 | 0.00 / 1.30 / 3.53 | 0.0 / 17.0 / 44.4 | 1530 / 4544 / 15322 | 0.00 / 1.27 / 3.44 |
| 60 | 0.0 / 17.6 / 48.0 | 1585 / 4723 / 16946 | 0.00 / 1.75 / 5.22 | 0.0 / 16.4 / 45.2 | 1641 / 4883 / 17970 | 0.00 / 1.61 / 4.85 |
| 75 | 0.0 / 17.0 / 51.3 | 2093 / 5425 / 19963 | 0.00 / 2.20 / 7.11 | 0.0 / 10.6 / 33.5 | 2328 / 5945 / 23131 | 0.00 / 1.49 / 4.61 |
| 100 | 0.0 / 21.5 / 62.6 | 1919 / 5111 / 13851 | 0.00 / 2.68 / 8.60 | 0.0 / 8.2 / 27.0 | 2416 / 5914 / 14273 | 0.00 / 1.16 / 3.36 |

### scenario A1: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 10067 / 22463 / 37515 | 21.92 / 48.46 / 81.46 | 18 / 64 / 94 | 1.90 / 4.52 / 7.29 | 1.0 / 3.7 / 7.6 | 0.0 / 0.0 / 0.0 | 0.9 / 19.3 / 37.3 | 7.16 / 22.05 / 43.21 | 0.66 / 1.88 / 3.38 |
| nine | 9513 / 21081 / 35479 | 20.80 / 47.07 / 78.72 | 17 / 49 / 81 | 1.84 / 4.31 / 6.88 | 1.1 / 4.1 / 8.3 | 0.0 / 0.0 / 0.0 | 11.0 / 27.6 / 40.0 | 6.75 / 18.06 / 34.16 | 0.63 / 1.74 / 3.13 |

### scenario A2 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 |
| 10 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 |
| 15 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 |
| 20 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 |
| 25 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 |
| 30 | 0.0 / 29.7 / 59.0 | 1800 / 5699 / 17277 | 0.00 / 3.26 / 8.88 | 0.0 / 29.7 / 59.0 | 1800 / 5699 / 17277 | 0.00 / 3.26 / 8.88 |
| 40 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 50 | 0.0 / 14.6 / 39.4 | 2505 / 6526 / 20868 | 0.00 / 2.05 / 6.01 | 0.0 / 12.3 / 34.4 | 2661 / 7071 / 22820 | 0.00 / 1.77 / 5.13 |
| 60 | 0.0 / 15.1 / 45.7 | 2660 / 6431 / 21636 | 0.00 / 2.35 / 7.73 | 0.0 / 10.1 / 31.3 | 2942 / 7372 / 24670 | 0.00 / 1.71 / 5.63 |
| 75 | 0.0 / 16.9 / 50.9 | 2297 / 6234 / 19019 | 0.00 / 2.41 / 7.89 | 0.0 / 7.6 / 25.5 | 2832 / 7492 / 25909 | 0.00 / 1.28 / 3.92 |
| 100 | 0.0 / 20.3 / 59.4 | 1768 / 5491 / 15264 | 0.00 / 2.66 / 8.26 | 0.0 / 7.1 / 24.0 | 2456 / 6492 / 17825 | 0.00 / 1.07 / 3.15 |

### scenario A2: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 10640 / 26440 / 45017 | 23.09 / 56.99 / 97.93 | 21 / 63 / 93 | 2.29 / 5.92 / 9.58 | 1.0 / 3.7 / 7.7 | 0.0 / 0.0 / 0.0 | 0.0 / 18.5 / 37.3 | 7.62 / 26.26 / 52.26 | 0.69 / 2.12 / 3.78 |
| nine | 10121 / 24530 / 42378 | 22.22 / 55.05 / 94.45 | 18 / 47 / 77 | 2.16 / 5.52 / 8.93 | 1.1 / 4.1 / 8.3 | 0.0 / 0.0 / 0.0 | 10.2 / 27.6 / 40.0 | 7.08 / 21.03 / 40.97 | 0.66 / 1.96 / 3.55 |

### scenario A3 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 |
| 10 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 |
| 15 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 |
| 20 | 30.1 / 38.8 / 49.0 | 741 / 910 / 1170 | 0.30 / 0.45 / 0.62 | 30.1 / 38.8 / 49.0 | 741 / 910 / 1170 | 0.30 / 0.45 / 0.62 |
| 25 | 17.5 / 28.7 / 42.2 | 618 / 804 / 1141 | 0.19 / 0.29 / 0.40 | 17.5 / 28.7 / 42.2 | 618 / 804 / 1141 | 0.19 / 0.29 / 0.40 |
| 30 | 1.3 / 19.1 / 43.0 | 542 / 859 / 5597 | 0.09 / 0.18 / 0.32 | 1.3 / 19.1 / 43.0 | 542 / 859 / 5597 | 0.09 / 0.18 / 0.32 |
| 40 | 1.0 / 16.3 / 38.6 | 422 / 713 / 4034 | 0.05 / 0.12 / 0.24 | 1.0 / 16.3 / 38.6 | 422 / 713 / 4034 | 0.05 / 0.12 / 0.24 |
| 50 | 0.9 / 13.8 / 33.5 | 357 / 719 / 2757 | 0.03 / 0.08 / 0.19 | 0.9 / 13.8 / 33.5 | 357 / 719 / 2757 | 0.03 / 0.08 / 0.19 |
| 60 | 0.0 / 25.7 / 59.0 | 885 / 2662 / 7908 | 0.00 / 1.11 / 3.13 | 0.0 / 25.7 / 59.0 | 885 / 2662 / 7908 | 0.00 / 1.11 / 3.13 |
| 75 | 0.0 / 18.5 / 54.0 | 1209 / 3719 / 14686 | 0.00 / 1.44 / 4.35 | 0.0 / 17.6 / 52.7 | 1216 / 3825 / 15050 | 0.00 / 1.36 / 4.14 |
| 100 | 0.0 / 21.2 / 63.7 | 1721 / 4628 / 12763 | 0.00 / 2.43 / 8.39 | 0.0 / 10.1 / 34.1 | 2224 / 5290 / 13037 | 0.00 / 1.28 / 4.14 |

### scenario A3: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 8476 / 17480 / 29215 | 18.27 / 37.73 / 63.09 | 15 / 63 / 94 | 1.54 / 3.17 / 5.25 | 1.1 / 3.9 / 7.8 | 0.0 / 0.0 / 0.0 | 1.5 / 20.5 / 37.4 | 6.25 / 16.64 / 33.31 | 0.57 / 1.50 / 2.83 |
| nine | 8234 / 16718 / 28191 | 17.87 / 36.83 / 62.15 | 14 / 54 / 86 | 1.50 / 3.09 / 5.11 | 1.1 / 4.1 / 8.2 | 0.0 / 0.0 / 0.0 | 5.0 / 25.3 / 40.0 | 5.97 / 14.62 / 27.32 | 0.55 / 1.42 / 2.66 |

### scenario A4 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 | 0.0 / 39.4 / 60.0 | 821 / 4889 / 11556 | 0.00 / 2.83 / 6.69 |
| 10 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 | 0.0 / 40.5 / 60.0 | 764 / 4772 / 12285 | 0.00 / 2.94 / 7.35 |
| 15 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 | 0.0 / 38.1 / 60.0 | 1306 / 4862 / 13287 | 0.00 / 2.93 / 7.69 |
| 20 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 | 0.0 / 36.6 / 60.0 | 1548 / 5053 / 13884 | 0.00 / 3.07 / 7.83 |
| 25 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 | 0.0 / 34.0 / 61.0 | 1571 / 4934 / 14586 | 0.00 / 3.02 / 7.83 |
| 30 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 40 | 0.0 / 18.9 / 46.7 | 1789 / 5751 / 19319 | 0.00 / 2.12 / 6.02 | 0.0 / 18.7 / 46.0 | 1789 / 5787 / 19595 | 0.00 / 2.09 / 5.96 |
| 50 | 0.0 / 16.7 / 45.0 | 2701 / 6831 / 22660 | 0.00 / 2.46 / 7.36 | 0.0 / 14.4 / 39.7 | 2897 / 7220 / 24385 | 0.00 / 2.17 / 6.50 |
| 60 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 75 | 0.0 / 15.1 / 47.0 | 2150 / 5821 / 18948 | 0.00 / 2.05 / 6.59 | 0.0 / 6.8 / 22.9 | 2514 / 7269 / 24823 | 0.00 / 1.08 / 3.37 |
| 100 | 0.0 / 19.2 / 57.6 | 1801 / 5036 / 14148 | 0.00 / 2.43 / 7.89 | 0.0 / 6.5 / 22.2 | 2301 / 6146 / 15829 | 0.00 / 0.97 / 2.85 |

### scenario A4: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 10345 / 24753 / 42850 | 22.37 / 53.33 / 91.92 | 18 / 60 / 92 | 2.15 / 5.65 / 9.35 | 1.0 / 3.8 / 7.8 | 0.0 / 0.0 / 0.0 | 0.0 / 19.2 / 37.5 | 7.31 / 23.93 / 48.08 | 0.67 / 1.98 / 3.64 |
| nine | 9788 / 23104 / 40445 | 21.72 / 51.79 / 90.36 | 15 / 44 / 74 | 2.06 / 5.29 / 8.84 | 1.2 / 4.2 / 8.4 | 0.0 / 0.0 / 0.0 | 10.1 / 27.5 / 40.0 | 6.81 / 19.41 / 37.91 | 0.64 / 1.84 / 3.43 |

### the share of each income decile in burden (scenario none, mean over paths, %)

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| set, year | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| six y5 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 |
| six y10 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 |
| six y15 | 40.1 | 39.7 | 39.4 | 39.1 | 38.7 | 38.4 | 38.0 | 37.5 | 36.9 | 33.6 |
| six y20 | 41.0 | 40.0 | 39.3 | 38.7 | 37.8 | 37.1 | 36.0 | 34.8 | 33.5 | 27.5 |
| six y30 | 34.3 | 33.3 | 32.7 | 32.1 | 31.3 | 29.5 | 28.7 | 27.7 | 26.7 | 20.7 |
| six y50 | 25.6 | 23.8 | 22.7 | 21.7 | 20.6 | 18.8 | 17.8 | 16.6 | 15.5 | 10.4 |
| six y100 | 29.1 | 26.9 | 25.6 | 24.5 | 23.2 | 21.1 | 19.7 | 18.4 | 17.1 | 10.6 |
| nine y5 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 | 39.4 |
| nine y10 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 | 40.5 |
| nine y15 | 40.1 | 39.7 | 39.4 | 39.1 | 38.7 | 38.4 | 38.0 | 37.5 | 36.9 | 33.6 |
| nine y20 | 41.0 | 40.0 | 39.3 | 38.7 | 37.8 | 37.1 | 36.0 | 34.8 | 33.5 | 27.5 |
| nine y30 | 34.3 | 33.3 | 32.7 | 32.1 | 31.3 | 29.5 | 28.7 | 27.7 | 26.7 | 20.7 |
| nine y50 | 23.4 | 20.9 | 19.4 | 18.3 | 16.9 | 15.2 | 14.1 | 12.8 | 11.7 | 6.9 |
| nine y100 | 17.3 | 12.5 | 10.2 | 8.5 | 6.7 | 5.3 | 4.1 | 3.0 | 2.2 | 0.4 |

### the worst decile (scenario none): the largest yearly aggregate burden and the rebate-sized figure, by decile, % of GDP (mean over paths)

| set | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| six largest yearly aggregate | 2.600 | 2.557 | 2.528 | 2.501 | 2.469 | 2.415 | 2.379 | 2.336 | 2.291 | 2.019 |
| six mean peak x payers | 3.561 | 3.511 | 3.478 | 3.446 | 3.408 | 3.343 | 3.299 | 3.246 | 3.190 | 2.840 |
| nine largest yearly aggregate | 2.404 | 2.275 | 2.199 | 2.131 | 2.056 | 1.976 | 1.905 | 1.827 | 1.753 | 1.461 |
| nine mean peak x payers | 3.263 | 3.069 | 2.953 | 2.847 | 2.728 | 2.606 | 2.488 | 2.357 | 2.232 | 1.758 |

## (b) 2.1% growth, all four classes

### scenario none (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 |
| 10 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 |
| 15 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 |
| 20 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 |
| 25 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 |
| 30 | 0.3 / 31.8 / 61.0 | 6565 / 13531 / 42491 | 0.11 / 6.72 / 17.09 | 0.2 / 25.2 / 52.6 | 8028 / 15059 / 44763 | 0.10 / 5.83 / 15.01 |
| 40 | 0.0 / 38.3 / 69.2 | 5153 / 13467 / 51698 | 0.02 / 8.70 / 22.81 | 0.0 / 19.6 / 47.1 | 9173 / 15647 / 67901 | 0.02 / 5.46 / 15.29 |
| 50 | 0.0 / 44.5 / 76.7 | 4663 / 15391 / 306023 | 0.01 / 11.18 / 29.98 | 0.0 / 19.8 / 48.1 | 8616 / 16594 / 490208 | 0.01 / 5.93 / 17.65 |
| 60 | 0.0 / 47.2 / 84.7 | 4176 / 15481 / 230860 | 0.01 / 12.16 / 32.87 | 0.0 / 22.0 / 53.6 | 6600 / 15175 / 348544 | 0.01 / 6.37 / 19.28 |
| 75 | 0.0 / 44.1 / 89.1 | 3275 / 18701 / 282869 | 0.00 / 11.75 / 33.81 | 0.0 / 21.4 / 57.2 | 4854 / 16625 / 316306 | 0.00 / 6.14 / 19.60 |
| 100 | 0.0 / 30.2 / 85.9 | 3840 / 30600 / 129841 | 0.00 / 9.24 / 30.90 | 0.0 / 15.8 / 55.6 | 4563 / 33760 / 123839 | 0.00 / 5.06 / 16.91 |

### scenario none: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 41913 / 69162 / 92542 | 89.92 / 150.86 / 202.13 | 57 / 77 / 94 | 14.13 / 17.42 / 20.80 | 2.4 / 6.3 / 10.8 | 0.0 / 0.0 / 0.0 | 0.0 / 2.2 / 7.0 | 47.50 / 83.25 / 112.85 | 4.30 / 6.83 / 9.61 |
| nine | 38060 / 62766 / 83507 | 90.10 / 140.61 / 185.40 | 52 / 72 / 91 | 11.34 / 13.71 / 15.60 | 2.9 / 7.6 / 12.9 | 0.0 / 0.0 / 0.0 | 8.7 / 17.6 / 29.6 | 33.26 / 64.97 / 91.93 | 3.79 / 6.30 / 9.01 |

### scenario A1 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 |
| 10 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 |
| 15 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 |
| 20 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 |
| 25 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 |
| 30 | 0.0 / 0.0 / 0.0 | 7 / 61 / 134 | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | 30 / 126 / 447 | 0.00 / 0.00 / 0.00 |
| 40 | 0.0 / 0.0 / 0.0 | 21 / 45 / 202 | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 50 | 0.0 / 23.6 / 52.0 | 3783 / 7841 / 38404 | 0.01 / 3.03 / 8.21 | 0.0 / 9.1 / 25.5 | 7457 / 10777 / 275494 | 0.01 / 1.54 / 4.14 |
| 60 | 0.0 / 32.0 / 65.9 | 3235 / 8687 / 101100 | 0.00 / 5.02 / 14.41 | 0.0 / 13.8 / 37.9 | 5982 / 9488 / 195101 | 0.00 / 2.57 / 7.83 |
| 75 | 0.0 / 40.8 / 80.7 | 2891 / 10891 / 163316 | 0.00 / 7.55 / 21.50 | 0.0 / 19.7 / 51.8 | 4564 / 10149 / 194772 | 0.00 / 4.03 / 12.67 |
| 100 | 0.0 / 39.2 / 89.7 | 2433 / 15714 / 58453 | 0.00 / 8.81 / 26.27 | 0.0 / 20.7 / 60.6 | 3312 / 15096 / 62016 | 0.00 / 5.03 / 15.85 |

### scenario A1: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 25688 / 45492 / 65335 | 54.24 / 99.11 / 143.49 | 70 / 85 / 97 | 6.86 / 10.26 / 12.77 | 2.5 / 6.6 / 11.4 | 0.0 / 0.0 / 0.0 | 0.0 / 6.3 / 23.3 | 24.40 / 53.23 / 79.57 | 2.23 / 4.51 / 6.89 |
| nine | 22992 / 41609 / 58729 | 53.05 / 93.25 / 130.41 | 45 / 73 / 93 | 5.98 / 8.64 / 10.55 | 2.9 / 7.9 / 13.4 | 0.0 / 0.0 / 0.0 | 9.4 / 20.9 / 31.0 | 19.20 / 41.62 / 63.95 | 2.01 / 4.16 / 6.50 |

### scenario A2 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 |
| 10 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 |
| 15 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 |
| 20 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 |
| 25 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 |
| 30 | 0.3 / 31.8 / 61.0 | 6565 / 13531 / 42491 | 0.11 / 6.72 / 17.09 | 0.2 / 25.2 / 52.6 | 8028 / 15059 / 44763 | 0.10 / 5.83 / 15.01 |
| 40 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 50 | 0.0 / 35.7 / 68.0 | 4078 / 11099 / 68959 | 0.01 / 6.81 / 18.93 | 0.0 / 13.7 / 35.3 | 8332 / 14094 / 391335 | 0.01 / 3.30 / 9.60 |
| 60 | 0.0 / 41.3 / 75.0 | 3575 / 11632 / 98601 | 0.01 / 8.64 / 24.23 | 0.0 / 17.5 / 44.9 | 6432 / 12253 / 234789 | 0.01 / 4.25 / 13.07 |
| 75 | 0.0 / 43.8 / 85.6 | 3138 / 14318 / 226214 | 0.00 / 9.79 / 27.60 | 0.0 / 20.2 / 53.0 | 4892 / 12743 / 260027 | 0.00 / 4.94 / 15.47 |
| 100 | 0.0 / 35.3 / 88.9 | 2699 / 23266 / 105643 | 0.00 / 9.62 / 30.69 | 0.0 / 18.0 / 57.1 | 3732 / 25665 / 115003 | 0.00 / 5.20 / 17.10 |

### scenario A2: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 33432 / 57869 / 79793 | 70.80 / 126.10 / 174.58 | 62 / 81 / 96 | 10.81 / 14.80 / 17.61 | 2.4 / 6.5 / 11.1 | 0.0 / 0.0 / 0.0 | 0.0 / 4.0 / 14.3 | 35.18 / 68.84 / 97.26 | 3.27 / 5.76 / 8.45 |
| nine | 29554 / 52593 / 72215 | 69.64 / 118.19 / 159.96 | 49 / 72 / 92 | 8.86 / 11.85 / 14.04 | 2.9 / 7.8 / 13.4 | 0.0 / 0.0 / 0.0 | 10.6 / 20.3 / 30.6 | 25.10 / 52.83 / 77.68 | 2.86 / 5.28 / 7.87 |

### scenario A3 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 |
| 10 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 |
| 15 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 |
| 20 | 11.5 / 20.3 / 29.7 | 1154 / 1515 / 1808 | 0.23 / 0.36 / 0.53 | 11.5 / 20.3 / 29.7 | 1154 / 1515 / 1808 | 0.23 / 0.36 / 0.53 |
| 25 | 0.9 / 1.3 / 1.2 | 7356 / 8798 / 9794 | 0.09 / 0.11 / 0.13 | 0.9 / 1.3 / 1.2 | 7356 / 8798 / 9794 | 0.09 / 0.11 / 0.13 |
| 30 | 0.9 / 1.1 / 1.0 | 4920 / 5844 / 7185 | 0.05 / 0.07 / 0.08 | 0.5 / 0.8 / 0.9 | 5193 / 5824 / 6532 | 0.04 / 0.05 / 0.07 |
| 40 | 0.6 / 0.8 / 0.8 | 2410 / 2698 / 3483 | 0.02 / 0.03 / 0.04 | 0.3 / 0.5 / 0.7 | 2530 / 2874 / 3262 | 0.01 / 0.02 / 0.02 |
| 50 | 0.3 / 0.6 / 0.7 | 1719 / 1853 / 2204 | 0.01 / 0.01 / 0.02 | 0.1 / 0.3 / 0.5 | 1836 / 2232 / 3752 | 0.00 / 0.01 / 0.01 |
| 60 | 0.0 / 16.5 / 41.1 | 3057 / 5353 / 31351 | 0.00 / 1.32 / 3.65 | 0.0 / 11.7 / 31.5 | 3727 / 5915 / 80109 | 0.00 / 0.99 / 2.76 |
| 75 | 0.0 / 28.9 / 65.0 | 2603 / 6565 / 128205 | 0.00 / 3.64 / 10.86 | 0.0 / 19.4 / 50.6 | 3311 / 6808 / 141079 | 0.00 / 2.57 / 7.60 |
| 100 | 0.0 / 41.3 / 91.0 | 2232 / 10574 / 45102 | 0.00 / 7.44 / 22.11 | 0.0 / 26.5 / 68.7 | 2774 / 9940 / 45929 | 0.00 / 5.01 / 15.79 |

### scenario A3: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 17298 / 31792 / 49071 | 37.48 / 69.04 / 108.30 | 60 / 83 / 97 | 3.74 / 6.10 / 8.58 | 2.6 / 7.0 / 11.8 | 0.0 / 0.0 / 0.0 | 0.0 / 11.4 / 30.0 | 14.89 / 35.59 / 59.74 | 1.33 / 3.16 / 5.27 |
| nine | 16568 / 30189 / 44529 | 36.76 / 66.59 / 99.46 | 33 / 73 / 95 | 3.59 / 5.64 / 7.51 | 2.8 / 7.8 / 13.2 | 0.0 / 0.0 / 0.0 | 6.0 / 20.7 / 31.0 | 13.61 / 30.22 / 50.14 | 1.27 / 3.00 / 5.00 |

### scenario A4 (3000 paths): by year

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| year | in burden % six | mean burden of those in burden, £ (P10 / median / P90) six | aggregate burden, % of GDP six | in burden % nine | mean burden of those in burden, £ (P10 / median / P90) nine | aggregate burden, % of GDP nine |
|---|---|---|---|---|---|---|
| 5 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 | 41.0 / 52.4 / 60.0 | 2307 / 7574 / 14716 | 0.89 / 5.31 / 9.94 |
| 10 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 | 41.0 / 55.3 / 60.0 | 2329 / 7715 / 17395 | 0.70 / 5.81 / 11.51 |
| 15 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 | 2.4 / 53.4 / 69.0 | 3265 / 8160 / 23079 | 0.55 / 6.13 / 13.09 |
| 20 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 | 1.0 / 47.0 / 69.0 | 4248 / 9589 / 33333 | 0.40 / 6.46 / 14.18 |
| 25 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 | 0.9 / 31.2 / 57.7 | 6354 / 12408 / 41212 | 0.25 / 5.68 / 13.29 |
| 30 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 40 | 0.0 / 32.0 / 63.7 | 4925 / 11096 / 41174 | 0.02 / 6.02 / 16.56 | 0.0 / 15.5 / 39.2 | 8843 / 14002 / 50861 | 0.02 / 3.66 / 10.28 |
| 50 | 0.0 / 39.6 / 72.2 | 4359 / 12711 / 69083 | 0.01 / 8.51 / 22.98 | 0.0 / 16.9 / 42.3 | 8165 / 14825 / 380522 | 0.01 / 4.38 / 12.54 |
| 60 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 | 0.0 / 0.0 / 0.0 | n/a / nan / n/a | 0.00 / 0.00 / 0.00 |
| 75 | 0.0 / 42.3 / 82.2 | 2867 / 13008 / 206722 | 0.00 / 8.69 / 24.31 | 0.0 / 18.6 / 49.1 | 4787 / 11560 / 253706 | 0.00 / 4.17 / 13.02 |
| 100 | 0.0 / 36.5 / 88.8 | 2734 / 20964 / 85086 | 0.00 / 9.31 / 28.62 | 0.0 / 18.1 / 56.3 | 3632 / 21584 / 98948 | 0.00 / 4.89 / 15.88 |

### scenario A4: peak, cumulative and years in burden (payers in burden at some point; mean over the ten deciles; by decile in `burden_by_decile.csv`)

| set | peak £ a year | peak % of income | peak year | cumulative, years of income | years in burden before the position turns positive | never positive % | payers never in burden % | rebate-sized: mean peak x payers, % of GDP | largest yearly aggregate of the worst decile, % of GDP |
|---|---|---|---|---|---|---|---|---|---|
| six | 31033 / 54748 / 76460 | 65.55 / 119.19 / 167.25 | 60 / 81 / 96 | 10.00 / 14.20 / 16.95 | 2.4 / 6.5 / 11.2 | 0.0 / 0.0 / 0.0 | 0.0 / 4.8 / 18.0 | 31.51 / 64.74 / 93.12 | 2.92 / 5.46 / 8.06 |
| nine | 26758 / 49546 / 69528 | 63.16 / 111.78 / 154.31 | 46 / 71 / 91 | 8.13 / 11.36 / 13.55 | 3.0 / 7.9 / 13.5 | 0.0 / 0.0 / 0.0 | 11.5 / 21.4 / 31.0 | 22.21 / 49.14 / 73.69 | 2.54 / 4.97 / 7.49 |

### the share of each income decile in burden (scenario none, mean over paths, %)

*Limit: one mean saving per income decile, no joint income-by-wealth table (wealth and income independent; every decile holds the same share of payers); the burden is a gross shortfall net of the retired taxes.*

| set, year | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| six y5 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 |
| six y10 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 |
| six y15 | 57.6 | 56.9 | 56.4 | 55.8 | 55.1 | 54.3 | 53.3 | 51.9 | 50.3 | 42.1 |
| six y20 | 52.5 | 51.5 | 50.8 | 50.1 | 49.3 | 46.6 | 45.8 | 44.7 | 43.6 | 35.0 |
| six y30 | 41.6 | 38.9 | 37.1 | 35.6 | 33.9 | 31.2 | 29.5 | 27.7 | 25.9 | 17.0 |
| six y50 | 53.9 | 51.4 | 49.9 | 48.6 | 46.9 | 44.3 | 42.6 | 40.6 | 38.8 | 28.5 |
| six y100 | 34.3 | 33.3 | 32.7 | 32.1 | 31.4 | 30.3 | 29.6 | 28.7 | 27.7 | 22.4 |
| nine y5 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 | 52.4 |
| nine y10 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 | 55.3 |
| nine y15 | 57.6 | 56.9 | 56.4 | 55.8 | 55.1 | 54.3 | 53.3 | 51.9 | 50.3 | 42.1 |
| nine y20 | 52.5 | 51.5 | 50.8 | 50.1 | 49.3 | 46.6 | 45.8 | 44.7 | 43.6 | 35.0 |
| nine y30 | 37.7 | 33.5 | 31.2 | 29.0 | 26.9 | 24.2 | 22.1 | 19.9 | 17.9 | 9.9 |
| nine y50 | 38.0 | 30.8 | 26.9 | 23.7 | 20.5 | 17.6 | 14.9 | 12.2 | 9.9 | 3.4 |
| nine y100 | 27.0 | 23.2 | 21.0 | 19.0 | 16.9 | 15.0 | 13.1 | 10.9 | 9.0 | 3.1 |

### the worst decile (scenario none): the largest yearly aggregate burden and the rebate-sized figure, by decile, % of GDP (mean over paths)

| set | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| six largest yearly aggregate | 6.830 | 6.767 | 6.725 | 6.684 | 6.633 | 6.547 | 6.487 | 6.413 | 6.334 | 5.809 |
| six mean peak x payers | 8.647 | 8.583 | 8.539 | 8.497 | 8.444 | 8.354 | 8.292 | 8.213 | 8.128 | 7.553 |
| nine largest yearly aggregate | 6.296 | 5.936 | 5.706 | 5.490 | 5.237 | 4.979 | 4.705 | 4.382 | 4.057 | 2.651 |
| nine mean peak x payers | 8.074 | 7.671 | 7.408 | 7.160 | 6.865 | 6.565 | 6.241 | 5.858 | 5.468 | 3.659 |

