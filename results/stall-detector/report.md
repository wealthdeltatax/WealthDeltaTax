# 272c Stall detector that tells a real stall from noise

Study of detector rules for the 256c stall hold (G1 pace governor plus hold plus n raised 3 to 4). Only the flag that turns the hold on changes. Inputs as 256c: corrected shares, household arm, E0, n 3, p 0.75, o 20 bp, seed 20261118. Sweep: 34 detectors in five families, 200 paths, cells 1.1% x3, 1.1% x4, 2.1% x4, 2.1% x5, scenarios none and A1 to A4. Stage 2: P0, G1, 256c S1G1 (D0) and the best two at 1,000 paths. Each family never firing reproduces G1 exactly (0 differences in ten checks). No detector reads data after the year it decides.

## Verdict

- **Falsifier, strict reading: not escaped.** Counted as the share of paths in which the detector ever fires in 100 years, no detector is under 20%. The minimum is 39% (D2 k=5), and it leaves fund failure at 0.75%, about G1's 0.81%. A noisy 100-year wealth-over-GDP series almost always has some stall-like window.
- **Falsifier, path-year reading: escaped.** Counted as the share of path-years in which the hold is on in the no-stall scenario, five detectors are under 20% with A1 to A4 fund failure under 0.5% (mean over the four cells): D5_n10_m8 (13%, 0.09%), D5_n10_m6_lo-50 (16%, 0.09%), D1_w15_lo-50 (19.9%, 0.16%), D1_w15_lo-100 (14%, 0.37%), D5_n10_m8_lo-50 (7%, 0.32%).
- **Best detector: D5_n10_m8**, "8 of the last 10 yearly five-year wealth-growth readings below 0.5%". Hold on in 13% of no-stall path-years. Years to complete the six: 33, against 56 for 256c S1G1 and 30 for G1. Fund failure at 1,000 paths 0.0 to 0.3% in all 20 cells, against 0.0 to 2.5% for P0 and 0.0 to 2.0% for G1.
- **It is not free.** It misses 30 to 49% of the one-off falls (A2, A4) at 1,000 paths (36% at 200) and reacts about 10 years late to the long stalls (A1, A3). Political success under a stall is lower than with S1G1 (about 100%): A3 gives 52 to 92% across the four cells, so the 75% line fails in A3 at 1.1% x4 and 2.1% x5 (65.8% and 51.6%) and in A1 at 1.1% x4 and 2.1% x5 (68.2% and 67.6%), where S1G1 holds ~99%. The cheaper variant (lo -0.5%) misses 48 to 65% of falls and fails the line more often.
- **Trade-off curve:** a smooth frontier. False alarms (path-years on) 2% to 48% against fund failure 0.8% to 0.0%. D2 k=5 (2%, 0.75%), D5_n10_m8_lo-50 (7%, 0.31%), D5_n10_m8 (13%, 0.09%), D5_n5_m4 (25%, 0.00%) are the efficient points. Below about 13% on-share fund failure rises toward G1. Fund-failure zero costs about 25% on-share.
- No recommended pace. This is a detector study; the hold remains an option for the author.

## Table 1. All detectors (200 paths; fund failure and misses are over A1 to A4 cells averaged)

Rows: the references first, then the detectors sorted by false-alarm share (path-years on). Ever-fired is the share of none-scenario paths that fire at least once. Delay is the median years from window start to first firing among paths not already on. Missed = no firing in the stall window, among paths not already on at start.

