# 311c: economic effect scenarios, stage one

Study run 47997912489, brief 311c, commit 68e913a6 (workflow `effects-stage-one.yml`; 246 runs, 0 errors, every cell pooled over three seeds 20261118, 20261125, 20261201 of 200 paths, 600 paths a cell; 300-year horizon; x 23.7 in situation a and 49.4 in b, the pace the levy solves to in each). Tables: `tables.md` (also `cells.csv`, `breakeven.csv`, `checks.json`, `meta.json`). The figures were read from the run log, since the artifact download is blocked.

**Every effect here is assumed and none is estimated.** Each lever is a stated size of an effect the data cannot show (`model-specs/effects.md`, constants in `levers.json`: asset pass-through 0.5, capital share 0.4, ramp 20 years, inflow 10 years, all judgement). A row is the fiscal consequence of that size, nothing more. **310c's severity marks are merged on main and are not in this run** (the study reads the core, not the manifest lines).

## Checks (read first)
- Every lever at 0 against the base cell: 0 differences in a and in b.
- Neutral check against 268c's stored counts, first 1,000 paths at 100 years: a 236 political and 2 fund failures, b 193 and 0; both match.
- Errors empty. The first run (47904116146) had one errored cell (b, E2 1.0, seed 20261125, I1). It was round-off, not a defect in `core/effects.py`: the failing line has a net class total of 0.41 and a pension of 6,154, and its 2.0e-7 gap is 3e-11 of its largest balance, against an absolute floor of 1e-7. The `arm.py` check is now relative to the larger of the net total and the line's absolute balances (the floor is unchanged, test E9 in `test_effects.py`). This run is the rerun; no cell is pooled over fewer than three seeds.
- The base cell is 306c's grounded case and reproduces its figures: six 40 / 54 (median / P90) in a, 21 / 23 in b; the nine never finish in 19.5% of a paths.

