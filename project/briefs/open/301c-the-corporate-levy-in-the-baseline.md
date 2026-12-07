# 301: The corporate levy in the baseline: the fund failure, the phase-in and the net levy to use

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none; the recommendation at the end is for the author to confirm
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 285c, 293c (done); horizons past 100 years come from 295c when it is merged
- **Read:** `results/corporate-levy-tranche/report.md` and `tables.md`; `results/corporate-levy-credited/report.md`; `model-specs/corporate-levy.md`; `model/model_v3/core/levy.py` and `core/revenue.py` (the fund, S and L, refunds, the pace rule); `results/council-scenario/report.md` (268c)

## Goal
Explain the 33 to 37% fund failure (a) and 9 to 12% (b) at the 75% boundary under the tranche levy, build the levy's phase-in, and give the author the net levy points a baseline should use.

## Decisions (author, 2026-12-06)
- The corporate levy gets no refund and no carry-forward in a loss year: symmetry does not apply to it. 293c's rule (pays nothing in a loss year) stands.
- The levy is scaled and phased with corporation tax and business rates (and other taxes and concessions the council agrees) during phase 1, so full revenue is not expected from day 1.
- The money is in `tau_f` on foreign attributed holdings and `tau_h` on unattributed foreign ones, not in how net-zero native holders settle (the other levy simplifications are noted, not modelled: `model-specs/corporate-levy.md`).

