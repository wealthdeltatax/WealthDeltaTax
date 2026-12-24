# The pace map under the tranche levy, x by N (359c)

Setting: `line_anchor` external, `line_growth` cohort, `promise_regime` backstop (unlimited), tranche levy with net rate N (% of GDP; K = N / 6.09), **`pace_carry` on** (the 350c setting; 356c's constant-levy map did not state it and ran with it off), council rule, scenario none, 1,000 paths a seed, seeds 20261118 and 20261125, horizon 300 years.
Years are from the start of replacement; "never" is the share of paths that do not finish within the horizon (it includes paths where the replacement never starts: `started` is the share that do start). Columns are the mean of the two seeds; `spread` is the gap between the seeds.
The bloc and the payer share are read at year 30 (median over paths). The constant 2.82% rows are 356c's (`pace-map.md`). Nothing here is a chosen x or N.

## Situation a: 1.1% growth, net financial and pension, tranche N 1

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 166.0 (141-196) | 0.0 | 0.3 | none finish |  | 100.0 | 0.6 | 25.8 | 0.0 | 1.7 | 2 | 0.0 | 0.0 | 50.0 | 0.000 | 0.000 |
| 10 | 100.0 | 87.5 (70-110) | 1.0 | 0.9 | 213.0 (188-244) | 0.0 | 17.1 | 18.1 | 38.6 | 0.0 | 6.7 | 216 | 0.4 | 0.4 | 50.0 | 0.500 | 0.500 |
| 20 | 100.0 | 45.0 (34-64) | 0.0 | 1.0 | 105.0 (90-128) | 0.0 | 54.0 | 69.2 | 76.9 | 0.0 | 46.5 | 164 | 1.7 | 1.5 | 50.0 | 0.661 | 0.661 |
| 30 | 100.0 | 32.0 (25-50) | 0.0 | 2.0 | 71.0 (60-97) | 0.0 | 69.5 | 87.8 | 90.2 | 0.0 | 68.7 | 142 | 2.6 | 2.1 | 50.0 | 0.835 | 0.835 |

## Situation a: 1.1% growth, net financial and pension, tranche N 2

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 166.0 (141-196) | 0.0 | 0.1 | none finish |  | 100.0 | 0.2 | 25.2 | 0.0 | 1.6 | 2 | 0.0 | 0.0 | 50.0 | 0.000 | 0.000 |
| 10 | 100.0 | 87.0 (70-110) | 2.0 | 0.3 | 215.0 (188-247) | 0.0 | 9.8 | 10.6 | 32.6 | 0.0 | 3.1 | 44 | 0.0 | 0.0 | 50.0 | 0.500 | 0.500 |
| 20 | 100.0 | 45.2 (34-64) | 0.5 | 0.1 | 107.5 (91-128) | 1.0 | 41.9 | 57.2 | 67.8 | 0.0 | 29.0 | 171 | 1.2 | 1.2 | 50.0 | 0.663 | 0.663 |
| 30 | 100.0 | 32.0 (25-51) | 0.0 | 0.4 | 72.5 (60-93) | 1.0 | 58.2 | 81.3 | 85.6 | 0.0 | 52.4 | 148 | 1.7 | 1.6 | 50.0 | 0.836 | 0.836 |

## Situation a: 1.1% growth, net financial and pension, tranche N 3

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 166.0 (142-196) | 0.0 | 0.1 | none finish |  | 100.0 | 0.2 | 25.0 | 0.0 | 1.6 | 2 | 0.0 | 0.0 | 50.0 | 0.000 | 0.000 |
| 10 | 100.0 | 87.5 (70-110) | 1.0 | 0.1 | 215.5 (189-249) | 1.0 | 5.8 | 6.0 | 29.2 | 0.0 | 2.1 | 3 | 0.0 | 0.0 | 50.0 | 0.500 | 0.500 |
| 20 | 100.0 | 45.2 (34-64) | 0.5 | 0.0 | 108.5 (92-130) | 1.0 | 31.2 | 46.7 | 60.0 | 0.0 | 18.2 | 176 | 0.9 | 0.9 | 50.0 | 0.666 | 0.666 |
| 30 | 100.0 | 32.5 (25-51) | 1.0 | 0.1 | 73.5 (62-93) | 1.0 | 46.6 | 73.2 | 79.9 | 0.0 | 38.2 | 156 | 1.4 | 1.3 | 50.0 | 0.838 | 0.839 |

## Situation b: 2.1% growth, all four classes, tranche N 1

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 139.0 (128-154) | 0.0 | 0.0 | none finish |  | 100.0 | 0.0 | 12.9 | 0.0 | 2.8 | 2 | 0.1 | 0.1 | 60.0 | 0.300 | 0.300 |
| 10 | 100.0 | 70.0 (64-80) | 0.0 | 0.0 | 186.0 (172-206) | 0.0 | 0.1 | 0.8 | 12.9 | 0.0 | 2.8 | 2 | 0.1 | 0.1 | 60.0 | 0.420 | 0.420 |
| 20 | 100.0 | 36.0 (34-45) | 0.0 | 0.0 | 95.0 (84-212) | 0.0 | 8.5 | 49.0 | 48.3 | 0.0 | 6.1 | 147 | 0.4 | 0.4 | 60.0 | 0.581 | 0.581 |
| 30 | 100.0 | 26.0 (24-34) | 0.0 | 0.0 | 70.5 (59-216) | 1.0 | 19.7 | 78.3 | 75.7 | 0.0 | 14.6 | 192 | 1.3 | 1.3 | 60.0 | 0.794 | 0.795 |

## Situation b: 2.1% growth, all four classes, tranche N 2

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 139.0 (128-154) | 0.0 | 0.0 | none finish |  | 100.0 | 0.0 | 12.9 | 0.0 | 2.5 | 2 | 0.1 | 0.1 | 60.0 | 0.300 | 0.300 |
| 10 | 100.0 | 70.0 (64-80) | 0.0 | 0.0 | 186.0 (172-206) | 0.0 | 0.0 | 0.5 | 12.9 | 0.0 | 2.5 | 2 | 0.1 | 0.1 | 60.0 | 0.420 | 0.420 |
| 20 | 100.0 | 36.0 (34-45) | 0.0 | 0.0 | 94.0 (84-201) | 0.0 | 4.3 | 38.4 | 38.4 | 0.0 | 3.9 | 3 | 0.1 | 0.1 | 60.0 | 0.582 | 0.582 |
| 30 | 100.0 | 26.0 (24-34) | 0.0 | 0.0 | 67.5 (59-211) | 1.0 | 12.1 | 69.2 | 67.5 | 0.0 | 9.9 | 192 | 1.1 | 1.1 | 60.0 | 0.792 | 0.795 |

## Situation b: 2.1% growth, all four classes, tranche N 3

| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 100.0 | 139.0 (128-154) | 0.0 | 0.0 | none finish |  | 100.0 | 0.0 | 12.8 | 0.0 | 2.5 | 2 | 0.1 | 0.1 | 60.0 | 0.300 | 0.300 |
| 10 | 100.0 | 70.0 (64-80) | 0.0 | 0.0 | 186.0 (171-206) | 0.0 | 0.0 | 0.3 | 12.8 | 0.0 | 2.5 | 2 | 0.1 | 0.1 | 60.0 | 0.420 | 0.420 |
| 20 | 100.0 | 36.0 (34-45) | 0.0 | 0.0 | 93.5 (84-183) | 1.0 | 2.2 | 30.2 | 30.8 | 0.0 | 3.0 | 2 | 0.1 | 0.1 | 60.0 | 0.583 | 0.583 |
| 30 | 100.0 | 26.0 (24-34) | 0.0 | 0.0 | 67.0 (59-199) | 0.0 | 7.2 | 60.0 | 59.3 | 0.0 | 7.0 | 174 | 0.5 | 0.5 | 60.0 | 0.792 | 0.795 |

---

# Part 2: the fund check under the tranche levy (350c cells, N 1 and 2)

Cells: "base (A2 s 3)", "A2 s 6 alone" (cap flag off), "A2 s 6 cap flag on", the three cells of `results/350c-fund-middle-path/run.py --cells rank`, tranche N 1 and N 2, x 5, 10, 20, 30, both situations, `pace_carry` on, 200 paths x seeds 20261118 to 20261120 pooled, 300 years, `promise_regime` backstop unlimited (run 48660088684). N 3 is 350c's (`results/350c-fund-middle-path/report.md`). Columns are 350c's (S short, L over GDP at years 25, 100 and the last, borrowing, political failure); `fund_check_tranche.csv` holds all 48 rows.

| situation | N | x | cell | S short % py | borrowing % paths | peak % GDP med / worst | L % GDP y25 / y100 / last | six | nine | political % paths |
|---|---|---|---|---|---:|---|---|---|---|---:|
| a | 1 | 5 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 168 / 2087 / 390800 | 164 (0% never) | - (100% never) | 0.7 |
| a | 1 | 5 | A2 s 6 alone | 0.1 | 0.0 | - / - | 152 / 2085 / 397560 | 166 (0% never) | - (100% never) | 1.2 |
| a | 1 | 5 | A2 s 6 cap on | 20.5 | 43.0 | 1.11 / 8.21 | 0 / 0 / 0 | 2 (2% never) | 80 (80% never) | 100.0 |
| a | 1 | 10 | A2 s 3 (base) | 0.7 | 5.5 | 0.69 / 4.56 | 166 / 1704 / 181085 | 85 (1% never) | 212 (17% never) | 17.5 |
| a | 1 | 10 | A2 s 6 alone | 1.2 | 0.7 | 0.12 / 0.77 | 151 / 1765 / 204640 | 87 (1% never) | 214 (14% never) | 15.5 |
| a | 1 | 10 | A2 s 6 cap on | 20.5 | 42.8 | 1.14 / 8.21 | 0 / 0 / 0 | 2 (2% never) | 91 (80% never) | 100.0 |
| a | 1 | 20 | A2 s 3 (base) | 5.2 | 44.5 | 1.09 / 7.21 | 159 / 284 / 0 | 45 (1% never) | 103 (54% never) | 67.3 |
| a | 1 | 20 | A2 s 6 alone | 8.4 | 15.2 | 0.72 / 3.92 | 147 / 511 / 0 | 47 (0% never) | 105 (47% never) | 62.5 |
| a | 1 | 20 | A2 s 6 cap on | 20.5 | 42.8 | 1.14 / 8.21 | 0 / 0 / 0 | 2 (2% never) | 81 (80% never) | 100.0 |
| a | 1 | 30 | A2 s 3 (base) | 8.3 | 69.3 | 1.38 / 7.76 | 148 / 0 / 0 | 32 (2% never) | 70 (68% never) | 89.5 |
| a | 1 | 30 | A2 s 6 alone | 13.3 | 30.3 | 0.78 / 7.01 | 140 / 0 / 0 | 33 (1% never) | 71 (61% never) | 84.2 |
| a | 1 | 30 | A2 s 6 cap on | 20.5 | 42.7 | 1.15 / 8.21 | 0 / 0 / 0 | 2 (2% never) | 88 (80% never) | 100.0 |
| a | 2 | 5 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 198 / 2555 / 502365 | 164 | - (100% never) | 0.2 |
| a | 2 | 5 | A2 s 6 alone | 0.1 | 0.0 | - / - | 182 / 2561 / 509505 | 166 | - (100% never) | 0.7 |
| a | 2 | 5 | A2 s 6 cap on | 19.6 | 36.7 | 1.02 / 8.21 | 0 / 0 / 0 | 2 | 76 (74% never) | 100.0 |
| a | 2 | 10 | A2 s 3 (base) | 0.4 | 1.5 | 0.23 / 2.42 | 197 / 2144 / 296105 | 85 (0% never) | 214 (10% never) | 10.8 |
| a | 2 | 10 | A2 s 6 alone | 0.7 | 0.2 | 0.23 / 0.23 | 181 / 2199 / 329375 | 87 (0% never) | 215 (9% never) | 9.7 |
| a | 2 | 10 | A2 s 6 cap on | 19.5 | 36.7 | 1.02 / 8.21 | 0 / 0 / 0 | 2 | 74 (74% never) | 100.0 |
| a | 2 | 20 | A2 s 3 (base) | 3.7 | 26.8 | 0.97 / 8.04 | 190 / 767 / 26 | 45 (0% never) | 105 (41% never) | 55.8 |
| a | 2 | 20 | A2 s 6 alone | 6.1 | 9.7 | 0.40 / 3.92 | 177 / 999 / 2057 | 46 (0% never) | 107 (35% never) | 50.5 |
| a | 2 | 20 | A2 s 6 cap on | 19.5 | 37.2 | 1.00 / 8.21 | 0 / 0 / 0 | 2 | 76 (73% never) | 100.0 |
| a | 2 | 30 | A2 s 3 (base) | 6.4 | 48.7 | 1.15 / 7.48 | 179 / 0 / 0 | 32 (0% never) | 72 (56% never) | 80.8 |
| a | 2 | 30 | A2 s 6 alone | 10.8 | 20.2 | 0.70 / 4.58 | 169 / 0 / 0 | 33 (0% never) | 73 (51% never) | 74.7 |
| a | 2 | 30 | A2 s 6 cap on | 19.5 | 37.0 | 0.96 / 8.21 | 0 / 0 / 0 | 2 | 75 (74% never) | 100.0 |
| b | 1 | 5 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 225 / 3480 / 776950 | 140 | - (100% never) | 0.0 |
| b | 1 | 5 | A2 s 6 alone | 0.0 | 0.0 | - / - | 203 / 3464 / 786650 | 140 | - (100% never) | 0.2 |
| b | 1 | 5 | A2 s 6 cap on | 12.1 | 6.3 | 0.71 / 6.43 | 0 / 0 / 0 | 2 | 112 (14% never) | 100.0 |
| b | 1 | 10 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 223 / 2873 / 509620 | 70 | 187 | 0.8 |
| b | 1 | 10 | A2 s 6 alone | 0.0 | 0.0 | - / - | 201 / 2938 / 534135 | 71 | 187 | 1.2 |
| b | 1 | 10 | A2 s 6 cap on | 12.1 | 6.3 | 0.71 / 6.43 | 0 / 0 / 0 | 2 | 112 (13% never) | 100.0 |
| b | 1 | 20 | A2 s 3 (base) | 0.9 | 2.0 | 1.96 / 5.10 | 214 / 923 / 26699 | 36 | 95 (8% never) | 48.7 |
| b | 1 | 20 | A2 s 6 alone | 1.6 | 0.3 | 0.35 / 0.56 | 196 / 1150 / 59066 | 36 | 97 (3% never) | 42.0 |
| b | 1 | 20 | A2 s 6 cap on | 12.1 | 6.2 | 0.71 / 6.43 | 0 / 0 / 0 | 2 | 112 (13% never) | 100.0 |
| b | 1 | 30 | A2 s 3 (base) | 2.5 | 9.3 | 2.03 / 7.53 | 200 / 0 / 77 | 26 | 71 (17% never) | 76.8 |
| b | 1 | 30 | A2 s 6 alone | 4.5 | 1.0 | 0.63 / 1.13 | 187 / 13 / 2648 | 26 | 71 (8% never) | 70.0 |
| b | 1 | 30 | A2 s 6 cap on | 12.1 | 6.2 | 0.71 / 6.43 | 0 / 0 / 0 | 2 | 115 (15% never) | 100.0 |
| b | 2 | 5 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 256 / 3939 / 888195 | 140 | - (100% never) | 0.0 |
| b | 2 | 5 | A2 s 6 alone | 0.0 | 0.0 | - / - | 231 / 3921 / 893220 | 140 | - (100% never) | 0.2 |
| b | 2 | 5 | A2 s 6 cap on | 11.8 | 5.5 | 0.48 / 5.49 | 0 / 0 / 0 | 2 | 103 (10% never) | 100.0 |
| b | 2 | 10 | A2 s 3 (base) | 0.0 | 0.0 | - / - | 254 / 3368 / 613860 | 70 | 186 | 0.3 |
| b | 2 | 10 | A2 s 6 alone | 0.0 | 0.0 | - / - | 229 / 3404 / 638170 | 71 | 187 | 0.3 |
| b | 2 | 10 | A2 s 6 cap on | 11.8 | 5.5 | 0.48 / 5.49 | 0 / 0 / 0 | 2 | 103 (9% never) | 100.0 |
| b | 2 | 20 | A2 s 3 (base) | 0.6 | 1.2 | 1.82 / 4.52 | 247 / 1442 / 79196 | 36 | 95 (3% never) | 38.8 |
| b | 2 | 20 | A2 s 6 alone | 0.9 | 0.0 | - / - | 223 / 1668 / 134850 | 36 | 96 (0% never) | 33.2 |
| b | 2 | 20 | A2 s 6 cap on | 11.8 | 5.3 | 0.48 / 5.49 | 0 / 0 / 0 | 2 | 104 (10% never) | 100.0 |
| b | 2 | 30 | A2 s 3 (base) | 1.8 | 4.8 | 2.12 / 6.82 | 232 / 19 / 1747 | 26 | 68 (10% never) | 67.8 |
| b | 2 | 30 | A2 s 6 alone | 3.3 | 0.0 | - / - | 215 / 253 / 9726 | 26 | 69 (4% never) | 60.0 |
| b | 2 | 30 | A2 s 6 cap on | 11.7 | 5.3 | 0.48 / 5.49 | 0 / 0 / 0 | 2 | 104 (11% never) | 100.0 |

## Reading

**Part 1, the map.** Every row starts the replacement in 100% of paths, so no tested N is too small a tranche K to start it; the cells are read over the years that exist, except that at x 5 the nine never finish in any situation or N (the six do: median 166 years in a, 139 in b). The six's median year does not depend on N (a: 166, 87, 45, 32 years at x 5, 10, 20, 30; b: 139, 70, 36, 26); the nine's moves by 1 to 5 years in a with N. The seed spread of the median years is at most 2 years in a and 1 in b. What N changes is the harm: political failure in a at x 20 is 69.2, 57.2, 46.7% at N 1, 2, 3 (x 30: 87.8, 81.3, 73.2; x 10: 18.1, 10.6, 6.0); in b at x 20 it is 49.0, 38.4, 30.2% (x 10: 0.8, 0.5, 0.3). The government draw falls with N the same way (a x 20: 46.5, 29.0, 18.2% of paths; b x 20: 6.1, 3.9, 3.0). Fund failure is not zero here, where 356c's constant-levy map had none: 25 to 26% of paths in a and 12.8 to 12.9% in b at x 5, independent of N and x, with the peak borrowing in year 2, so it is an opening-years shortfall of the fund before the tranche is paid in, not a late one; it rises with x to 76 to 90% (a, N 1, x 20 and 30), where it matches political failure. Unpaid refund is 0 everywhere (the backstop pays). `pace_carry` is on (350c's setting); 356c's constant-levy map ran with it off, so the two maps differ in more than the levy; the neutral check (levy constant, carry off) reproduces the stored 356c row (`NEUTRAL a identical`, `NEUTRAL b identical`, seed 20261118, x 10).

