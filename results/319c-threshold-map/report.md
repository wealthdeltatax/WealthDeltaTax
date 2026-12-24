# 319c: the threshold map: fixed against descents, read against the visible-majority benchmark

Study run 48285820652 (brief 319c, commit aeca8ad0, six stages, 13.6 to 13.7 minutes each at 300 years, 200 paths by three seeds 20261118 to 20261120, 0 failed jobs), read from its job logs (`decode_read.py`, every printed sha256 checked: tables.md of a_core cabd3ab2d384, a_levy 4542000141b7, a_var 47668bf6cadc, b_core 1493b2cad55a, b_levy bdbd91630b0f, b_var 7b46db80654c). Full tables: `tables.md` (by decade for every cell, the severity of the refund promise). An earlier run, 48258333713 (commit fc7ffb4), read `maj50`, the bloc and `half` on the six taxes retired only; this run reads both the six and the nine, and the six's numbers are the same in both. The benchmark is the nine (315c): at least 50% of households with a net tax cut of at least half their old bill after the WDT (`maj50`).

Settings: the 268c council, both situations, tranche levy N 3 (N 2, N 1 and the constant levy at `fixed` and the centre descent), `pace_carry` on (off at the centre cell), `incidence: etb` (`proportional` at the centre), the opening reserve 0.5% of year-1 GDP, the government pays the fund's running cost for 20 years (the author's confirmed point, 2026-12-08; the brief said Y 10). A sub-grid of 21 descents, not the 180-descent grid: start GBP 1m, 2m, 10m; speed 20, 50, 100, 200 years; shape log-linear, slow early, slow late; end GBP 600k, 300k, 150k, 75k and "all adults"; the four coupled cells (`triggered`, milestone 0.5 and 1, dwell 1 and 5). The centre cell is start 2m, 50 years, log-linear, end 150k. **"All adults" is a threshold of GBP 1,500 an adult** (ratio 0.005), below the mean wealth of the poorest line D1, about GBP 2,670, so every line is a payer line.

## Answer
- **`maj50` (nine) is reached in every cell in every path**: 0% of paths never reach it in 300 years. The median first year is 41 to 89 in (a) (fixed 54) and 31 to 39 in (b) (fixed 32). Apart from "all adults" (41), a lower threshold is at most five years earlier than `fixed` in (a) (49 to 51 at the fastest descents to GBP 75k or 150k), and the slow descents are later (61 to 65 at 100 to 200 years to GBP 150k; 81 from GBP 10m over 200 years to GBP 600k). In (b) no descent is more than one year earlier than `fixed`.
- **It does not last.** In `fixed` the median path falls back below 50% two years after it first passes (56 against 54 in (a), 34 against 32 in (b)) and stays above for 10 more years in 4% of paths in (a) and 5% in (b), for 50 more years in 1% and 0%. The nine is above 50% for 72% of the 300 years in (a) and 78% in (b) (the share of the horizon, counting every return), so the benchmark is met on and off, not held. The cells that hold are the slow descents from a high start: from GBP 10m over 200 years to GBP 600k, 10 / 25 / 50 more years in 88 / 82 / 52% of paths in (a) (first year 81, median fall-back 140) and 79 / 75 / 30% in (b) (first year 39, fall-back 87); to GBP 75k, 76 / 65 / 24% and 68 / 58 / 4%. A higher end holds longer and comes later (GBP 600k against 150k at 50 years from GBP 2m: 24 / 20 / 11% against 3 / 2 / 1% in (a), first year 62 against 54).
- **The six alone reach it late and never hold it.** With only the six taxes retired the first year is 39 to 150 in (a) and 35 to 107 in (b) (the earliest are "all adults"; the others 61 or later in (a), 43 or later in (b)), and 0% of paths hold it for 10 more years; the six are not the benchmark.
- **The fund fills first.** Both reserves fill in year 6 (median, 0% never) in every cell. `maj50` (nine) comes 35 to 83 years later in (a) and 25 to 33 years later in (b).
- **"All adults" (GBP 1,500).** In (a) it is the earliest cell (first year 41 against 54 for `fixed`), the only one with no unpaid refund (promise broken 0%, fund failure 0%, against 22% for `fixed` and 19 to 33% for the other cells of the core grid), political failure 41% (50% for `fixed`), `maj50` held for 10 / 25 / 50 more years in 12% of paths, and 13% of paths never reach 100% of the nine replaced (18% for `fixed`). In (b) it gains nothing on `maj50` (first year 32, as `fixed`; held 4%) and political failure is 32% (34%). It costs time on the six: the six first reach `maj50` in year 39 in (a) and 35 in (b), and in 18% and 17% of paths never (against 2%).
- **The refund promise.** In (a) the promise is broken in 19 to 33% of paths in every other cell of the core grid except the coupled ones (`fixed` 22%, the centre descent 29%; 36% at the centre descent with levy N 1); the coupled cells lower it to 9 to 16% and political failure to 21 to 34%, at the price of `maj50` 13 to 35 years later (year 67 to 89) and the six 15 to 34 years later. In (b) it is not broken in any cell and fund failure is 0%; political failure is 10 to 86% (15% at the centre descent), highest for the slowest descents from GBP 10m (84 to 86%, against 34% for `fixed`).
- **Levy and the variants move the first year by at most a few years.** N 2 and N 1 in (a): `fixed` first year 59 and 61 (54 at N 3); the constant levy 53, and its fund failure 8% against 22%. `pace_carry` off at the centre: 55 (a), 36 (b) against 54 and 33; `proportional` incidence: 53 and 33.

