# 277c: one-at-a-time retirement with phase two at the parallel pace

Study run 47521753641 (`code 277c phase-two-pace study`), commit 3eef4186, read through run 47526479658. All figures: brief 277c, that run and commit, the first 1,000 of the 10,000 paths drawn at seed 20261118, the 268c council (G1, the D5_n10_m8 hold, levy 2.82% of GDP). Full tables: `tables.md`; success by n: `success.csv`; the solve: `solve.json`. Artifact sha256: tables.md `cc412eff…`, solve.json `3304059a…`, success.csv `a217e66f…`, early.json `eaa10044…`, grid.json `0ee92729…` (all 66 files listed in the read run's summary).

n is the whole years per phase-one tax; the six are scheduled for 6 n years in all three cases. `asc-fast` is 268c's rule: one at a time, smallest receipts first, x = 100 / n %, phase two at 0.1 x. `asc-matched` is the same with phase two at 0.1 x_par, where x_par = 100 / (6 n) %. `par` is the parallel rule at x_par. Comparing asc-fast with asc-matched isolates phase-two pace; comparing asc-matched with par isolates the order. Success means no political failure in 100 years.

## Verdict
**Phase-two pace accounts for all of 268c's one-at-a-time against parallel gap, and more.** At equal phase-two pace the ascending order is better than parallel, not worse. In the base scenario it is better by 5.9 points in (a) at 268c's step (n 4) and by 0 to 1.5 points in (b). In every scenario the order term is zero or positive (paired 95% intervals in `tables.md`). The pace term is 31 points in (a) at n 4 and 32 in (b) at n 2. Phase two at 0.1 x under one-at-a-time is a six-times-faster phase two, and that drives political failure.

The price of the slower phase two is that **the nine are not replaced within 100 years** at the n that reach 75%. Under asc-matched and par, 100% of paths never complete the nine in (a) at n 3 and 4 and in (b) at n 2. Delivered replacement of the nine at year 100 is a median of 41.9% (a, n 4) and 72.8% (b, n 2), against 100% under asc-fast. Which pace to take is a council decision (author, 2026-12-05), so both are reported and neither is made the rule.

## Early check
asc-fast reproduces 268c's probe rows exactly: at n 4 in (a) (x 25), success is 0.633, and at n 2 in (b) (x 50) it is 0.677, the same as `results/268c-council-scenario/step-probe.txt`. The check was run by hand and repeated in the study's `early` stage.

## The smallest n with success at or above 75% (scenario none, Wilson 95%)
| situation | case | n (six in years) | success at n | n below | success below |
|---|---|---|---|---|---|
| a | asc-fast | 5 (30) | 84.2 (81.8 to 86.3) | 4 | 63.3 (60.3 to 66.2) |
| a | asc-matched | 3 (18) | 84.2 (81.8 to 86.3) | 2 | 63.1 (60.1 to 66.0) |
| a | par | 4 (24) | 88.5 (86.4 to 90.3) | 3 | 74.7 (71.9 to 77.3) |
| b | asc-fast | 3 (18) | 91.1 (89.2 to 92.7) | 2 | 67.7 (64.7 to 70.5) |
| b | asc-matched | 1 (6) | 94.9 (93.4 to 96.1) | none: bottom of the grid | |
| b | par | 1 (6) | 93.4 (91.7 to 94.8) | none: bottom of the grid | |

Success rises with n in every case, with no fall back under 75%. In (a), par at n 3 is 74.7%: a Wilson interval of 71.9 to 77.3 straddles the line, so par's boundary is n 3 or 4. In (b), asc-matched and par pass 75% even at n 1 (one year per tax, all six in 6 years), so their boundary lies below the grid.

## How much of 268c's gap is pace and how much is order (paired, same paths, 95% intervals)
The gap is asc-fast − par, which splits into pace (asc-fast − asc-matched) plus order (asc-matched − par).

| situation, n | scenario | gap, points | pace | order |
|---|---|---|---|---|
| a, n 4 (268c's x 25) | none | −25.2 (−27.9 to −22.5) | −31.1 (−34.0 to −28.2) | +5.9 (+4.4 to +7.4) |
| | A1 | −22.8 (−25.6 to −20.0) | −35.6 (−38.6 to −32.6) | +12.8 (+10.7 to +14.9) |
| | A2 | −27.5 (−30.3 to −24.7) | −37.5 (−40.5 to −34.5) | +10.0 (+8.1 to +11.9) |
| | A3 | +3.0 (+0.8 to +5.2) | −21.5 (−24.0 to −19.0) | +24.5 (+21.8 to +27.2) |
| | A4 | −26.8 (−29.6 to −24.0) | −38.1 (−41.1 to −35.1) | +11.3 (+9.3 to +13.3) |
| b, n 2 (268c's x 50) | none | −32.3 (−35.2 to −29.4) | −32.3 (−35.2 to −29.4) | 0.0 (0.0 to 0.0) |
| | A1 | −75.5 (−78.2 to −72.8) | −80.0 (−82.5 to −77.5) | +4.5 (+3.2 to +5.8) |
| | A2 | −64.8 (−67.8 to −61.8) | −65.7 (−68.6 to −62.8) | +0.9 (+0.3 to +1.5) |
| | A3 | −36.4 (−39.4 to −33.4) | −42.8 (−45.9 to −39.7) | +6.4 (+4.9 to +7.9) |
| | A4 | −64.2 (−67.2 to −61.2) | −64.9 (−67.9 to −61.9) | +0.7 (−0.0 to +1.4) |

Plainly: in the base scenario, pace accounts for 123% of the gap in (a) and 100% in (b). The order offsets about a fifth of it in (a) and none of it in (b). The same holds at every solved n (`tables.md`): the pace term is between −5 and −80 points and the order term between 0 and +25. The 268c warning ("likely phase two, not isolated by a run") is confirmed. The order's own effect is to help, most of all in the long low-growth scenario A3.

Fund failure follows the same pattern. Under asc-fast it is up to 19 points higher in a stall (b, n 1, A2). Its order term is never above +0.1 point. Years to replace the six are equal between the two one-at-a-time cases (the phase-one schedule is the same). Against par, asc-matched is 0.1 to 1.9 years sooner under stalls in (a) and 1 year later at n 1 in (b).

## Other measures (p10 / median / mean / p90; `tables.md` has every scenario)
- (a), n 4, none: the six take a median of 32 years under all three cases. The nine take a median of 76 years under asc-fast, and 39.8% of paths never complete them; asc-matched and par never complete them. Median D at year 100 is 31.5% of GDP under asc-fast and 13.2% under both other cases. Median L over L* at year 100 is 4.9 (asc-fast), 30.9 (asc-matched) and 23.0 (par). Under the fast phase two, L in the p10 path is drawn to 0 from about year 80.
- (b), n 2, none: the six take a median of 16 years. The nine take a median of 37 years under asc-fast (4.6% never); they are never completed under asc-matched or par. asc-matched and par give identical per-path results at this n.

## Choices made here, and what this does not show
- The solved n is the smallest n in the grid at which it and every larger n are at or above 75%. Steps are whole years, so there is no interpolation. The grid is n 1 to 10, the solve uses scenario none, and A1 to A4 are run at every n, so every comparison is paired.
- asc-matched gets its pace by passing the phase-two multiplier I-D8p (register central 0.1) divided by six to the fund rows, inside the driver only. The run records the multiplier the rule used (`none|m_phase_two`). Nothing under `model/` changes.
- The intervals are normal approximations on per-path differences. Year comparisons are over paths where both cases reach the six.
- This study uses one batch: paths 0 to 999 of the 10,000 draw, the same for every case, so the early check could match. A path's result can depend on its batch (278c). No 10,000-path run was made, and no pace is chosen.
- The 100-year horizon cuts off the nine under the parallel phase-two pace, so "never" means not within 100 years.
