# 239: Locate the political-success boundary properly: x between 2% and 5%, 1,000 paths

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c (retired: no fault, so no model fix to wait for; 237c may change the calibration later and a rerun then is cheap), 217c (stage 2)
- **Read:** `results/screening/report.md` (the x boundary, readings 1 to 3, what it does not say); `results/screening/sweep.py`; `results/screening/sweep_series3.py`; `model-specs/swf-redesign.md` section 11

## Goal
The screen brackets the 75% line between x of 2% and 5% (household) and between 1% and 2% (legacy), on 200 paths where one path is half a point. Locate it, with an error you can state.

## Design
Household arm, E0, n 3, p 0.75, o 20 bp, the 217c schedule. x at 1.5, 2, 2.5, 3, 3.5, 4, 5 (and 1, 10 for continuity), 1,000 paths, three seeds (the 217c seed and two others) to separate seed noise from path noise. Save the same series as 233c. Report political success with a 95% interval, fund failure share, T(six, 0.9) and the fill year, and read off the boundary x at 75% with its interval. Also the same at E1 for the limit case at the lowest three x. State the run time per point and per seed.

## Touches
`results/boundary/` (driver, report, npz kept under 10 MB; thin the series and say how). Nothing under `model/`.

## Acceptance criteria
- The boundary x and its interval stated; seeds compared.
- 200-path points agree with the 217c table within the stated noise (a count).
- Size and time reported.

## Checks to run
`tests/project`.

## Out of scope
The legacy arm; other schedules; model changes.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0 (branch brief/239c-boundary-1000-paths, report skeleton)
- **Next:** read report.md, sweep.py, sweep_series3.py, swf-redesign s11; write driver
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** in progress (block 0)
<!-- progress:end -->
