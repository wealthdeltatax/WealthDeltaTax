# 538c S1: coarse to fine, levels, thresholds and the backtest on 488c and 489c

**S1 below; section 5 was ruled (option B, `project/decisions.md`, 2026-12-28). The 508c backtest is section 7.** From 488c's and 489c's committed rows (no study run), and a check on 8 paths. `backtest.py` writes `tables.md`; every figure below is from it unless it names another source. These are model results under named scenarios, not forecasts.

## Result
- **The conclusions are cheap, the frontier figures are not.** One seed gives the same recommended policy, the same worst five and the same most-short scenario as three, whichever seed is used (37% of the full cost). Matching every frontier figure takes 87 to 90%.
- **The best saving that still looks after the frontier is about 40 to 46%** (option B): 5 of the 7 columns exact; tier 2 off by up to 0.13 point and the short share by up to 0.5 point.
- **"Refine any rare outcome" saves only 4 to 7%.** 92 of 111 cells have some path short by over 0.5% of GDP and 13 have a tier 2 path.
- **Why.** The seed spread is as large as the gaps between scenarios near the worst, so any margin around a worst takes in most cells.

## 1. A smaller run cannot be built up
A seed draws 10,000 paths and a job takes a slice of them, so the paths of a small run are inside a larger one. **The results are not.** The council reads the median return and median GDP growth of the year over the paths of its own run (`model/model_v3/core/council_policy.py:86-87`, target T2, used by all three policies), so a path's record depends on which other paths ran beside it. `additive.py`, one 488c cell on 8 paths against 4 and 4: 14 and 15 of 30 per-path columns differ in the two cells tried; with the two medians held constant, 0 differ.

So 250-path blocks would not add up to a 1,000-path run, and a 250-path screen would have to be run again. **The smallest unit that can be kept and added to is one seed of 1,000 paths**, run as today. It also means a one-seed screen is backtested exactly from the rows already committed. That the medians move the rule at all is a model question (`project/brief-suggestions.md`); nothing is changed here.

