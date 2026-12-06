# 294: Relax the burden cap: what tax rates does each take need, and what is the ceiling?

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 260c (done), 268c (done), 286c (done)
- **Read:** `results/effective-rate-frontier/report.md` (286c: why only M2 1.0 and 1.5 could be built) and `curve.py`; `results/nine-taxes/report.md` (the M2 cap and the relaxed-cap sweep, 260c); `project/briefs/done/249c-fixed-parameters-phase-in-and-a-stylised-council-rule.md` (the cap); `model-specs/i1-gap.md`; `model/model_v3/core/schedule.py`; `model/model_v3/levers.json`; `results/council-scenario/run.py`

## Goal
Open the design space the 2% line closed. Find what schedules reach a wealth-tax-equivalent take (M2) of 2, 3, 4 and 5% of wealth a year and beyond, what marginal rates they need, where the ceiling is, and what the take does to the base.

## Decisions (author, 2026-12-06)
- Relax the 2% cap, to see what tax rates are needed. If the top rate goes above 100% of the gain, the rate scale may need re-exploring: one that caps at `tau_m`.
- `tau_m` may be raised, including above 100%. Above 100% the schedule is explicitly a redistribution device away from the wealthy. There is no physical reason the area cannot be explored, even if it is not thought politically feasible. Label it so.
- Wanted: to explore the whole information area, not to choose one point. 286c's multiplier `lam` on the whole schedule is the wrong dial above about 1.5%.

## Design
1. **Reshape, do not scale.** Keep `tau_m` as the top and raise the take by moving the other schedule parameters: `tau_0` up, the threshold ratio down, `k_ln` up (the logistic in ln W). Grid: `tau_m` in {0.7, 0.9, 1.0, 1.25, 1.5}, `tau_0` in {0.04, 0.08, 0.12, 0.2}, threshold ratio in {0.5, 0.25, 0.1}, `k_ln` in {0.5, 1, 2, 4} (adjust to what the schedule function accepts; say so). For each cell solve M1 (or report the take it gives) with the 249c cap and the I1 check switched to reported outputs, not filters: report the implied top marginal rate, the share of gain taken at each decile, and whether the cap or I1 would have failed. If the cap cannot be switched off by an existing parameter, stop at S1 and report the exact change needed before editing `model/`.
2. **The ceiling.** For each `tau_m` find the largest M2 reached anywhere in the grid and the shape that reaches it. Compare with the arithmetic bound: a tax on gains cannot take more than the gain, so the mean take is below `tau_m` times the mean real return (about 4.3% a year) times the taxed share of wealth; say whether the grid agrees.
3. **What it does.** For M2 targets 2, 3, 4, 5% and the ceiling: wealth erosion of the top decile over the first 30 years (the household arm evolves wealth), the net rate by decile (D1 to D10, the median payer), the share of payers whose wealth falls in a normal year, and the replacement times of the six and the nine at the 268c council in both situations, scenario none and A1 to A4 at the ceiling. Report the pace and the political line as outputs and show the 75% screening line only as one row, not as a filter (the author is replacing that line: project/decisions.md, 2026-12-06).
4. **Regime labels.** Rows with `tau_m` at or below 1.0 are "taxation of gains"; rows above 1.0 are "redistribution of wealth". Say in the report which findings hold in each.
5. Not splittable beyond the stages: one grid, one report.

