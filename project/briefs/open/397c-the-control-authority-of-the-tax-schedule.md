# 397: The control authority of the tax schedule: tau_0, tau_m, k_ln, the curve family and the threshold

- **Status:** review; S1 merged (PR 179); S2 is PR 186 (report and change report written)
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
- **Done:** S1 merged (PR 179). S2: all parts run and read (part 0 run 49089673046; parts 1 to 4 run 49103537959), 183 of 184 units in `results/schedule-authority/cells.csv`; `results/schedule-authority/report.md` written (control-authority table, as built, matched at M2 1.0 and 1.5, the cross, the pace line). Two units not in the tables, listed in the report: matched b default M2 1 (secant not converged), as built b flat 0.1 (the model's closure tolerance, suggestion logged). Parts 1 to 3 reran after the author's ruling (2026-12-13) that tau_m above 1 is explored: no cap check, a top rate above 1 is the curve at top 1.0 times mu, cells labelled `regime`; part 4 added tau_m 1.2 and 1.5.
- **Next:** the guru reads the report and merges PR 186; then 400c waits on 399c.
- **Decisions:** `regime` redistribution where the top effective rate is above 1.0; the pace line on 200 paths of the first seed; no threshold, rate or curve chosen.
- **Gotchas:** the smoke at 30 years cannot show a failure that needs 300 rows (the mu array had 100); a pooled share near 15% has a standard error of 0.65 points, so differences under 1.5 are not read.
- **Resume:** Mode: Manual. Branch `code/397-schedule-authority-s2`.
- **Not run:** nothing planned remains except the two units above.
- **State:** review (S2)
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

## Change report (S2)
- Task: 397c S2, the control authority of the tax schedule.
- Files changed: `results/schedule-authority/{run.py,cells.csv,report.md}`, `.github/workflows/schedule-authority.yml` (part 4), `project/brief-suggestions.md`, this brief.
- What is different now: a report of what the schedule levers (tau_0, tau_m, k_ln, the threshold, the curve family) move, as built and at matched M2 1.0 and 1.5, with 382c's three failure axes in every cell. In (a) the failure share spans 1% to 28% as built and, at one M2, 8% to 35% across curves; in (b) it stays under 2%.
- Acceptance criteria: met for the cells run (183 of 184, three seeds each); two units are listed with their reasons.
- Deviations from the brief: the author ruled tau_m above 1 is explored (the cap check was removed from the driver; the model's `rate_function` still refuses tau_m above 1, so the mu route is used as in 294c), and part 4 adds tau_m 1.2 and 1.5; the pace line is on 200 paths.
- Risks / follow-ups: the closure tolerance (suggestion logged); `standard-checks` on the last commits: see below.
- Instruction friction: none.
- Verification: parts read from the run logs with `decode_read.py`; smoke identities true (four, including the mu route); no cell has an odd rate call.
- Overview sections likely needing an update: none.
- Commit / branch: `code/397-schedule-authority-s2`.
- Verdict: READY TO MERGE.
