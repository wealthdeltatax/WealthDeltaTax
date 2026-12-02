# 234: A path with no payer is left out of a burden cell and counted

- **Status:** hold; waits for 221c part B to merge
- **Agent:** 5
- **Needs:** 221c
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02 (ruling on 221c part B finding)
- **Depends on:** 221c part B (market paths in the headline run)
- **Read:** `results/household-headline/part-b.md` ("Finding for the guru"); `model/model_v3/core/burden.py` (`m2`); `model/model_v3/out/assemble.py` (`_stats`); how `out_sweeps` leaves out and counts "a draw with no root"

## Goal
With market paths on, one path in 1,000 can have no paying line in the transition window, so its burden is nan, the cell comes out empty at `quick`, and a `final` run would refuse. Ruling: leave such a path out of the cell and count it; never report it as zero (nobody paid, so no burden exists).

## Design
In `_stats`, take the percentiles over the finite draws, record the count left out and the draws kept beside the cell (a field in the output, `n_left_out`), and print it in the run's report line. A cell with no finite draw stays null and a `final` run refuses, as now. Fixed gains: unchanged (no nan path ever). Check other outputs at 1,000 paths in all four horizons and the other schedules for the same cause, and list any.

## Touches
`model/model_v3/out/assemble.py`, `tests/model/model_v3/` (one test: a nan draw is left out and counted; an all-nan cell stays null). Not `burden.py`.

## Acceptance criteria
- The 12 empty `quick` cells of 221c part B are filled and show `n_left_out` of 1 (or the count found).
- Fixed-gains run unchanged (cmp equal).
- The count of cells with any path left out, per output, in the report; the tripwire passes.

## Checks to run
The relevant model tests once on the final commit; CI by pull request.

## Out of scope
Changing what a payer is; any other output.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
