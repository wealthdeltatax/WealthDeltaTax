# 531: Split the runner and the waterfall so lever briefs stop colliding

- **Status:** hold; built on `code/531-split-runner`, checks green; merges after 508c
- **Agent:** 3
- **Needs:** ~508c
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

## Released 2026-12-29: order and conflicts (author, with the guru)

- Moved to agent 3 and put first, so the three lever briefs behind it are built on the split and do not collide.
- Build on a branch from `code/508-new-design`, not `main`: 508c's model fixes are not merged. If 508c changes the model again, merge its branch in. Open the pull request only after 508c is merged, after merging `main`. Agent 3 builds 531c, 534c, 536c, 514c in that order, each branch stacked on the one before, and they merge in that order.
- Possible conflict: 508c changes `runner/arm.py` and `runner/booking.py`; this brief moves code out of `runner.py` and `core/waterfall.py`. A later 508c fix in either of those two must be carried into the moved module by hand.
- Do not run the split against 508c's running commit or edit its workflow.
