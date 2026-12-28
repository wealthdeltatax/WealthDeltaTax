# 534: Close four differences between the model and WDT.md

- **Status:** hold; agent 3 (author, 2026-12-28); after 508c is read; first of the briefs behind it
- **Agent:** 3
- **Needs:** 508c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name; `project/WDT.md` 4.6, 4.7, 5.1, 7.6, 12

## Goal
The model follows the ruled design on the four points that 508c only labels.

## Design
1. Dropped: Route D bills wait for the window's end, as the code does (author on 527g, `model-specs/route-moves.md` A10, A11, A16). No change.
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

## After 508c's rerun (guru with the author, 2026-12-28)

- Fifth item: Route B and forced Route D liens are capped at the threshold each year, as 508c now caps the pension lien (WDT 3.6; `runner/booking.py`). Today they are capped only when collected (`project/brief-suggestions.md`, 508c).
- With item 4: the threshold room in `settle` leaves out fund units, which the yearly cap counts.
- After the merge, rerun the 508c cells these fixes affect, with them on (author). Say which cells they are.
