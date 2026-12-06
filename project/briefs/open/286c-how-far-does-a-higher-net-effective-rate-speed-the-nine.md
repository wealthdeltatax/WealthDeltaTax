# 286: How far does a higher net effective rate on taxpayers speed the replacement of the nine?

- **Status:** ready
- **Agent:** 5
- **Needs:** 284c, ~282c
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