## The map
Per cell: end reached (median year and share never), fund and political failure (% of paths), the refund promise broken (% of paths), the six's and the nine's median year to 100% replaced and the share never, the first year the nine meets `maj50` (median over paths and share never), the share of all paths where it stays at or above 50% for 10, 25 and 50 more years, the median year it falls back and the share of the horizon above 50%, and the first year for the six taxes retired. Cells with the end at GBP 150,000 show no end value.

### Situation a: core grid

| cell | end £ | end reached (median yr / never) | fund fail | political fail | promise broken | six | nine | maj50 first, nine (median yr / never) | holds 10 / 25 / 50 y | falls back (yr) | share of horizon above 50% | maj50 first, six |
|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---|
| fixed | 1 / 0% | 22% | 50% | 22% | 37 / 0% | 88 / 18% | 54 / 0% | 4% / 3% / 1% | 56.0 | 72% | 78 / 2% |
| d_2m_n50_log_linear_e150k | 51 / 0% | 29% | 62% | 29% | 37 / 0% | 90 / 21% | 54 / 0% | 3% / 2% / 1% | 55.0 | 69% | 76 / 2% |
| d_1m_n50_log_linear_e150k | 51 / 0% | 31% | 67% | 31% | 32 / 0% | 88 / 23% | 50 / 0% | 2% / 0% / 0% | 52.0 | 69% | 76 / 1% |
| d_10m_n50_log_linear_e150k | 51 / 0% | 30% | 68% | 30% | 35 / 0% | 92 / 22% | 53 / 0% | 2% / 0% / 0% | 54.0 | 67% | 75 / 1% |
| d_2m_n20_log_linear_e150k | 21 / 0% | 27% | 63% | 27% | 32 / 0% | 86 / 22% | 51 / 0% | 3% / 1% / 0% | 53.0 | 70% | 76 / 1% |
| d_2m_n100_log_linear_e150k | 101 / 0% | 29% | 57% | 29% | 43 / 0% | 100 / 19% | 61 / 0% | 10% / 5% / 1% | 66.0 | 67% | 88 / 0% |
| d_2m_n200_log_linear_e150k | 201 / 0% | 30% | 57% | 30% | 45 / 0% | 113 / 11% | 65 / 0% | 45% / 34% / 14% | 89.0 | 63% | 112 / 0% |
| d_2m_n50_slow_early_e150k | 51 / 0% | 27% | 57% | 27% | 41 / 0% | 95 / 19% | 57 / 0% | 2% / 1% / 0% | 59.0 | 69% | 76 / 1% |
| d_2m_n50_slow_late_e150k | 51 / 0% | 30% | 67% | 30% | 32 / 0% | 88 / 24% | 50 / 0% | 2% / 1% / 0% | 52.0 | 69% | 76 / 1% |
| d_2m_n50_log_linear_e600k | 600,000 | 51 / 0% | 29% | 57% | 29% | 44 / 0% | 111 / 9% | 62 / 0% | 24% / 20% / 11% | 69.0 | 62% | 113 / 1% |
| d_2m_n50_log_linear_e300k | 300,000 | 51 / 0% | 33% | 60% | 33% | 40 / 0% | 100 / 15% | 57 / 0% | 8% / 4% / 2% | 61.0 | 66% | 89 / 0% |
| d_2m_n50_log_linear_e75k | 75,000 | 51 / 0% | 21% | 61% | 21% | 35 / 0% | 87 / 24% | 51 / 0% | 2% / 1% / 0% | 53.0 | 71% | 63 / 2% |
| d_2m_n50_log_linear_eall | 1,500 | 51 / 0% | 0% | 41% | 0% | 32 / 0% | 93 / 13% | 41 / 0% | 12% / 12% / 12% | 41.0 | 78% | 39 / 18% |
| d_1m_n20_log_linear_e600k | 600,000 | 21 / 0% | 33% | 64% | 33% | 36 / 0% | 116 / 10% | 56 / 0% | 26% / 21% / 12% | 65.5 | 62% | 113 / 1% |
| d_1m_n20_log_linear_e75k | 75,000 | 21 / 0% | 20% | 54% | 20% | 34 / 0% | 86 / 24% | 50 / 0% | 2% / 1% / 0% | 51.5 | 74% | 62 / 6% |
| d_1m_n200_log_linear_e600k | 600,000 | 201 / 0% | 27% | 54% | 27% | 46 / 0% | 113 / 8% | 65 / 0% | 42% / 35% / 21% | 88.0 | 62% | 124 / 1% |
| d_1m_n200_log_linear_e75k | 75,000 | 201 / 0% | 31% | 60% | 31% | 40 / 0% | 101 / 17% | 59 / 0% | 15% / 9% / 2% | 64.5 | 67% | 94 / 0% |
| d_10m_n20_log_linear_e600k | 600,000 | 21 / 0% | 33% | 70% | 33% | 32 / 0% | 136 / 11% | 53 / 0% | 23% / 17% / 8% | 64.5 | 60% | 113 / 1% |
| d_10m_n20_log_linear_e75k | 75,000 | 21 / 0% | 21% | 57% | 21% | 33 / 0% | 86 / 25% | 49 / 0% | 2% / 1% / 0% | 51.0 | 74% | 61 / 5% |
| d_10m_n200_log_linear_e600k | 600,000 | 201 / 0% | 19% | 48% | 19% | 62 / 0% | 123 / 5% | 81 / 0% | 88% / 82% / 52% | 140.0 | 57% | 150 / 1% |
| d_10m_n200_log_linear_e75k | 75,000 | 201 / 0% | 27% | 58% | 27% | 51 / 0% | 110 / 10% | 70 / 0% | 76% / 65% / 24% | 112.0 | 62% | 122 / 0% |
| trig_m05_d1 | 51 / 0% | 14% | 34% | 14% | 52 / 0% | 123 / 10% | 67 / 0% | 1% / 0% / 0% | 69.0 | 65% | 82 / 1% |
| trig_m05_d5 | 92 / 0% | 16% | 34% | 16% | 58 / 0% | 122 / 9% | 77 / 0% | 7% / 3% / 0% | 80.0 | 61% | 96 / 0% |
| trig_m1_d1 | 74 / 0% | 9% | 21% | 9% | 69 / 0% | 127 / 6% | 81 / 0% | 1% / 1% / 0% | 82.0 | 62% | 88 / 1% |
| trig_m1_d5 | 113 / 0% | 11% | 23% | 11% | 71 / 0% | 127 / 6% | 89 / 0% | 10% / 4% / 1% | 93.0 | 59% | 106 / 1% |

