# 441c S1: the inventory (read only)

No model change, no run beyond three small measurements. Stops here for the guru.

## 1. The premise needs a ruling: the headline already runs 10 phases, not six

- The household arm, which every headline and run 10 cell uses, runs **10 death phases**: `runner/switches.py:131` `N_PHASE = 10` (149c: "a numerical approximation"), read by `phase_kw(arm)` (`switches.py:166`) and passed into `burden.Tap` and `revenue.run_lines` (`runner.py:368 to 376`). Only the legacy arm keeps the core default of six (`n_phase=6` in `revenue.run_lines`, `burden.line_flows`).
- Measured here: one proactive-council cell (a, x 34) shows `n_phase` 10 in both `Tap` and `run_lines` and 140 lines (14 lines x 10 phases); with `N_PHASE` set to 6, 15 and 30 the lines are 84, 210 and 420.
- So "the six-phase cell reproduces run 10's base to the digit" cannot hold: **the 10-phase cell is run 10's base.** I checked that: run 10's own `work()` on arm C, a, x 10, seed 20261118 (1,000 paths) gives breach 0.7, L at year 100 1,786.2874049195348, six 96, nine 234, never-nine 14.7, equal to the stored `rows_coarse.csv.gz` row to the last digit.
- `model-specs/limitations.md` row "Six death phases ... six phases" and assumptions-ledger wording therefore describe the legacy arm and the convention, not the headline. The sensitivity that matters to the papers is 10 against 6, 15 and 30. Proposal: counts 6, 10 (base), 15, 30; the one-line statement says "the headline uses 10 phases".

## 2. How the phases enter

| where | what |
|---|---|
| `core/revenue.run_lines` (`n_phase`, G = 30) | each line is run in `n_phase` death phases: first deaths at `ceil(i G / n_phase)`, then every G years; weights `weights / n_phase`; phases and paths are one line axis (200c batch). The year's sums are taken per phase and added in phase order |
| household arm death settlement (`runner/arm.py:212, :230`) | a settlement, the heir's tax and the pension lien (N18) fall in the years a phase dies; a new book restarts each phase from opening balances (`arm.py:99`) |
| `core/burden.Tap` / `line_flows` | the per-line flows (net, death, delta) filed per phase: payer shares and the block read them |
| refunds (`core/revenue.py`; `run['refund']`) | refund claims arise on lines of each phase; the waterfall sees only the year's sum, so the phases act as a lumpiness of the year-by-year receipts and refunds (the 149c swing) |
| the fund, council and replacement | do not know the phase count: they read the year's M1a, M1b, refunds and claims. A phase count changes them only through those series |
| `core/declare` (428c blocks) | `blocks(d, n_phase, L)`: off in the headline |

