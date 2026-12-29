# 536: Build the route moves: B to D and Route D sales

- **Status:** hold; built on `code/536-route-moves`, checks green; merges after 534c
- **Agent:** 3
- **Needs:** ~534c, ~508c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 527g merged; A1 to A16 ruled; 534c (liens first)
- **Read:** `model-specs/route-moves.md` sections 3 to 5; `model/model_v3/core/kernel.py`; `core/window.py`; `runner/switches.py` (`settlement`); `runner/arm.py` (`post`, `settle`)

## Goal
The model carries the route moves that change aggregates (spec 4.2), each a lever, off by default.

## Design
Spec 4.3, items 3 and 4, in that order; item 1 is 534c. A move to D is a soft reset; every reset and sale is billed at the window's end; part of a holding may move. Shares of holdings moving or sold are inputs with no default value other than 0.

## Touches
`model/model_v3/core/kernel.py`, `core/window.py`, `runner/switches.py`, `runner/arm.py`, `levers.json`, `lever_smoke/`, `tests/model/model_v3/`, `model-specs/lever-register.md`, the budget rows in `model-specs/architecture.md`.

## Stages and session budget
- S1: `route_b_to_d_share`. Push.
- S2: `route_d_sale_share`, with the B lien falling due at a sale. Push.

## Acceptance criteria
Each lever off: equal to today byte for byte. Each on: a hand case from the spec reproduced in a test.

## Checks to run
The new test files, each lever's smoke entry, `standard-checks` on the pull request.

## Out of scope
A ↔ C and D → B moves, private borrowing, the liquidity facility, `WDT.md`.

## Open questions
None; the spec's questions are ruled.

## Released 2026-12-29: order and conflicts (author, with the guru)

- Build on a branch from `code/508-new-design`, not `main`: 508c's model fixes are not merged. If 508c changes the model again, merge its branch in. Open the pull request only after 508c is merged, after merging `main`. Agent 3 builds 531c, 534c, 536c, 514c in that order, each branch stacked on the one before, and they merge in that order. `runner/runner.py` is at 671 of 675 lines: new lever readers go in the modules 531c makes, not in it.
- Possible conflict: `runner/arm.py` (508c, 534c), `core/kernel.py` (534c, 514c, 543c S2).

## Fix before merge (guru, from 548c, 2026-12-29)
`results/548c-build-review/report.md`, 536c:
1. A lien that moved to Route D must fall due when a D price is realised (`route-moves.md` A4: the lien stays with the person).
2. A refund on a D or B sale at a loss must not be lost under `refund_form today` for want of the state's stake on Route A.
A test for each from the report's case. Finding 3 (no grace period on a move) stays as the lever's note has it.
