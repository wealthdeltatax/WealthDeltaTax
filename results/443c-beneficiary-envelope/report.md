**Provisional:** the funding side is viable in every cell at year 100 and the block is above 0.5 at year 100 in 265 of 288 cells, but the block is a transition measure that varies far more with the pace, the schedule's shape and the growth situation than with rho; the R arm is a hypothesis (OA-20261218-06) and is shown as a range; the stage 2 sensitivities ran on 26 cells chosen by outcome (section 9), and the fund return and the asset base (40 x GDP) are held where run 10 and 436c put them. No number here is a paper headline; the author chooses one.

# 444c: the beneficiary envelope, the sweep and the report

Brief 444c, branch `code/444c-beneficiary-envelope`. Stage 1 at return 4.74 (run **50465009912**, commit `6beeb58b`): check, 12 funding parts, 4 block parts, merge. Stage 2 at returns 3.5 and 5.5 (runs **50467845926** and **50467844334**, commit `e2dbeacb`, `rets` input): funding parts and merge only (the block's walks are shared across the returns). Funding: 1,000 paths a seed, three seeds, 864 cell-seeds a return; block: 200 paths a seed, three seeds, 288 cells. `fund.csv` sha256 at 4.74 `30b78a69...`, 3.5 `7a5adff1...`, 5.5 `558abe44...`; `block.csv` `e9db0063...`; `meta.json` `c58b5d30...` (the artifact host is not reachable from the agent's network, so the merged files were read with `read.yml` and the tables made by `tables.py`; `tables.md` is its output, in full). The reproduction check (rho = 1 at the base reproduces 443c's 79.93% and 436c's stored base, 162 fields, 0 differ) passed in the check job of all three runs.

The block here is the **yearly** share of adults whose smoothed cash bill is more than their relief (G1, G2), headline with refunds counted (G12). It is not the 30-year-mean block of 430c and 434c; see section 6.

## 1. The answer

