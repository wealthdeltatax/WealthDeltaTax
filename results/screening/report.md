# 217c: screening sweep of the new fund and replacement rule (stage 1)

**EXPLORATORY. A 200-path directional screen, not tail probabilities and not the first official run. No central x is named, and no rule or measure was changed between any two compared points.**

## What was run

- Driver `results/screening/sweep.py`; per-point results `legacy_points.json`, `household_points.json` (settings and aggregate measures); **per-path event records** `legacy_paths.npz`, `household_paths.npz` (every point, every measure's per-path array, so a new measure is computed offline without a rerun); tables `tables.py` -> `tables.md` (all 96 points, all measures). No model code was changed: each point calls `core_run` with the runner's wiring (216c): `fund_switches.setting('waterfall', replacement = income tax, NICs, VAT, rows = the point)`.
- Size: **stage 1**, 48 points per arm (x in 1, 2, 5, 10 percent; n in 0, 1, 3; extra-cut case E0 to E3), **p = 0.75**, running cost **o = 20 bp** of fund assets (I-D8m central, held through stage 1), `median_mid` (household arm), legacy arm, 200 paths, seed 20261118, one schedule (tau_0 0.04, tau_m 0.9, k_ln 1.0, ratio 0.5, a point of the lever grid; the 207c schedule used by the earlier early checks; the sweep does not vary it).
- Run time on 2 cores (2 workers): legacy 36 s, household 64 s; the 20-path smoke ran first (4 points per arm, 2 s) and was not kept.
- The household arm is run with per-path market returns (`paths: true`), the safe-fund default (`fund_return` unset), and as 216c labels it the state's class returns are replaced by the fund's asset return (approximate). Household points run on the fixed code of 223c.
- Phase two (income tax, NICs, VAT) opens when the six taxes are fully replaced (`sequential`, theta 1); council vector all 1; wealth-link off.

## Measures (as in `swf-redesign.md` section 9; none added)

T(q) for the six and for all nine (median over the paths that reach q, and the share that do not by year 100); fill period; **fund failure share** (paths with a refund or cost left unpaid; the **75% closure line** applies: closed share >= 75%); **political failure share** (paths with any unmet committed replacement; the F1 reading 100 minus this, against the same 75%); paused years; L backstop draws. In `tables.md` each row is flagged for the 75% test. Political failure is taken over the whole 100 years, whereas the old F1 was taken over the short window, so the old and new figures are not like-for-like.

## Results

### Replacement time, failures, by x and extra-cut case

**legacy** (n = 3, p = 0.75, o = 20 bp). Cells: median year over the paths that reach it (share of paths that never reach it by year 100).

| x % | case | T six 0.5 | T six 0.9 | T six 1.0 | T all 0.5 | T all 0.9 | T all 1.0 | fund failure % | political failure % |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | E0 | 55 (0%) | 95 (4%) | - (100%) | - (100%) | - (100%) | - (100%) | 0 | 4 |
| 1 | E1 | 7 (0%) | 8 (9%) | 8 (10.5%) | 10 (51.5%) | 10 (89.5%) | 10 (91.5%) | 2 | 100 |
| 1 | E2 | 9 (0%) | 10 (14.0%) | 10 (23.5%) | 10 (65.5%) | 15 (93.5%) | 15 (95.5%) | 0 | 100 |
| 1 | E3 | 8 (0%) | 10 (21.5%) | 11 (26.5%) | 13 (70%) | 15 (93.5%) | 22.5 (96%) | 0 | 100 |
| 2 | E0 | 30 (0%) | 50 (7.0%) | 55 (12%) | - (100%) | - (100%) | - (100%) | 0 | 34 |
| 2 | E1 | 7 (0%) | 8 (8.5%) | 8 (11%) | 10 (52.5%) | 10 (90.5%) | 10 (92.5%) | 2 | 100 |
| 2 | E2 | 9 (0%) | 10 (13%) | 10 (21.5%) | 10 (65.5%) | 14 (93.5%) | 15 (95.5%) | 0 | 100 |
| 2 | E3 | 8 (0%) | 10 (20%) | 11 (26.5%) | 13 (71%) | 17.5 (93%) | 25 (95.5%) | 0 | 100 |
| 5 | E0 | 15 (0%) | 23 (8.5%) | 25 (14.0%) | 91 (68.5%) | - (100%) | - (100%) | 0 | 70 |
| 5 | E1 | 7 (0%) | 8 (9%) | 8 (11.5%) | 9.5 (54%) | 10 (91%) | 10 (92.5%) | 2 | 100 |
| 5 | E2 | 9 (0%) | 10 (12.5%) | 10 (19.5%) | 10 (64.5%) | 14 (93.5%) | 15 (95.5%) | 0.5 | 100 |
| 5 | E3 | 8 (0%) | 10 (18%) | 11 (24.5%) | 13 (72.5%) | 17.5 (94%) | 22.5 (96%) | 0 | 100 |
| 10 | E0 | 10 (0%) | 14 (10%) | 15 (14.5%) | 48 (70.5%) | - (100%) | - (100%) | 0 | 92.5 |
| 10 | E1 | 7 (0%) | 8 (8.5%) | 8 (11.5%) | 9 (56.5%) | 10 (91%) | 10 (92.5%) | 2 | 100 |
| 10 | E2 | 8 (0%) | 10 (13%) | 10 (16.5%) | 10 (65%) | 14 (93.5%) | 15 (95.5%) | 0.5 | 100 |
| 10 | E3 | 8 (0%) | 9 (14.5%) | 10 (22.5%) | 13 (72.5%) | 20 (94%) | 24 (96%) | 0 | 100 |

**household** (n = 3, p = 0.75, o = 20 bp). Cells: median year over the paths that reach it (share of paths that never reach it by year 100).

| x % | case | T six 0.5 | T six 0.9 | T six 1.0 | T all 0.5 | T all 0.9 | T all 1.0 | fund failure % | political failure % |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | E0 | 55 (0%) | 95 (1%) | - (100%) | - (100%) | - (100%) | - (100%) | 0 | 1 |
| 1 | E1 | 7 (0%) | 8 (2%) | 8 (4.5%) | 8 (72.5%) | 65 (97%) | 67 (97.5%) | 6.5 | 100 |
| 1 | E2 | 8 (0%) | 9 (11.5%) | 11 (18%) | 18 (87.5%) | 64.5 (98%) | 66 (98%) | 5.5 | 100 |
| 1 | E3 | 8 (0%) | 10 (10.5%) | 11 (18%) | 20 (85.5%) | 60 (97.5%) | 69 (98.5%) | 5.5 | 100 |
| 2 | E0 | 30 (0%) | 50 (0.5%) | 55 (3%) | - (100%) | - (100%) | - (100%) | 0 | 18.5 |
| 2 | E1 | 7 (0%) | 8 (2.5%) | 8 (4.5%) | 8 (74%) | 66 (97%) | 66 (97%) | 6.5 | 100 |
| 2 | E2 | 8 (0%) | 9 (9%) | 11 (17.5%) | 18 (87.5%) | 64.5 (98%) | 66 (98%) | 5.5 | 100 |
| 2 | E3 | 7.5 (0%) | 10 (10.5%) | 11 (18%) | 20 (87%) | 60 (97.5%) | 69 (98.5%) | 5.5 | 100 |
| 5 | E0 | 15 (0%) | 23 (1.5%) | 25 (4.5%) | 91 (73%) | - (100%) | - (100%) | 1 | 75 |
| 5 | E1 | 7 (0%) | 8 (3%) | 8 (5.5%) | 8 (73%) | 66 (97%) | 66 (97%) | 6.5 | 100 |
| 5 | E2 | 8 (0%) | 9 (6.5%) | 9 (14.5%) | 15 (86.5%) | 64.5 (98%) | 68.5 (98%) | 5.5 | 100 |
| 5 | E3 | 7 (0%) | 9 (12%) | 10 (16%) | 20 (86.5%) | 56 (97.5%) | 74 (99%) | 5 | 100 |
| 10 | E0 | 10 (0%) | 14 (2%) | 15 (6.5%) | 48 (82%) | - (100%) | - (100%) | 2.5 | 95.5 |
| 10 | E1 | 7 (0%) | 8 (3%) | 8 (7.0%) | 8 (74%) | 60.5 (97%) | 60.5 (97%) | 6.5 | 100 |
| 10 | E2 | 8 (0%) | 9 (8%) | 9 (14.0%) | 15 (85.5%) | 64.5 (98%) | 69 (98.5%) | 6 | 100 |
| 10 | E3 | 7 (0%) | 9 (9.5%) | 10 (15.5%) | 18 (88%) | 56 (98.5%) | 79 (99.5%) | 5 | 100 |

### Political success (the 75% line) and fund failure by x
| arm | x % | political success % (E0, any n) | fund failure % (E0, n = 3) | fund failure % (E1, n = 3) | refund unpaid / cost unpaid % (E1, n = 3) | L backstop % (E0 / E1) |
|---|--:|--:|--:|--:|--:|--:|
| legacy | 1 | 96.0 | 0 | 2 | 2 / 0 | 0.5 / 0 |
| legacy | 2 | 66.0 | 0 | 2 | 2 / 0 | 0.5 / 0 |
| legacy | 5 | 30.0 | 0 | 2 | 2 / 0 | 0.5 / 0 |
| legacy | 10 | 7.5 | 0 | 2 | 2 / 0 | 0.5 / 0 |
| household | 1 | 99.0 | 0 | 6.5 | 6.5 / 1.5 | 5 / 0.5 |
| household | 2 | 81.5 | 0 | 6.5 | 6.5 / 1.5 | 5 / 0.5 |
| household | 5 | 25.0 | 1 | 6.5 | 6.5 / 1.5 | 4.5 / 0.5 |
| household | 10 | 4.5 | 2.5 | 6.5 | 6.5 / 1.5 | 3 / 0.5 |

### The effect of n (x = 5%, p = 0.75)
| arm | case | n = 0: T six 0.9, T all 0.5 | n = 1 | n = 3 | paused years (mean) n = 0 / 1 / 3 |
|---|---|---|---|---|---|
| legacy | E0 | 23 (5.5%), 91 (67.5%) | 23 (5.5%), 91 (67.5%) | 23 (8.5%), 91 (68.5%) | 38.5 / 38.6 / 40.2 |
| legacy | E1 | 8 (3.5%), 10 (45.5%) | 8 (3.5%), 10 (45.5%) | 8 (9%), 9.5 (54%) | 90.4 / 90.4 / 90.8 |
| legacy | E3 | 8 (5%), 10 (47.5%) | 8 (6.5%), 10 (51%) | 10 (18%), 13 (72.5%) | 89.4 / 89.1 / 81.7 |
| household | E0 | 23 (0%), 91 (71.5%) | 23 (0%), 91 (71.5%) | 23 (1.5%), 91 (73%) | 35.8 / 35.8 / 37.6 |
| household | E1 | 8 (1%), 8 (61.5%) | 8 (1%), 8 (61.5%) | 8 (3%), 8 (73%) | 91.2 / 91.2 / 90.9 |
| household | E3 | 8 (3%), 11 (82%) | 8 (3%), 11 (82%) | 9 (12%), 20 (86.5%) | 88.4 / 88.4 / 83.0 |

## Readings (numbers from the tables; each stops where it stops)

1. **No extra cut (E0): the boundary on the 75% political line sits between x = 1% and x = 5%.** Political success is 96% (legacy) and 99% (household) at x = 1%, 66% and 81.5% at 2%, 30% and 25% at 5%, 7.5% and 4.5% at 10%. The legacy arm crosses 75% between 1% and 2%, the household arm between 2% and 5%. At x = 1% the six taxes reach half replaced at year 55 and 0.9 at year 95, and 1.0 is not reached by year 100 (100% never); all nine do not reach even the half mark within 100 years at x = 1 or 2% (100% never), and 68 to 80% of paths miss it at 5 and 10%. So the pace that passes the line is slow.
2. **Where the old rule's boundary moves.** The old rule (`results/feasibility-map/`) passed no schedule at strict closure at `median_mid`: best F1 31.5% (market fund) and 21.5% (safe fund) against 75%. Under the waterfall, E0 at x = 1% passes 75% on both arms and x = 2% on the household arm. This is indicative only: different schedules, a different fund and a different window, and the new measure is the whole-horizon one.
3. **Extra cut from surplus (E1, E2, E3) replaces the six within 7 to 11 years but every path ends in political failure.** In all 12 combinations at every x and both arms the political failure share is 100%, and the fund failure share is 0 to 2.5% on the legacy arm (0% at every E0 point) and 5 to 6.5% on the household arm (E0: 0 to 2.5%). The extra cut buys speed for the six (median T six 0.5 is 7 to 9 years against 10 to 55 under E0) and spends the surplus that the L target needs. E1 is a limit case, not a recommendation; no case is named central.
4. **Fund failure stays under the 75% line everywhere** (worst 6.5% of paths, household, E1), which is not a statement that the refund guarantee is met: 2 to 6.5% of paths in E1 to E3 leave a refund unpaid, and in the household arm 1 to 2.5% do so at E0 with x >= 5%. Cost unpaid appears only under E1 to E3 on the household arm (1.5%) and on 0 to 0.5% of legacy paths. L is drawn for refunds (the backstop) on 0 to 5% of paths (household E0: 3 to 5%; legacy: none).
5. **n:** n = 1 changes little against n = 0 (identical at x = 5% for E0 and E1 on both arms and for E3 on the household arm; a few points apart elsewhere, e.g. legacy x = 1%, E1, T six 1.0 never share 6% to 7%); n = 3 changes more: it lengthens the time to replace and raises the paused years (x = 5%, E3, legacy: T six 0.9 from 8 to 10 years, share never 5% to 18%). That n = 1 does not bind where n = 3 does is read from the tables and not traced to a level of D against 3 A.
6. **Fill period:** the year both reserves fill is a median 6 (P10 5 or 6, P90 8) at every point of both arms except the legacy x = 10% points (7); no path fails to fill.
7. **Schedules in which the fund stops being able to pay refunds:** none of the 96 points reaches a closed share below 75%; the largest fund failure share is 6.5% (household, E1, every x and every n). The cap invariant (E1) shows zero violations at every point.

## What this screen does not say

200 paths are directional (a 1-path difference is 0.5 percentage points); one schedule and one `median_mid` point; o fixed at 20 bp (5 and 55 are the stage 2 family); x only at 1, 2, 5, 10%, so the boundary in reading 1 is bracketed, not located; p fixed at 0.75. The household arm is approximate as labelled.

## Stage 2 (second session, not run)

Every whole x in 1 to 10; p in 0.5, 0.75, 0.9, 1.0; n in 0, 1, 2, 3, 5; o in 5, 20, 55 on its own; one family changed at a time; the ceiling is 640 points per arm. At about 0.75 s a point (legacy) and 1.3 s (household) the whole ceiling would take under 20 minutes per arm, so the run time does not limit it; the points run and why will be listed in the stage 2 report.
