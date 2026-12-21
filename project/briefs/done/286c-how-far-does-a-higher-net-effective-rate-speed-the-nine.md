# 286: How far does a higher net effective rate on taxpayers speed the replacement of the nine?

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** which point on the curve the author takes as the headline rate (read the report, then choose)
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 260c (done), 268c (done), 277c (done), 284c
- **Read:** `results/nine-taxes/report.md` (steps 3 and 4, the M2 cap and the relaxed-cap sweep) and `tables.md`; `results/council-scenario/report.md` and `run.py`; `results/phase-two-pace/report.md` (277c); `model-specs/outputs.yml` (M2, M2b, `m2_cap_pct_per_year`); `levers.json` (schedule axes: tau_0, tau_m, k_ln, ratio); 284c's change report

## Goal
The author reads 268c's median payer at 0.29 to 0.44% of wealth a year as room to tax more, against proposals of up to 2%. The mean wealth-tax equivalent in 268c is already 1.45 to 1.82% (income-tax equivalent 15 to 20% of payer income); 260c relaxed the 2% cap and no answer moved, because replacement was held back by political failure at a fast pace, not by the cap. This brief draws the curve the author needs: completion time of the nine, and its never-share, against the mean and median net effective rate, at 75% political success.

## Design
Expect the credited-levy curve to sit well below the constant-levy one: 284c's magnitude check puts the credited net levy near 0.24% of GDP against 2.82%, and 268c's no-levy side run had 44.1% success in (a). Report both curves; do not drop the credited one where no cell passes.
Analysis only: nothing under `model/`. Driver `results/effective-rate-frontier/run.py`; the 268c council, both situations, with the credited levy at central (284c) and, for comparison, the constant 2.82% levy.
1. **Rate axis.** Scale the schedule (260c's sweep, `lam` as in 259c) to reach a mean wealth-tax equivalent M2 of 1.0, 1.5, 2.0, 3.0, 4.0 and 5.0% of wealth in the short window, holding the shape (tau_m 0.9, k_ln 1, ratio 0.5) and also at ratio 0.25 and 1.0. Report the median payer's net rate, M2b, and M2 by wealth band (D8 to D10) at each point, so the incidence is visible.
2. **Pace axis.** For each rate, the pace x on 268c's grid and phase two at the parallel pace (277c) and at m of 0.5 and 1.0. Report, per cell, success (Wilson interval), fund failure, years to replace the six and the nine, never-share. Method: 200 paths to find the cells near the 75% line, then 1,000 paths by three seeds at the three nearest each boundary.
3. **Curve.** For each rate level and situation: the fastest nine-completion (median years and never-share) among cells with success at least 75%; or "none" where no cell reaches 75%, with the best success. Say where the curve flattens and what binds there (political failure, fund failure, the six, phase two), reading it from the tables, not assuming it.
4. **A reading line for the author.** The first rate at which the nine complete within 50, 75 and 100 years at 75% success, per situation, and what that rate asks of D8 to D10 and of the median payer.
5. Not splittable: one driver, one curve; run in blocks of rate levels.

## Touches
`results/effective-rate-frontier/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/` (the study and read callers for this driver, from the 268c caller), `project/agents/friction-log.md`. Not `model/`.

## Stages and session budget
- S1: driver, tables and caller, with the neutral check as the first case; dispatch the 200-path stage over all rate levels; push. Checkpoint: the run id.
- S2: read it (stop if the neutral check fails); dispatch the 1,000-path by three seeds run at the cells nearest the 75% line; push. Checkpoint: the cells and the run id.
- S3: read it; the curve, the reading line, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The neutral check: the 1.5% point at the 217c shape and 268c's pace reproduces 268c's success and fund failure for the same paths, else stop and report.
- Both situations, five rate levels, three paces; every cell has its run id, brief and commit.
- The curve and the reading line exist; where no cell passes 75%, that is stated with the best success, not omitted.
- Studies start by dispatch; nobody waits.

## Out of scope
Choosing the rate; changing the 2% cap constant (260c: it does not bind); a different retirement order (266c, 276c); the levy design (284c, 285c); the welfare comparison (281c).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

### Progress block (agent 4, 2026-12-06)
- **Done (S1 code):** `results/effective-rate-frontier/run.py` (stages `checks`, `calib`, `grid`, `all`), `tables.py`, caller `.github/workflows/effective-rate-frontier.yml` (branch `code/286-*`, push with `[run]`). Nothing was run by hand (`AGENTS.md` Tests); the code is checked by syntax only.
- **Next:** S1 run (dispatch), then S2: read it, write the 1,000-path three-seed stage into `run.py` from `stage2_cells.json`, dispatch it; S3: curve, reading line, report.
- **Decisions (do not redo):** rate scaled by `tau_0` only (260c: `tau_m` 0.9, `k_ln` 1 held), calibrated per situation and ratio to the mean short-window M2 on 200 paths at x 10, tolerance 1%; the credited levy stays at tau 4% (not scaled with the rate), the constant 2.82% only at ratio 0.5; ratios 0.25 and 1.0 with the credited levy only; phase two at the parallel pace (I-D8p 0.1 / 6, 277c's asc-matched), m 0.5 and m 1.0; x on 268c's grid (5 to 100); scenario none only. Six rate levels are run (the Design lists 1.0, 1.5, 2.0, 3.0, 4.0, 5.0; the acceptance line says five).
- **Neutral check:** lam 1 (the 217c schedule, constant 2.82% levy) on 1,000 paths at 268c's x (a 23.7, b 49.4) against `results/council-scenario/stats_side.csv` (political failure 0.236 and 0.193, fund failure 0.002 and 0), within 6e-4; the run stops on a miss. The brief's "1.5% point" is the lam 1 schedule itself: 268c's M2 of 1.45 to 1.82 is not 1.5 exactly, so the calibrated 1.5 point is a separate cell.
- **Gotchas:** the credited levy enters through a stand-in for `council_two.R` (`replace(ctx, levy={'tau': 0.04})`), the phase-two rows through a stand-in for `council_two.fs` (277c); `ratio` 0.1 is unbuildable (260c), a failed calibration or cell is a recorded row, not a crash.
- **Not run:** everything (study on Actions only). **State:** stage 1 pushed; the S1 study is dispatched by the `[run]` commit that follows (run id in the next line).
- **S1 run:** study 47646448617 (code 286c effective-rate-frontier study, branch `code/286-effective-rate-frontier`, commit 17081e9), started, not read. The skipped run 47646436923 is the earlier push without the trigger. Expected about 1 hour (neutral check, calibration of 36 rate points, 1,296 cells at 200 paths). **Resume:** read it with `gh run view 47646448617 --log > run.log` then `python -I project/tools/decode_read.py run.log outdir` (checks, `calib.json`, `tables.md`, `stage2_cells.json`, `cells.csv` are printed); stop if `checks.json` shows a miss; then S2.
- **S1 run read (agent 4, 2026-12-06):** 47646448617 green. Neutral check passed exactly (a 0.236 / 0.002, b 0.193 / 0.0; credited levy net 0.1442% of GDP). But the rate axis was wrong: scaling `tau_0` alone cannot set M2 (not monotone, floor near 1.3, nothing buildable at 5.0 in situation a; `results/effective-rate-frontier/s1-tau0-route/`). **Supersedes the Decisions line above on the rate:** the whole schedule is now multiplied by `lam` (259c: T = lam x tau(W / W_min) G) through `council_two.core`'s `mu`, constant over years and paths, shape held (tau_0 0.04, tau_m 0.9, k_ln 1). `lam` above 1.11 puts the top marginal rate above 100% of the gain (the 249c cap), which the brief's 3 to 5% targets need (lam about 2 to 3.3); read the high points with that in view. A new check: `mu` of ones equals no `mu`. Rerun, because the rate route changed (a result in doubt).
- **S1 rerun read (code, 2026-12-06):** 47648930696 (commit 320b221) green, 432 cells, 0 errors, wall 527 s. Neutral check passed exactly (a 0.236 / 0.002, b 0.193 / 0.0); `mu` of ones changes nothing; credited levy net 0.1442% of GDP (284c: 0.144). **Finding for the author:** the rate levels M2 2.0, 3.0, 4.0 and 5.0% are unbuildable by the `lam` route in both situations and at every ratio (I1 fails above lam about 1.11, the 249c top-rate cap); only M2 1.0 and 1.5 have cells. So "five rate levels" is not met by this construction; the question beyond about 1.5 to 1.8% M2 needs another construction or a ruling. Stage 1 boundaries (provisional, 200 paths): situation a credited, success 75% only near x 10; situation b credited, nine in 45 to 61 years at x 15 to 20 (M2 1.5, m 0.5 and 1.0).
- **S2 (code):** `run.py stage2` reads `results/effective-rate-frontier/stage2_cells.json` (48 cell sets from stage 1, the three x nearest each boundary, lam as calibrated) and runs 1,000 paths by seeds 20261118, 20261119 and 20261120; `tables2.py` pools them. Caller job `stage2` runs on `[run2]` in the head commit message.
- **S2 run:** study 47653560751 (stage2 job, branch `code/286-effective-rate-frontier`, commit e228a25), started, not read. 144 cells by 3 seeds = 432 runs at 1,000 paths. **Resume (S3):** `gh run view 47653560751 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir` (`grid2.json`, `cells2.csv`, `tables2.md` are printed); then the curve and reading line from `cells2.csv`, report, change report, pull request.
- **S2 run read (code, 2026-12-06):** 47653560751 green, 432 runs, 0 errors, wall 1,888 s. Data in `results/effective-rate-frontier/stage2-run47653560751/`; curve and reading line by `curve.py`; `report.md`.

### Change report
```
Change report
- Task: 286c, how far does a higher net effective rate on taxpayers speed the replacement of the nine?
- Files changed: results/effective-rate-frontier/{run.py (stages checks, calib, grid, all, stage2; rate by lam through mu), tables.py, tables2.py, curve.py, stage2_cells.json, report.md, stage1-run47648930696/, stage2-run47653560751/, s1-tau0-route/}; .github/workflows/effective-rate-frontier.yml (study job on [run], stage2 job on [run2]); this brief; project/agents/friction-log.md. Nothing under model/.
- What is different now: the curve and reading line exist for M2 1.0 and 1.5% of wealth a year in both situations, both levies, three phase-two paces. Situation b finishes the nine in 39 to 45 years (credited levy) at 75% success; situation a does not finish them for 75% of paths within 100 years under the credited levy (best success 0.886 to 0.870, nine median 82 yr, 35% never finish); with the constant levy 63 to 69 yr. The rate buys pace slowly: +0.5 points of M2 moves the 75% boundary about 1.5 to 2 units of x and shortens the nine by about 6 years in (b), none in (a).
- New or changed interfaces: run.py stage2 (caller job stage2, [run2]); tables2.py; curve.py.
- Acceptance criteria: neutral check reproduces 268c (a 0.236 / 0.002, b 0.193 / 0.0, exact): met. Both situations, five rate levels, three paces, every cell with run id, brief and commit: NOT MET on rate levels: only M2 1.0 and 1.5 are buildable (I1 fails above lam about 1.11, M2 2.0 to 5.0); both situations and three paces met; cells carry run ids in the artifacts and the record files. Curve and reading line exist, with "none" and best success stated: met. Studies started by dispatch, nobody waited: met.
- Deviations from the brief: the rate axis is a multiplier on the whole schedule (lam), not tau_0 alone (the tau_0 route could not set M2; s1-tau0-route/); five rate levels not reached (above); the credited levy at the central tau 4% and not scaled; the constant levy at ratio 0.5 only; stage 2 only at the three x nearest each stage-1 boundary, as the brief says.
- Risks / follow-ups: the question above M2 1.5 is open and needs another construction or a ruling; a boundary between grid points may differ; years are means of per-seed medians; fund failure with the credited levy is 22 to 25% in (a) at the passing cells (not in the 75% line).
- Instruction friction: one entry (the brief lists six rate levels and accepts five, and levels above the cap cannot be built).
- Verification: check_agent_docs.py and build_lane_plan.py --check run locally, no output of concern; study runs: stage 1 47648930696 (green, read), stage 2 47653560751 (green, read). Standard checks on the pull request: started, not read. Study first run's artifact sha256 in the run summaries; later commits (report, curve.py, data copies) have no effect on the run.
- Overview sections likely needing an update: the headline-rate question; the replacement-pace section.
- Commit / branch: code/286-effective-rate-frontier; PR below.
```
