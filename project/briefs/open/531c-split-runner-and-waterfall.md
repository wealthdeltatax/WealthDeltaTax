# 531: Split the runner and the waterfall so lever briefs stop colliding

- **Status:** hold; agent 6 (author, 2026-12-27); after 508c is merged
- **Agent:** 6
- **Needs:** 508c, ~530c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name

## Goal
A new lever adds a module and one line, not an edit to the same lines of `runner.py` and `core/waterfall.py`.

## Design
1. Move the lever readers and prerequisite checks out of `runner.py` (671 of 675 lines); one `HORIZONS`.
2. Move the lever hooks of `core/waterfall.py` into their own modules, called from a sorted list.
3. No behaviour change.

## Touches
`model/model_v3/runner/`, `core/waterfall.py`, `model-specs/architecture.md` budget rows, tests.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Tripwire and smoke outputs byte for byte as before; `runner.py` at least 25 lines under budget.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Anything not listed.

## Open questions
None.

## After 508c's rerun (guru with the author, 2026-12-28)

Recount the line figures after 508c merges. The I1 check moved to `runner/booking.py`.
