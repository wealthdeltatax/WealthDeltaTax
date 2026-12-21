# 306: What sets the pace of replacement, and which levers shorten it

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 294c, 295c, 298c, 301c (done)
- **Read:** `results/replaced-revenue/report.md`; `results/relaxed-cap/report.md` (294c); `results/replacement-time/report.md` (the 300-year horizon, 295c; check it is the right folder); `results/levy-baseline/report.md` (301c); `core/replacement.py` (the pace `x`, E0 to E3); `core/revenue.py`; `model-specs/swf-redesign.md`; `project/decisions.md` (the six taxes first, the 75% line retired)

## Goal
Replacement of the six taxes takes 40 to 50 years at the pace the model finds feasible, and never in 1 to 32% of paths; pace matters far more than the threshold path or the levy. The author's belief is that wealth outgrows government spending, so replacement is a matter of time. Explain what sets the time and what shortens it.

## Design
1. **The identity.** Write down, in `model-specs/pace.md`, the quantities that decide time to replace: the take as a share of wealth, the growth of wealth against the growth of the revenue to replace, the fund's drag (running cost, refunds), the pace `x`. State the condition under which replacement completes at all (take growth above the replaced tax's growth) and check it against the council's return, wealth and GDP draws.
2. **Decomposition.** On the 268c council, both situations, 200 paths by three seeds at the base cell: of the paths that never finish, how many fail because the take never exceeds the replaced tax (the fundamental fails), because the fund is drawn down (returns), or because the pace rule slows to zero. Median and P90 time to replace, by cause, with the 300-year horizon.
3. **Levers.** One at a time, the time to replace the six (median, P90, never-share): the schedule's ceiling (294c), the pace `x`, the net levy N (301c, N 1 to 3 and the constant levy), the start and end threshold (299c's map), the running-cost rule (304c if merged, else say it is not in), the asset return. Rank by the years saved per unit.
4. **The question.** Is there any setting in the map where all six replace in under 25 years in 90% of paths? If not, which combination comes closest.

## Touches
`model-specs/pace.md` (new), `results/pace-of-replacement/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code.

## Stages
- S1: the spec note and a driver; dispatch with `[run]`; push.
- S2: read, tables, report, change report, pull request.

## Acceptance criteria
- The identity and the completion condition stated and tested against the draws.
- A cause split of the never-finishing paths, both situations, with run id, brief and commit.
- The lever ranking and the answer to the question in 4.

## Out of scope
New model rules, the coupled retirement rule, behavioural response, choosing a baseline.

## Progress (code)
- S1 done: model-specs/pace.md, results/pace-of-replacement/{run.py,tables.py}, workflow. Study run 47817844343 (branch code/306-pace-of-replacement, commit c3788f7): started, not read. S2 next: read via decode_read, write tables.md, report.md, change report, pull request. 304c running-cost rule is not on main (say so).

## Implementation notes
```
Change report
- Task: 306c What sets the pace of replacement, and which levers shorten it
- Files changed: model-specs/pace.md (identity, completion condition); results/pace-of-replacement/{run.py,tables.py,report.md,tables.md,stage1-run47817844343/}; .github/workflows/pace-of-replacement.yml; this brief
- What is different now: the pace, the completion condition and the lever ranking are measured on the 268c council, both situations, 300 years
- New or changed interfaces: none (no model code)
- Acceptance criteria: identity and completion condition stated and tested against the draws: met (six: 19,797 of 19,800 reach it, 3 do not and none finish; nine: unmet replacement lets 396 of 3,948 under it finish); cause split of never-finishing paths, both situations, with run id 47817844343, brief 306c, commit c3788f70: met (six never finish 0 of 600 at base; nine in a 117, of which 115 cause A); lever ranking and answer to 4: met, with the qualification that finish counts unmet replacement and the failure is not dated against the finish (a follow-up); 304c's rule is not on main, so that lever is "not in"
- Deviations from the brief: none
- Risks / follow-ups: clean-finish share inside 25 years needs the failure year in the per-path record; the answer to 4 differs by definition (from start year vs calendar year)
- Instruction friction: none
- Verification: run 47817844343 read (decode_read, sha256 OK), 198 runs, 0 errors, neutral check equal to 268c; check_agent_docs passes; no tests run (no model code); first run's artifact files committed under stage1-run47817844343; later commits have no effect on the run
- Overview sections likely needing an update: replacement pace; levers
- Commit / branch: code/306-pace-of-replacement, PR below
```
