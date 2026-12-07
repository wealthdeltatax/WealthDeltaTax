# 306c: what sets the pace of replacement, and which levers shorten it

Study run 47817844343, brief 306c, commit c3788f70 (workflow `pace-of-replacement.yml`). 268c council, both situations, 200 paths by three seeds (600 per cell), 300-year horizon, base cell, 66 cells, 198 runs, 0 errors. Neutral check: the first 1,000 paths at 100 years reproduce 268c's stored counts (a 236 / 2, b 193 / 0). Tables: `tables.md`; csv and the run's files in `stage1-run47817844343/`. The identity is in `model-specs/pace.md`. 304c's running-cost rule is not on main, so it is not in; the cost row is the existing running cost (20 bp) at 0 and 40 bp.

Years are from the start year unless marked calendar (the fill year is year 1; calendar counts from year 1 of the model, so the lag before the start year is added; in b 97.7% finish within 25 years of the start and 2.7% by calendar year 25, so the two answers differ much).

## 1. Identity and completion condition, against the draws
- **Pace floor.** The six go one at a time, so at pace x they need at least 6 ceil(100/x) years: 30 at a's x 23.7, 18 at b's 49.4, 60 at x 10. No path finishes at the floor. The median sits above it by 10 years in a (5 to 16 over x), by 3 to 5 in b. Clean paths (no pause, no hold) in b sit 3 to 4 above, so the first-step lag and the fill year account for that; in a the excess is pauses and the 256c hold.
- **Funding.** A step needs the long reserve at 0.75 x 3 = 2.25 years of the revenue already replaced (plus the next step) and a flow of relief at or above replaced revenue plus running cost. Both are in `pace.md`.
- **Completion condition** (relief R = M1a+M1b+M1c, decade mean, reaches the target taxes' share of GDP). For the six it holds: 19,797 of 19,800 paths in a reach it and 19,796 finish; the 3 that do not never finish. For b all 19,800 reach it and finish. For the nine it is necessary only up to unmet replacement: of the paths under it, 396 of 3,948 (a) and 7 of 14 (b) still finish, because M1d counts a political-failure shortfall as replaced. Payers' wealth growth against GDP growth (1.57%) separates the groups: the nine finishes at 1.69% in a and never finishes at 0.97% (b: 2.36% against 1.13%).

## 2. Cause of never finishing
The six never fail to finish in 300 years in either situation at base (0 of 600); the only never-finishing six are 2 paths in a with no levy, both cause A. The cause split is therefore about the nine.

| sit, cell | nine never | A relief under the revenue | B fund drawn down | C paused or held | D other |
|---|---:|---:|---:|---:|---:|
| a base | 117 of 600 (19.5%) | 115 | 2 | 0 | 0 |
| a x 10 | 26 | 25 | 1 | 0 | 0 |
| a no levy | 217 | 215 | 2 | 0 | 0 |
| b, all three cells | 0 | 0 | 0 | 0 | 0 |

Never finishing is the fundamental (take never reaches the replaced taxes in situation a, where payers' wealth grows 0.2 to 1.0% a year against GDP 1.57%); the fund is a second order cause and the pace rule never stops a path for good. Times by history (section 2 of `tables.md`): in a, six clean 34 / 42 (median / P90), with a failure on the path 42 / 56, paused 40 / 53; in b, 21 for all three.

## 3. Levers, one at a time (six median / P90 / never; a then b)
- **Pace x** is the lever for the six: a 76 / 95 at x 10, 41 / 55 at 20, 40 / 54 base, 23 / 37 at 40, 17 / 30 at 80; b 65 / 73, 34 / 37, 21 / 23, 16 / 17 at 80. Years saved at x 80: 23 (a, 4.1 a year per +10 points) and 5 (b, 1.6). Faster pace raises political failure (a 50% base, 94% at x 80; b 26% to 54%) and, in a, the nine's never share (19.5% base, 29% at 40, 28% at 80): speed trades against the nine.
- **Asset return** +1 point: a 35 / 48 (saves 5 years, 5.0 per point) and the nine's never share falls to 2.2%; -1 point: nine never 56%. In b it changes nothing for the six (21 / 22), it cuts political failure from 26% to 8%.
- **Start and end threshold.** a: the steeper start (w1m_n20) saves 6 years (34 / 45); end 300k saves 3. b: no change in the six (21 / 23), and the combination w10m_n100 slows it (21 / 25, nine 76). The end 600k lengthens the nine (a 150, b 51).
- **Schedule ceiling (294c)** lengthens the six (a 50 / 65 at 1.0, -10 years; b 27 / 38, -6), but it nearly removes the nine's never share (a 19.5% to 3.3 to 4.7%, nine median 100 against 93 base) and cuts political failure (50% to 12 to 16%).
- **Net levy N 0 to 3** and the constant 2.82: the six's median and P90 do not move (40 / 54 to 56 in a, 21 / 23 in b). It moves the nine in a: median 229 (no levy), 118, 97, 94 (N 3), never 36.2% to 18.8% against the base 93 and 19.5%; fund failure over the 300 years is 59 to 80% on paths in a at every N (the horizon is long; the cause is not tested here).
- **Running cost** 0 or 40 bp: six unchanged (40 / 54, 21 / 23); the nine's never share is 17.2% and 22.3% in a (base 19.5%).

Ranking, years saved on the six's median per unit: a: return 5.0 a point, pace 4.1 per +10 points, steeper start about 6 for the setting, end threshold about 3, ceiling and levy and cost none (the ceiling costs 10). b: pace 1.6 per +10 points, nothing else saves years; the six are already at their floor plus a few years.

## 4. The question: is there a setting where all six replace in under 25 years in 90% of paths?
- **Situation b: yes, at the base cell, counted from the start year** (97.7%; 99.8% at x 80; 100% at x 100). Counted by calendar year the base gives 2.7%; only x 80 or more reaches 90% (98.2% at x 80, 100% at x 100). Of the levers beyond pace, none moves the six's 25-year share to 90% by calendar year.
- **Situation a: no setting except pace at 100%.** Within 25 years of the start the best is x 100 with the base schedule: 93.0% (const levy) and 92.7% (N 3); by calendar year 25 it is 85.5% and 84.3%, under 90%. x 80 gives 82.7% and 66.7%; x 40 gives 60.3% and 1.7%. The ceiling combinations are worse (x 100 with the 1.25 ceiling 52.5%). So no combination of the tested levers does it by calendar year in a; the closest is x 100, base schedule, constant levy, with a 25-year share of 93.0% from the start year and 85.5% by calendar year.
- **The qualification.** "Finished" is the rule's completion and counts a political-failure shortfall as replaced. At the settings that qualify, a political failure occurs on 97.7% (a, x 100) and 70.5% (b, x 100) of paths at some time in 300 years, and a fund failure on 25% (a) and 0.3% (b); with the N 3 levy the fund failure is 97% (a) and 49.5% (b). The run does not date the failure against the finish, so the share of paths that finish in 25 years without a failure on the path is not measured here; it is a follow-up.

## Not measured, and follow-ups
- Clean-finish share inside 25 years (failure dated against the finish): needs the failure year in the per-path record.
- 304c's rule is not on main.
- The six are insensitive to the levy; the levy's value is the nine and the fund (the 301c question), not the six's pace.
