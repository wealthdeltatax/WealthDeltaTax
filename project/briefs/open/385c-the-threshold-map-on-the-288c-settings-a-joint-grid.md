# 385: The threshold map on the 288c settings: a joint grid of coverage pace and replacement pace

- **Status:** underway (S2: driver and smoke)
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the exemption-threshold discussion; the author's answers 1 to 4)
- **Depends on:** 288c (done); 319c (done); 298c and 317c (the threshold path lever); 380c and 381c (done); 373c (the dashboard view waits for it)
- **Read:** `model-specs/phased-threshold-plan.md`; `results/threshold-map/report.md` and `tables.md`; `results/final-run/2026-12-11-run8/run-record.md`; `results/headline/run.py`; `model/model_v3/levers.json` (`threshold_path`); `model-specs/lever-register.md` (threshold ratio, threshold path); `project/inbox/from-openai/OA-20261212-05-headline-implementation-scenario.md`; `results/failure-archetypes/report.md`; `results/fund-size/report.md`

## Goal
The headline map (288c run 8) holds the end threshold fixed at about £150,000 from year 1, so half of households pay from the start: the end state, not the slow careful start the author ruled for (about £10m, lowered over time). 319c mapped descents on the older 268c settings and found the end threshold moves failure and the refund promise about as much as the levy does. The author's rulings (2026-12-12): sweep the end threshold beside x and N; the headline family includes a descent with the fixed threshold as its limiting case; coverage pace (how fast the threshold falls) and replacement pace (x) are reported as a joint grid. This brief redoes the threshold map on run 8's settings so the two paces and the end threshold read together. Nothing is chosen: it maps the space.

