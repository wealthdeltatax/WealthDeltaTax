# 430c S2: the majority block, steady state, threshold all adults

Run settings: 200 paths by 3 seeds, 10 years of returns, every line a payer (threshold GBP 1,500 an adult; the lowest line holds GBP 2,348), rate = min(scale x shape, 0.9), legacy-arm line flows, wealth and income independent. The nine's pounds carry the one factor **0.9381** (pack bill over the nine's receipts; the nine's receipts here sum to **31.13% of GDP** from the pack lines). Households per adult figures use 1.93 adults a household (the base). Median (p10 to p90) over the pooled paths.

## 1. What the WDT can raise, and what it must (receipts, % of GDP)

| shape | most the WDT raises at the rate cap | fund yield needed for the nine (% of GDP) | scale at the nine (if reachable) |
|---|---|---|---|
| proportional | 15.36 | 15.77 | not reachable: the cap binds |
| low_logistic | 15.35 | 15.78 | not reachable: the cap binds |
| council_logistic | 13.77 | 17.36 | not reachable: the cap binds |

The fund yield needed is the nine's receipts less what the WDT can raise at the cap: below it no rate closes the budget. In every shape the WDT alone cannot replace the nine; a fund is part of the steady state.

## 2. The block against the WDT receipts the fund leaves to raise

Block = share of households (and of adults) whose WDT is below their share of the nine. Rows are the WDT receipts (the nine's receipts less the fund's yield). Scale: the multiple of the shape that raises them.

