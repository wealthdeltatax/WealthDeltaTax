# 538c S1: coarse to fine, levels, thresholds and the backtest on 488c and 489c

**For the author to rule: section 5.** From 488c's and 489c's committed rows (no study run), and a check on 8 paths. `backtest.py` writes `tables.md`; every figure below is from it unless it names another source. These are model results under named scenarios, not forecasts.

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