- **The rate level is not monotone in the block (provisional; no rule is derived from it).** A higher rate level lowers the block at year 30 in 69% of cells (mean -7.3 points a step) and raises it at year 100 in 65% (mean +4.1), because a higher rate puts a bill on households before the relief reaches them and pays more relief later. At x 34, a, council shape, rho 1: the block at year 30 is 64, 47, 30 and 49% at the 5, 8, 12 and 20% levels and at year 100 91, 90, 94 and 95%. The levels are solved in situation a and held in b (see section 8 for b's own scales).
- **The funding side does not discriminate.** Breach is at most 0.03% of paths at year 100 in every cell at every return, with no unpaid refunds. The viable region at year 100 is the whole grid (288 of 288) at 3.5, 4.74 and 5.5. At year 300 it is the whole grid at 4.74 and 5.5 and 240 of 288 cells at 3.5; the 48 that fail are rho 0.6 to 1, mostly x 10 (39 of 48), up to 6.97% breach (rho 1, 5% level, x 10, b). Only 4 cells exceed 5%.
- **Time to a majority is set by the six, not by rho.** The first year the block reaches 0.5 (median path) is the same at every rho in every cell (spread 0.0 years): the three do not retire until after the six have carried the block over the line. In situation a the median first year is 22 (lines 0.3 and 0.4: 17 and 19); in b it is 39 (27 and 30).
- **rho acts on the level late and on staying.** Year 100: +1.9 points a step of 0.2 (never negative, up to 11.4); year 30: +0.4. The share of paths that never stay at or above 0.5 falls with rho (a: 12% at rho 0 to 6% at rho 1; b: 51% to 23%).
- **What moves the block more than rho does:** the pace (x 10 to 34 to 70: +19.3 points at year 30, +9.0 at year 100), the schedule's shape (council over proportional: +15.7 at year 30, +4.2 at year 100) and the situation (b against a: -4.0 at year 30, **-19.9** at year 100). The rate level is not monotone (section 5).
- **In b the block does not stay above 0.5 on every cell.** 23 cells are under 0.5 at year 100 (three level-shape-pace combinations at all six rho values, five more at one rho value each), all in situation b and mostly x 10: 12% proportional x 10 b is 23.3% at every rho. **At H = 300 all of them reach a majority (section 9): the year-100 shortfall is a horizon result.**
- **54 cell-seeds failed at each return** (the same ones): proportional shape, situation a, levels 8, 12 and 20%, one seed in each of 54 cells (seed 2 in 36, seed 3 in 18; seed 1 never), `I1 fails: the book's family value is not the class total, or its pension is not the pension balance`. No cell is lost, but 54 of 288 cells rest on two seeds. Diagnosed in section 8: a model bug at flat rates of about 0.3 and above on a pension-only line, logged in `project/agents/friction-log.md`; the 54 cells are labelled "two seeds" in every table.

## 2. The viable region with the block's time measures overlaid

| return % | viable y100 | breach <= 5% y100 | viable y300 | max breach y100 | max breach y300 |
|---|---|---|---|---|---|
| 3.5 | 100% | 100% | 83.3% | 0.03% | 6.97% |
| 4.74 | 100% | 100% | 100% | 0.00% | 0.73% |
| 5.5 | 100% | 100% | 100% | 0.00% | 0.03% |

At 3.5 the 48 cells that are not viable at year 300 have a mean block at year 100 of 68.2% against 74.7% over all cells, and a median first year of line 0.5 of 41.6 against 30.6 over all cells. They are the slow-pace, high-rho cells, mostly at the low levels (5%: 17, 8%: 15, 20%: 9, 12%: 7), where D is large and the fund (return 3.5) cannot carry it; the block is lower there too, but the two are separate: breach is a funding failure, the block a household count. Four time measures by pace and rho (line 0.5, council shape, 8% level, a) are in `tables.md` section 5. At x 34: reached on 100% of paths, first year p10/p50/p90 13/20/43 at every rho, stay p50 32 (37 at rho 0), share of paths that never stay 10% at rho 0 and 1% at rho 1, share of years below 0.27, longest spell below 1 year (3 at rho 0).

## 3. The retired part and the combined-funding condition

- **Completion** (return 4.74): the six complete on every path in a and b (never 0.0 to 0.1%), median year 67 (a) and 69 (b) over the cells. The nine's never-complete share rises with rho: a 0.0, 0.5, 2.3, 5.8, 11.0, 19.6% at rho 0 to 1; b 0.1, 0.2, 0.6, 1.5, 3.3, 6.3%. The nine's median year rises with rho too: a 67, 83, 100, 118, 139, 163; b 69 to 144. The retired part is longer the more of the three it retires; it is not faster.
- **Combined-funding condition** `T + (r - g) L >= D` (share of paths covered, return 4.74): at year 100, 78 to 80% at rho 0 down to 67 to 73% at rho 1; at year 300 76 to 83%. It falls with rho (D rises from 6.8 to 17.1% of GDP at year 100 in a) and rises with the fund return: 62, 74 and 82% at year 100 for 3.5, 4.74, 5.5, and 73, 79, 85% at year 300. The condition is not met on about a quarter of paths at the base even though no cell breaches at year 100: breach (unmet replacement) and the combined-funding condition are different tests, as 436c found.

## 4. The block, benefit size and the materiality cut

Adults, year 100, mean over cells (situation a / b, council shape): rho 0 82.5 / 57.6; rho 0.4 86.6 / 67.6; rho 1 88.4 / 73.0 (proportional: 79.4 / 54.5; 83.2 / 62.6; 84.9 / 66.6). Households and adults are the same to the first decimal (G1). The median gain at year 100 is 1,683 pounds an adult at rho 0, 3,152 at 0.4, 4,782 at 1 (p90 3,098; 8,690; 14,901).

The materiality cut matters far more than the 443c probe suggested. Share of adults who gain more than the cut, year 100, mean over cells: cut 0: 68.5% (rho 0) to 78.2% (rho 1); 100: 66.6 to 76.6; 250: 63.9 to 74.2; 500: 59.9 to 71.1; 1,000: 52.4 to 65.7; 2,500: 20.3 to 53.5. A cut of 1,000 lowers the block by 13.6 points on average and 2,500 by 31.7. The line 0.5 is reached on fewer paths and later with the cut (rho 1: 31 median year on 97% of paths at cut 0, 49 on 82% at 1,000, 56 on 67% at 2,500). rho decides the size of the gains more than whether there is one: at cut 2,500 the block is 20% at rho 0 and 54% at rho 1.

The refunds-floored block (G12): at year 100 it equals the headline to 0.011 points on average (maximum 0.5). In the early years it does not: it is 1.3% against 3.8% at year 10 (every rho), the largest gap in a year is 3.2 points, 19 years differ on average, and the median first year of line 0.5 is 35 floored against 31 headline (the first year differs on 13% of paths). The refund-counting block comes earlier because a refund (a lien turned back) puts a household in the block before its relief exists.

## 5. The open-loop map: which direction moves the block up where it is below 50%

Below 0.5 means: at year 1 every cell (no relief yet); at year 30 most cells (219 of 288 are under 0.5 at year 30 or do not reach it on every path); at year 100 only the 23 cells in b listed in `tables.md` section 8. One step on each axis, all else held (mean change in points, share of cells where it falls):

| step | year 10 | year 30 | year 100 |
|---|---|---|---|
| rho + 0.2 | 0.0 (0%) | +0.4 (0%) | +1.9 (0%) |
| rate level up one (5, 8, 12, 20%) | +1.6 (6%) | **-7.3 (69%)** | +4.1 (35%) |
| pace x up one (10, 34, 70) | +1.9 (0%) | +19.3 (0%) | +9.0 (11%) |
| shape, proportional to council | | +15.7 (4%) | +4.2 (33%) |
| situation a to b | | -4.0 (85%) | -19.9 (99%) |

What the map shows: (1) rho never lowers the block and never moves it before about year 30; where the block is under 0.5 at year 100 (b, x 10, 8 and 12% proportional) rho 0 to 1 moves it by 0 to 1.5 points (8% proportional x 10 b: 41.1 to 42.6; 12% proportional x 10 b: 23.3 at every rho). (2) A faster pace and the council's shape raise it, in almost every cell. (3) A higher rate level **lowers** the block at year 30 in 69% of cells and **raises** it at year 100 in 65%: a higher rate puts a bill on households before the relief reaches them, then pays more relief. At x 34, a, council shape: the block at year 30 is 64, 47, 30, 49% at the four levels (rho 1) and at year 100 91, 90, 94, 95%. The 12% level is the worst at year 30 and not the best at year 100 in the proportional shape (86.5 against 89.1 at 20%, 79.1 at 8%). (4) Situation b (faster growth) lowers it at every horizon. The map says nothing about a rule; it is the open-loop map the council's legitimacy rule is to be designed from.

## 6. The 432c items

- **Sensitivity to the fund return and size.** The return moves the fund at year 100 (p50, % of GDP as the column is named, mean over cells) from 1,275 to 3,461 to 6,465 at rho 0 and 918, 2,629, 5,209 at rho 1: fivefold between 3.5 and 5.5. It moves breach only at year 300 (3.5: 4 cells above 5%) and the covered share by 20 points. It does not move the block (acts on the funding side; the block is shared across returns). The asset base is held at 40 x GDP in every cell, so the sensitivity to the fund's size is **not** measured here (413c's elasticity is the reference).
- **What in 430c's numbers is no longer comparable.** 430c's block counts the legacy arm's one-year, no-death bill; 434c and here count the household arm's cash bill over 14 wealth lines with death phases, here smoothed over the phase spacing (window G / n_phase = 3 years) with the horizon year dropped, as a yearly block rather than a 30-year mean. The 79.93% check reproduces 434c on its own definition; the yearly block at year 100 for rho 1, 12% level, council shape, a, x 34 is 94%, which is a different object from the 79.93% (a 30-year mean bill on the 7.68% cells). 430c's 93.4 and 97.5 pairing figures are not comparable with any figure here.
- **No paper headline.** Nothing here is chosen as one.

