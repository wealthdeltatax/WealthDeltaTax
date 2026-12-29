# 534: Close four differences between the model and WDT.md

- **Status:** hold; built on `code/534-close-differences`, checks green; merges after 531c
- **Agent:** 3
- **Needs:** ~531c, ~508c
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

## Released 2026-12-29: order and conflicts (author, with the guru)

- Build on a branch from `code/508-new-design`, not `main`: 508c's model fixes are not merged. If 508c changes the model again, merge its branch in. Open the pull request only after 508c is merged, after merging `main`. Agent 3 builds 531c, 534c, 536c, 514c in that order, each branch stacked on the one before, and they merge in that order. `runner/runner.py` is at 671 of 675 lines: new lever readers go in the modules 531c makes, not in it.
- The fifth item is already done: by the author's ruling of 2026-12-29, 508c writes off every lien, Route B included, down to the threshold each year. Do not build it again; test that the other items keep it. The units part of item 4 (the threshold room in `settle`) is still to do.
- Possible conflict: item 2 works on the lien code 508c changed (`runner/arm.py`, `runner/booking.py`).
- Possible conflict: item 3 changes Route D auctions (`core/declare.py`, `core/kernel.py`), which 543c S2 also changes. This brief goes first.
- The rerun of the affected 508c cells comes after the merge and takes runners: see the run order in `project/STATUS.md`.

## Added to the rerun after the merge (author, 2026-12-29)
- Run 508c's declaration cells (ratios 0.5, 1, 2; hazards 5% and 20%) on new-endpoint as well as new-area, on the same seeds and paths, so only the assessment rule differs.
- Report, under each rule: the tax an upward correction adds, the basis moved down with no refund (item 3), and receipts, for honest and misdeclaring holders.
- A correction is taxed as the change from the declared basis (`WDT.md` 4.7), not re-rated. Say what a low declaration followed by a correction saves under end-point by splitting the rise.

## Fix before merge (guru, from 548c, 2026-12-29)
`results/548c-build-review/report.md`, 534c:
2. With `units_in_base on`, a lien left unpaid must not leave the floor's write-off record while the holder still has units.
3. At death, liens are reduced by the refund before they are collected (`WDT.md` 5.1), the forced Route D lien included.
A test for each. Finding 1 (author, 2026-12-29): no change to `auction_fall`. Its random hazard calls any fall, however small, so report its cost as a worst case; 543c S2 brings the three-body check.