| shape | WDT receipts, % GDP | scale | capped | block: households | block: adults | members: saving GBP a year (household) | saving % of income | saving % of previous tax | pay more: share of households | pay more: GBP a year |
|---|---|---|---|---|---|---|---|---|---|---|
| proportional | 15.36 | cap | yes | 85.2% (75.0% to 95.0%) | 85.2% (75.0% to 95.0%) | 24406 (21918 to 28123) | 34.2 (29.4 to 39.1) | 101.6 (87.1 to 116.4) | 14.8% | 30593 (22008 to 47691) |
| proportional | 11.61 | 0.6523 |  | 88.1% (78.2% to 96.6%) | 88.1% (78.2% to 96.6%) | 23828 (21667 to 26689) | 33.7 (29.4 to 37.4) | 100.3 (87.1 to 111.3) | 11.9% | 26515 (20875 to 59367) |
| proportional | 7.71 | 0.4159 |  | 92.0% (83.9% to 98.3%) | 92.0% (83.9% to 98.3%) | 23293 (21428 to 25115) | 33.1 (29.5 to 35.6) | 98.6 (87.4 to 106.1) | 8.0% | 23947 (19349 to 340083) |
| proportional | 4.80 | 0.2517 |  | 95.8% (89.9% to 99.4%) | 95.8% (89.9% to 99.4%) | 22956 (21400 to 24054) | 32.9 (30.0 to 34.4) | 98.0 (89.5 to 102.6) | 4.2% | 24658 (19284 to 431472) |
| proportional | 2.88 | 0.1479 |  | 98.3% (95.1% to 99.8%) | 98.3% (95.1% to 99.8%) | 22805 (21560 to 23440) | 32.9 (30.8 to 33.9) | 98.0 (91.9 to 101.0) | 1.7% | 28321 (20414 to 663158) |
| proportional | 1.44 | 0.07284 |  | 99.6% (98.7% to 99.9%) | 99.6% (98.7% to 99.9%) | 22832 (22031 to 23209) | 33.1 (31.8 to 33.7) | 98.6 (94.8 to 100.4) | 0.4% | 249413 (22651 to 985618) |
| proportional | 0.48 | 0.02404 |  | 99.9% (99.7% to 100.0%) | 99.9% (99.7% to 100.0%) | 22986 (22681 to 23130) | 33.4 (32.9 to 33.6) | 99.4 (98.1 to 100.1) | 0.1% | 909283 (242747 to 1698563) |
| low_logistic | 15.35 | cap | yes | 85.2% (75.0% to 95.0%) | 85.2% (75.0% to 95.0%) | 24407 (21919 to 28120) | 34.1 (29.4 to 39.2) | 101.6 (87.1 to 116.4) | 14.8% | 30593 (22008 to 47691) |
| low_logistic | 11.60 | 1.043 |  | 88.5% (79.2% to 96.8%) | 88.5% (79.2% to 96.8%) | 23914 (21883 to 26776) | 33.9 (29.8 to 37.6) | 100.9 (88.5 to 111.8) | 11.5% | 29006 (22781 to 46852) |
| low_logistic | 7.70 | 0.6618 |  | 92.3% (84.3% to 98.3%) | 92.3% (84.3% to 98.3%) | 23374 (21649 to 25235) | 33.4 (29.9 to 35.8) | 99.2 (88.7 to 106.5) | 7.7% | 25821 (21248 to 298235) |
| low_logistic | 4.80 | 0.3993 |  | 95.9% (90.0% to 99.4%) | 95.9% (90.0% to 99.4%) | 23065 (21591 to 24118) | 33.0 (30.3 to 34.5) | 98.4 (90.1 to 102.9) | 4.1% | 26013 (20809 to 445551) |
| low_logistic | 2.87 | 0.2342 |  | 98.2% (94.9% to 99.8%) | 98.2% (94.9% to 99.8%) | 22857 (21668 to 23485) | 33.0 (31.0 to 33.9) | 98.2 (92.4 to 101.2) | 1.8% | 29816 (21489 to 636573) |
| low_logistic | 1.43 | 0.1152 |  | 99.6% (98.6% to 99.9%) | 99.6% (98.6% to 99.9%) | 22864 (22095 to 23218) | 33.1 (31.9 to 33.7) | 98.7 (95.0 to 100.4) | 0.4% | 153514 (22952 to 891058) |
| low_logistic | 0.48 | 0.03798 |  | 99.9% (99.7% to 100.0%) | 99.9% (99.7% to 100.0%) | 22993 (22687 to 23131) | 33.4 (32.9 to 33.6) | 99.5 (98.1 to 100.1) | 0.1% | 845469 (177619 to 1682949) |
| council_logistic | 13.77 | cap | yes | 86.7% (77.2% to 95.7%) | 86.7% (77.2% to 95.7%) | 25026 (23034 to 28187) | 34.9 (31.8 to 39.4) | 103.5 (94.0 to 117.0) | 13.3% | 33676 (23254 to 54290) |
| council_logistic | 11.59 | 7.327 |  | 90.0% (81.8% to 97.4%) | 90.0% (81.8% to 97.4%) | 24337 (22689 to 27052) | 34.4 (31.4 to 38.1) | 102.2 (93.2 to 113.2) | 10.0% | 37972 (29639 to 56695) |
| council_logistic | 7.68 | 3.292 |  | 94.5% (87.9% to 99.2%) | 94.5% (87.9% to 99.2%) | 23625 (22351 to 25420) | 33.9 (31.5 to 36.2) | 100.9 (93.6 to 108.0) | 5.5% | 52750 (42849 to 96095) |
| council_logistic | 4.78 | 1.477 |  | 97.8% (94.1% to 99.7%) | 97.8% (94.1% to 99.7%) | 23325 (22330 to 24382) | 33.7 (31.8 to 35.1) | 100.5 (94.8 to 104.7) | 2.2% | 88499 (63798 to 262728) |
| council_logistic | 2.86 | 0.8192 |  | 99.1% (97.0% to 99.8%) | 99.1% (97.0% to 99.8%) | 23200 (22373 to 23783) | 33.6 (32.3 to 34.4) | 100.2 (96.1 to 102.6) | 0.9% | 101335 (69088 to 695560) |
| council_logistic | 1.42 | 0.3934 |  | 99.5% (99.0% to 99.8%) | 99.5% (99.0% to 99.8%) | 23124 (22611 to 23404) | 33.5 (32.8 to 34.0) | 100.0 (97.6 to 101.2) | 0.5% | 97018 (53193 to 1096039) |
| council_logistic | 0.47 | 0.1277 |  | 99.7% (99.5% to 99.9%) | 99.7% (99.5% to 99.9%) | 23099 (22912 to 23197) | 33.5 (33.2 to 33.7) | 99.9 (99.0 to 100.3) | 0.3% | 670566 (35193 to 2065392) |

## 3. Fund cases: the fund size and return, read at the WDT receipts they leave

Fund yield = return x size (% of GDP). WDT receipts = the nine less the yield (0 where the yield covers the nine). A size is read from the walk (`fund_paths.json`: a stored 319c table, not credible as a steady state: 341c) and from a grid; 426c's figure replaces the walk's when it merges.