## 7. The 14 predictions scored

| # | Prediction | Result | Score |
|---|---|---|---|
| 1 | The block rises with rho; a fall over 10 points in at most 5% of cells | No fall at all in 240 rho steps at year 30 or year 100 | Held (stronger) |
| 2 | 12% level at rho 1: 80 to 86% (a, proportional); 5% level 95 to 98%; the 20% level within 2 points of 12%; not monotone in rho and rate together | rho 1, 12%, proportional, year 100: 73.1, 92.7, 93.6 (a, x 10, 34, 70) and 23.3, 62.3, 75.5 (b); 5% level 52 to 92; 20% level +9.8 points over 12%. Non-monotone in the rate, but as higher at year 100 and lower at year 30 | Wrong in size; non-monotone held in another form |
| 3 | Below 0.5 nowhere in the steady state; only in early years | Held in a (lowest year 100 over a cells is above 0.5); **fails in b: 23 of 288 cells under 0.5 at year 100** | Partly wrong |
| 4 | x 34: first year 10 to 60 (rho >= 0.4); x 10 two to three times later; x 70 within 5 years of x 34 | x 34: 16 to 32 (mean 22): held. x 10: 20 to 48 (mean 29), 1.3 times later: wrong. x 70: 13 to 19 (mean 16), 6 years earlier: just outside | Partly |
| 5 | rho moves T_first by under 10 years | 0.0 years in every cell; rho moves the level and staying, not the time | Held (stronger) |
| 6 | T_stay 0 to 30 years after T_first; never-stay under 10% at rho >= 0.4 at 8, 12% | a: 25.9 years, never-stay 8.5% (max 36.5); **b: 22.1 years, never-stay 33.0% (max 91.7)** | Held in a on average; wrong in b |
| 7 | Viable region at least 90% of cells at 4.74 and 5.5; at 3.5 breach over 5% only at high rho and low level | 100% and 100% at year 100 and 300; at 3.5 no cell over 0.03% at year 100; at year 300 four cells over 5% (rho 1, 5 and 8% levels, x 10); unpaid 0 everywhere | Held |
| 8 | At rho <= 0.4 the retired part completes in every path in b and 90% in a; at rho 1 never-share 14 to 39% (a), under 1% (b); time falls with rho | rho <= 0.4: a 97.7 to 100%, b 99.4 to 99.9%; rho 1: a 19.6%, **b 6.3%**; time **rises** with rho (a 67 to 163) | Partly wrong |
| 9 | b lowers the block by 0 to 4 points; brings T_first forward | b lowers it by 19.9 points at year 100 (range -49.8 to +0.8), 4.0 at year 30; T_first is later in b (39 against 22) | Wrong |
| 10 | Cuts 100, 250: under 1 point; 1,000: 2 to 4; 2,500: 10 to 20 | 1.7, 4.2, 13.6, 31.7 points (maximum 20.6, 40.5, 58.6, 78.3) | Wrong in size, direction held |
| 11 | Floored differs from headline under 1 point in every year once relief is above 0 | At year 100: 0.011 mean (max 0.5): held. Early years: 3.2 points, 19 years differ, T_first 4 years later | Partly |
| 12 | R: block unchanged, breach falls (more at 3.5), viable region widens at 3.5 and not at 4.74 | Block unchanged by construction, not measured here (R lowers D; the relief never reads it, 443c's test; this grid does not recompute the block). Breach at year 300 at 3.5: 0.46, 0.28, 0.11, 0.00% at R 0, 25, 50, 75 (max 3.1 to 0.1); at 4.74 0.01 to 0.00. Viable at year 300 at 3.5 from R 50 on (R 0: some cells over 1%); at 4.74 already viable at R 0 | Held |
| 13 | ONS pairing raises the block by 3 to 8 points at 8% | ONS minus independent at year 100: mean -0.2 points (range -1.4 to +1.7) over the 26 stage 2 cells (section 9); not an 8%-level sample | Wrong |
| 14 | rho = 1 reproduces 443c (79.93%) and 436c's stored base | Check job green at 4.74, 3.5 and 5.5 (162 fields, 0 differ) | Yes |

Held: 1, 5, 7, 12, 14. Partly: 3, 4, 6, 8, 11. Wrong: 2 (size), 9, 10, 13. The wrong ones are findings (the brief). The common cause of 9 and part of 3 and 6 is that the predictions were anchored on a and on 434c's 30-year mean block; situation b at year 100 is a different object, and the 6-path probe of 443c at rho 0.5 was one cell.

## 8. The R arm (a hypothesis, shown as a range)

**Labelled: the behavioural-feedback hypothesis (OA-20261218-06).** R is the percentage by which the required taxes' ramp (410c's wrapper on `replacement.factor`) lowers the demand D; "costless" is accounting (the relief `PHI x inc` never reads R), not an empirical claim that relief reduces support spending. The real mapping from relief to lower support is untested; R is a range, never one value. Run 50472509785 (`arm=rfund`, commit `24048391`): 288 cell-seeds (rho 0.4, 0.8, 1.0; levels 8 and 12%; council shape; x 34; a and b; returns 3.5 and 4.74; R 0, 25, 50, 75), no failures; `rfund.csv` sha256 `8fae2d69...`. Mean over the 36 cell-seeds of each row:

| return | R | D % GDP y100 | breach y300 % (max) | covered y100 / y300 % | nine never % | fund y100 p50 |
|---|---|---|---|---|---|---|
| 3.5 | 0 | 17.5 | 0.46 (3.1) | 49 / 72 | 25.6 | 608 |
| 3.5 | 25 | 16.5 | 0.28 (2.2) | 53 / 71 | 16.0 | 820 |
| 3.5 | 50 | 12.1 | 0.11 (0.8) | 60 / 70 | 7.0 | 1,135 |
| 3.5 | 75 | 6.1 | 0.00 (0.1) | 69 / 70 | 1.2 | 1,490 |
| 4.74 | 0 | 24.0 | 0.01 (0.3) | 67 / 78 | 8.4 | 2,399 |
| 4.74 | 25 | 18.3 | 0.01 (0.1) | 72 / 79 | 3.9 | 2,900 |
| 4.74 | 50 | 12.2 | 0.00 (0.0) | 77 / 80 | 1.0 | 3,402 |
| 4.74 | 75 | 6.1 | 0.00 (0.0) | 81 / 81 | 0.1 | 3,927 |

Breach at year 100 is 0.0 in every row. R falls D roughly in proportion, finishes the nine on nearly every path at R 75 (1.2 and 0.1% never), and lifts the fund and the covered share; it widens the viable region only at 3.5 and year 300. The block is not recomputed in this arm and is unchanged by construction; the test that the relief does not read the factor is 443c's (`test_beneficiary_block.py`); this driver has no separate R-on and R-off block run, so Q8's test is covered there and not repeated here. D at R 0 is the highest here because these are the high-rho cells (0.4, 0.8, 1.0) at the 8 and 12% levels; do not compare these rows with section 3.

