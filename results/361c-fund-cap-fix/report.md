# The fund cap with the release `replace_safe` (361c)

Run 48743352345 (read), driver `results/361c-fund-cap-fix/run.py` (350c's driver, 26 cells per job), 200 paths x seeds 20261118 to 20261120 pooled, 300 years. Basis as 350c: 268c council, household arm, `line_growth` cohort, `line_anchor` external (1.1% a, 2.1% b), `pace_carry` on, `promise_regime` backstop unlimited, tranche levy N 1 and 3, S on A2 at s 6, cap flag off, `fund_cost` government share 1 for 20 years, opening reserve 0.5% of year-1 GDP. x 10 and 20. `replace_safe`: the release is limited to X <= (L - n (D' + Delta)) / (1 + n) (`model-specs/fund-cap.md`). Nothing chosen; no default, register row or point changed. All 208 rows are in `fund_cap_fix.csv` (the table below leaves out `l_bound` 2, which gives the same numbers as `l_bound` off in every one of the 104 pairs: it never binds here).

## Answer

**No cap setting works. `replace_safe` does not repair `replace`: political failure is 100% in all 32 `replace_safe` cells (c 1, 2, 3, 5; N 1, 3; x 10, 20; a, b), exactly as in the 32 `replace` cells.** L is 0 at year 25 in situation a at every c and at c 1 to 3 in b (0 to 3%; b, N 3, x 20, c 5: 29 and 37%), and the six finish in 1 to 10 years, as under `replace`. The limit does bind (S short and the nine's years differ from `replace`, for instance a, N 1, x 20, c 1: the nine finish in 154 years in 11% of paths against 82 in 21%) but it only moves how the collapse happens, not whether.

Why (a reading, not a trace of `replace_safe`): the formula keeps L at n times the replaced revenue D *after* the release, one year ahead. But the release buys cuts that cost X a year for ever; from then on D is paid from L every year and L holds only n years of it, while the levy and the surplus cannot refill L at that rate. The 360c trace (`results/360c-fund-cap-trace/report.md`: D 23.6% of GDP, n 3, L 0 by year 17) shows the same mechanism. A stock released to buy a permanent flow stays unsafe however the stock is limited. `rebate` has no such flow and is the only cap use that bounds L.

`rebate` bounds L (a, N 1, x 20: 14 to 61% of GDP at year 25, 0 to 8 at year 100; b, N 3: 28 to 118 and 39 to 63) but fails in the way 350c found: political failure 63.3 to 100% (22 of 32 cells under 100%), the nine stall (never in 82 to 100% of paths at c 1 and 2 in b, N 3, x 20), against the no-cap A2 s 6 alone (a 5.0 to 62.5%, b 0.3 to 42.0%, L unbounded). So the answer to "does a cap now work" is no: the repair of the release did not change 350c's finding, and the proposal (A2 s 6 alone, cap off) stays as 350c left it. What would be needed is a limit on the cut's flow (the pace the surplus can carry) and not on the stock released; that is a design question for the author, not tried here.

## Table (`l_bound` off; N 1 and 3, x 10 and 20)

| situation | N | x | cell | S short % py | borrowing % paths | L % GDP y25 / y100 / last | six | nine | political % paths |
|---|---|---|---|---:|---:|---|---|---|---:|
| a | 1 | 10 | A2 s 3 (base) | 0.7 | 5.5 | 166 / 1704 / 181085 | 85 (1% never) | 212 (17% never) | 17.5 |
| a | 1 | 10 | A2 s 6 alone, no cap | 1.2 | 0.7 | 151 / 1765 / 204640 | 87 (1% never) | 214 (14% never) | 15.5 |
| a | 1 | 10 | c 1 rebate | 3.3 | 25.3 | 14 / 8 / 6 | - (100% never) | - (100% never) | 95.5 |
| a | 1 | 10 | c 2 rebate | 8.2 | 22.0 | 27 / 14 / 0 | 196 (63% never) | - (100% never) | 100.0 |
| a | 1 | 10 | c 3 rebate | 11.3 | 29.7 | 39 / 19 / 0 | 112 (31% never) | - (100% never) | 100.0 |
| a | 1 | 10 | c 5 rebate | 11.9 | 30.0 | 62 / 27 / 0 | 91 (20% never) | 238 (100% never) | 100.0 |
| a | 1 | 10 | c 1 replace | 20.5 | 42.8 | 0 / 0 / 0 | 2 (2% never) | 85 (79% never) | 100.0 |
| a | 1 | 10 | c 2 replace | 20.2 | 43.8 | 0 / 0 / 0 | 4 (2% never) | 55 (77% never) | 100.0 |
| a | 1 | 10 | c 3 replace | 20.1 | 42.3 | 0 / 0 / 0 | 7 (3% never) | 18 (70% never) | 100.0 |
| a | 1 | 10 | c 5 replace | 19.7 | 42.3 | 0 / 0 / 0 | 10 (2% never) | 10 (67% never) | 100.0 |
| a | 1 | 10 | c 1 replace_safe | 19.2 | 42.3 | 0 / 0 / 0 | 7 (4% never) | 155 (89% never) | 100.0 |
| a | 1 | 10 | c 2 replace_safe | 19.4 | 41.7 | 0 / 0 / 0 | 4 (3% never) | 135 (87% never) | 100.0 |
| a | 1 | 10 | c 3 replace_safe | 19.4 | 42.3 | 0 / 0 / 0 | 7 (3% never) | 97 (80% never) | 100.0 |
| a | 1 | 10 | c 5 replace_safe | 19.2 | 41.7 | 0 / 0 / 0 | 10 (2% never) | 13 (77% never) | 100.0 |
| a | 1 | 20 | A2 s 3 (base) | 5.2 | 44.5 | 159 / 284 / 0 | 45 (1% never) | 103 (54% never) | 67.3 |
| a | 1 | 20 | A2 s 6 alone, no cap | 8.4 | 15.2 | 147 / 511 / 0 | 47 (0% never) | 105 (47% never) | 62.5 |
| a | 1 | 20 | c 1 rebate | 3.2 | 23.8 | 14 / 8 / 6 | - (100% never) | - (100% never) | 96.5 |
| a | 1 | 20 | c 2 rebate | 12.0 | 32.2 | 27 / 8 / 0 | 109 (32% never) | - (100% never) | 100.0 |
| a | 1 | 20 | c 3 rebate | 14.4 | 36.8 | 39 / 0 / 0 | 61 (16% never) | 266 (98% never) | 100.0 |
| a | 1 | 20 | c 5 rebate | 15.0 | 36.0 | 61 / 0 / 0 | 47 (9% never) | 170 (96% never) | 100.0 |
| a | 1 | 20 | c 1 replace | 20.5 | 42.8 | 0 / 0 / 0 | 2 (2% never) | 82 (79% never) | 100.0 |
| a | 1 | 20 | c 2 replace | 20.2 | 43.8 | 0 / 0 / 0 | 4 (2% never) | 55 (77% never) | 100.0 |
| a | 1 | 20 | c 3 replace | 20.0 | 42.3 | 0 / 0 / 0 | 7 (3% never) | 10 (75% never) | 100.0 |
| a | 1 | 20 | c 5 replace | 19.8 | 42.5 | 0 / 0 / 0 | 10 (2% never) | 10 (71% never) | 100.0 |
| a | 1 | 20 | c 1 replace_safe | 19.2 | 42.3 | 0 / 0 / 0 | 7 (5% never) | 154 (89% never) | 100.0 |
| a | 1 | 20 | c 2 replace_safe | 19.3 | 41.7 | 0 / 0 / 0 | 4 (3% never) | 126 (86% never) | 100.0 |
| a | 1 | 20 | c 3 replace_safe | 19.4 | 42.7 | 0 / 0 / 0 | 7 (3% never) | 81 (83% never) | 100.0 |
| a | 1 | 20 | c 5 replace_safe | 19.3 | 42.2 | 0 / 0 / 0 | 10 (2% never) | 10 (80% never) | 100.0 |
| a | 3 | 10 | A2 s 3 (base) | 0.2 | 0.7 | 228 / 2640 / 421670 | 85 | 216 (5% never) | 6.0 |
| a | 3 | 10 | A2 s 6 alone, no cap | 0.3 | 0.0 | 209 / 2682 / 443635 | 87 | 217 (4% never) | 5.0 |
| a | 3 | 10 | c 1 rebate | 3.2 | 18.8 | 20 / 13 / 13 | - (100% never) | - (100% never) | 93.8 |
| a | 3 | 10 | c 2 rebate | 6.5 | 11.8 | 37 / 22 / 0 | 184 (24% never) | - (100% never) | 99.7 |
| a | 3 | 10 | c 3 rebate | 9.0 | 16.3 | 54 / 35 / 0 | 113 (8% never) | 236 (100% never) | 99.8 |
| a | 3 | 10 | c 5 rebate | 9.7 | 18.0 | 83 / 64 / 0 | 92 (4% never) | 234 (99% never) | 100.0 |
| a | 3 | 10 | c 1 replace | 19.1 | 32.3 | 0 / 0 / 0 | 1 | 70 (65% never) | 100.0 |
| a | 3 | 10 | c 2 replace | 18.6 | 33.0 | 0 / 0 / 0 | 4 (0% never) | 10 (60% never) | 100.0 |
| a | 3 | 10 | c 3 replace | 18.4 | 32.5 | 0 / 0 / 0 | 5 (0% never) | 10 (55% never) | 100.0 |
| a | 3 | 10 | c 5 replace | 18.2 | 31.7 | 0 / 0 / 0 | 8 (0% never) | 10 (49% never) | 100.0 |
| a | 3 | 10 | c 1 replace_safe | 17.9 | 31.7 | 0 / 0 / 0 | 3 | 93 (80% never) | 100.0 |
| a | 3 | 10 | c 2 replace_safe | 17.9 | 32.2 | 0 / 0 / 0 | 4 (0% never) | 80 (74% never) | 100.0 |
| a | 3 | 10 | c 3 replace_safe | 17.9 | 31.5 | 0 / 0 / 0 | 6 (0% never) | 45 (66% never) | 100.0 |
| a | 3 | 10 | c 5 replace_safe | 17.9 | 31.3 | 4 / 0 / 0 | 9 (0% never) | 13 (59% never) | 100.0 |
| a | 3 | 20 | A2 s 3 (base) | 2.7 | 18.0 | 222 / 1266 / 20653 | 45 (0% never) | 108 (32% never) | 46.2 |
| a | 3 | 20 | A2 s 6 alone, no cap | 4.6 | 5.5 | 205 / 1448 / 50485 | 46 (0% never) | 109 (27% never) | 41.2 |
| a | 3 | 20 | c 1 rebate | 3.2 | 17.0 | 20 / 13 / 12 | - (100% never) | - (100% never) | 95.0 |
| a | 3 | 20 | c 2 rebate | 10.5 | 20.3 | 37 / 19 / 0 | 95 (8% never) | 281 (100% never) | 100.0 |
| a | 3 | 20 | c 3 rebate | 12.6 | 25.7 | 53 / 1 / 0 | 59 (2% never) | 250 (96% never) | 100.0 |
| a | 3 | 20 | c 5 rebate | 13.2 | 26.8 | 83 / 0 / 0 | 47 (1% never) | 118 (90% never) | 100.0 |
| a | 3 | 20 | c 1 replace | 19.1 | 32.3 | 0 / 0 / 0 | 1 | 62 (65% never) | 100.0 |
| a | 3 | 20 | c 2 replace | 18.6 | 32.8 | 0 / 0 / 0 | 4 (0% never) | 10 (60% never) | 100.0 |
| a | 3 | 20 | c 3 replace | 18.4 | 32.7 | 0 / 0 / 0 | 5 (0% never) | 8 (58% never) | 100.0 |
| a | 3 | 20 | c 5 replace | 18.3 | 32.3 | 0 / 0 / 0 | 8 (0% never) | 10 (53% never) | 100.0 |
| a | 3 | 20 | c 1 replace_safe | 17.9 | 31.5 | 0 / 0 / 0 | 3 | 96 (80% never) | 100.0 |
| a | 3 | 20 | c 2 replace_safe | 17.9 | 32.0 | 0 / 0 / 0 | 4 (0% never) | 71 (74% never) | 100.0 |
| a | 3 | 20 | c 3 replace_safe | 17.8 | 31.8 | 0 / 0 / 0 | 6 (0% never) | 50 (69% never) | 100.0 |
| a | 3 | 20 | c 5 replace_safe | 17.9 | 31.8 | 4 / 0 / 0 | 9 (0% never) | 11 (64% never) | 100.0 |
| b | 1 | 10 | A2 s 3 (base) | 0.0 | 0.0 | 223 / 2873 / 509620 | 70 | 187 | 0.8 |
| b | 1 | 10 | A2 s 6 alone, no cap | 0.0 | 0.0 | 201 / 2938 / 534135 | 71 | 187 | 1.2 |
| b | 1 | 10 | c 1 rebate | 0.9 | 2.5 | 22 / 34 / 4 | - (100% never) | - (100% never) | 69.0 |
| b | 1 | 10 | c 2 rebate | 4.5 | 3.7 | 43 / 60 / 0 | 142 (8% never) | - (100% never) | 79.3 |
| b | 1 | 10 | c 3 rebate | 6.2 | 4.8 | 61 / 82 / 0 | 78 (0% never) | 232 (77% never) | 95.7 |
| b | 1 | 10 | c 5 rebate | 6.0 | 4.8 | 97 / 152 / 0 | 72 | 208 (65% never) | 95.0 |
| b | 1 | 10 | c 1 replace | 12.1 | 6.2 | 0 / 0 / 0 | 2 | 109 (13% never) | 100.0 |
| b | 1 | 10 | c 2 replace | 11.7 | 5.8 | 0 / 0 / 0 | 4 | 109 (18% never) | 100.0 |
| b | 1 | 10 | c 3 replace | 11.3 | 5.8 | 0 / 0 / 0 | 6 | 101 (21% never) | 100.0 |
| b | 1 | 10 | c 5 replace | 11.1 | 5.7 | 3 / 0 / 0 | 10 | 85 (17% never) | 100.0 |
| b | 1 | 10 | c 1 replace_safe | 10.8 | 6.2 | 2 / 0 / 0 | 4 | 130 (20% never) | 100.0 |
| b | 1 | 10 | c 2 replace_safe | 10.8 | 6.0 | 0 / 0 / 0 | 4 | 120 (20% never) | 100.0 |
| b | 1 | 10 | c 3 replace_safe | 10.7 | 5.7 | 0 / 0 / 0 | 6 | 121 (23% never) | 100.0 |
| b | 1 | 10 | c 5 replace_safe | 10.8 | 5.7 | 10 / 0 / 0 | 10 | 106 (20% never) | 100.0 |
| b | 1 | 20 | A2 s 3 (base) | 0.9 | 2.0 | 214 / 923 / 26699 | 36 | 95 (8% never) | 48.7 |
| b | 1 | 20 | A2 s 6 alone, no cap | 1.6 | 0.3 | 196 / 1150 / 59066 | 36 | 97 (3% never) | 42.0 |
| b | 1 | 20 | c 1 rebate | 0.8 | 2.3 | 22 / 34 / 4 | - (100% never) | - (100% never) | 70.3 |
| b | 1 | 20 | c 2 rebate | 6.5 | 4.8 | 42 / 53 / 0 | 76 (0% never) | 219 (94% never) | 91.3 |
| b | 1 | 20 | c 3 rebate | 7.9 | 5.0 | 60 / 31 / 0 | 40 | 172 (48% never) | 99.5 |
| b | 1 | 20 | c 5 rebate | 7.8 | 5.3 | 95 / 23 / 0 | 36 | 157 (32% never) | 99.5 |
| b | 1 | 20 | c 1 replace | 12.1 | 6.2 | 0 / 0 / 0 | 2 | 112 (13% never) | 100.0 |
| b | 1 | 20 | c 2 replace | 11.7 | 5.8 | 0 / 0 / 0 | 4 | 109 (20% never) | 100.0 |
| b | 1 | 20 | c 3 replace | 11.3 | 5.8 | 0 / 0 / 0 | 6 | 103 (22% never) | 100.0 |
| b | 1 | 20 | c 5 replace | 11.1 | 5.5 | 5 / 0 / 0 | 10 | 94 (18% never) | 100.0 |
| b | 1 | 20 | c 1 replace_safe | 10.8 | 6.2 | 2 / 0 / 0 | 4 | 130 (20% never) | 100.0 |
| b | 1 | 20 | c 2 replace_safe | 10.8 | 6.0 | 0 / 0 / 0 | 4 | 120 (20% never) | 100.0 |
| b | 1 | 20 | c 3 replace_safe | 10.6 | 5.7 | 0 / 0 / 0 | 6 | 121 (25% never) | 100.0 |
| b | 1 | 20 | c 5 replace_safe | 10.8 | 5.5 | 10 / 0 / 0 | 10 | 116 (22% never) | 100.0 |
| b | 3 | 10 | A2 s 3 (base) | 0.0 | 0.0 | 285 / 3828 / 723490 | 70 | 186 | 0.2 |
| b | 3 | 10 | A2 s 6 alone, no cap | 0.0 | 0.0 | 258 / 3860 / 737500 | 71 | 187 | 0.3 |
| b | 3 | 10 | c 1 rebate | 0.9 | 2.0 | 28 / 39 / 10 | - (100% never) | - (100% never) | 63.3 |
| b | 3 | 10 | c 2 rebate | 4.1 | 3.2 | 53 / 70 / 0 | 128 (0% never) | - (100% never) | 81.8 |
| b | 3 | 10 | c 3 rebate | 5.5 | 3.7 | 76 / 96 / 0 | 78 | 225 (72% never) | 94.5 |
| b | 3 | 10 | c 5 rebate | 5.3 | 3.5 | 121 / 169 / 0 | 72 | 199 (56% never) | 92.0 |
| b | 3 | 10 | c 1 replace | 11.6 | 4.8 | 0 / 0 / 0 | 1 | 94 (8% never) | 100.0 |
| b | 3 | 10 | c 2 replace | 11.1 | 4.7 | 0 / 0 / 0 | 4 | 80 (9% never) | 100.0 |
| b | 3 | 10 | c 3 replace | 10.6 | 4.5 | 0 / 0 / 0 | 6 | 79 (12% never) | 100.0 |
| b | 3 | 10 | c 5 replace | 10.3 | 4.3 | 28 / 0 / 0 | 9 | 17 (9% never) | 100.0 |
| b | 3 | 10 | c 1 replace_safe | 10.5 | 4.8 | 3 / 0 / 0 | 2 | 114 (10% never) | 100.0 |
| b | 3 | 10 | c 2 replace_safe | 10.5 | 4.7 | 0 / 0 / 0 | 4 | 104 (12% never) | 100.0 |
| b | 3 | 10 | c 3 replace_safe | 10.2 | 4.3 | 0 / 0 / 0 | 6 | 104 (14% never) | 100.0 |
| b | 3 | 10 | c 5 replace_safe | 10.1 | 4.3 | 36 / 0 / 0 | 9 | 67 (12% never) | 100.0 |
| b | 3 | 20 | A2 s 3 (base) | 0.3 | 0.2 | 277 / 1906 / 160145 | 36 | 95 (2% never) | 31.7 |
| b | 3 | 20 | A2 s 6 alone, no cap | 0.6 | 0.0 | 251 / 2171 / 218705 | 36 | 95 | 26.5 |
| b | 3 | 20 | c 1 rebate | 0.9 | 2.0 | 28 / 39 / 10 | - (100% never) | - (100% never) | 64.8 |
| b | 3 | 20 | c 2 rebate | 6.2 | 3.8 | 52 / 63 / 0 | 66 | 209 (82% never) | 94.7 |
| b | 3 | 20 | c 3 rebate | 7.3 | 4.0 | 75 / 58 / 0 | 40 | 161 (35% never) | 99.7 |
| b | 3 | 20 | c 5 rebate | 7.1 | 4.2 | 118 / 52 / 0 | 37 | 145 (21% never) | 99.5 |
| b | 3 | 20 | c 1 replace | 11.5 | 4.8 | 0 / 0 / 0 | 1 | 94 (6% never) | 100.0 |
| b | 3 | 20 | c 2 replace | 11.1 | 4.7 | 0 / 0 / 0 | 4 | 82 (10% never) | 100.0 |
| b | 3 | 20 | c 3 replace | 10.6 | 4.5 | 0 / 0 / 0 | 6 | 79 (12% never) | 100.0 |
| b | 3 | 20 | c 5 replace | 10.3 | 4.2 | 29 / 0 / 0 | 9 | 18 (10% never) | 100.0 |
| b | 3 | 20 | c 1 replace_safe | 10.5 | 4.8 | 3 / 0 / 0 | 2 | 114 (10% never) | 100.0 |
| b | 3 | 20 | c 2 replace_safe | 10.5 | 4.7 | 0 / 0 / 0 | 4 | 108 (12% never) | 100.0 |
| b | 3 | 20 | c 3 replace_safe | 10.2 | 4.3 | 0 / 0 / 0 | 6 | 103 (14% never) | 100.0 |
| b | 3 | 20 | c 5 replace_safe | 10.1 | 4.2 | 37 / 0 / 0 | 9 | 74 (12% never) | 100.0 |
