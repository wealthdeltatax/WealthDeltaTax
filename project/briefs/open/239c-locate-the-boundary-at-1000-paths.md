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
- **Done:** block 0 (branch, skeleton); block 1: driver `results/boundary/boundary.py` (reuses sweep.py, sweep_series2/3 unchanged), wiring check reproduces 217c exactly (0 differences in 6 of 6 points, 200 paths); block 2: the run, 3 seeds x (E0 at 9 x + E1 at 3 x) x 1,000 paths = 36 points, 141 s on 2 workers, files 2.7 MB.
- **Next:** `analyse.py` (boundary x, bootstrap interval, seed comparison, 200-path agreement), fill `report.md`, `tests/project`, change report, PR.
- **Decisions:** seeds 20261118 (217c), 20261125, 20261202; E1 run at all three seeds (cheap); boundary by linear interpolation of the pooled political success, interval by a path bootstrap (CRN: paths resampled jointly across x within a seed).
- **Gotchas:** 1,000 paths at seed 20261118 is a fresh sample, not an extension of the 200-path one (ar1_paths draws a row of paths per year).
- **Resume:** `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/boundary/boundary.py --workers 2` (141 s) rebuilds the three data files.
- **Not run:** rough (nothing under model/ touched).
- **State:** in progress (block 3: analysis)
<!-- progress:end -->