What changes with the count: the death years (6: 5, 10 ... 30; 10: 3, 6 ... 30; 15: 2, 4 ... 30; 30: every year), the number of settlement lumps per generation, and the line count (x 1, 1.67, 2.5, 5 against the household arm's 10 phases: 0.6, 1, 1.5, 3). 149c: M1a swing 11.1, 6.7, 4.6, 1.0 points of GDP at 6, 10, 15, 30.

## 3. Is the phase count a setting?

Not a lever. It is the module constant `switches.N_PHASE`, read inside `phase_kw` at each call. Patching it in the driver (`sw.N_PHASE = n`, as 433c patched `pension_gain_lien`) reaches the kernel (lines 84, 140, 210, 420 above) and the results move (below). So **no model change is needed**; a labelled lever `death_phases` (default 10 household, 6 legacy) would be the alternative if the guru wants the count to be a recorded setting (small: `levers.json`, register, one test). Proposal: the driver patch, default untouched.

## 4. What I measured (100 paths, 300 years, a, x 34, proactive lag 1, lien on, seed 20261118, no other change)

| phases | wall s | peak MB | lines | fund y100 (% GDP) | six / nine median | breach 300 | M1a years 5 to 60, sd of the path mean (pp GDP) |
|---|---|---|---|---|---|---|---|
| 6 | 2.1 | 255 | 84 | 258 | 37 / 182 | 0.0 | 4.85 |
| 10 (base) | 3.1 | 370 | 140 | 243 | 36 / 186 | 0.0 | 3.32 |
| 15 | 4.6 | 457 | 210 | 253 | 35 / 189 | 0.0 | 2.39 |
| 30 | 10.3 | 750 | 420 | 247 | 35 / 187 | 0.0 | 0.44 |

The lumpiness (sd) falls steeply with the count, as 149c found; at 100 paths the headline moves by a few points of the fund and a few years of the nine. That is sampling-sized here: S2 measures it on 1,000 paths and three seeds.

## 5. Outputs to read (all exist; nothing new in the model)

- Run 10's row (the C arm, one row per cell and seed): breach (`fail_pct`, `fail100_pct`), six and nine (p10, p50, p90, never share, kept and replaced shares at years 100, 200, 300), fund (% GDP and % asset base at years 100, 200, 300, p10 to p90), `unpaid_refund_paths_pct`, `backstop_paths_pct`, reversals, `levy_pct_gdp_y91_100`, `wdt_pct_gdp_y91_100`, **the combined funding condition** (`cf_T0`, `cf_T1`, `cf_D`, `cf_F`, `cf_p1_breakeven_F` in five windows), payer shares by decile (`payers_d1..d10`, taken at x 10, 30, 100).
- Added in S2 per path and year from the raw run: annual M1a, M1b, refund, death tax, heir and the lien flows from `raw.run` (`tax`, `refund`, `death_tax`, `heir`, `ledger`), as medians and the year-to-year swing (the 149c measure) on the headline, so receipts and refunds by year are shown beside the headline.
- The pension-lien settlement: the written-off and outstanding lien (433c: the lien stock reaches 28.7% GDP a, 61.6% b by year 100) read from the ledger per phase count.
- The majority block at the 8% target: `results/434c-ldw-household/run.py` (434c): `PHASES = 10` there is a module constant and the walk's arrays are shaped by it; patching `PHASES` together with `N_PHASE` carries the 6, 15 and 30 cases; its walk costs 0.67 s for 200 paths and 31 years at 10 phases (about 3.3 s at 30), and one target solve is a few tens of walks: minutes.

## 6. The grid and its cost

Paired: the same 1,000 paths and seeds (20261118, 20261125, 20261201) for every count.

| axis | values |
|---|---|
| phases | 6, 10, 15, 30 |
| situation | a, b |
| pace x | 10 and 30 (run 10's grid has no 34: see question 2) |
| seeds | 3 |
| arm | C (proactive council lag 1, lien on, net), as run 10 |

= 48 runs, 1,000 paths, 300 years. Cost at run 10's 58 s a C cell-seed (including its payer extract at x 10 and 30), scaled by the measured wall ratios (0.68, 1, 1.5, 3.3): about 39, 58, 87, 193 s, 12 cell-seeds x 377 s = **75 core-minutes**. Memory scales with the lines: 750 MB a 100 paths at 30 phases is about 7.5 GB a 1,000-path run (370 MB, 3.7 GB at 10). One workflow, two parts: part 0 the 30-phase runs (12) on one worker, about 40 minutes; part 1 the 6, 10, 15 runs (36) on four workers, about 10 minutes. The block: 4 counts x 2 situations x 2 shapes (council_logistic cap 1.0, proportional) at the 8% target, minutes. `[dry]` first times the 30-phase run and its memory, then `[run]`. No risk to 16 GB runners at one worker per 30-phase run; an out-of-memory would show in the dry.

## 7. Questions for the guru (S2 waits)

1. **Baseline.** Accept that the headline is 10 phases, the comparison 6, 15, 30, and the acceptance line read as "the 10-phase cell reproduces run 10's base to the digit" (verified for one cell)? The limitations and ledger rows say six: a later edit for the guru.
2. **Paces.** x 10 and 34, as the brief says, or x 10 and 30 (run 10 has no x 34 cell, so the reproduction would not be to the digit at 34; 433c and 431c use 34)? Proposal: x 10 and 30.
3. **The count as a driver patch** (default untouched), or a labelled lever `death_phases`?
4. **The block** at the 8% target: council_logistic (cap 1.0) and proportional, a and b, on 200 paths as 434c; confirm.
5. **The verdict rule.** To say "stands" or "moves by X", fix now what counts as inside the noise. Proposal: the headline range across phase counts is compared with the seed range of the 10-phase cell; "stands" if each headline's range across counts is within 1.5 times its seed range (breach and never shares in points, six and nine in years, fund as a ratio); otherwise the report states the range as the effect.