**Part 2, the ranking.** The proposal's ranking over the base is "A2 s 6 alone": political failure within 0.7 points of the base or below it, the six and nine finish when the base's do, and it borrows less (350c, N 3). At N 1 and N 2:
- *Political failure*: A2 s 6 alone is 0.2 to 0.5 points above the base at x 5 (a 0.7 to 1.2 and 0.2 to 0.7; b 0.0 to 0.2) and at b x 10 N 1 (0.8 to 1.2), and 1 to 8 points below it at x 10 in a and at x 20 and 30 in both (a N 1: 17.5 to 15.5, 67.3 to 62.5, 89.5 to 84.2; b N 2 x 30: 67.8 to 60.0). It never exceeds the base by more than 0.5. Holds.
- *Six and nine*: the same years or within 2 (a N 1 x 20: six 45 against 47, nine 103 against 105). Holds.
- *Borrowing*: lower or equal in every cell (a N 1 x 30: 69.3 to 30.3% of paths; b N 2 x 30: 4.8 to 0.0%). Holds.
- *S short*: higher, as at N 3, because S* doubles (a N 1 x 20: 5.2 to 8.4% py; x 30: 8.3 to 13.3). Not part of the ranking test but stated.
- *L over GDP*: not bounded at N 1 or N 2 either (a N 2 x 5: 2,555% at year 100 against 2,561%; 509,505 at the last year), as at N 3; at x 30 it is 0 by the last year in a because the tax retires.
- *Cap flag on*: S short 19.5 to 20.5% py in a and 11.7 to 12.1% in b at every x, L at 0 and political failure 100% in every cell, N 1 and N 2 alike. It stalls the replacement at every tested N.

So the ranking over the base holds at N 1, N 2 and N 3 (N 3 from 350c, situation a at x 5, 10, 20, 30: political failure 0.7, 5.0, 41.2, 66.0% for A2 s 6 alone against 0.0, 6.0, 46.2, 71.0% for the base). No default, register row or point changes; no x or N is chosen.

Sources: `results/268c-council-scenario/pace_map_tranche.csv` (means of the two seeds, rebuilt from the printed tables; the per-seed rows are the `pace-map-tranche-tables` artifact of run 48660088697), `results/268c-council-scenario/fund_check_tranche.csv`.
