# 397: The control authority of the tax schedule: tau_0, tau_m, k_ln, the curve family and the threshold

- **Status:** underway; S1 merged (PR 179); S2 started
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 294c (the schedule levers and the stored solves); 259c (`lam`); 286c (the effective-rate frontier); 249c (the 100% cap); 385c (the threshold grid, merged)
- **Read:** `model/model_v3/core/schedule.py`; `model/model_v3/levers.json` (axes); `model-specs/lever-register.md` (policy section); `results/effective-rate-frontier/report.md`; `results/rate-trace/report.md`; `results/threshold-grid/report.md`; `results/headline/run.py` (the skipped schedule levers, lines about 143 to 145)

## Goal
The author wants to see how much control the model gives over the take: tau_0 (the rate at the threshold), tau_m (the ceiling), k_ln (the steepness on the log scale), the shape of the curve itself, and the threshold. Run 8 skipped the three schedule levers because the council core takes the pace as given and the schedule rebuilds the tranche rows. This brief wires them and maps what each moves. It is a static map: no council response.

## Decisions (author, 2026-12-12)
The curve is a variable too (flat, logistic, other shapes), but no steps for now: smooth and continuous curves only. Guru defaults, to be overturned by the author: stay inside the 249c cap (a marginal rate of at most 100% of the gain, tau_m at most 1.0); tau_m above 1.0 (the redistribution regime) is out of this map.

## Design
(1) **Wiring.** Run the schedule levers in the council core: the stored 294c solves per cell, or a solve of the tranche rows and the pace x per cell, whichever the code allows; S1 says which and checks that the default schedule reproduces run 8's cell exactly. (2) **A curve family by knots.** Add a schedule form given by a rate at each multiple of the threshold, joined by straight lines in ln(W / W_min) (continuous, no steps), so the logistic, a flat rate (tau_m = tau_0) and a ramp are all points in one family; keep the progressivity check (R10) and the 249c cap check at every knot. (3) **Axes.** tau_0 0.04, 0.06, 0.08, 0.12; tau_m 0.5, 0.7, 0.9, 1.0; k_ln 0.5, 1, 2, 4; threshold ratio 0.25, 0.5, 1.0 (and the 385c start paths at the reference only); curve family: logistic_ln, flat at three levels, ramp. A fractional design for the cross, full for each axis alone around the default. (4) **Matched take.** Compare shapes at the same wealth-tax equivalent M2 (1.0 and 1.5% of wealth a year, the range 286c could build) and the same threshold, so a difference is the shape and not the level. (5) **Read.** For each cell: M2, M2 by wealth band, the share of adults paying, the relief as a share of GDP, the median time to replace the six and the nine at the pace x solved for the cell, and the three failure axes at x 10, N1 (unreactive, situations a and b, one seed of 1,000 paths); the cells where the cap check fails are listed, not dropped. The answer is a table of control authority: for each axis, the range of M2, of the relief and of the replacement time it spans, and where it saturates.

## Touches
`model/model_v3/core/schedule.py` (the knot form), `levers.json`, `model-specs/lever-register.md`, `runner.py`, `conftest.py` layer table, `architecture.md` rows and totals, the tripwire baseline, `results/headline/run.py` or a new driver `results/schedule-authority/`, a caller workflow, tests (the Touches checklist in `brief-template.md`).

