# 293c: the corporate levy by holder tranche

Study runs: stage 1 **47670560243** (commit `d40347f`: checks, unit profile, boundary on 200 paths by five seeds, the sweep) and stage 2 **47673345418** (commit `878d56c`: 306 runs of 1,000 paths by three seeds at the cells nearest each boundary, 18 minutes). The 268c council, situations a and b, scenario none. Files: `tables.md`, `cases.csv` (900 cells), `stage1/`, `stage2/` (`final.csv`, `final.json`).

## What was built, and the one fact that shapes the sweep
`corporate_levy: tranche` (`core/levy.py`, rows `I-D7g` to `I-D7j`; spec in `model-specs/corporate-levy.md`). `constant` and `credited` are unchanged: the neutral check reproduces 268c on the same 1,000 paths with **0 differences** (a 236 / 2, b 193 / 0); `credited` is bit-identical by construction; the two special cases hold (n 0, a 0, tau_h = tau_0 equals `credited` at s_in 0; n 1 gives zero net), 0 paths differing in both situations.

The council sees the levy only through the net receipt, `M1b = K x U_t` with `K = (1 - n)(a tau_f + (1 - a) tau_h) m` and U_t the gain per year. So the five parameters act on pace, success, fund failure and completion times through **K alone**; gross cash and credit are memo lines. This was tested, not assumed: three different five-way cells at K 0.14 gave 0 differing paths in both situations, and `levy.lines` equals K U and m tau_prov U. The boundary was therefore run on a grid of K (17 values plus the constant levy) and every five-way cell mapped to its K. One mean path: net levy = K x 6.09% of GDP (U mean 6.09, p10 5.1, p90 7.2; a gain in 72% of path-years).