### proportional

| fund size, % GDP | return | yield, % GDP | WDT receipts, % GDP | reachable | block: households | block: adults | saving % of previous tax | pay more: share of households |
|---|---|---|---|---|---|---|---|---|
| walk a (year 93) | 3.5% | 50.52 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| walk a (year 93) | 4.74% | 68.42 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| walk a (year 93) | 5.5% | 79.39 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| walk b (year 45) | 3.5% | 33.05 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| walk b (year 45) | 4.74% | 44.76 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| walk b (year 45) | 5.5% | 51.94 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| 0 | 3.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 4.74% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 5.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 100 | 3.5% | 3.50 | 27.63 | no: the cap binds |  |  |  |  |
| 100 | 4.74% | 4.74 | 26.39 | no: the cap binds |  |  |  |  |
| 100 | 5.5% | 5.50 | 25.63 | no: the cap binds |  |  |  |  |
| 200 | 3.5% | 7.00 | 24.13 | no: the cap binds |  |  |  |  |
| 200 | 4.74% | 9.48 | 21.65 | no: the cap binds |  |  |  |  |
| 200 | 5.5% | 11.00 | 20.13 | no: the cap binds |  |  |  |  |
| 300 | 3.5% | 10.50 | 20.63 | no: the cap binds |  |  |  |  |
| 300 | 4.74% | 14.22 | 16.91 | no: the cap binds |  |  |  |  |
| 300 | 5.5% | 16.50 | 14.63 | yes | 85.8% | 85.8% | 101.3 | 14.2% |
| 400 | 3.5% | 14.00 | 17.13 | no: the cap binds |  |  |  |  |
| 400 | 4.74% | 18.96 | 12.17 | yes | 87.7% | 87.7% | 100.5 | 12.3% |
| 400 | 5.5% | 22.00 | 9.13 | yes | 90.6% | 90.6% | 99.3 | 9.4% |
| 500 | 3.5% | 17.50 | 13.63 | yes | 86.5% | 86.5% | 101.0 | 13.5% |
| 500 | 4.74% | 23.70 | 7.43 | yes | 92.4% | 92.4% | 98.6 | 7.6% |
| 500 | 5.5% | 27.50 | 3.63 | yes | 97.3% | 97.3% | 98.0 | 2.7% |
| 600 | 3.5% | 21.00 | 10.13 | yes | 89.6% | 89.6% | 99.7 | 10.4% |
| 600 | 4.74% | 28.44 | 2.69 | yes | 98.5% | 98.5% | 98.1 | 1.5% |
| 600 | 5.5% | 33.00 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| 800 | 3.5% | 28.00 | 3.13 | yes | 98.0% | 98.0% | 98.0 | 2.0% |
| 800 | 4.74% | 37.92 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |
| 800 | 5.5% | 44.00 | 0.00 | yes | 99.9% | 99.9% | 99.4 | 0.1% |

### low_logistic