### Situation a: other levies and variants

| cell | end £ | end reached (median yr / never) | fund fail | political fail | promise broken | six | nine | maj50 first, nine (median yr / never) | holds 10 / 25 / 50 y | falls back (yr) | share of horizon above 50% | maj50 first, six |
|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---|
| fixed_N2 | 1 / 0% | 23% | 49% | 23% | 41 / 0% | 101 / 22% | 59 / 0% | 1% / 0% / 0% | 61.0 | 69% | 78 / 3% |
| d_centre_N2 | 51 / 0% | 30% | 62% | 30% | 42 / 0% | 104 / 26% | 58 / 0% | 0% / 0% / 0% | 59.0 | 65% | 76 / 2% |
| fixed_N1 | 1 / 0% | 29% | 54% | 29% | 44 / 0% | 107 / 27% | 61 / 0% | 0% / 0% / 0% | 63.0 | 65% | 78 / 3% |
| d_centre_N1 | 51 / 0% | 36% | 67% | 36% | 44 / 0% | 113 / 30% | 60 / 0% | 0% / 0% / 0% | 62.0 | 61% | 77 / 2% |
| fixed_const | 1 / 0% | 8% | 53% | 8% | 35 / 0% | 85 / 20% | 53 / 0% | 6% / 4% / 2% | 55.0 | 74% | 78 / 2% |
| d_centre_const | 51 / 0% | 14% | 66% | 14% | 36 / 0% | 89 / 23% | 52 / 0% | 3% / 1% / 0% | 54.0 | 70% | 76 / 1% |
| d_centre_carry_off | 51 / 0% | 26% | 59% | 26% | 39 / 0% | 92 / 20% | 55 / 0% | 3% / 1% / 1% | 57.0 | 69% | 76 / 2% |
| d_centre_proportional | 51 / 0% | 29% | 62% | 29% | 37 / 0% | 90 / 21% | 53 / 0% | 3% / 1% / 0% | 55.0 | 70% | 76 / 2% |

