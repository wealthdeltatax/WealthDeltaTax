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