## Design
Cells: the 288c settings unchanged (council scenario, zero effects, the unreactive baseline, `pace_carry` on, tranche levy net 1% as the reference with N 2 and N 3 at the fixed threshold and the centre descent only, fund A2 s 6 cap off, horizon 300, situations (a) and (b)). Axes: pace x 5, 10, 20, 30; end threshold £75k, £150k, £300k, £600k (the register's range); descent: `fixed` (the limiting case), and `descending` from £10m over 20, 50, 100 and 200 years (log-linear; slow-early and slow-late at 50 years only), the start swept £1m, £2m, £10m at the centre only. S1 proposes the grid with its cost (jobs, minutes a part, headroom under the 355-minute cap) from the 288c run's own figures; it is a sub-grid at 1,000 paths and one seed (as 359c and 382c did), with the reference points at 10,000 paths; the guru approves the grid before the run. Outputs: the 288c outputs (political failure, completion, shortfall severity, the 382c failure archetypes and runway tiers, borrowing, L over GDP) plus, per case, the payer share by decade, the year half of households are payers, the beneficiary bloc and the visible-majority benchmark of 319c, and the fund's payments as a share of receipts. Report as a joint grid: coverage pace (descent length) by replacement pace (x), one panel per end threshold, failure and completion in each cell, the fixed threshold marked as the limit, and each descent beside the 288c fixed cell for the same case. A final stage adds the joint-grid view to the dashboard after 373c lands. No setting is chosen.

## Stages
- S1: the grid, its cost and the check that the fixed cell reproduces run 8's cell (counted from the start of replacement); the guru approves the grid
- S2: the run on Actions (one part checkpointed before another dispatch, chunk 1000, three workers, a fresh process per job, as run 8), read, `results/threshold-grid/report.md`
- S3: the dashboard view for the joint grid (after 373c is merged)

## Touches
`results/threshold-grid/` (new: driver, report, tables), `results/headline/run.py` only if it needs the threshold path axis, `.github/workflows/`, the dashboard (S3).

## Acceptance criteria
- The fixed cell equals the 288c cell for the same case (a test or a recorded comparison).
- Every case is in the grid or listed with its reason; no failed job; the identity checks hold.
- The report reads each cell against the unreactive baseline and states one seed, 1,000 paths, no chosen setting.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the Actions run; the tripwire if any model file is touched.

## Out of scope
Any model change; choosing a path or an end value (council parameters, swept); behavioural responses to an announced path (restructuring ahead of a coming threshold is outside the model and named as a limit); the reactive council (364c, 386c).

## Open questions
S1 settles the exact grid and cost.

## Guru approval of the grid (2026-12-12)
The S1 grid (`results/threshold-grid/grid.md`, PR 164) is approved with these four decisions: (1) **three seeds** (20261118, 20261125, 20261201, as run 8's ribbons): 719 weight, 4 parts of about 55 minutes, so a cell's sampling error falls to about 1 to 1.7 points, which the comparison of descents against the fixed cell needs; the 10,000-path points stay on one seed. (2) Block B across x (16 cells per seed). (3) Block D's centre descent at all four x. (4) The 382c archetypes and runway tiers for every cell (a row per cell). Dispatch one part at full size as the timing run before the second (`only_part`), then the rest; read the fixed cells against run 8's before reading any descent. Reading of the end threshold against the levy and x is the point of the map; nothing is chosen.

## Author ruling on failure reporting (2026-12-12)
Reports and pages use the three axes of 382c (`results/failure-archetypes/report.md`), not the old flags: **severity** (maximum gap: under 5, 5 to 10, 10 to 20, 20% of GDP or more), **persistence** (years in breach: 1 to 9, 10 to 49, 50 to 99, 100 or more) and **lowest runway from year 50** (30 or more, 20 to 30, 10 to 20, 5 to 10, under 5 years), each as a share of paths, with a breach at 0.01% of GDP. The old flags (political failure, the 1e-9 fund flag, never finish) are retired from reports and headline pages and stay in the csv as labelled numerical diagnostics; earlier records (run 8, the predictions) are not rewritten. A figure that needs one number uses the share of paths in a stated tier, with the tier named. Censoring at 300 years is stated.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (PR 164, grid approved with three seeds). S2 started: `results/threshold-grid/run.py` (the driver: 228 units, a cell per unit, 288c's own `cell` and `run_cell`, failure on 382c's three axes with the old flags as `diag_` columns), `.github/workflows/threshold-grid.yml` (4 parts; `[smoke]` part 0 at smoke size, `[run]` part 0 at full size as the timing run, `[run-all]` all four). Smoke run 48975967859 (green, read); timing part 48977615666 (part 0, green, read: 57 of 57 units, no failure).
- **Next:** read the smoke; the timing part (part 0 at full size) before the other three; read the fixed cells against run 8's before any descent; then the report `results/threshold-grid/report.md`. S3 after S2.
- **Decisions:** parts by weight, longest first (deterministic); a part prints `cells_part<k>.csv`, `decades_part<k>.csv`, `part.json`; the grid is assembled from the logs (artifact download is blocked).
- **Gotchas:** run 8's grid cases are 10,000 paths on one seed (its log: "grid cases 10000"), not the 3,000 the record says; so 385c's 3,000-path fixed cells are not run 8's paths and are compared within sampling error; the exact check is block E's `fixed` cases (10,000 paths, seed 20261118) against run 8's point (logged in brief-suggestions). The part 0 timing: 57 units, weight 179.7, 4,965 s (83 minutes, plan 55; cap 355).
- **Resume:** read the run ids in the change report.
- **Not run:** the timing part, the other parts, the report, S3.
- **State:** underway (S2)
<!-- progress:end -->

## Change report (S1)
- **What changed:** new `results/threshold-grid/grid.md` (the proposal); this brief. No model file, number, test, workflow or default changed; nothing run.
- **Result:** S1 done: the grid, its cost and the reproduction check are proposed; the four decisions for the guru are at the end of the page.
- **Checks:** `check_agent_docs.py` and lane plan `--check` run locally (below). The tripwire is not needed (no model file touched).
- **Instruction friction:** none.
- **Verdict:** READY TO MERGE for S1 (docs only, inside Touches); S2 waits for the guru's approval of the grid.
