# 356: Re-solve the pace x under the external anchor

- **Status:** ready (gates 288c and 350c S2)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none; if no x from 5 up reaches the 75% target in a situation, report it and stop (NEEDS THE AUTHOR)
- **Author/date:** K. Ogata with the guru, 2026-12-10 (from 341c S3 and its brief suggestion)
- **Depends on:** 341c (done), 268c, 292c
- **Read:** `results/line-anchor/report.md` (S3, 'What this does not say'); `results/council-scenario/run.py` (the `solve` stage, lines 222 to 273) and `solve_a_20261118.json`; `model-specs/pace.md`; `model-specs/line-anchor.md`

## Goal
The council's pace x (23.7 in (a), 49.4 in (b)) is the largest x with 75% political success under the council rule, solved for the arm as it was (`line_anchor: arm`, `persons`). The headline point uses `line_anchor: external` and `line_growth: cohort` (author, 2026-12-09). Under them 341c measured political failure of 57 to 60% in (a) and 83 to 87% in (b) at the old x, partly because x is too high for the smaller base. Solve x again under the headline setting, so the headline, 350c's study and 288c use one pace and nothing is run twice.

## Design
Use the existing `solve` stage of `results/council-scenario/run.py` unchanged in its rule (the largest x with 75% political success, scenario none, 1,000 paths, path bootstrap interval, the grid and the same two seeds 20261118 and 20261125), with the levers `line_anchor: external` and `line_growth: cohort` set for both situations. Add them as arguments (default off, so the committed solves still reproduce byte for byte). Report per situation: x_star, x_used (the rounded value), the 95% interval, the curve, the share above the grid, and the change from 23.7 and 49.4; the six's and the nine's median year to replace, never-share, political failure and unpaid refund at the new x against the old x (the 341c cells). If the curve never reaches 75% at x = 5 in a situation, say so with the curve and stop: that is a finding about the anchor, not a number to force.

## Stages
- S1: the arguments, the dry run (tiny), the workflow `council-solve-external.yml` (dispatch only, name `code 356c solve`)
- S2: the full solve on Actions (both situations, both seeds), read it, write `results/council-scenario/solve-external.md` and the change report; the committed `solve_*_*.json` are not overwritten (new files with `_external`)

## Touches
`results/council-scenario/run.py` (arguments only), a new workflow, `results/council-scenario/solve-external.md` and the two new solve files.

## Acceptance criteria
- The old solves reproduce (same x_star with the arguments off).
- A solve for each situation and seed under the headline setting, with its interval and curve, or the stated finding that none reaches 75%.
- The report gives the new x for the author to rule on; no default and no register row changes.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire (it must not move; no `model/` file is touched).

## Out of scope
The headline run; changing the 75% rule; any lever default; the register row (the guru enters it after the author rules).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