### Situation b: core grid

| cell | end £ | end reached (median yr / never) | fund fail | political fail | promise broken | six | nine | maj50 first, nine (median yr / never) | holds 10 / 25 / 50 y | falls back (yr) | share of horizon above 50% | maj50 first, six |
|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---|
| fixed | 1 / 0% | 0% | 34% | 0% | 18 / 0% | 41 / 0% | 32 / 0% | 5% / 1% / 0% | 34.0 | 78% | 52 / 2% |
| d_2m_n50_log_linear_e150k | 51 / 0% | 0% | 15% | 0% | 18 / 0% | 50 / 0% | 33 / 0% | 3% / 0% / 0% | 37.0 | 73% | 55 / 1% |
| d_1m_n50_log_linear_e150k | 51 / 0% | 0% | 18% | 0% | 18 / 0% | 42 / 0% | 33 / 0% | 3% / 0% / 0% | 35.0 | 74% | 55 / 1% |
| d_10m_n50_log_linear_e150k | 51 / 0% | 0% | 17% | 0% | 18 / 0% | 59 / 0% | 33 / 0% | 10% / 0% / 0% | 41.0 | 72% | 57 / 2% |
| d_2m_n20_log_linear_e150k | 21 / 0% | 0% | 25% | 0% | 18 / 0% | 41 / 0% | 32 / 0% | 4% / 0% / 0% | 34.0 | 77% | 51 / 1% |
| d_2m_n100_log_linear_e150k | 101 / 0% | 0% | 44% | 0% | 18 / 0% | 67 / 0% | 32 / 0% | 47% / 7% / 0% | 48.0 | 70% | 67 / 1% |
| d_2m_n200_log_linear_e150k | 201 / 0% | 0% | 64% | 0% | 18 / 0% | 77 / 0% | 31 / 0% | 59% / 30% / 0% | 58.0 | 63% | 80 / 0% |
| d_2m_n50_slow_early_e150k | 51 / 0% | 0% | 26% | 0% | 18 / 0% | 60 / 0% | 32 / 0% | 26% / 0% / 0% | 42.0 | 72% | 58 / 2% |
| d_2m_n50_slow_late_e150k | 51 / 0% | 0% | 20% | 0% | 18 / 0% | 42 / 0% | 33 / 0% | 3% / 0% / 0% | 35.0 | 75% | 52 / 1% |
| d_2m_n50_log_linear_e600k | 600,000 | 51 / 0% | 0% | 44% | 0% | 18 / 0% | 66 / 0% | 32 / 0% | 46% / 8% / 0% | 48.0 | 61% | 71 / 1% |
| d_2m_n50_log_linear_e300k | 300,000 | 51 / 0% | 0% | 26% | 0% | 18 / 0% | 57 / 0% | 33 / 0% | 16% / 1% / 0% | 40.0 | 67% | 61 / 1% |
| d_2m_n50_log_linear_e75k | 75,000 | 51 / 0% | 0% | 15% | 0% | 18 / 0% | 43 / 0% | 33 / 0% | 0% / 0% / 0% | 36.0 | 78% | 50 / 2% |
| d_2m_n50_log_linear_eall | 1,500 | 51 / 0% | 0% | 32% | 0% | 18 / 0% | 45 / 0% | 32 / 0% | 4% / 4% / 4% | 33.0 | 86% | 35 / 17% |
| d_1m_n20_log_linear_e600k | 600,000 | 21 / 0% | 0% | 44% | 0% | 18 / 0% | 63 / 0% | 32 / 0% | 32% / 10% / 0% | 43.0 | 62% | 71 / 1% |
| d_1m_n20_log_linear_e75k | 75,000 | 21 / 0% | 0% | 32% | 0% | 19 / 0% | 41 / 0% | 32 / 0% | 2% / 0% / 0% | 34.0 | 82% | 43 / 4% |
| d_1m_n200_log_linear_e600k | 600,000 | 201 / 0% | 0% | 54% | 0% | 18 / 0% | 72 / 0% | 31 / 0% | 60% / 26% / 2% | 55.0 | 59% | 78 / 1% |
| d_1m_n200_log_linear_e75k | 75,000 | 201 / 0% | 0% | 42% | 0% | 18 / 0% | 65 / 0% | 31 / 0% | 44% / 10% / 0% | 47.0 | 69% | 68 / 1% |
| d_10m_n20_log_linear_e600k | 600,000 | 21 / 0% | 0% | 37% | 0% | 18 / 0% | 62 / 0% | 33 / 0% | 29% / 7% / 0% | 43.0 | 62% | 71 / 1% |
| d_10m_n20_log_linear_e75k | 75,000 | 21 / 0% | 0% | 30% | 0% | 18 / 0% | 41 / 0% | 32 / 0% | 2% / 0% / 0% | 34.0 | 82% | 43 / 4% |
| d_10m_n200_log_linear_e600k | 600,000 | 201 / 0% | 0% | 86% | 0% | 26 / 0% | 94 / 0% | 39 / 0% | 79% / 75% / 30% | 87.0 | 55% | 107 / 1% |
| d_10m_n200_log_linear_e75k | 75,000 | 201 / 0% | 0% | 84% | 0% | 23 / 0% | 86 / 0% | 36 / 0% | 68% / 58% / 4% | 74.5 | 62% | 91 / 1% |
| trig_m05_d1 | 24 / 0% | 0% | 17% | 0% | 18 / 0% | 43 / 0% | 33 / 0% | 2% / 0% / 0% | 36.0 | 75% | 51 / 1% |
| trig_m05_d5 | 72 / 0% | 0% | 50% | 0% | 18 / 0% | 70 / 0% | 35 / 0% | 48% / 2% / 0% | 52.0 | 69% | 66 / 1% |
| trig_m1_d1 | 27 / 0% | 0% | 11% | 0% | 18 / 0% | 46 / 0% | 35 / 0% | 2% / 0% / 0% | 38.0 | 74% | 52 / 2% |
| trig_m1_d5 | 73 / 0% | 0% | 52% | 0% | 18 / 0% | 70 / 0% | 39 / 0% | 49% / 3% / 0% | 53.0 | 69% | 67 / 1% |