## Touches
`results/relaxed-cap/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/relaxed-cap.yml` (the study caller, from 286c's), `project/agents/friction-log.md`; `model/model_v3/` only if S1 shows the cap cannot be reported as an output (then one small change, named in the report, neutral check 0 differences).

## Stages and session budget
- S1: read the schedule and cap code; build the grid driver, the caller and the 200-path grid; push with `[run]`. Checkpoint: the run id as "started, not read" (or the exact change needed to `model/` if the cap cannot be an output).
- S2: read it; solve the ceiling per `tau_m`; fix the cells for the 1,000-path stage by seeds 20261118 to 20261120; dispatch; push. Checkpoint: the chosen cells and the run id.
- S3: read it; tables, ceiling, decile table, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
The 286c solver (`curve.py`, `lam` search) is the starting point for solving M2. Early check: at `tau_m` 0.9, `tau_0` 0.04, threshold 0.5, `k_ln` 1 the grid must reproduce 286c's M2 1.0 and 1.5 cells (same take, same pace). Stop and report if not.

## Acceptance criteria
- The early check reproduces 286c.
- For each of M2 2, 3, 4, 5% and the ceiling: the reshaped schedule found (or "not reachable at this `tau_m`" with the largest M2 reached), the implied top marginal rate, and the decile table.
- The ceiling per `tau_m` is stated and compared with the arithmetic bound.
- Every figure names its run id, brief and commit; the study starts by dispatch or `[run]`; nobody waits.

## Checks to run
Through `standard-checks` on the pull request. The study on Actions. Nothing run by hand.

## Out of scope
Choosing a headline rate (the author reads the space first); the corporate levy (293c); the success criteria (a guru discussion); behavioural responses of taxpayers beyond the wealth path the household arm already evolves.

## Open questions
If wealth erosion makes the base shrink so that M2 as a share of the starting wealth differs from the share of the evolving wealth, report both and say which M2 is meant in each table.

## Implementation notes
<!-- progress:start -->
- **Done (S1 code, agent 4, 2026-12-06):** `results/relaxed-cap/run.py` (stages `checks`, `grid`, `all`), `tables.py`, caller `.github/workflows/relaxed-cap.yml` (branch `code/294-*`, push with `[run]`). Syntax and `check_agent_docs.py` only; nothing run by hand.
- **Next:** read the S1 run (`gh run view <id> --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`; checks, ceiling, errors, cells printed); stop if `checks.json` shows a miss; S2: ceiling per `tau_m`, choose the cells, add the 1,000-path three-seed stage and the council outputs (decile table, erosion, A1 to A4 at the ceiling) to `run.py`; S3: report.
- **Decisions:** (1) The cap is not a switch. `rate_function` refuses `tau_m` above 1, and a top rate above 100% of the gain makes the household arm raise "I1 fails" (`runner/arm.py` `_check`; 286c hit it at lam above 1.11). So `tau_m` above 1 is built as `tau_m` 1 and `tau_0 / tau_m` times the constant multiplier `mu = tau_m` (`council_two.core`; same schedule), and a cell that raises is a recorded error row ("would the cap or I1 have failed" is read from the rows, not filtered). If the run shows I1 fails for every `tau_m` above 1, the change to `model/` is to make `arm._check`/the payment path tolerate tax above the gain; named in the report, neutral check 0 differences, not edited before the run. A probe (`tau_m` 1.02, 1.05, 1.1 on the central shape) places the break. (2) Grid as the brief: 5 `tau_m` x 4 `tau_0` x 3 ratios x 4 `k_ln` per situation; every cell at x 10, 200 paths, the 268c council with the constant levy and the register's I-D8p (the take does not depend on them). (3) Early check: 286c's lam for M2 1.0 and 1.5 (stage-1 `calib.json`) rebuilt by the mu route and by the direct schedule must give its stored take, success, fund failure and nine median (stage-1 `cells.csv`, constant levy, m 1.0, x 10). (4) `M2` is on the start-of-year (evolving) wealth; `M2_on_initial_short` is on year-1 wealth (the brief's open question). (5) Bound: `tau_m` x 4.3% a year.
- **Gotchas:** ratio 0.1 may be unbuildable (260c); the grid has no phase-two or x axes (S2 and S3 add the pace at chosen cells); the 286c checks read `results/effective-rate-frontier/stage1-run47648930696/`.
- **Not run:** everything (study on Actions only).
- **State:** S1 pushed. **S1 run:** study 47669906431 (code 294c relaxed-cap study, branch `code/294-relaxed-cap`, commit e48b556), started, not read; 47669892923 is the earlier push without the trigger (skipped). Expect 20 to 40 minutes (480 grid cells and 6 probe cells at 200 paths, plus the early check at 200 paths). If `checks.json` shows a miss the run stopped before the grid.
- **Resume:** branch `code/294-relaxed-cap`, first action `git fetch origin main`
<!-- progress:end -->
