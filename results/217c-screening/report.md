# 217c: screening sweep of the new fund and replacement rule (stages 1 and 2)

> **Stored files are historic (352c, 2026-12-11).** The points (`*_points.json`, `household_paths.npz`, `household_2_X_paths.npz`) and the series (`household_series{,2,3,4}.npz`) were saved before 241c (commit aa8458a) and are not regenerated. On current main the unpatched model differs from the saved series in 20 of 48 fields at x 5% and at x 1% (at most 7 of 20,000 path-years each: S, L, relief, refunds) and from the stored 217c points in four fields (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`) on one path of 200 at every x tested; every aggregate measure is identical except `D_over_3A_max_median` at x = 5 (248c, 249c). A study that reads these files compares aggregate measures, not "0 differences" per path or per field; one that needs exact equality regenerates them on Actions first.

**EXPLORATORY. A 200-path directional screen, not tail probabilities and not the first official run. No central x is named, and no rule or measure was changed between any two compared points.**

## What was run

- Driver `results/217c-screening/sweep.py`; per-point results `legacy_points.json`, `household_points.json` (settings and aggregate measures); **per-path event records** `legacy_paths.npz`, `household_paths.npz` (every point, every measure's per-path array, so a new measure is computed offline without a rerun); tables `tables.py` -> `tables.md` (all 96 points, all measures). No model code was changed: each point calls `core_run` with the runner's wiring (216c): `fund_switches.setting('waterfall', replacement = income tax, NICs, VAT, rows = the point)`.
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
2. **Where the old rule's boundary moves.** The old rule (`results/089c-feasibility-map/`) passed no schedule at strict closure at `median_mid`: best F1 31.5% (market fund) and 21.5% (safe fund) against 75%. Under the waterfall, E0 at x = 1% passes 75% on both arms and x = 2% on the household arm. This is indicative only: different schedules, a different fund and a different window, and the new measure is the whole-horizon one.
3. **Extra cut from surplus (E1, E2, E3) replaces the six within 7 to 11 years but every path ends in political failure.** In all 12 combinations at every x and both arms the political failure share is 100%, and the fund failure share is 0 to 2.5% on the legacy arm (0% at every E0 point) and 5 to 6.5% on the household arm (E0: 0 to 2.5%). The extra cut buys speed for the six (median T six 0.5 is 7 to 9 years against 10 to 55 under E0) and spends the surplus that the L target needs. E1 is a limit case, not a recommendation; no case is named central.
4. **Fund failure stays under the 75% line everywhere** (worst 6.5% of paths, household, E1), which is not a statement that the refund guarantee is met: 2 to 6.5% of paths in E1 to E3 leave a refund unpaid, and in the household arm 1 to 2.5% do so at E0 with x >= 5%. Cost unpaid appears only under E1 to E3 on the household arm (1.5%) and on 0 to 0.5% of legacy paths. L is drawn for refunds (the backstop) on 0 to 5% of paths (household E0: 3 to 5%; legacy: none).
5. **n:** n = 1 changes little against n = 0 (identical at x = 5% for E0 and E1 on both arms and for E3 on the household arm; a few points apart elsewhere, e.g. legacy x = 1%, E1, T six 1.0 never share 6% to 7%); n = 3 changes more: it lengthens the time to replace and raises the paused years (x = 5%, E3, legacy: T six 0.9 from 8 to 10 years, share never 5% to 18%). Traced in stage 2 (section below): the n term does set L* at n = 1 in part of the years, yet it moves no outcome measure.
6. **Fill period:** the year both reserves fill is a median 6 (P10 5 or 6, P90 8) at every point of both arms except the legacy x = 10% points (7); no path fails to fill.
7. **Schedules in which the fund stops being able to pay refunds:** none of the 96 points reaches a closed share below 75%; the largest fund failure share is 6.5% (household, E1, every x and every n). The cap invariant (E1) shows zero violations at every point.

## What this screen does not say

200 paths are directional (a 1-path difference is 0.5 percentage points); one schedule and one `median_mid` point; o fixed at 20 bp (5 and 55 are the stage 2 family); x only at 1, 2, 5, 10%, so the boundary in reading 1 is bracketed, not located; p fixed at 0.75. The household arm is approximate as labelled.

## Stage 2

**Commit of each run.** Every number in this report (both arms, stage 1 and stage 2) ran on commit `a9fc1a7`: `main` at 95c3aef (with 219c, 223c, 216c and **224c, the legacy refund floor**) merged into this branch, plus the driver that saves the yearly series. The first runs were made on `fb565c9`, before 224c merged; rerunning every point on `a9fc1a7` gave **the same value for every measure of every point on both arms** (0 differences in 896 points), so the 224c floor does not reach these runs' measures. Stage 1 was also rerun on `fb565c9` with the extended driver and reproduced the very first run exactly.

**Identity result.** No walk stopped on I1 or on the account identity: all 48 + 400 points per arm ran to completion (the household checks raise on a break, none did). One line each: legacy, none stopped; household, none stopped.

### Points run and why

One family changed at a time, the others at the stage 1 settings (n = 3, p = 0.75, o = 20 bp), each for x = 1 to 10 (every whole percent) and each extra-cut case E0 to E3, 200 paths, seed 20261118, the stage 1 schedule, both arms. Run time on 2 cores, 2 workers: legacy 30 s, 88 s, 120 s, 59 s; household 51 s, 157 s, 210 s, 106 s for the four families.

| Family | Changed setting | Values | Points per arm |
|---|---|---|--:|
| X | x only (stage 1 settings otherwise) | 1 to 10 | 40 |
| P | p | 0.5, 0.9, 1.0 (0.75 is X) | 120 |
| N | n | 0, 1, 2, 5 (3 is X) | 160 |
| O | o (bp of fund assets) | 5, 55 (20 is X) | 80 |

That is 400 points per arm against the ceiling of 640. Not run: crossings of the families (p with n, o with x and so on), p and n at the grid's other combinations; these were left out to keep every comparison to one changed setting, not because of run time. Files: `<arm>_2_<X|P|N|O>_points.json` and `_paths.npz`; every matrix is in `tables_stage2.md` (generated by `tables2.py`).

### Replacement time and political success by x (E0, no extra cut; n = 3, p = 0.75, o = 20 bp)

| x % | legacy: political success % | legacy: T six 0.5 / 0.9 | household: political success % | household: fund failure % | household: T six 0.5 / 0.9 |
|--:|--:|--:|--:|--:|--:|
| 1 | 96 | 55 / 95 | 99 | 0 | 55 / 95 |
| 2 | 66 | 30 / 50 | 81.5 | 0 | 30 / 50 |
| 3 | 48 | 22 / 35 | 54 | 0 | 22 / 35 |
| 4 | 37 | 18 / 28 | 40 | 1 | 18 / 28 |
| 5 | 30 | 15 / 23 | 25 | 1 | 15 / 23 |
| 6 | 23 | 14 / 20 | 19.5 | 0.5 | 14 / 20 |
| 7 | 18 | 13 / 18 | 12.5 | 1 | 13 / 18 |
| 8 | 14 | 12 / 17 | 8 | 1.5 | 12 / 17 |
| 9 | 10 | 11 / 15 | 6 | 2 | 11 / 15 |
| 10 | 7.5 | 10 / 14 | 4.5 | 2.5 | 10 / 14 |

### Running cost o on its own (E0)

Political success % (100 minus political failure) and fund failure %:

| x % | legacy o = 5 / 20 / 55 | household o = 5 / 20 / 55 | household fund failure % o = 5 / 20 / 55 |
|--:|--:|--:|--:|
| 1 | 97 / 96 / 94 | 99 / 99 / 98 | 0 / 0 / 0 |
| 2 | 69 / 66 / 61 | 83 / 81.5 / 74 | 0 / 0 / 0 |
| 3 | 50.5 / 48 / 44 | 56.5 / 54 / 49.5 | 0 / 0 / 0 |
| 4 | 40 / 37 / 33.5 | 41.5 / 40 / 31 | 0.5 / 1 / 0.5 |
| 5 | 32.5 / 30 / 24.5 | 27 / 25 / 22 | 0.5 / 1 / 0.5 |
| 6 | 24.5 / 23 / 18.5 | 21 / 19.5 / 13.5 | 0.5 / 0.5 / 1 |
| 7 | 20 / 18 / 14.5 | 13.5 / 12.5 / 9 | 1 / 1 / 1 |
| 8 | 15.5 / 14 / 9.5 | 10 / 8 / 6 | 1 / 1.5 / 1.5 |
| 9 | 11 / 10 / 7.5 | 6 / 6 / 4.5 | 2 / 2 / 2 |
| 10 | 8.5 / 7.5 / 6 | 5.5 / 4.5 / 3.5 | 2 / 2.5 / 3 |

### Share of years paused, beside the political failure share (mean over paths, %; n = 3, p = 0.75, o = 20)

Reason for adding it: the political failure share is saturated at 100% for every E1 to E3 point, so it cannot tell them apart; the paused-year share can. The 75% line does not apply to it (it is not a failure share); it is reported only to separate cases.

| arm | x % | E0 | E1 | E2 | E3 |
|---|--:|--:|--:|--:|--:|
| legacy | 1 | 0.6 | 90.7 | 84.4 | 79.7 |
| legacy | 2 | 12.1 | 90.7 | 84.9 | 80.5 |
| legacy | 5 | 40.2 | 90.8 | 86.0 | 81.7 |
| legacy | 10 | 62.3 | 90.8 | 87.2 | 83.3 |
| household | 1 | 0.1 | 90.8 | 81.6 | 80.7 |
| household | 2 | 5.4 | 90.8 | 82.3 | 81.7 |
| household | 5 | 37.6 | 90.9 | 84.0 | 83.0 |
| household | 10 | 65.8 | 91.0 | 85.8 | 84.5 |

## Stage 2 readings (numbers from the tables; exploratory)

1. **The 75% political boundary, E0:** legacy passes at x = 1% (96%) and fails at 2% (66%); household passes at 2% (81.5%) and fails at 3% (54%). So the boundary lies between 1 and 2% (legacy) and between 2 and 3% (household), where stage 1 could only bracket it between 1 and 5%. Political success falls steadily with x (legacy 96, 66, 48, 37, 30, 23, 18, 14, 10, 7.5). Fund failure under E0 is 0% at every x on the legacy arm and 0 to 2.5% on the household arm (rising from x = 4%).
2. **p changes nothing visible.** Across p = 0.5, 0.75, 0.9, 1.0 (E0) political success differs by at most 0.5 points at any x on either arm, and the household fund failure differs by at most 0.5 points. The cause was not traced; the paused-year shares show pauses are common at high x (E0: 0.1% of years at x = 1% to 62 to 66% at x = 10%), so p does not matter for the outcomes read here, not because pauses do not happen.
3. **n changes no outcome measure either.** Political success at E0 is the same for n = 0, 1, 2, 3 at every x on both arms, and within 0.5 points at n = 5. The **n term does bind**, though: it sets L* in a growing share of years (legacy x = 5%, E0: 0% at n = 0, 31% at n = 1, 69% at n = 2, 77% at n = 3, 84% at n = 5; household 0, 19, 65, 78, 86%). **Guru note 4 answered:** in the model's own numbers for this schedule, D (the revenue already replaced) exceeds 3 A in some year on the median path at x = 5% (D / 3A peaks at a median of 1.5 on the legacy arm and 1.6 on the household arm under E0, and 2.3 and 2.2 under E1), so n = 1 is not dominated by 3 A everywhere; it binds in 31% (legacy) and 19% (household) of the years. The stage 1 remark that "3 A dominates" is withdrawn. A raised L* has not translated into any change in who fails.
4. **o on its own:** 5 bp raises political success by 1 to 3 points and 55 bp lowers it by 2 to 9 points against 20 bp (E0). On the household arm 55 bp takes x = 2% below the 75% line (74% against 81.5%); at 5 bp x = 2% stays above it (83%), and the legacy arm stays below 75% at x = 2% at all three (61, 66, 69). Household fund failure at E0 moves by at most 1 point across o. Under E1, o = 5 and 55 leave the fund failure share where it was (legacy 2 to 2.5%, household 6 to 6.5%) and the cost-unpaid share at 0% (legacy) and 1.5% (household).
5. **E1 to E3 are told apart by the paused-year share, not by political failure.** E1 pauses about 91% of the years on both arms at every x, E2 84 to 87% (legacy) and 82 to 86% (household), E3 80 to 83% and 81 to 85%; E0 runs from under 1% at x = 1% to 62 to 66% at x = 10%.
6. **Across all 400 points per arm:** no path fails to fill either reserve, no E1 point has a cap violation, and the largest fund failure share is 2.5% (legacy) and 6.5% (household).

## Yearly series for the dashboard (author, 2026-12-02, review note 5)

Cheap, so done. For **every point** `<arm>[_2_<family>]_series.npz` holds `q/<point>/<series>`: a (3, 100) array, p10, median and p90 over the 200 paths by year. For **five points** (n 3, p 0.75, o 20; x 5 at E0 as the base, x 5 at E1, x 5 at E3, x 1 at E0, x 10 at E0) it also holds `full/<point>/<series>`: the (100, 200) per-path series. Series (all float32): `S_pct_gdp`, `L_pct_gdp` (fund balances, percent of GDP), `D_pct_gdp` (revenue of the taxes already replaced, percent of GDP, M1d), `relief_pct_gdp`, `refunds_due`, `refunds_paid` (S and L together) and `unpaid_new` (pounds billions, real), `M1` and its parts `M1a`, `M1b`, `M1c` (net fiscal effect, percent of GDP), `gdp_bn`, `gdp_index`, `market_return`. **Not saved as such: total tax over GDP**, because the baseline receipts are not in the run record; it is the baseline plus M1 (percent of GDP), and the baseline is a constant of the pack. No dashboard is built here.

## Where the old rule's boundary moves

The old rule passed no schedule at strict closure at `median_mid` (best F1 21.5% safe fund, 31.5% market fund, against 75%; `results/089c-feasibility-map/`). Under the waterfall with no extra cut, x = 1% (legacy) and x = 2% (household) pass a 75% political line. Not like-for-like: a different schedule, fund and window (here the whole 100 years, there the short window), and the household arm is approximate as 216c labels it.

## What stage 2 does not say

One schedule and one `median_mid` point; 200 paths (half a point per path); one family changed at a time, so no interaction between p, n, o and x is measured; o only at 5, 20, 55; stage 2 is not a recommendation of any x and names no central case.

## Reproduce

`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep.py --arm legacy|household --paths 200 --stage 1 --workers 2`, and with `--stage 2 --family X|P|N|O`; then `python -I results/217c-screening/tables.py > tables.md` and `python -I results/217c-screening/tables2.py > tables_stage2.md`.