## 2. Levels (each adds to the one before; nothing is run twice)
| level | paths | seeds | scenarios | arms, policies, lever values |
|---|---|---|---|---|
| L1 screen | 1,000 | 1 (20261118) | all | all |
| L2 refine | 1,000 | +2 (488c's) | the cells the rule picks | the cells the rule picks |
| L3 tails | 1,000 | +7 (489c's) | each arm's worst six | recommended policy |

Always at L2: the central cells (W0, return 4.74, situations a and b). No scenario or lever value is dropped at L1. "Seeds that disagree" cannot be seen on one seed; it is covered by L3, which always runs all ten.

## 3. Backtest on 488c (full run 333 cell-seeds; ranges over the three screen seeds)
| | A conclusions | B chase the worst | C frontier exact |
|---|---|---|---|
| rule after the screen | centrals only | centrals and tier 2 cells; then any cell that reaches a worst, until none is left | as B, and short share within 1.5 points of the worst |
| cell-seeds | 123 (37%) | 179 to 201 (54 to 60%) | 291 to 299 (87 to 90%) |
| runner-hours, at 488c's 12.8 for 333 (*est.*) | 4.7 | 6.9 to 7.7 | 11.2 to 11.5 |
| rounds (runs one after another) | 2 | 4 | 3 to 4 |
| worst five, most-short scenario | found | found | found |
| frontier values that differ (of 42) | 26 to 27 | 1 to 3 | 0 |
| largest frontier error: tier 2 / short, points | 0.17 / 0.87 | 0.13 / 0.50 | 0 / 0 |
| unfinished, points; retired P50, years | 1.3; 7 | 0; 0 | 0; 0 |
| policy order on the frontier, pairs changed (of 42) | 6 to 9 | 0 to 5 | 0 |
| cells with a tier 2 path left unrefined (of 13 with one) | 13 | 4 to 8 | 1 to 5 |

Rounds count the screen. B and C were shaped on these rows, so their figures here are the best case; 508c is the first fair test.

**What is missed under every option.**
- One cell, not refined, can be off by up to 6 years at the retirement median and 1.6 points in the short share (B and C).
- 488c's per-scenario statement "the band's median year is within one year of Fast" fails in up to 5 (B) or 7 (C) more scenarios of 37 on a single seed, and "unfinished within 0.1 point" in up to 3 or 8. These margins are smaller than the noise of one seed. "The band is never short more than Fast" and "Light-75 is slower everywhere" hold under all three.
- The orderings that flip under A and B are between policies within 0.2 point of each other.
- Fixed thresholds do worse for their cost: short 2% and unfinished 10% takes 72 to 75% and still misses (`tables.md`).

## 4. Tails (489c): no early stop
At three seeds X5-y30-a had 0 tier 2 paths in 3,000; at ten it had 4 in 10,000, all in two of the seven new seeds. No rule read from the first three seeds would have asked for more. **Keep all ten seeds for every tail cell, and take the worst six from every arm** (their union), not from the area arm alone as 508c's driver does. This costs more than 508c's tails: each scenario in the union beyond six adds 7 cell-seeds an arm.

## 5. For the author to rule, before the 508c rows are read
1. **Which option for the core cells.** Recommended: **B**, with the tails of section 4 carrying the safety figures. A if only the choice among policies and arms matters; C if every published frontier figure must equal a full run's, at a saving of about one tenth.
2. **When a lever "moves the result"** (508c's one-at-a-time cells; no 488c data can test this, so these are judgement). Against its arm's central, both scenarios pooled: tier 2 by 0.1 point, short share 0.5, unfinished 1 point, retired P50 5 years, or fund at year 100 by 200% of GDP. Screen each variant on seed 20261118 against the central on the same seed; refine it if any difference reaches half of these. Same-seed differences between policies move across seeds by up to about these amounts (`tables.md`), so a lever just under half can still be missed.
3. **The tail union** of section 4: accept the extra cost?

## 6. Reuse of stored runs (for S2's driver)
A stored cell-seed is reused only on an exact match of: the cell's definition, seed, paths, horizon, `levers.json`, the pack, the register, the code under `model/` and the drivers it loads. A finer rule ("this source only touches these cells") is not safe to claim without a per-cell record of what was read, which the model does not keep. So a changed assumption reruns everything it can reach, at L1 first.

## Not done, S2
The 508c backtest (its rows are not read; its driver and plan were, for its cells), the driver and its smallest case. Levels and thresholds here apply to 508c only after the author's ruling.

## 7. S2: the backtest on 508c, rules unchanged
From 508c's rows (runs 52724716294 and 52763818349, commits 7e976abb and dbfea4ee; no new run). `backtest508.py` writes `tables508.md`; figures are from it unless marked. Model results under named scenarios, not forecasts. The ruled screen seed is 20261118; the other two seeds are shown as a test of luck.

### Verdict
**The method does not fully pass.** It keeps the recommended policy, the tail scenarios and the levers that move the result. On the ruled seed it gets two conclusions wrong by a narrow margin:
- **Area arm, most-short scenario:** it names X2-y30-a, the full run names X1-1929-y5-a.
- **End-point arm, worst five:** it leaves out X2-y30-a. That scenario is still in the tail union, so it would still get ten seeds.

It saves about 40% of 508c's runner time: **28.9 to 30.1 runner-hours against 49.3** (*est.*, at 508c's seconds per cell-seed), 767 to 795 cell-seeds against 1,301. It saves no wall time: the core needs three or four runs one after another.

### Against the full run
| conclusion | ruled seed 20261118 | other two seeds |
|---|---|---|
| recommendation (band at 40 to 80 keeps Fast T2 from shortfalls) | holds | holds |
| policy order on the frontier, pairs changed of 42 per arm | 0 to 3 | 0 to 5 |
| order of the arms, pairs changed of 126 | 5 | 4 and 8 |
| worst five scenarios, per arm | control and area found; end-point 4 of 5 | area 4 of 5 on both; end-point 4 of 5 on one |
| most-short scenario, per arm | area wrong | end-point wrong on one |
| tail union (8 scenarios, three arms) | all found | 6 and 7 of the 8 |
| levers that move the result (2) | both refined, none missed | both refined, none missed |

- **Frontier figures:** unfinished, retirement years and the fund at year 100 are exact on every seed. The largest errors are 0.13 point in tier 2 and 0.5 point in the short share (all three seeds).
- **Arm order:** every pair that changes is in tier 2 or the short share, and the full run's gap there is at most 0.2 point.
- **Fund failure** (a column 508c added, so no rule covers it): the frontier figure is off by up to 0.17 point.
- **The tail union matters.** On seed 20261125 it drops W0-a-r5.5-l1, which holds the end-point arm's bound on the short share (21 paths of 10,000; next, X2-y30-a, 14).

### Levers
Only two of the 34 variants move the result under the ruled thresholds: the two levy cells, both on the retirement year. The screen refines 3 to 7 variants and misses neither.

**The ruled thresholds do not include receipts, which is how 508c's report ranks the levers.** All Route B bills as liens (-0.90 point of GDP, years 1 to 30), tau_0 5.5% (+0.69), double declarations (+0.58 to +0.70) and Route D annual (-0.56) are large there; only the tau_0 and some double-declaration cells are refined, for other reasons. Little is lost in the figures: an unrefined variant's screen difference in receipts is within 0.007 point of the three-seed one. Tier 1 is not in the rules either (largest screen error 0.7 point).

### Tails
- **The ruled union has one scenario 508c did not run:** res3-a-r5.5, from the control arm's worst six. It has no ten-seed rows in any arm.
- Control's core rows equal 488c's, so 489c's ten-seed rows can stand for control where it ran the scenario. It did not run W0-a-r5.5-l1, X4-1929-y30-a or res3-a-r5.5.
- **Ten seeds still matter.** X5-y30-a (area) had no short or tier 2 path in 3,000 at three seeds and 3 in 10,000 at ten.

### What the saving is worth
508c's full run cost 49.3 runner-hours (42 core, 9 central and 7 tail jobs), against the 225 planned before the speedups. The rules would have saved about 20 runner-hours and would have needed the reading above to be trusted. **Recommendation: run the next rerun in full, and build no driver.** Use coarse to fine only if a rerun grows well past this size. For the author to rule; nothing is changed by this brief.

### Store
Section 6 stands: a stored cell-seed is reused only on an exact match of its code, pack, register, levers and drivers. 508c's rows were made at two commits, and no per-cell record of what a cell read exists.

