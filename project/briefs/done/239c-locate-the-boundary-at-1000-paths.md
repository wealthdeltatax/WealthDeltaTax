# 239: Locate the political-success boundary properly: x between 2% and 5%, 1,000 paths

- **Status:** done; retired 2026-12-03 (boundary located at 1,000 paths: x = 2.26%)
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
- **Done:** all blocks: driver, 36-point run (3 seeds x 12 points x 1,000 paths), analysis, report, `tests/project`.
- **Next:** pull request; merge when `fast` passes.
- **Decisions:** seeds 20261118 (217c), 20261125, 20261202; E1 run at all three seeds; boundary by linear interpolation of the pooled share, interval by a path bootstrap (paths resampled within seed, jointly across x).
- **Gotchas:** the 1,000 paths at the 217c seed are a fresh draw, not an extension of the 200.
- **Resume:** `NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/boundary/boundary.py --workers 2` (141 s), then `python -I results/boundary/analyse.py`.
- **Not run:** `rough` and the model suites (nothing under `model/` changed; main's new commits touch no `model/` or `tests/` path).
- **State:** done, awaiting CI
<!-- progress:end -->

```
Change report
- Task: 239c, locate the political-success boundary at 1,000 paths
- Files changed: results/boundary/boundary.py (driver, reuses sweep.py and sweep_series2/3 unchanged); analyse.py (boundary, bootstrap, seeds, 217c agreement); report.md; tables.md and boundary.json (generated); boundary_points.json, boundary_paths.npz, boundary_series.npz, repro217_points.json (data, 2.8 MB); this brief (progress block, report)
- What is different now: household E0 boundary on the 75% political line is x = 2.26% (95% interval 2.21 to 2.31%), from 3 seeds x 1,000 paths; the 200-path bracket (2 to 3%) is replaced by a located value
- New or changed interfaces: none (results scripts only)
- Acceptance criteria: boundary x and interval stated, seeds compared (single-seed 2.323, 2.214, 2.239; SD 0.057 against bootstrap SE 0.048; seed equality not rejected at any of 9 x) MET; 200-path points agree with 217c within noise: political success 8 of 8, fund failure 8 of 8, T six 0.9 8 of 8 (exact binomial p >= 0.05; driver reproduces 217c with 0 differences in 6 of 6) MET; size 2.8 MB and time (7.7 s per point, 47 s per seed, 141 s total on 2 workers) reported MET
- Deviations from the brief: E1 run at all three seeds, not only one; x grid 1 to 10 as the brief says (9 points: 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 10)
- Risks / follow-ups: interval is sampling error only; one schedule, o 20 bp (217c: o 55 moves the boundary below 2%); a rerun after 237c is 141 s; an x = 2.25 point would pin the crossing directly (PCHIP and linear differ by 0.002)
- Instruction friction: none
- Verification: boundary.py --repro (0 differences in 6 points); tests/project 93 passed; check_agent_docs.py and build_lane_plan.py --check clean; rough not run (nothing under model/ touched)
- Overview sections likely needing an update: the screening results line (boundary located at 2.26%)
- Commit / branch: brief/239c-boundary-1000-paths
```