## 9. S4: the situation-b gap, the I1 failures and the stage 2 sensitivities

**The cells.** 26 cells chosen by outcome, so their share is not a rate over the grid: the three H = 300 cells (443c named three without listing them; taken as the council shape at the 8% level, rho 0.6, a, at x 10, 34 and 70) and the 23 cells under 0.5 at year 100 in stage 1 (all b; `s2_cells.json`). Three seeds each, 200 paths. Run 50482571863 (`arm=s2`, commit `d220b8d0`); `s2.csv` sha256 `eee86822...`.

**The b gap is not the anchor.** The rate scales are solved on situation a and held in b. Re-solved on b's own receipts (run 50482573654, `arm=ownb`; the 12 cells at x 10 and 34, council and proportional, three levels, rho 0 and 1; `solve_b.json`) the scales are about half (proportional 0.139, 0.245, 0.441 against 0.21, 0.381, 0.799; council 0.661, 1.388, 3.933 against 1.094, 2.808, 35.566, which in a is the receipts peak, 11.6%, and does not reach 12%). Block over the 24 cells, mean: year 30 **26.0% (a-solved) against 35.2% (b-solved)**; year 100 **54.3% against 53.8%**; the same cells in situation a: 29.5% at year 30 and 80.0% at year 100. So the level as receipts raises the block at year 30 by 9 points (above a's 29.5) and leaves year 100 where it was: the 26-point gap at year 100 is not the anchor. Not explained. Ruled out: the scale anchor. Not ruled out and not tested: the growth path itself (b's higher growth changes the bill's size against the relief over the century), the death phases in b, and the horizon (below).