## Reading of paper 6 used (stated in the spec; where it departs)
Native holders are all attributed: the company pays, they reclaim it against their own WDT, net zero to the fund; the credit rate is `tau_0` (paper 6's floor for the provisional levy). Foreign attributed pay `tau_f`, foreign unattributed `tau_h = ratio x tau_f` (refused above `tau_m` 0.9). `tau_prov` is the blend (an output), as the brief says. A loss year pays and refunds nothing. Departures: `n` is swept to 30 and 60% as a stress outside the ONS range (41.2 to 46.3); the ONS 2024 value is the lowest of the series, so `n` low equals central.

## The result: pace by net levy (75% success line, 1,000 paths by three seeds where it brackets)
Pace x is 268c's: one tax at a time, x% of its original receipts a year; 268c's constant levy sits at 23.4 (a) and 48.5 (b).

| net levy, % of GDP (K) | pace a | pace b | boundary at a: fund failure; nine never | boundary at b: fund failure; nine median yr |
|---|---:|---:|---|---|
| 0 (K 0) | 16.9 | 35.6 | 33%; 100% | 12%; 52 |
| 0.24 (0.04) | 17.0 | 36.6 | 33%; 100% | 12%; 51 |
| 0.61 (0.10) | 17.3 | 39.0 | 36%; 100% | 12%; 50 |
| 1.10 (0.18) | 19.0 | 40.0 | 34%; 95% | 11%; 49 |
| 2.07 (0.34) | 20.0 | 44.4 | 36%; 71 to 88% | 11%; 45 to 46 |
| 3.04 (0.50) | 23.4 | 47.0 | 35%; 49% | 9%; 45 |
| 4.87 (0.80) | 27.2 | 52.9 | 36%; 27% | 11%; 37 |
| 5.48 (0.90) | 29.2 | 56.8 | 37%; 23% | 11%; 35 |
| constant 2.82% | 23.4 | 48.5 | 0%; 48% | 0%; 44 |

- **Pace follows the net levy almost one for one.** Each 1% of GDP of net levy buys about 2 points of pace in (a) and about 4 in (b); the tranche at net 3.0% matches the constant 2.82% levy (23.4 / 47.0 against 23.4 / 48.5), within a point.
- **In (b) the nine finish** (median 45 to 52 years, never-share 2 to 11%); **in (a) they barely do**: at net levies under about 1% none finish within 100 years, at 2% 71 to 88% of paths never finish, at 3% about half, at 5.5% 23%. Six finish in 47 to 56 years.
- **Fund failure is the cost of the tranche rule in (a).** At the boundary 33 to 37% of paths have a fund failure with the tranche levy, against 0% with the constant levy, because the tranche levy is zero in a loss year; in (b) it is 9 to 12% against 0%. The 75% line counts political failure only, so a tranche cell can pass it with this fund failure; read the two together.

## Regions: net levy 0.5, 1, 2, 3% of GDP, and the drain on companies
A cell is in the region when its net mean is within 20% of the target. Ranges are over cells with `n` in the ONS range (41.2 to 46.3); the full 900-cell sweep, with n 30 and 60, is in `tables.md` and `cases.csv`. The drain is the gross cash the company pays (`m x tau_prov x U`, % of GDP) against what companies pay in corporation tax today, 2.89% of GDP (£87.9bn, 2024-25) and against the 3.37% the levy replaces.

| net target | cells | tau_f | tau_h | a | m, % of GDP | gross, % of GDP: min / median / max | against today's taxes (2.89%) | cells within 1x / 2x | pace a / b |
|---|---:|---|---|---|---|---|---|---|---|
| 0.5 | 72 | 4 to 15% | 8 to 90% | 0 to 100% | 63.6 to 175.3 | 0.47 / 0.61 / 0.77 | 0.16x to 0.27x | 72 / 72 | 16.9 / 38.6 |
| 1.0 | 72 | 4 to 30% | 15 to 90% | 0 to 100% | 63.6 to 175.3 | 0.92 / 1.06 / 1.37 | 0.32x to 0.47x | 72 / 72 | 18.7 / 39.9 |
| 2.0 | 48 | 8 to 70% | 30 to 90% | 0 to 100% | 63.6 to 175.3 | 1.69 / 2.05 / 2.56 | 0.58x to 0.89x | 48 / 48 | 20.0 / 44.1 |
| 3.0 | 14 | 8 to 30% | 48 to 90% | 0 to 50% | 84.1 to 175.3 | 2.57 / 3.21 / 3.64 | 0.89x to 1.26x | 3 / 14 | 23.2 / 46.9 |

- The gross drain exceeds the net by 11 to 49% at 0.5% net, 5 to 25% at 1%, and only 3 to 12% at 2 to 3%: the credit to native holders is small next to the final charge once the foreign share is charged at a high `tau_h`.
- **Up to net 2% of GDP the gross drain stays inside today's business taxes in every cell** (0.89x at most). At net 3% it is within 1x in 3 of 14 ONS-range cells and always within 2x; it passes today's 2.89% at the median (3.21).
- The higher targets need a high final charge: at net 3% `tau_h` is 48 to 90% (nine of the 36 all-`n` cells sit at the `tau_m` ceiling of 90%), with `a` at most 50%: unattributed foreign holders carry it.
- The drain is smallest where `a` is 0 and `n` low (best cell per target in `tables.md`: tau_f 15%, m 63.6%, n 30%, a 0%): 0.16x, 0.30x, 0.58x and 0.86x of today's taxes at net 0.5, 1, 2, 3.

## For the author
**Asks:** none open. Choose the net levy you want; the table gives the pace it buys and the region of parameters that delivers it. `tranche` is not made the default (out of scope).

**Caveats.**
- Stage 2 bracketed the 75% line in 11 (a) and 9 (b) of 18 cases; where it did not (every x run passed), the stage-1 boundary (200 paths by five seeds) is used. Where both exist they agree within 0.5, except 2.6 in (b) at K 0.8.
- U is the calm-path mean: A1 to A4 shocks are in `stage1/tables.md` (by decade) but the regions are calm.
- The levy is exogenous to household behaviour (094r): no avoidance response and no `tau_h` deterrence calibration (paper 6a), both out of scope.
- The pace is a 75% screening line, not an acceptable level (268c).
