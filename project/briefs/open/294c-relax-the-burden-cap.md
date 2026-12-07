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


## Ruling (guru, 2026-12-06)
S2's I1 failures above `tau_m` 1.1 fail on line D1 with the family value equal to the class total and the year's tax 0, so the family half of the check is not what fails. 295c found the same symptom: the pension half fails by one unit in the last place against an absolute tolerance of 1e-12. 295c's agent is changing that comparison to a relative tolerance in `arm.py` (a ruling in 295c). Do not report the cap above 100% as a model limit until you have re-run the probe on that fix; if it is merged to main before your S3, merge main and re-run the probe at `tau_m` 1.15 to 1.5 (the run is small); if not, report the probe as blocked by that comparison, not as a finding about the design.

## Update (guru, 2026-12-07)
295c merged with the relative tolerance in `arm.py` `_check` and `household.py` line 88. Merge main, then re-run the probe at `tau_m` 1.15 to 1.5 before S3: the I1 failures above 1.1 may now run. Read the 295c report (`results/horizon/report.md`) before quoting anything past 100 years.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 run 47669906431 read (green). Early check reproduces 286c exactly (M2 1.0 and 1.5 cells, both situations, mu route = direct build, bit for bit). S2 code written and pushed: `run.py` stages `solve`, `pace`, `all2`; `tables2.py`; caller job `stage2` (push with `[run2]`).
- **S1 findings (200 paths, x 10, council 268c, scenario none):** (1) ratio 0.1 raises `BaseError` (a line at or above W_min has no income or liquid assets) at every `tau_m`, both situations: unbuildable, as 260c's 0.1; S2 uses 0.15 and 0.2. (2) Every `tau_m` up to 1.0 ran in the other 32 cells per situation; the probe ran at top rates 1.02, 1.05 and 1.1 on the central shape (M2 a 1.64 to 1.69, b 1.97 to 2.03). `tau_m` 1.25 and 1.5: I1 fails in 31 + 32 of 32 cells in (a) and all 64 in (b); the single survivor is the mildest cell (a, tau_0 0.04, ratio 0.5, k_ln 0.5, M2 1.22). So I1 is not "top rate above 100%" alone; it depends on how far above 100% and on the shape. (3) The S1 ceilings sit on the grid edge (tau_0 0.2, ratio 0.25, k_ln 4): a tau_m 0.7 3.34 / 3.85, 0.9 4.11 / 4.64, 1.0 4.63 / 5.11 (a / b), so they are floors, not ceilings; they already exceed tau_m x 4.3% (share 1.06 to 1.28): the tax is on the rise in declared wealth, which includes saving and the path's drawn returns, not on the mean real return alone. M2 on year-1 wealth is 7 to 40% above M2 on the evolving wealth (the base shrinks in a, grows in b).
- **Next:** read the S2 run; S3: report (regime split, ceiling vs bound, decile table, erosion, A1 to A4 at the ceiling, the 75% line as one row), change report, pull request. If S2's probe shows the I1 failure comes from the household arm's payment path at tax above the line's non-pension classes, the change to `model/` (to run `tau_m` above about 1.1) is named in the report and left to the author (`NEEDS THE AUTHOR`): outside `Touches` unless the author rules.
- **Decisions:** S2 is one chained run (`all2`): 200-path solve (extended ceiling search tau_0 {0.2, 0.4, 0.6, 0.95 tau_m} x ratio {0.25, 0.2, 0.15} x k_ln {4, 8, 16}; probe tau_m 1.15 to 1.3 on three shapes with the failing line's state recorded by a driver-side wrap of `HouseholdHook._check` (re-raises, no `model/` edit); per tau_m {0.7, 0.9, 1.0, 1.1} and shape mild (0.5, 1) / mid (0.25, 2) / steep (0.25, 4): tau_0 solved for M2 2, 3, 4, 5 or "not reachable" with the largest M2), then pace at 1,000 paths by seeds 20261118 to 20 at every solved schedule and each ceiling, x 5, 10, 20, 40, 80, scenario none, and the ceilings under A1 to A4 at x 10, 20, 40. `tau_m` 1.25 and 1.5 are not in S2's grid (S1: they do not run); the probe stands for them. New metrics in S2 only (decile M2 and take of the rise, payer shares, share of payer-years whose wealth falls, D10 wealth over GDP at year 30): they add keys; S1's numbers are unchanged ("no effect on the run").
- **Gotchas:** ceilings at `tau_m` above 1 inherit S1's finding; the S2 ceiling search is bounded (flat limit, ratio 0.15, k_ln 16): an edge maximum is a floor on that direction's ceiling and the table says so.
- **Not run:** S2 (started below), S3.
- **State (S3):** S2 run 47671677247 read; outputs stored in `results/relaxed-cap/stage2-run47671677247/`. S3 code pushed (commit b852fd4): `run.py` stages `detail` (job `stage3a`: the solved S2 schedules and ceilings at x 10 and 20, decile tables, register and 1.0 phase-two multiplier) and `high` (job `stage3b`: a neutral check that the relative pension comparison (driver stand-in for 295c's `arm.py` change) changes nothing, the probe tau_m 1.15 to 1.5, solve and pace for tau_m 1.25 and 1.5). **S3 run:** 47700724647 (push with `[run3]`), started, not read. **Resume:** `gh run view 47700724647 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`; then merge `origin/main` (keep main's Ruling, my progress block); if 295c has landed, re-run the probe on it; write `report.md`, `tables.md`, the change report, the pull request. Do not call the cap above 100% a model limit unless it persists with the fix.
- **State (S2, earlier):** S2 code pushed. **S1 run:** 47669906431 (commit e48b556) read. **S2 run:** 47671677247 (code 294c relaxed-cap study, job `stage2`, branch `code/294-relaxed-cap`, commit c607244), started, not read; 47671657711 is the earlier push without the trigger (skipped). Expect about 3 to 4 hours (solve: about 290 ceiling and probe cells and about 100 target solves at 200 paths; pace: up to about 1,900 runs of 1,000 paths). **Resume:** `gh run view 47671677247 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir` (grid_solve.json, grid_pace.json, solve.csv, ceiling2.csv, probe.csv, tables2.md printed); the full `cells_pace.jsonl` is in the artifact `relaxed-cap-stage2`.
- **Resume:** branch `code/294-relaxed-cap`, first action `git fetch origin main`
<!-- progress:end -->