**The H = 100 block is censored; H = 300 changes the picture.** In the 23 b cells under 0.5 at year 100 the line 0.5 is reached on 75% of paths by year 100 and on 100% by year 300; the share of paths that never stay falls from 74.6% to 1.2%; the median first year moves from 59 to 71 (the paths that reach it late) and the median stay year from 93 to 240; the block in the last year is 97.8%. In the three pace cells (a): never stays 5.8% to 0.2%, stay p50 39 to 60, block at year 300 98.6% against 83.5% at year 100. The year-100 block itself moves with the horizon: 39.9% (H = 100) against 45.1% (H = 300) in the 23 cells and 83.5% against 85.7% in the three, the horizon's settlement of liens (295c). The 23 cells' "under 0.5 at year 100" is a horizon result: with a longer walk every one of them reaches a majority, late. A censored measure is read as a lower bound on the block, and the sweep's `never reached` and `never sustained` shares at H = 100 are overstatements for slow cells.

**ONS pairing and threshold raise** (labelled; the HMRC table is not attached, the raise is a lognormal shape with sigma 0.4, 0.6, 0.8 on the UK schedule as data). Block at year 100 against the independent arm, 26 cells: ONS mean -0.2 points (range -1.4 to +1.7; year 30 -0.4); threshold raise +0.23, +0.19, +0.17 points at sigma 0.4, 0.6, 0.8 (range 0 to 0.75). Neither moves the first year or the share that never stays. Prediction 13 (ONS +3 to 8 points at 8%) is wrong on these cells, which are mostly b and mostly not at 8%; the stage 1 grid has no ONS cells at 8% in a.

**The 54 failed cell-seeds are a model bug, not the driver.** One failing cell-seed reproduced locally (rho 1, 8% proportional, x 34, a, return 4.74, seed 20261125, 24 s). The I1 check fails on 1 of 14,000 line-paths: a line holding only a pension (37,750 pounds), every other class zero, family value -1,812 against a class total of -1,784, a gap of about 29 pounds against a tolerance of 1e-7 million. At the same seed a flat rate of 0.30 fails the same way (a pension-only line of 1.2 million pounds, gap about 843 pounds) and 0.25 passes; the 5% level (0.21) never fails. The council schedules charge 4% at such a wealth, so only the flat shape reaches the state. The driver's patch only supplies the rate; the check that fails is the model's lien netting of a pension-only line whose tax exceeds its pension. Per the ruling the model is not fixed in this PR: the cause and the failing input are a bug entry in `project/agents/friction-log.md`, and the 54 cells (proportional, a, levels 8, 12 and 20%) are "two seeds" in every table.

**Explained and fixed by 449c (2026-12-19):** the failing line holds units of 1e8 to 1e13 left by an earlier rescale near zero; their rounding (about 1e-14 of the units' value) is 29 pounds on a line worth 500, and `_check`'s tolerance of 1e-7 million did not allow for it. The lien netting is right (the lien equals the tax the classes could not pay). The check now scales its tolerance with the units' size; a line with ordinary units keeps 1e-7. The model of record does not move (436c base: 162 fields, 0 differ; 443c: 79.93%). The 54 cell-seeds are re-run at the three returns by the 449c workflow (`i1-failed.json`): run 50487083111 read: all 162 cell-seeds (54 at each return) completed with no I1 failure; the tables above keep "two seeds" until the author folds the re-run in.

## 10. What is not covered, and what to look at

- **H = 300 for the block** ran on the 26 stage 2 cells only (section 9); the 288 stage 1 cells are at H = 100 and their never-reached and never-sustained shares are overstated for slow cells.
- **Situation b:** the gap at year 100 (b below a by 20 points) is not the scale anchor (section 9) and is not explained; the horizon explains part of the b cells under 0.5.
- **Pace limit:** rho changes what the pace means for the last three (the nine finish later the larger rho is); the paces map to the six's median years 108, 46, 32 (a, level 8%, council) and the block follows the six.
- **Linked work:** the chamber measures (DR pool, TP bonds) are 445c's; nothing here is repeated.