| detector | false alarm: paths that ever fire | false alarm: share of path-years on | fund failure % none / A1 / A2 / A3 / A4 | missed share A1 / A2 / A3 / A4 | delay in years A1 / A2 / A3 / A4 | already on at stall start (A1) | years to complete the six (none) | phi6 year 30 (none) | reversals per path (none) | L at zero from year 30 (stall mean) | success none / stall mean |
|---|--:|--:|---|---|---|--:|--:|--:|--:|--:|---|
| P0 | 0% | 0% | 0.62 / 0.62 / 0.88 / 2.38 / 1.12 | 100% / 100% / 100% / 100% | n/a / n/a / n/a / n/a | 0% | 26.0 | 0.93 | 0.37 | 61% | 74% / 39% |
| G1 | 0% | 0% | 0.12 / 0.50 / 0.25 / 1.88 / 0.62 | 100% / 100% / 100% / 100% | n/a / n/a / n/a / n/a | 0% | 29.8 | 0.83 | 0.35 | 54% | 81% / 46% |
| D0_S1G1 | 100% | 48% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 1% | 4.0 / 2.0 / 4.0 / 2.0 | 52% | 56.2 | 0.36 | 4.24 | 0% | 100% / 100% |
| D2_k5.0 | 39% | 2% | 0.12 / 0.50 / 0.25 / 1.88 / 0.38 | 76% / 48% / 68% / 69% | 22.2 / 2.0 / 42.0 / 2.0 | 2% | 29.8 | 0.83 | 0.74 | 53% | 81% / 47% |
| D2_k4.0 | 66% | 4% | 0.12 / 0.50 / 0.25 / 1.88 / 0.38 | 70% / 30% / 62% / 52% | 22.0 / 2.0 / 42.0 / 2.0 | 5% | 29.8 | 0.82 | 1.13 | 52% | 81% / 48% |
| D5_n10_m8_lo-50 | 72% | 7% | 0.12 / 0.25 / 0.25 / 0.38 / 0.38 | 0% / 54% / 0% / 58% | 11.5 / 6.0 / 12.0 / 5.5 | 8% | 30.2 | 0.77 | 1.18 | 38% | 86% / 62% |
| D2_k3.0 | 92% | 9% | 0.12 / 0.25 / 0.12 / 1.75 / 0.25 | 52% / 17% / 52% / 30% | 14.0 / 2.0 / 41.0 / 2.0 | 9% | 30.0 | 0.81 | 1.87 | 51% | 82% / 49% |
| D5_n10_m8 | 89% | 13% | 0.12 / 0.12 / 0.12 / 0.12 / 0.00 | 0% / 36% / 0% / 36% | 10.5 / 6.0 / 9.5 / 6.2 | 17% | 33.0 | 0.70 | 1.76 | 24% | 92% / 76% |
| D1_w15_lo-100 | 79% | 14% | 0.12 / 0.25 / 0.00 / 1.12 / 0.12 | 0% / 36% / 24% / 45% | 14.0 / 3.0 / 13.8 / 3.0 | 22% | 30.5 | 0.72 | 1.25 | 34% | 90% / 66% |
| D5_n10_m6_lo-50 | 89% | 16% | 0.12 / 0.12 / 0.00 / 0.25 / 0.00 | 0% / 23% / 0% / 31% | 9.5 / 6.0 / 9.5 / 6.0 | 17% | 33.4 | 0.69 | 1.83 | 25% | 92% / 75% |
| D2_k2.0 | 100% | 17% | 0.00 / 0.25 / 0.12 / 1.50 / 0.25 | 16% / 7% / 28% / 16% | 7.0 / 2.0 / 23.5 / 2.0 | 22% | 31.5 | 0.80 | 2.81 | 47% | 85% / 53% |
| D1_w15_lo-50 | 86% | 20% | 0.12 / 0.12 / 0.00 / 0.38 / 0.12 | 0% / 25% / 0% / 34% | 11.5 / 2.5 / 12.0 / 3.0 | 29% | 34.0 | 0.68 | 1.56 | 19% | 94% / 81% |
| D1_w10_lo-100 | 91% | 20% | 0.12 / 0.12 / 0.00 / 0.75 / 0.00 | 0% / 12% / 13% / 21% | 10.0 / 2.5 / 11.0 / 3.0 | 21% | 35.0 | 0.66 | 1.99 | 25% | 93% / 75% |
| D2_k1.5 | 100% | 21% | 0.00 / 0.12 / 0.12 / 1.25 / 0.25 | 4% / 4% / 17% / 9% | 5.8 / 2.0 / 7.5 / 2.0 | 26% | 31.8 | 0.79 | 3.24 | 45% | 85% / 55% |
| D5_n5_m4 | 100% | 25% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 3% / 0% / 6% | 6.5 / 4.0 / 6.5 / 4.0 | 30% | 39.8 | 0.58 | 3.81 | 10% | 96% / 90% |
| D2_k1.0 | 100% | 26% | 0.00 / 0.12 / 0.12 / 1.25 / 0.12 | 0% / 2% / 7% / 4% | 5.5 / 1.5 / 6.5 / 2.0 | 30% | 33.6 | 0.78 | 3.61 | 43% | 86% / 57% |
| D1_w10_lo-50 | 97% | 26% | 0.00 / 0.12 / 0.00 / 0.12 / 0.00 | 0% / 7% / 0% / 13% | 8.5 / 2.5 / 9.5 / 3.0 | 29% | 39.2 | 0.59 | 2.38 | 10% | 97% / 90% |
| D5_n10_m6 | 98% | 26% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 12% / 0% / 15% | 7.5 / 5.5 / 7.5 / 6.0 | 31% | 39.8 | 0.58 | 2.50 | 8% | 98% / 92% |
| D3_a-100_b50 | 99% | 26% | 0.00 / 0.00 / 0.00 / 0.62 / 0.00 | 0% / 2% / 6% / 4% | 6.0 / 2.0 / 7.0 / 2.0 | 28% | 39.8 | 0.58 | 3.50 | 16% | 96% / 84% |
| D1_w15_lo0 | 92% | 27% | 0.00 / 0.12 / 0.00 / 0.12 / 0.00 | 0% / 17% / 0% / 22% | 10.0 / 2.5 / 10.5 / 3.0 | 39% | 38.2 | 0.63 | 1.83 | 9% | 98% / 91% |
| D3_a-50_b50 | 100% | 30% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 1% / 0% / 3% | 5.0 / 2.0 / 6.0 / 2.0 | 32% | 41.8 | 0.55 | 3.92 | 8% | 97% / 92% |
| D1_w15_lo25 | 94% | 30% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 14% / 0% / 20% | 9.5 / 2.5 / 9.5 / 3.0 | 44% | 40.4 | 0.60 | 1.91 | 6% | 99% / 94% |
| D1_w10_lo0 | 98% | 33% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 5% / 0% / 8% | 7.0 / 2.2 / 7.5 / 3.0 | 38% | 44.0 | 0.52 | 2.68 | 3% | 100% / 97% |
| D1_w15_lo50 | 96% | 33% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 11% / 0% / 15% | 9.0 / 2.5 / 8.5 / 2.5 | 50% | 42.9 | 0.58 | 1.98 | 4% | 100% / 96% |
| D4_lo-50 | 99% | 34% | 0.00 / 0.12 / 0.00 / 0.00 / 0.00 | 0% / 1% / 0% / 4% | 5.0 / 2.0 / 5.5 / 2.0 | 37% | 44.8 | 0.52 | 3.54 | 5% | 99% / 95% |
| D5_n5_m3 | 100% | 34% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 5.5 / 3.0 / 6.0 / 3.5 | 39% | 46.0 | 0.49 | 4.16 | 4% | 99% / 96% |
| D3_a0_b100 | 100% | 35% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.5 / 2.0 / 5.0 / 2.0 | 39% | 46.1 | 0.48 | 4.18 | 4% | 99% / 96% |
| D1_w10_lo25 | 99% | 36% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 4% / 0% / 5% | 6.5 / 2.0 / 6.5 / 2.5 | 42% | 46.1 | 0.49 | 2.79 | 2% | 100% / 98% |
| D3_a25_b100 | 100% | 37% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.0 / 2.0 / 4.5 / 2.0 | 40% | 47.2 | 0.47 | 4.42 | 3% | 99% / 97% |
| D3_a0_b150 | 100% | 38% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.5 / 2.0 / 5.0 / 2.0 | 42% | 47.6 | 0.46 | 3.95 | 2% | 100% / 98% |
| D3_a50_b100 | 100% | 38% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.0 / 2.0 / 4.0 / 2.0 | 42% | 48.5 | 0.45 | 4.61 | 2% | 100% / 98% |
| D3_a25_b150 | 100% | 39% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.0 / 2.0 / 4.5 / 2.0 | 43% | 49.5 | 0.44 | 4.15 | 2% | 100% / 98% |
| D1_w10_lo50 | 100% | 39% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 3% / 0% / 4% | 6.0 / 2.0 / 5.5 / 3.0 | 46% | 49.0 | 0.46 | 2.92 | 1% | 100% / 99% |
| D3_a50_b150 | 100% | 41% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.0 / 2.0 / 4.0 / 2.0 | 45% | 50.8 | 0.42 | 4.31 | 2% | 100% / 98% |
| D4_lo25 | 100% | 42% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 2% | 4.0 / 2.0 / 4.0 / 2.0 | 48% | 51.5 | 0.42 | 3.90 | 1% | 100% / 99% |
| D4_lo50 | 100% | 46% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 1% | 4.0 / 2.0 / 4.0 / 2.0 | 52% | 54.5 | 0.39 | 3.99 | 1% | 100% / 99% |
| D0_S1G1 | 100% | 48% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 1% | 4.0 / 2.0 / 4.0 / 2.0 | 52% | 56.2 | 0.36 | 4.24 | 0% | 100% / 100% |
| D4_lo75 | 100% | 48% | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 0% / 0% / 0% / 1% | 3.5 / 2.0 / 3.8 / 2.0 | 55% | 56.8 | 0.36 | 4.03 | 0% | 100% / 100% |