## What the base leaves to buy, and why the targets changed
The first targets (the six's median at 50 and 25 years) were already met at base (40 years in a, 21 in b), so the author replaced them (2026-12-08) with what an effect buys against the base: the size that saves 5 and 10 years on the six's median, the size at which the nine's never-finish share falls to 10% and 5% (base 19.5% in a), and the size at which the six are within 25 years in 90% of paths. Sizes are found on the grid by linear interpolation, never beyond the largest; "at base" and "not reached in range" are printed where they apply.

The pace floor from 306c bounds all of this: the six go one at a time, so at pace x they need at least 6 ceil(100/x) years, 30 in a (x 23.7) and 18 in b (x 49.4). In b the base median is 21, so 3 years is the most any lever could save and 5 and 10 are out of reach by construction. In a the base is 10 above the floor (pauses and the 256c hold); that margin is all an effect can take. The pace rule steps in x (at x = 100/6, among others), so the floor is a step function; 312c is adding a smooth-rule lever. **Every break-even below depends on x:** it is read at a's 23.7 and b's 49.4 and is not a statement about other paces, and the results are not smooth in x (306c).

## Break-even sizes (full tables in `tables.md` section 2)
| lever (range) | a: saves 5 years | a: saves 10 | b: saves 5 / 10 | a: nine never to 10% / 5% | six within 25 years in 90% (a / b) |
|---|---|---|---|---|---|
| E1 level, % (1 to 10) | not reached | not reached | not reached | not reached | not reached / at base |
| E2 growth, points a year (0.1 to 1) | not reached | not reached | not reached | not reached | not reached / at base |
| E3 productivity, % (1 to 10) | not reached | not reached | not reached | not reached | not reached / at base |
| E4 efficiency, % (1 to 10) | not reached | not reached | not reached | not reached | not reached / at base |
| B1 base growth, points a year (0.5 to 2) | 1.0 (calendar 1.5) | not reached | not reached | 0.48 / 0.90 | not reached / at base |
| M1 inbound, % a year (0.5 to 2) | not reached | not reached | not reached | not reached | not reached / at base |
| T1 shock dampening, share (0.25 to 1) | 0.75 (calendar 0.875) | not reached | not reached | 0.29 / 0.48 | not reached / at base |
| S1 spending response, share (0.1 to 0.5) | not reached | not reached | not reached | 0.22 / 0.35 | not reached / at base |
| S1 debt-service inflow, % of GDP (0.25 to 1) | not reached | not reached | not reached | not reached | not reached / at base |

In b the nine never fail to finish at base (0 of 600), so those two targets and the 90%-within-25 target (P90 23 years at base) are "at base". M1 has negative sizes (flight); only the positive sizes are searched. By calendar year only B1 (1.5) and T1 (0.875) save 5 years in a; nothing saves 10, and nothing saves 5 or 10 in b.

**Levers that did not reach their targets.** None reaches the six within 25 years in 90% of paths in a (P90 54 at base; the best, B1 2, is 43). For the six's median, E1, E2, E3, E4, M1, S1 (spending) and S1 (debt service) save no 5 years at their largest size in a, and no lever saves 10 in a or 5 in b. Of the nine's never share, E1 to E4, M1 and S1 debt service do not reach 10% in a. E2 makes the six slower (a 45 / 63 at 1.0, b P90 26).

## Per-lever results (bloc is M16 at year 30, independent reading; six never share is 0 in every row)
Size is the break-even grid point where one is reached, else the largest; a lever is marked **max** when it entered at its largest size without reaching a target.

| sit | lever, size | six median / P90 | nine median / never | fund failure | political failure | bloc, six |
|---|---|---|---|---:|---:|---:|
| a | base | 40 / 54 | 93 / 19.5% | 8.8% | 50.3% | 67.3% |
| a | E1 10 (max) | 39 / 52 | 95 / 24.2% | 9.8% | 55.2% | 71.0% |
| a | E2 1.0 (max) | 45 / 63 | 107 / 35.2% | 0.8% | 66.0% | 67.8% |
| a | E3 10 (max) | 41 / 54 | 96 / 22.2% | 10.5% | 53.8% | 68.9% |
| a | E4 10 (max) | 40 / 54 | 95 / 21.5% | 9.7% | 52.7% | 68.9% |
| a | B1 1.0 (5 years) | 35 / 48 | 86 / 3.8% | 2.8% | 37.5% | 60.9% |
| a | B1 2.0 (max for 10 years) | 34 / 43 | 80 / 0.0% | 0.2% | 26.3% | 54.2% |
| a | M1 2.0 (max) | 38 / 53 | 92 / 18.0% | 7.8% | 46.3% | 65.4% |
| a | T1 0.75 (5 years) | 35 / 47 | 84 / 0.7% | 0.0% | 34.7% | 65.8% |
| a | T1 1.0 (max for 10 years) | 34 / 44 | 81 / 0.2% | 0.0% | 30.5% | 65.9% |
| a | S1 0.2 (spending, nine to 10%) | 40 / 54 | 92 / 10.8% | 6.3% | 34.5% | 67.3% |
| a | S1 0.5 (spending, max) | 40 / 54 | 91 / 1.2% | 1.8% | 11.2% | 67.3% |
| a | S1d 1.0 (max) | 40 / 54 | 93 / 16.2% | 3.7% | 43.0% | 67.2% |
| b | base | 21 / 23 | 42 / 0.0% | 0.0% | 25.7% | 66.4% |
| b | E1 10 (max) | 21 / 23 | 43 / 0.0% | 0.0% | 36.3% | 70.1% |
| b | E2 1.0 (max) | 21 / 26 | 46 / 2.8% | 0.3% | 74.0% | 73.1% |
| b | E3 10 (max) | 21 / 23 | 43 / 0.0% | 0.0% | 35.5% | 70.1% |
| b | E4 10 (max) | 21 / 23 | 43 / 0.0% | 0.0% | 35.2% | 69.8% |
| b | B1 2.0 (max) | 21 / 22 | 42 / 0.0% | 0.0% | 13.5% | 50.8% |
| b | M1 2.0 (max) | 21 / 23 | 43 / 0.0% | 0.0% | 23.8% | 64.5% |
| b | T1 1.0 (max) | 21 / 22 | 42 / 0.0% | 0.0% | 13.5% | 59.1% |
| b | S1 0.5 (spending, max) | 21 / 23 | 42 / 0.0% | 0.0% | 0.0% | 66.4% |
| b | S1d 1.0 (max) | 21 / 23 | 42 / 0.0% | 0.0% | 20.0% | 66.4% |

What it says, as numbers: the output effects (E1, E3, E4) lift the bloc and the six's household position in b but do not shorten the six, and they raise political failure (a 50.3% to 52.7 to 55.2%; b 25.7% to 35 to 36%) and the nine's never share in a (19.5% to 21.5 to 24.2%). E2 is the one that cuts a's fund failure (8.8% to 0.8%) while lengthening the six and lifting political failure to 66% (a) and 74% (b). B1 and T1 are the two that shorten the six in a (B1 2 saves 6 years, T1 1 saves 6) and bring the nine's never share toward 0, and both cut political failure; B1 lowers the bloc (67.3% to 54.2%, net pounds a household -357 to -2,430). S1 spending does not touch the six or the bloc but cuts the nine's never share and political failure. The six's time is set by the pace floor, which these effects do not move.

## The two combinations at their break-evens (`tables.md` section 3)
Each lever at its break-even for the target; E4 has none, so it enters at its largest size (10%), marked at maximum. B1 and T1 are at 2 and 1 where the 10-year target is not reached.

| sit | combination | target | six median / P90 | nine median / never | fund | political | bloc, six |
|---|---|---|---|---|---:|---:|---:|
| a | E4 10 (max) + B1 1.0 | 5 years | 37 / 48 | 86 / 4.3% | 2.8% | 40.5% | 61.5% |
| a | E4 10 (max) + B1 2 (max) | 10 years | 34 / 44 | 81 / 0.0% | 0.3% | 28.2% | 54.9% |
| a | E4 10 (max) + T1 0.75 | 5 years | 37 / 49 | 85 / 0.7% | 0.0% | 38.3% | 65.9% |
| a | E4 10 (max) + T1 1 (max) | 10 years | 35 / 46 | 82 / 0.0% | 0.0% | 32.0% | 65.1% |
| b | E4 10 (max) + B1 2 (max) | 5 years | 21 / 23 | 42 / 0.0% | 0.0% | 16.7% | 53.8% |
| b | E4 10 (max) + T1 1 (max) | 5 years | 21 / 22 | 42 / 0.0% | 0.0% | 18.2% | 62.5% |

Adding E4 at 10% does not help the six: B1 1.0 alone gives 35 years and E4 10 with B1 1.0 gives 37; T1 0.75 alone 35 and with E4 37. Neither combination saves 10 years in a (best 34, saving 6).

## Files, layer, budget, tripwire
- Touched this stage: `model/model_v3/runner/arm.py` (`_check` tolerance; the runner layer, no import added), `tests/model/model_v3/test_effects.py` (test E9), `results/311c-effects-stage-one/{be.py,tables.py,run.py}` and the outputs above, `model-specs/effects.md` (the targets). Earlier stages' rows are in the brief's progress notes.
- Budget rows: `runner/arm.py` 330 code lines and `test_effects.py` 120 lines, both exactly at their budgets (no row raised, block sums unchanged). No new layer row, no tripwire row.
- Defaults unchanged: the `arm.py` change only widens a consistency check at large balance and cannot alter a number; every lever at 0 shows 0 differences against the base and the neutral check matches 268c in this run; `standard-checks` on the latest head (47998027754) is green; `timing-check` 47997993691 succeeded.