| fund size, % GDP | return | yield, % GDP | WDT receipts, % GDP | reachable | block: households | block: adults | saving % of previous tax | pay more: share of households |
|---|---|---|---|---|---|---|---|---|
| walk a (year 93) | 3.5% | 50.52 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| walk a (year 93) | 4.74% | 68.42 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| walk a (year 93) | 5.5% | 79.39 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| walk b (year 45) | 3.5% | 33.05 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| walk b (year 45) | 4.74% | 44.76 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| walk b (year 45) | 5.5% | 51.94 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| 0 | 3.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 4.74% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 5.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 100 | 3.5% | 3.50 | 27.63 | no: the cap binds |  |  |  |  |
| 100 | 4.74% | 4.74 | 26.39 | no: the cap binds |  |  |  |  |
| 100 | 5.5% | 5.50 | 25.63 | no: the cap binds |  |  |  |  |
| 200 | 3.5% | 7.00 | 24.13 | no: the cap binds |  |  |  |  |
| 200 | 4.74% | 9.48 | 21.65 | no: the cap binds |  |  |  |  |
| 200 | 5.5% | 11.00 | 20.13 | no: the cap binds |  |  |  |  |
| 300 | 3.5% | 10.50 | 20.63 | no: the cap binds |  |  |  |  |
| 300 | 4.74% | 14.22 | 16.91 | no: the cap binds |  |  |  |  |
| 300 | 5.5% | 16.50 | 14.63 | yes | 85.9% | 85.9% | 101.4 | 14.1% |
| 400 | 3.5% | 14.00 | 17.13 | no: the cap binds |  |  |  |  |
| 400 | 4.74% | 18.96 | 12.17 | yes | 88.0% | 88.0% | 101.0 | 12.0% |
| 400 | 5.5% | 22.00 | 9.13 | yes | 90.9% | 90.9% | 99.8 | 9.1% |
| 500 | 3.5% | 17.50 | 13.63 | yes | 86.8% | 86.8% | 101.2 | 13.2% |
| 500 | 4.74% | 23.70 | 7.43 | yes | 92.6% | 92.6% | 99.2 | 7.4% |
| 500 | 5.5% | 27.50 | 3.63 | yes | 97.3% | 97.3% | 98.3 | 2.7% |
| 600 | 3.5% | 21.00 | 10.13 | yes | 89.9% | 89.9% | 100.3 | 10.1% |
| 600 | 4.74% | 28.44 | 2.69 | yes | 98.4% | 98.4% | 98.3 | 1.6% |
| 600 | 5.5% | 33.00 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| 800 | 3.5% | 28.00 | 3.13 | yes | 97.9% | 97.9% | 98.3 | 2.1% |
| 800 | 4.74% | 37.92 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |
| 800 | 5.5% | 44.00 | 0.00 | yes | 99.9% | 99.9% | 99.5 | 0.1% |

### council_logistic

| fund size, % GDP | return | yield, % GDP | WDT receipts, % GDP | reachable | block: households | block: adults | saving % of previous tax | pay more: share of households |
|---|---|---|---|---|---|---|---|---|
| walk a (year 93) | 3.5% | 50.52 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| walk a (year 93) | 4.74% | 68.42 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| walk a (year 93) | 5.5% | 79.39 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| walk b (year 45) | 3.5% | 33.05 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| walk b (year 45) | 4.74% | 44.76 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| walk b (year 45) | 5.5% | 51.94 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| 0 | 3.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 4.74% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 0 | 5.5% | 0.00 | 31.13 | no: the cap binds |  |  |  |  |
| 100 | 3.5% | 3.50 | 27.63 | no: the cap binds |  |  |  |  |
| 100 | 4.74% | 4.74 | 26.39 | no: the cap binds |  |  |  |  |
| 100 | 5.5% | 5.50 | 25.63 | no: the cap binds |  |  |  |  |
| 200 | 3.5% | 7.00 | 24.13 | no: the cap binds |  |  |  |  |
| 200 | 4.74% | 9.48 | 21.65 | no: the cap binds |  |  |  |  |
| 200 | 5.5% | 11.00 | 20.13 | no: the cap binds |  |  |  |  |
| 300 | 3.5% | 10.50 | 20.63 | no: the cap binds |  |  |  |  |
| 300 | 4.74% | 14.22 | 16.91 | no: the cap binds |  |  |  |  |
| 300 | 5.5% | 16.50 | 14.63 | no: the cap binds |  |  |  |  |
| 400 | 3.5% | 14.00 | 17.13 | no: the cap binds |  |  |  |  |
| 400 | 4.74% | 18.96 | 12.17 | yes | 89.2% | 89.2% | 102.6 | 10.8% |
| 400 | 5.5% | 22.00 | 9.13 | yes | 92.9% | 92.9% | 101.4 | 7.1% |
| 500 | 3.5% | 17.50 | 13.63 | yes | 86.9% | 86.9% | 103.4 | 13.1% |
| 500 | 4.74% | 23.70 | 7.43 | yes | 94.8% | 94.8% | 100.9 | 5.2% |
| 500 | 5.5% | 27.50 | 3.63 | yes | 98.6% | 98.6% | 100.4 | 1.4% |
| 600 | 3.5% | 21.00 | 10.13 | yes | 91.7% | 91.7% | 101.7 | 8.3% |
| 600 | 4.74% | 28.44 | 2.69 | yes | 99.1% | 99.1% | 100.2 | 0.9% |
| 600 | 5.5% | 33.00 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| 800 | 3.5% | 28.00 | 3.13 | yes | 98.9% | 98.9% | 100.3 | 1.1% |
| 800 | 4.74% | 37.92 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |
| 800 | 5.5% | 44.00 | 0.00 | yes | 99.7% | 99.7% | 99.9 | 0.3% |

