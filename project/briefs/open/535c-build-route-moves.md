# 535: Build the route moves: B to D and Route D sales

- **Status:** hold (draft from 527g; waits for A11, A12 and A15 of `model-specs/route-moves.md` section 5 and for 508c to be read)
- **Agent:** none
- **Needs:** 527g, 534c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 527g merged; A11, A12, A15 answered (the rest ruled); 534c (liens first, D bills due at once)
- **Read:** `model-specs/route-moves.md` sections 3 to 5; `model/model_v3/core/kernel.py`; `core/window.py`; `runner/switches.py` (`settlement`); `runner/arm.py` (`post`, `settle`)

## Goal
The model carries the route moves that change aggregates (spec 4.2), each a lever, off by default.

## Design
Spec 4.3, items 3 and 4, in that order; items 1 and 2 are 534c. A move to D is a soft reset; a D sale is billed at the window's end; part of a holding may move. Shares of holdings moving or sold are inputs with no default value other than 0.

## Touches
To be listed when released, with the `brief-template.md` checklist for new levers (lever register, budgets, smoke files, tests).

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
Those of the spec, until answered.