## Design
1. **Where the failures come from (S1).** The 293c failure rates are at the boundary pace, which differs by K (K 0 pace 16.9 with 33% failure; the constant levy pace 23.4 with 0%). So first separate pace from levy: at fixed pace x in {5, 10, 15, 20, 25} and K in {0, 0.1, 0.18, 0.34, 0.5, 0.8} and the constant levy, 1,000 paths by three seeds, the 268c council, both situations, scenario none: the fund failure rate, the year of the first failure, the share of failures that follow a run of loss years (define: a loss year within the five before the failure), and the share that happen with L above its floor at the start of the year (so the pace rule did not hold). Say in words which of three causes dominates: a slow fill, a loss-year run when refunds fall due, or the pace rule not slowing in time.
2. **The phase-in (S2).** A lever `levy_phase` on the net levy: `fixed` (default; today's behaviour, 0 differences), `ramp` with parameter `P` (the net levy is scaled by `min(t / P, 1)`, linear, P in {0, 10, 20, 30} years), and `with_retirement` (the scale is the share retired of the corporation tax and the business rates lines, so the levy rises as they are retired; build only if the retirement state is readable in `levy.py` without a new module, else report why and stop at `ramp`). The phase scales only the net receipt `K x U_t`; gross cash and credit scale with it.
3. **The net levy points (S3).** For net levy targets {0, 0.5, 1, 2, 3}% of GDP at full phase (K from 293c) and `ramp` P in {0, 10, 20, 30}: the six and nine completion (median, P90, never-share, to 100 years; extend to 300 if 295c is merged by then), the pace at the 75% line (as a screening row only), fund failure at fixed pace x = 10 and 20, the levy's share of inflow by decade, the gross drain on companies against today's 2.89% of GDP, and the beneficiary bloc (M16). Do not choose one point: show the map.
4. **Recommendation.** From the map, name two or three net levy points a baseline should report and why (for example the point where fund failure at x = 10 falls under a stated figure, the point where the drain stays within today's business taxes, the point where the nine finish). The author decides.
5. Not splittable beyond the stages: one levy, one map.

## Touches
`model/model_v3/core/levy.py` (the phase), `runner/` (the lever), `model/model_v3/levers.json` (the lever and pin), `model-specs/corporate-levy.md` (the phase section, written before its code), `tests/model/model_v3/test_levy.py`, `results/levy-baseline/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), `.github/workflows/levy-baseline.yml` (study caller, from 293c's), `project/agents/friction-log.md`.

## Stages and session budget
- S1: the fixed-pace failure study, its driver and caller; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S2: read it; write the phase section of the spec; build `levy_phase` and its tests (`fixed` equals today's, 0 differences; `ramp` with P 0 equals `fixed`); push. Checkpoint: pushed.
- S3: the baseline map driver (200 paths for the grid, 1,000 by three seeds at the cells the recommendation will name); dispatch with `[run]`; push. Checkpoint: the run id.
- S4: read it; tables, the three-cause statement, the recommendation, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
293c's K grid and stored cases. Early check at S1: the constant levy at pace 23.4 (a) and 48.5 (b) reproduces 0% fund failure, and K 0 at pace 16.9 and 35.6 reproduces 33% and 12% (293c). Stop and report if not.

## Acceptance criteria
- The three-cause statement for the failures, with the numbers behind each cause, both situations, run ids, brief and commit.
- `levy_phase: fixed` unchanged (0 differences); `ramp` with P 0 equals `fixed`.
- The baseline map for the net levy targets and phases above; the recommendation names the points and the reason for each.
- Every figure names its run id, brief and commit; the study starts by dispatch or `[run]`.

## Checks to run
The levy test and the neutral check through `standard-checks` on the pull request; the studies on Actions. Nothing by hand.

## Out of scope
Making `tranche` the default (the author decides); refunds or carry-forward for the levy (ruled out); behavioural response and `tau_h` calibration; the phased threshold (298c, 299c).

## Open questions
Whether the five-year window for "follows a run of loss years" is the right one: use five and say so; also report one and ten.

## Ruling (guru, 2026-12-07, on the S1 stop)
The early check is not a stop. 293c's 33% was read at x 15 to 16.6 (32.9 to 34.9% at 1,000 paths); your 42.2% is at x 16.94. Between 16.6 and 16.94 the rate would jump 7 points, which is either a cliff in the pace rule or two definitions of failure. Settle it with one small addition to S3, not a stop: run K 0 in (a) at x 16, 16.6, 16.94 and 17.5, 1,000 paths by the three seeds, and report both `insolvent_year > 0` and `fund_fail > 0` per cell. Then carry on to S3 with `insolvent_year` as the definition (state it). The S1 finding (22 to 23% of paths in (a) fail in year 2 for every K at slow pace, 0 with the constant levy) is the main result: keep it in the report with its cause stated: the fund is empty when the first crash's refunds fall due.

## Ruling (author via guru, 2026-12-07): running-cost shortfalls are government-funded, not fund failure
The fund is meant to rely on central government for its running cost, especially in the early years; it pays from its own profits only when government provides too little, and if government does not cooperate the fund takes the shortfall from government's receipts. So an unpaid running cost in the early years is expected, not a failure. Do not change the code in 301c (the rule is brief 304c). In the S1 cause statement, split the failures into refunds unpaid and running cost unpaid (`refund_unpaid`, `cost_unpaid` events), report each, and say how much of the fund failure is running cost alone.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 driver `results/levy-baseline/run.py`, `tables.py`, caller `.github/workflows/levy-baseline.yml` (push with `[run]`).
- **Next:** S4: read the map rerun with tables (the S3 run 47773271013 was read and decoded; it had no tables script: `map_tables.py` is new, and the map is rerun with it, same code and seeds), then `report.md`, the three-cause statement (from S1 run 47710463134), the ruling's answer, the recommendation, change report, mark PR 86 ready. Read points from S3 (decoded by hand, to be confirmed by the rerun's tables): K 0 in (a) fund failure 34.7% (x 16), 34.9% (16.6), 42.1% (16.94), 42.6% (17.5), both definitions identical: a real cliff in the pace rule between x 16.6 and 16.94, not two definitions (political failure 21.8 to 30.9%). At x 10, failure is 22 to 23% (a) and 3.8% (b) for every K and P (the year-2 empty fund); the levy and the ramp move it only at x 20 (a: 55% at K 0 to 32% at N 3).
- **Decisions:** the driver reuses 293c's (`results/corporate-levy-tranche/run.py` imported as a module: `run_spec`, `CASES`, `unit_levy`). Fixed pace x 5, 10, 15, 20, 25; K 0, 0.10, 0.18, 0.34, 0.50, 0.80 plus the constant levy; 1,000 paths by seeds 20261118, 20261125, 20261201 (the first three of 293c's). First failure = `insolvent_year` (first unpaid refund or cost). Loss year = levy U_t = 0 (g_t <= 0). Cause shares are exclusive in the order slow fill, loss-year run (w 5; also w 1 and 10 reported), pace rule not holding (L at or above L* at the start of the failure year), other.
- **Gotchas:** the early-check points are 293c's 200-path boundaries, so at 1,000 paths they agree to sampling error, not exactly.
- **Not run:** S2 to S4.
- **State:** S3 run 47773271013 read (green, 82552b3); main merged again (294c, 303c); `map_tables.py` and the tables step added to the map job; rerun pushed with `[run2]`: started, not read: run 47791719923 on 57c24ca.
- **Resume:** branch `code/301-levy-baseline`, first action `git fetch origin main`
<!-- progress:end -->
