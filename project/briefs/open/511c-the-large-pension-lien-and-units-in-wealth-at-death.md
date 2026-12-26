# 511: The large pension lien and units in wealth at death

- **Status:** ready; agent 6 (author, 2026-12-26); from main once 507c (PR 329, which must be merged first) is merged; first of the chain 511c, 508c
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 507c (PR 329)
- **Read:** `project/brief-suggestions.md` (the 507c lien entry and the 506c death-wealth entry); `model/model_v3/core/{kernel,revenue}.py`, `runner/arm.py`; `results/507c-fund-units/run.py` (cell `bills-half`)

## Goal
Remove two faults before 508c runs the new design.

## Design
1. Trace why `bills-half` builds a pension lien of about 14 million per adult line against a pension of 0.83. Fix the cause, not the tolerance; restore the old tolerance if the fix allows. If it is correct behaviour, say why, with the path, years and cash flows.
2. `death_wealth` and `type_wealth` include units held at the unit price.

## Touches
The files above, their tests, `project/brief-suggestions.md` (your two entries). Chain: branch `code/511-faults-and-rerun`; open a pull request after 511c, then carry on with 508c on it (from `main` if merged meanwhile). Never a second pull request on top.

## Stages and session budget
One stage.

## Acceptance criteria
- A test that fails today for each fault.
- With `fund_units` off and refunds in cash, output is byte-identical.
- State what 507c's reported figures the fixes change, from a rerun of its `base`, `bills-half` and `share0` cells.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
New rules; defaults.

## Open questions
None.