### Situation b: other levies and variants

| cell | end £ | end reached (median yr / never) | fund fail | political fail | promise broken | six | nine | maj50 first, nine (median yr / never) | holds 10 / 25 / 50 y | falls back (yr) | share of horizon above 50% | maj50 first, six |
|---|---:|---|---:|---:|---:|---|---|---|---|---:|---:|---|
| fixed_N2 | 1 / 0% | 0% | 35% | 0% | 19 / 0% | 43 / 0% | 34 / 0% | 4% / 1% / 0% | 35.0 | 77% | 52 / 2% |
| d_centre_N2 | 51 / 0% | 0% | 14% | 0% | 19 / 0% | 55 / 0% | 35 / 0% | 1% / 0% / 0% | 38.0 | 72% | 55 / 1% |
| fixed_N1 | 1 / 0% | 0% | 34% | 0% | 21 / 0% | 48 / 0% | 36 / 0% | 1% / 0% / 0% | 38.0 | 76% | 52 / 2% |
| d_centre_N1 | 51 / 0% | 0% | 10% | 0% | 21 / 0% | 58 / 0% | 39 / 0% | 0% / 0% / 0% | 41.0 | 72% | 55 / 1% |
| fixed_const | 1 / 0% | 0% | 36% | 0% | 17 / 0% | 39 / 0% | 31 / 0% | 8% / 1% / 0% | 33.0 | 78% | 52 / 2% |
| d_centre_const | 51 / 0% | 0% | 15% | 0% | 17 / 0% | 52 / 0% | 31 / 0% | 5% / 0% / 0% | 35.0 | 74% | 55 / 1% |
| d_centre_carry_off | 51 / 0% | 0% | 10% | 0% | 21 / 0% | 45 / 0% | 36 / 0% | 3% / 0% / 0% | 38.0 | 73% | 55 / 1% |
| d_centre_proportional | 51 / 0% | 0% | 15% | 0% | 18 / 0% | 50 / 0% | 33 / 0% | 6% / 0% / 0% | 37.0 | 74% | 55 / 1% |

## What the map does not say
- Households, not adults: a line is a representative household of a band, and the map counts households.
- The independence of wealth and income: a net cut of half the old bill is read from the model's wealth and incidence assumptions (`etb`, with `proportional` at the centre), not from a joint distribution.
- The 14-line payer step: the payer share moves in steps of the base's 14 lines (a descent adds a line at a time, not a continuous mass), so a year's payer share and `maj50` jump when a line crosses.
- Sampling: 200 paths by three seeds; a hold is a per-path event near a threshold the share crosses and returns to, so a small change in the mean moves it a lot.
- A sub-grid of 21 descents, not the 180: the map shows where the large effects are (speed, start and end), not a full response surface.
- Late years: values at year 250 to 300 (the net WDT of thousands of per cent of GDP at year 300, and a fund of tens of thousands of per cent) are the horizon's own settlement and wealth growing past GDP; they are not read here. The net WDT shows spikes at years 30, 60 and 90, consistent with the 30-year death cycle; they are not read here.
- The political failure and refund promise are of the whole 300 years, and the political failure is the council's rule (no taxes replaced after L is exhausted), not a prediction of votes.
- Not the benchmark's support: `maj50` is a conditional design target (decisions, 2026-12-08), not evidence of support.