Break-even fund size (% of GDP) at which the fund alone carries the nine (WDT nothing): 3.5%: 889, 4.74%: 657, 5.5%: 566.

## 4. Detail: who is in the block, council_logistic shape, by WDT receipts

Block share by income decile (households; median over paths):

| WDT receipts, % GDP | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13.77 | 80% | 81% | 83% | 83% | 85% | 86% | 88% | 90% | 92% | 98% |
| 11.59 | 83% | 84% | 87% | 88% | 89% | 91% | 92% | 93% | 95% | 99% |
| 7.68 | 89% | 90% | 92% | 93% | 94% | 95% | 96% | 97% | 98% | 100% |
| 4.78 | 95% | 95% | 97% | 98% | 98% | 99% | 99% | 99% | 99% | 100% |
| 2.86 | 98% | 98% | 99% | 99% | 99% | 99% | 99% | 99% | 100% | 100% |
| 1.42 | 99% | 99% | 99% | 99% | 99% | 100% | 100% | 100% | 100% | 100% |
| 0.47 | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% | 100% |

Share of each wealth line's households in the complement (pay more tax than before), median over paths, by WDT receipts:

| line | wealth GBP an adult | 13.8% GDP | 11.6% GDP | 7.7% GDP | 4.8% GDP | 2.9% GDP | 1.4% GDP | 0.5% GDP |
|---|---|---|---|---|---|---|---|---|
| D1 | 2,348 | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| D2 | 13,248 | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| D3 | 33,047 | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| D4 | 66,302 | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| D5 | 110,135 | 0% | 0% | 0% | 0% | 0% | 0% | 0% |
| D6 | 161,364 | 12% | 2% | 0% | 0% | 0% | 0% | 0% |
| D7 | 223,490 | 22% | 9% | 1% | 0% | 0% | 0% | 0% |
| D8 | 305,022 | 27% | 19% | 6% | 0% | 0% | 0% | 0% |
| D9 | 444,043 | 33% | 31% | 18% | 5% | 0% | 0% | 0% |
| D10a | 578,305 | 37% | 37% | 27% | 12% | 4% | 0% | 0% |
| D10b | 3,949,936 | 50% | 50% | 50% | 50% | 49% | 45% | 26% |
| RL3 | 1,173,611,121 | 60% | 60% | 60% | 60% | 60% | 60% | 60% |
| RL2 | 5,317,042,235 | 60% | 60% | 60% | 60% | 60% | 60% | 60% |
| RL1 | 38,851,046,884 | 60% | 60% | 60% | 60% | 60% | 60% | 60% |

Rate (% of the year's gain) each line pays, by WDT receipts (the shape times the scale, capped):

| line | 13.8% GDP | 11.6% GDP | 7.7% GDP | 4.8% GDP | 2.9% GDP | 1.4% GDP | 0.5% GDP |
|---|---|---|---|---|---|---|---|
| D1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D5 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| D6 | 90.0 | 31.4 | 14.1 | 6.3 | 3.5 | 1.7 | 0.5 |
| D7 | 90.0 | 42.5 | 19.1 | 8.6 | 4.7 | 2.3 | 0.7 |
| D8 | 90.0 | 56.3 | 25.3 | 11.3 | 6.3 | 3.0 | 1.0 |
| D9 | 90.0 | 78.0 | 35.1 | 15.7 | 8.7 | 4.2 | 1.4 |
| D10a | 90.0 | 90.0 | 43.6 | 19.6 | 10.9 | 5.2 | 1.7 |
| D10b | 90.0 | 90.0 | 90.0 | 63.6 | 35.3 | 16.9 | 5.5 |
| RL3 | 90.0 | 90.0 | 90.0 | 90.0 | 57.2 | 27.5 | 8.9 |
| RL2 | 90.0 | 90.0 | 90.0 | 90.0 | 57.3 | 27.5 | 8.9 |
| RL1 | 90.0 | 90.0 | 90.0 | 90.0 | 57.3 | 27.5 | 8.9 |

Per adult (household figures over the base's adults a household): the members' saving in the rows of section 2 divided by 1.93.

