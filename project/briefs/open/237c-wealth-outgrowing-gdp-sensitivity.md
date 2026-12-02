# 237: Sensitivity: wealth that outgrows GDP (screening rerun, no model change)

- **Status:** hold; waits for 235c and 236r
- **Agent:** none
- **Needs:** 235c, 236r
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c (the growth law and c), 236r (the range)
- **Read:** `results/rate-trace/report.md`; `research/notes/` note from 236r; `results/screening/sweep.py`; `model-specs/inputs.md` (return and consumption rows)

## Goal
Test whether L still empties if private wealth over GDP rises at the rate recent UK history suggests. The author's question is whether the receipts side is too pessimistic.

## Design
Use the parameters 235c names (return mean, c, saving) to set, through the existing inputs only (no code change), three wealth-growth cases from 236r: flat (as now), central and high. Rerun the household base point and x of 1, 2, 5, 10% at E0, 200 paths, saving the series of 233c plus wealth over GDP. Report by case: wealth over GDP by decade, M1a, receipts, D, M1, L at years 10, 25, 50, 100, share of paths with L at zero, the political success share, and the boundary x at 75%. State plainly how much of the political failure is the receipts side.

## Touches
`results/wealth-growth/`; nothing under `model/`.

## Acceptance criteria
- Three cases, all five x, the base point detail, one table of boundary x by case.
- The report says whether the L drain remains in the high case and at what wealth growth it stops.
- Equality of the flat case with 217c (a count of differences, expected 0).

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; a new schedule; legacy arm.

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
