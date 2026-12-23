# 493: Record fund coverage and the council's release

- **Status:** unassigned; after 491c merges (both edit `waterfall.py`, and the records must hold when stepped); before 488c dispatches (author, 2026-12-23)
- **Agent:** none
- **Needs:** 491c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-23
- **Depends on:** 481c (the release), 490g (the decision brief)
- **Read:** `results/490g-fund-boundary/decision.md` section 2; `model/model_v3/core/{record,council_policy,waterfall}.py`; `results/484c-pilot/engine.py`

## Goal
488c reports whether spending is covered, and whether the release fired. Records only: no result of the model changes.

## Design
1. **Release.** The record counts `release_cut` (`council_policy.py:169`) as well as `cap_cut` and `rebate` (`record.py:90`).
2. **Coverage, per path and year:** `T + p L >= D`.
   - `L` only, not S + L (S is for refunds).
   - `T` = receipts less refunds, less the top-up of S and any repayment of the government backstop.
   - `p` = that path's mean return less GDP growth over the last 3 years, less the running cost, floor 1%. No later year is read. Do not deduct the cost from T as well.
   - `D` = the replaced revenue of the year; also a second measure with the completed-plan D.
3. **Outputs** in the run's rows, for both D measures: share of paths covered at years 30, 100, 200 and 300, and the median of `(T + p L) / D` at those years; `T`, `p L` and `D` as % of GDP (medians). Years where D is 0 count as covered and their share is reported.

## Touches
`model/model_v3/core/{record,waterfall}.py`, `results/484c-pilot/engine.py`, their tests under `tests/model/model_v3/`, the budget rows in `model-specs/` if needed.

## Stages and session budget
- S1: both records, tests, push, pull request.

## Acceptance criteria
- A test where the release fires reads `release_changes` above 0.
- A hand-computed two-path case matches the coverage outputs.
- The new records are equal with `council_stepping` on and off (a small council case).
- Every output that existed before is byte-identical on the rough run.

## Checks to run
The new and changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Any release or size rule; a new study run (488c reads these).

## Open questions
None.