Efficient points are in `tradeoff.csv` (flag `efficient`). Full per-cell rows are in `detectors.csv`.

## Table 2. Stage 2, 1,000 paths

Each cell: political success % / fund failure % / L at zero from year 30 / years to complete the six (median). Cells: growth 1.1% or 2.1%, x multiple.

|---|---|---|---|---|---|---|
| P0 | 1.1%, 3 | 79.8 / 0.0 / 20% / 34 | 42.5 / 0.6 / 57% / 34 | 64.7 / 0.2 / 35% / 34 | 11.2 / 1.6 / 89% / 34 | 61.5 / 0.2 / 38% / 34 |
| P0 | 1.1%, 4 | 67.7 / 0.3 / 32% / 25 | 27.1 / 1.6 / 73% / 25 | 49.5 / 0.8 / 50% / 25 | 4.2 / 2.5 / 96% / 25 | 45.8 / 1.2 / 54% / 25 |
| P0 | 2.1%, 4 | 85.9 / 0.1 / 14% / 25 | 48.5 / 0.9 / 52% / 25 | 71.7 / 0.1 / 28% / 25 | 11.1 / 1.5 / 89% / 25 | 68.3 / 0.9 / 32% / 25 |
| P0 | 2.1%, 5 | 78.9 / 0.2 / 21% / 20 | 35.5 / 1.3 / 64% / 20 | 63.2 / 0.6 / 37% / 20 | 4.8 / 1.8 / 95% / 20 | 59.5 / 1.9 / 40% / 20 |
| G1 | 1.1%, 3 | 86.1 / 0.0 / 14% / 37 | 52.0 / 0.2 / 48% / 37 | 71.0 / 0.0 / 29% / 37 | 16.5 / 1.1 / 84% / 37 | 68.0 / 0.0 / 32% / 37 |
| G1 | 1.1%, 4 | 76.2 / 0.0 / 24% / 29 | 35.1 / 0.8 / 65% / 29 | 59.6 / 0.3 / 40% / 29 | 7.6 / 2.0 / 92% / 29 | 55.2 / 0.4 / 45% / 29 |
| G1 | 2.1%, 4 | 89.6 / 0.0 / 10% / 29 | 59.0 / 0.4 / 41% / 29 | 79.1 / 0.0 / 21% / 29 | 17.4 / 1.2 / 83% / 29 | 75.5 / 0.1 / 24% / 29 |
| G1 | 2.1%, 5 | 85.7 / 0.1 / 14% / 24 | 46.9 / 0.8 / 53% / 24 | 72.0 / 0.3 / 28% / 24 | 9.8 / 1.5 / 90% / 24 | 68.0 / 0.8 / 32% / 24 |
| D0_S1G1 | 1.1%, 3 | 100.0 / 0.0 / 0% / 75 | 100.0 / 0.0 / 0% / 84 | 99.9 / 0.0 / 0% / 79 | 100.0 / 0.0 / 0% / 89 | 99.9 / 0.0 / 0% / 82 |
| D0_S1G1 | 1.1%, 4 | 99.9 / 0.0 / 0% / 63 | 99.9 / 0.0 / 0% / 77 | 99.4 / 0.0 / 1% / 68 | 99.9 / 0.0 / 0% / 86 | 99.6 / 0.0 / 0% / 73 |
| D0_S1G1 | 2.1%, 4 | 99.9 / 0.0 / 0% / 51 | 99.9 / 0.0 / 0% / 70 | 99.3 / 0.0 / 1% / 58 | 100.0 / 0.0 / 0% / 83 | 99.1 / 0.0 / 1% / 61 |
| D0_S1G1 | 2.1%, 5 | 99.6 / 0.0 / 0% / 42 | 98.7 / 0.0 / 1% / 63 | 98.4 / 0.0 / 2% / 49 | 99.5 / 0.0 / 0% / 78 | 98.3 / 0.0 / 2% / 48 |
| D5_n10_m8 | 1.1%, 3 | 95.6 / 0.0 / 4% / 44 | 89.4 / 0.0 / 11% / 61 | 88.3 / 0.0 / 12% / 46 | 91.8 / 0.0 / 8% / 76 | 86.8 / 0.0 / 13% / 47 |
| D5_n10_m8 | 1.1%, 4 | 89.8 / 0.0 / 10% / 34 | 68.2 / 0.0 / 32% / 36 | 75.6 / 0.1 / 24% / 33 | 65.8 / 0.2 / 34% / 68 | 73.8 / 0.1 / 26% / 36 |
| D5_n10_m8 | 2.1%, 4 | 95.1 / 0.0 / 5% / 30 | 81.6 / 0.2 / 18% / 30 | 87.7 / 0.0 / 12% / 30 | 76.0 / 0.0 / 24% / 66 | 84.4 / 0.0 / 16% / 30 |
| D5_n10_m8 | 2.1%, 5 | 91.4 / 0.0 / 9% / 25 | 67.6 / 0.3 / 32% / 25 | 79.5 / 0.1 / 20% / 25 | 51.6 / 0.2 / 48% / 34 | 76.4 / 0.2 / 24% / 25 |
| D5_n10_m8_lo-50 | 1.1%, 3 | 91.2 / 0.0 / 9% / 38 | 74.2 / 0.0 / 26% / 53 | 80.4 / 0.0 / 20% / 38 | 58.9 / 0.1 / 41% / 67 | 77.4 / 0.0 / 23% / 41 |
| D5_n10_m8_lo-50 | 1.1%, 4 | 82.8 / 0.0 / 17% / 30 | 51.6 / 0.2 / 48% / 29 | 67.0 / 0.1 / 33% / 29 | 32.8 / 0.5 / 67% / 59 | 63.7 / 0.4 / 36% / 30 |
| D5_n10_m8_lo-50 | 2.1%, 4 | 92.2 / 0.0 / 8% / 29 | 71.5 / 0.3 / 28% / 29 | 83.3 / 0.0 / 17% / 29 | 49.7 / 0.0 / 50% / 60 | 80.1 / 0.0 / 20% / 29 |
| D5_n10_m8_lo-50 | 2.1%, 5 | 87.9 / 0.1 / 12% / 24 | 59.0 / 0.4 / 41% / 24 | 75.2 / 0.2 / 25% / 24 | 30.5 / 0.7 / 70% / 24 | 72.2 / 0.4 / 28% / 24 |


## Reading

- D1 (longer windows) and D3 (hysteresis) cut false alarms only a little (D1 w15 lo -1%: 14%, fund failure 0.38%). D3 is nearly the same as S1G1 at 26 to 41%.
- D2 (level against a 20-year trend) is cheapest but blind to the long stalls (A1, A3 missed 52 to 76% at k 3 to 5), and A3 fund failure stays at 1.75 to 1.88%.
- D4 (two signals) is no better than S1G1: receipts fall with wealth, so the second signal adds nothing.
- D5 (persistence) is the best family. It ignores one-off dips, and a sustained stall of 8 of 10 years gets caught at about 10 years.
- A1 to A4 miss rates for D5_n10_m8 at 200 paths: 0%, 36%, 0%, 36%. A2 and A4 are single falls that recover, so a miss costs little (fund failure 0.00 to 0.12%).
- Already on at stall start: 17 to 27% of paths for D5_n10_m8 (the hold is running from noise before the stall).
