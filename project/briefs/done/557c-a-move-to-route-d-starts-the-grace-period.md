# 557: A move to Route D starts the death grace period

- **Status:** done; PR 365 merged and retired 2026-12-31
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-31
- **Depends on:** 536c
- **Read:** `project/WDT.md` 4.4, 4.8; `model-specs/route-moves.md` 1.3 and 3; `results/548c-build-review/report.md` item 3

## Goal
`move_b_to_d` leaves `t_reset` alone, so a moved holding is auctioned at death as if never reset. Start the grace period with the move.

## Decisions (author, 2026-12-31)
A move is a soft reset as long as it has a self-declaration at the transition window. It can also be a hard reset (owner-directed auction), which starts the grace period too.

## Design
- The move as built (declaring the previous record, nothing due) starts the grace period (spec 1.3: "To the old figure ... still starts the grace period").
- The hard reset by auction is not built; do not build it here.
- `t_reset` is one number a line. Do not let a moved share waive the death auction on the line's older unreset Route D holding without saying so: carry the moved part apart if it is cheap, else choose, state the direction and size of the error.

## Touches
`model/model_v3/core/kernel.py`, `levers.json` note, tests; the `WDT.md` 12 row is the guru's.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
548c's case (`death_waiver any`, move at year 1, death at year 2) is waived. With `route_b_to_d_share` 0, byte-equal to main.

## Checks to run
The hand case; `standard-checks` on the pull request.

## Out of scope
Large runs; other route changes.

## Conflicts
554c (agent 5) also edits `core/kernel.py`. Whichever merges second merges main first.
