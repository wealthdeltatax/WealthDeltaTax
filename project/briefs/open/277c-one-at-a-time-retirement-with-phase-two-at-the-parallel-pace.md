# 277: One-at-a-time retirement with phase two at the parallel pace

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 266c, 268c, 276c (done)
- **Read:** `results/council-scenario/report.md` ("The retirement order", "The pace") and `run.py`; `results/retirement-order/report.md` sections 1 and 2 and `ro.py`; `model/model_v3/core/replacement.py` (module text on ORDER)

## Goal
Separate the effect of retirement order from the effect of phase-two pace. In 266c and 268c, x under one-at-a-time is the step of one tax, so phase two (m 0.1 x) runs about six times faster than under the parallel rule, and the two orders cannot be compared.

## Decisions (author, 2026-12-05)
The phase-two pace is a council decision; the project maps the information space. So both settings are reported and neither is made the rule. The lever `retirement_pace` stays `pounds`.

## Design
The 268c council (G1 plus the D5_n10_m8 hold, levy 2.82%), situations (a) and (b) as in 268c, 1,000 paths, seed 20261118, scenarios none and A1 to A4. Index the pace by n, the whole years per phase-one tax. Three cases at each n, same paths:
1. `asc-fast`: one at a time, phase two at 0.1 x with x = 1 / n (268c's rule);
2. `asc-matched`: one at a time, phase two at 0.1 x_par with x_par = 1 / (6 n), so the six have the same scheduled time as case 3;
3. `par`: the parallel rule at x_par.
Solve for the smallest n with success at or above 75% for each case (success steps in n: no linear interpolation across a step), with the Wilson interval of success at that n and the one below. Report success, fund failure, years to replace the six and the nine (and never reached), delivered replacement, and L over L* by decade, as p10, median, mean and p90 where the measure is per path. Paired differences between cases with intervals.

## Touches
`results/phase-two-pace/`, workflow files for the study and its read, this brief file.

## Inputs and early check
268c's driver. First check: `asc-fast` at n 4 in situation (a) (x 25) and n 2 in (b) (x 50) on the first 1,000 paths reproduces 268c's probe rows, success 0.633 and 0.677 (`results/council-scenario/step-probe.txt`); stop and report if it does not.

## Acceptance criteria
- The early check reproduces, with the numbers.
- The smallest n at 75% for each case and situation (or "none in range"), with intervals.
- A plain statement of how much of 268c's one-at-a-time against parallel gap is phase-two pace and how much is order, with paired intervals.

## Checks to run
`standard-checks` on the pull request; the study by one `[run]` commit or dispatch on Actions.

## Out of scope
Changing the model, the lever or its default; full 10,000-path runs; choosing a pace.

## Open questions
None.

## Implementation notes
Change report
- Task: 277c, one-at-a-time retirement with phase two at the parallel pace.
- Files changed: `results/phase-two-pace/run.py` (driver: loads the 268c driver unchanged, adds the three cases and the n grid); `results/phase-two-pace/tables.py` (success by n with Wilson intervals, the solved n, paired decomposition, per-path p10 / median / mean / p90); `.github/workflows/phase-two-pace.yml` (study caller on `study-reusable.yml`); this brief file.
- What is different now: a study maps success against n (1 to 10 whole years per phase-one tax) for `asc-fast` (268c's rule), `asc-matched` (phase two at 0.1 x_par) and `par` (parallel at x_par), both situations, scenarios none and A1 to A4, 1,000 paths. `asc-matched` gets its phase-two pace by passing I-D8p (register central 0.1) to the fund rows divided by the six phase-one taxes, inside the driver only: the run records the m the rule actually used (`none|m_phase_two`, 0.0167 in the smoke run). Nothing under `model/` changes. `par` is 268c's side case `parallel_order`.
- New or changed interfaces: `python -I results/phase-two-pace/run.py {early,grid,all} [--workers k] [--out d] [--smoke]`; `python -I results/phase-two-pace/tables.py OUT`.
- Acceptance criteria:
  1. Early check reproduces: met, measured by hand at commit 3791548 plus this driver: `asc-fast` n 4 (a, x 25) success 0.633, n 2 (b, x 50) 0.677, equal to `results/council-scenario/step-probe.txt`. The study's `early` stage repeats it and stops the run on a miss.
  2. Smallest n at 75% per case and situation, with intervals: NOT YET MEASURED; the study run is started, not read.
  3. The pace and order shares of 268c's gap, with paired intervals: NOT YET MEASURED (same run). The tables give it at n 4 (a) and n 2 (b), 268c's step, and at every solved n.
- Deviations from the brief: none. Choices made here: the solved n is the smallest n in the grid at which every larger n is also at or above 75% (a fall back under 75% at a larger n is flagged); the grid is n 1 to 10 ("none in range" beyond); scenarios A1 to A4 are run at every n, so pairs exist at any n; paired intervals are normal on per-path differences; years are compared over paths where both cases reach the six.
- Risks / follow-ups: paths depend on their batch (278c); this study keeps 268c's batch (paths 0 to 999 of the 10,000 draw) so the early check can match, and every case uses the same batch.
- Instruction friction: none.
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` pass locally; smoke run of driver and tables (40 paths) by hand. Study run 47521753641 (`code 277c phase-two-pace study`): started, not read. No tests run locally (AGENTS.md Tests). The commit that adds this report touches only this brief file: no effect on the run.
- Overview sections likely needing an update: none until the results are read.
- Commit / branch: 3eef418 and this commit, branch `code/277-phase-two-pace`; PR below. NEEDS THE AUTHOR (or the guru) to restart a chat when run 47521753641 is green: read it, write `results/phase-two-pace/report.md` and criteria 2 and 3, then enable auto-merge.
