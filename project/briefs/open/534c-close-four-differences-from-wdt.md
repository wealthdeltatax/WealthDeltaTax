# 534: Close four differences between the model and WDT.md

- **Status:** hold; after 508c is read
- **Agent:** none
- **Needs:** 508c
- **Length:** 2
- **Asks:** these can change figures of 508c: rerun any of its cells after the fix, or keep 508c as labelled
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name; `project/WDT.md` 4.6, 4.7, 5.1, 7.6, 12

## Goal
The model follows the ruled design on the four points that 508c only labels.

## Design
1. Route D bills under a window: hard resets and auctions are assessed at the window's end (author on 527g, `model-specs/route-moves.md` A10, A11), as the code does. Change nothing for soft resets until A16 there is answered.
2. A refund on any route reduces an outstanding Route B or forced Route D lien first (5.1).
3. A corrective auction never refunds; a lower bid moves the basis down, and the fall is left out of the next change (4.7; author on 527g, `model-specs/route-moves.md` 3.3).
4. Units count in the threshold's index and the refund claim (7.6).
Each behind its existing lever or a new one that is off by default.

## Touches
`model/model_v3/core/`, `tests/model/model_v3/`, `project/WDT.md` 12.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
A hand case for each; with the levers off, byte for byte as before.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Anything not listed.

## Open questions
None.
