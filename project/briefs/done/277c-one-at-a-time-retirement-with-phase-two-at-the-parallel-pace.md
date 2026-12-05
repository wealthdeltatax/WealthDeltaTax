# 277: One-at-a-time retirement with phase two at the parallel pace

- **Status:** done
- **Agent:** none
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
- Files changed: `results/phase-two-pace/run.py` (driver: loads the 268c driver unchanged, adds the three cases and the n grid); `tables.py` (success by n with Wilson intervals, the solved n, paired decomposition, per-path p10 / median / mean / p90); `report.md` (the reading); `tables.md`, `success.csv`, `solve.json`, `early.json`, `grid.json` (copied from the run's artifact, sha256 equal to the artifact's); `.github/workflows/phase-two-pace.yml` (study caller) and `phase-two-pace-read.yml` (read caller); `project/agents/friction-log.md` (one entry); this brief file.
- What is different now: a study maps success against n (1 to 10 whole years per phase-one tax) for `asc-fast` (268c's rule), `asc-matched` (phase two at 0.1 x_par) and `par` (parallel at x_par), both situations, scenarios none and A1 to A4, 1,000 paths. `asc-matched` gets its phase-two pace from I-D8p (register 0.1) divided by the six phase-one taxes, passed to the fund rows inside the driver only; nothing under `model/` changes.
- New or changed interfaces: `python -I results/phase-two-pace/run.py {early,grid,all} [--workers k] [--out d] [--smoke]`; `python -I results/phase-two-pace/tables.py OUT`.
- Acceptance criteria (run 47521753641, commit 3eef4186):
  1. Early check: met. asc-fast n 4 (a) 0.633, n 2 (b) 0.677, equal to `results/council-scenario/step-probe.txt` (by hand and in the run).
  2. Smallest n at 75% (Wilson 95%): met. (a) asc-fast 5: 84.2 (81.8 to 86.3), n 4 63.3; asc-matched 3: 84.2, n 2 63.1; par 4: 88.5, n 3 74.7 (71.9 to 77.3, straddles 75). (b) asc-fast 3: 91.1, n 2 67.7; asc-matched and par at n 1 (94.9, 93.4), the bottom of the grid.
  3. Pace against order: met. Base scenario, 268c's step: (a) n 4 gap -25.2 points (-27.9 to -22.5) = pace -31.1 (-34.0 to -28.2) + order +5.9 (+4.4 to +7.4); (b) n 2 gap -32.3 = pace -32.3 + order 0.0. Phase-two pace is all of the gap; the ascending order helps or is neutral in every scenario. Cost of the slow phase two: the nine are never completed in 100 years at those n.
- Deviations from the brief: none. Choices: solved n is the smallest at which it and every larger n are at or above 75%; grid n 1 to 10; A1 to A4 at every n; normal paired intervals; years compared over paths where both cases reach the six.
- Risks / follow-ups: one batch (paths 0 to 999 of the 10,000 draw) for every case, to match 268c; batch dependence is 278c. In (b) the boundary of asc-matched and par is below n 1 (not resolved). 268c's report section "The retirement order, and a warning about it" is now answered: the guru may want to note it there or in decisions.
- Instruction friction: one entry (2026-12-05, 277c): `read-caller.yml.template` has no `permissions:` block, so a caller copied from it fails at startup (run 47526410370).
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` pass locally; smoke run by hand. Study run 47521753641: read (green; tables.md sha256 cc412eff...). Read run 47526479658: green. Read run 47526410370: startup failure (friction entry), superseded. Later commits (report, copied outputs, read caller, this report): no effect on the run. `standard-checks` on PR 66: green before this commit; its run on this head is started, not read.
- Overview sections likely needing an update: the retirement-order finding (266c, 268c lines in STATUS and OVERVIEW section 6).
- Commit / branch: branch `code/277-phase-two-pace`, PR 66.