## Stages
- S1: the wiring and the knot form, the identity (default equals run 8's cell), the cost of the grid; the guru approves the grid. Checkpoint: pushed; check: the identity test
- S2: the run on Actions (one part first, chunk 1000, three workers, a fresh process per job), `results/schedule-authority/report.md`

## Acceptance criteria
- The default schedule equals run 8's cell to the last digit; a flat curve at tau_0 = tau_m equals the logistic with tau_m = tau_0.
- Every cell is in the grid or listed with its reason; the cap failures are reported; no setting is chosen.

## Checks to run
The schedule and identity tests; the tripwire; the Actions run.

## Out of scope
A council that moves the schedule (399c); stepped curves; tau_m above 1.0; behavioural responses to the curve (bunching, avoidance: the effects levers stay zero here and are named as a limit, especially where a curve is steep).

## Open questions
The two guru defaults above (the cap, the curve family); S1 asks if the code cannot hold the cell identity.

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 400c council search (`project/briefs/open/400*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Mode: Automated (`AGENTS.md`, Modes): wait on your own runs by that schedule (1, 5, 15, 30 minutes, then hourly), read them, and go on. (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Guru approval of the grid (2026-12-13)
Approved as in `results/schedule-authority/grid.md`, with the three choices it asks for: (1) three seeds a cell (20261118 to 20261120, 1,000 paths each), the same footing as 385c: about 4.6 hours in four parts of about 70 minutes, `[run]` part 0 first as the timing run, one part read before the next is dispatched; (2) the pace line (the 75% line) for the 12 axis cells, the default, the flat, the ramp and the matched version of each, both situations, the other cells at x 10 only; (3) the ramp top at 1,000 times the threshold and the flat levels 0.1, 0.2 and 0.3 as proposed. The 249c cap and the smooth curve family stand. Report the three failure axes in every cell. After the S2 report is merged-ready, go to 400c as in your plan.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 merged (PR 179). S2 driver changed to the guru's rulings: three seeds (20261118 to 20261120, 1,000 paths each, pooled), the 75% pace line for the default, the axis cells, the flat 0.2, the ramp and the matched version of each (both situations), x 10 for the rest; the three failure axes in every cell. Plan weights: about 610 in all (about 4.2 hours at three workers, four parts of about an hour).
- **Next:** smoke 49089378083 read (green, identities true, the new columns present); part 0 (run 49089673046) read: green, 42 of 43 units, wall 2,936 s (49 min, weight 152.8: four parts fit the cap), one unit failed (matched b k_0.5 M2 1.0: the secant tried a scale whose tau_m is above 1; fixed: the trial is held at the cap and an unreachable target is a listed cap failure; the unit is redone in part 3). part 1 (run 49094716024) was red: matched cells whose scale sat a hair above the cap (tau_m 1.000000000001) were refused; the cap and the held trial scale are now exact (rates at most 1.0, trial at one part in a billion under it). The author then ruled (2026-12-13) that tau_m above 1 is explored and every cell with a top effective rate above 1 is labelled redistribution: the cap check is gone, a top rate above 1.0 is built as the curve at top rate 1.0 times mu (294c's route, also for knots), the cells carry `regime`, and part 4 adds the tau_m axis at 1.2 and 1.5 (as built and matched, with the pace line). The parallel run 49098610257 was cancelled; smoke read (green, four identities true including the mu route for knots); parts 1 to 4 in parallel (run 49099568923) failed in parts 3 and 4 on the high-rate cells (`IndexError`: the multiplier array had council_two's 100 rows, the cells run 300; the smoke at 30 years could not show it) and was cancelled; fixed (the array takes the growth array's shape); parts 1 to 4 pushed again (`[run-rest]`, started, not read); part 0 is kept; then then dispatch parts 1 to 3 one at a time (`[run-rest]` is for when the guru allows), assemble `cells.csv`, write `results/schedule-authority/report.md` (control-authority table: per axis the range of M2, relief and replacement time, where it saturates; the three failure axes; the cap failures listed), change report.
- **Decisions:** the pace line is read on 200 paths of the first seed (success = breach share at most 25%).
- **Gotchas:** nothing is run locally; part 0's timing decides whether four parts fit the 355-minute cap.
- **Resume:** Mode: Manual. Branch `code/397-schedule-authority-s2`.
- **Not run:** every S2 part.
- **State:** underway (S2)
<!-- progress:end -->

## Change report (S1)
- Task: 397c S1, the wiring, the knot form, the identities and the grid.
- Files changed: `model/model_v3/core/schedule.py` (`knots_function`), `model/model_v3/runner/runner.py` (one line), `tests/model/model_v3/test_schedule.py` (S6 to S9), `results/schedule-authority/{run.py,grid.md}`, `.github/workflows/schedule-authority.yml`, this brief.
- What is different now: a schedule curve can be given by knots (continuous, no steps); the study driver sets tau_0, tau_m, k_ln, the threshold and the curve in a cell and scales a curve to a target M2; the grid (30 curves, 172 units, about 200 weight) is written for approval. No result is read.
- Acceptance criteria: the default schedule equals 288c's cell and a flat knot curve equals the logistic with tau_m = tau_0 (identity run 49032062114, true at 1,000 paths; unit test S6 for the arrays); the cap failures and every cell are written by the driver (S2 reads them).
- Deviations from the brief: the curve family is not a lever (no `levers.json` change), so the tripwire and register are untouched; the pace x is not solved per cell (x 10; the 75% line is an open decision in grid.md).
- Risks / follow-ups: a matched scale s above the cap is listed, not run; M2 at 200 paths for the solve against 1,000 in the cell differs by sampling (both are written).
- Instruction friction: none.
- Verification: smoke 49031876799 and identity 49032062114 read, green; docs checks rc 0; `standard-checks` on PR 179 (run 49032346700, including the new unit tests S6 to S9): read, green.
- Overview sections likely needing an update: none.
- Commit / branch: `code/397-schedule-authority`.
- Verdict: NEEDS THE AUTHOR (the grid awaits the guru's approval); the code and checks are green.
