# 487c: the council design, Run 3, add one and leave one out

Run 51332123520 (commit 99c57dc7), 48 of 48 jobs, 254 cells, none failed, no unsettled paths. Driver `run.py` on 484c's `engine.py` and 486c's `run.py`, both unchanged. 1,000 paths, 300 years, one seed (20261118). Full tables: `tables.md` (A levels, B differences, C actions, D probes, E checks); data `rows.csv`, `series.csv`, `manifest.json`.

## In short

- **The target does most of the work.** It takes 34 to 38 points off unfinished paths in the seven *a* scenarios (pace-only baseline) and multiplies the year-100 fund. Light's full stack without it leaves 75 to 100 points more unfinished.
- **Release is what makes Fast fast, and what makes most of its shortfall.** It brings the median retirement year forward by about 57 to 81 years, for a smaller fund and more shortfall.
- **The levy trades shortfall for fund; the rate does little for completion; the threshold is harmful for Light without a target** and mildly slows Fast in the full stack.
- **Of the six expected interactions, one shows mildly (release x lag), one partly (lower rates x target, in Light only), four do not show.**

## What each instrument adds or costs

A difference is the arm with the instrument less the arm without it. "Alone": added to the pace-only baseline. "In full": the full stack less the stack without it. Ranges are over the seven *a* scenarios; *b* is one cell.

| instrument | alone | in the full stack |
|---|---|---|
| G target (T2) | unfinished -38 to -34; fund y100 +354 to +1787% of GDP (b +2653) | only with C, below |
| G with C dropped as well | | Fast: unfinished -57 to -38, short -16 to +0.5, tier 2 -8 to -0.1. Light: unfinished -97 to -75 (b -100) |
| C release (Fast; on top of G) | unfinished -19 to -1; median year -68 to -81 (b -56) on W0, W5, X5; fund -964 to 0 (b -1873) | short >0.5% +0.8 to +3.7 points (b +2.6); median year -57 to -59 (b -48); fund -538 to -4 |
| L levy | short +0.4 to +8.2 | Fast: short +0.7 to +4.1, fund +157 to +530 (b +811), net tax about 0. Light: fund +131 to +337, median year 9 to 13 sooner on W5 and X5 |
| R rate, both ways | short +0.1 to +3.7 Fast, +0.6 to +9.9 Light; completion barely moves | Fast: short +0.6 to +4.2. Net tax y91-100 0 to -0.8 (b -2.6). Tier 1 -3.8 to -0.4 |
| H threshold | Fast: tier 2 up to +5.2, short up to +6.4. Light: unfinished +34 to +62 (b +100), net tax -1.5 to -2.9 (b -6.9) | Fast: median year +2 to +6, fund -238 to -44, net tax +0.2 to +0.6 (b +1.4) |

Light never releases (`model/model_v3/core/council_policy.py:143`), so C is nothing to it: 8 of 8 scenarios identical with and without.

**Actions.** With no target the pace turns often (W0-a: 49 changes, 28 reversals a path in 300 years; with G, 7 and 4). The full stack on W0-a, Fast: levy 16 changes (2 reversals), pace 11 (7), rate 13 (2), threshold 14 (0), 1.3 release years.

**Gate arm** (431c, on the pace-only baseline). Against pace only it cuts unfinished from 38 to 30% on W0-a, not at all on W5 (51 to 53%) or X5 (65%), and leaves shortfall above 0.5% at 0.0. It is shut 51 to 72 years a path on W0-a and W5. It does less for completion than G (0.9, 18 and 28% unfinished).

## The six expected interactions (design.md section 4)

| expected | appears? | evidence (`tables.md` D unless said) |
|---|---|---|
| synchronised windows x large x | No, on W5 | W5 raises tier 1 by about 5.5 points at x_max 5, 10 and 30 alike; shortfall differs by 1 point at most. A large x_max *lowers* Fast's shortfall (22% at 5, 1% at 30). W4 was not run at the three x_max. |
| release x reserve floor s | No | Floor 6 to 3 raises tier 1 a lot (30 to 62% on W0-a) with or without C. The release's own effect moves by 2 points at most. |
| release x lag | Mildly, in W0 | Shortfall caused by release (full less no-C), lags 1, 2, 3: 3.7, 4.3, 5.0 points on W0-a; 2.6, 2.8, 2.8 on W0-b; 0.5, 0.4, 0.9 on W2. |
| lower rates x target | Partly, Light only | Rate instrument, median year, without and with target: Light +19 and +6 on W0-a, +12 and +4 on W0-b. Fast moves 2 years at most. On *b*, z at year 100 is lower with R (Fast 2.5 against 3.0). "Without" and "with" differ in more than the target (the other instruments too). |
| threshold x rates | No | Rate changes and reversals match with and without H to 0.1 a path, threshold changes match with and without R, threshold never reverses (rows: `full`, `full-R`, `full-H`). |
| levy x foreign share | No | I-D7j 41.2 to 46.3 moves the levy's effect on shortfall by under 1 point and on the fund by under 35% of GDP. The register's high is the only side: its low equals the central. |

## Read with care

- **One seed, one *b* scenario.** Seven of the eight are *a*; do not read an interaction in *b* from its one cell as general.
- **Release cannot be left out or added alone as design.md lists it:** it needs the target (`model/model_v3/core/council_policy.py:51`). C is added on top of G ("P+GC" against "P+G"), and leaving G out drops C too ("full-GC").
- **`release_changes` reads 0 in this run**, which predates 493c: the record then did not count `release_cut` (`model/model_v3/core/council_policy.py:169`). The driver counts `release_years` instead (`results/487c-stack/run.py:105`). 493c, merged since, records it.

## Method and departures

- **Settings.** 486c's centre settings by class; the arms are `run.py:25`, the cell `run.py:29-38`.
- **Gate arm:** `sustain_gate on` on 456c's `break_even` envelope (`run.py:26`). The other basis takes the median GDP growth of the whole run, which looks ahead (`model/model_v3/core/architecture.py:66`).
- **Cells:** 192 stack, 16 gate and 46 probe (design.md planned 192).
- **Reserve floor:** the arm already carries run 10's s = 6 (I-D8f), so the probe lowers it to 3.
- **Time:** `--plan` said 17.6 runner-hours at 250 s a cell; design.md said about 32 for 192 cells, the brief about 37.
- **Stepping:** every cell with a walk-side instrument records `stepped` (`run.py:105`); the rest record `none`.
- **Reproduction:** the Fast pace-only arm equals 485c's baseline row in all 8 scenarios at the same seed, in every column compared but `rate_floor`, a setting that is inert without the rate instrument.
