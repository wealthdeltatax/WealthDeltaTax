# 246: Does phase two (income tax, NICs, VAT) drive the L drain? Six taxes only, slower phase two, later phase two

- **Status:** done; retired 2026-12-03 (phase two is about a third of the failures, not most; six only moves the 75 percent boundary from 2.24 to 2.51; merged PR 35; equality with 217c differs by one path since 241c, accepted)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c, 238c, 240c (retired)
- **Read:** `results/commitment-brake/brake.py` (the study-driver pattern); `results/rate-trace/report.md` section 5 and the receipts-against-demand table in `project/decisions.md` (2026-12-02 analysis); `model-specs/swf-redesign.md` section 6 (council options, m_k, phase rule theta) and section 7; `results/screening/sweep.py`

## Goal
In the base point demand D reaches 7.7% of GDP in decade 3 and 9.9% in decade 5 while receipts stall near 9%, and net M1 turns negative as phase two grows. The six phase-one taxes alone are 8.1% of GDP. The guru's inference, not yet tested: the drain is mostly phase two. Test it.

## Design
Study driver pattern as 229c, 235c and 238c: a driver in `results/<folder>/` that wraps or subclasses the existing hooks and restores them; **nothing under `model/` changes**. Base point: household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x of 1, 2, 3, 5, 10%; the no-change point must equal 217c (a count of differences, expected 0). Reuse 233c series and 240c measures (P14a to P14d) for the report. One seed and 200 paths are directional only; say so.
Cases (phase two is income tax, NICs and VAT; the screen opens it when the six are replaced, with m 0.1): (a) as now; (b) **six only** (phase two never opens); (c) phase two at **half** its pace (m 0.05); (d) phase two opens only when the six are **90% replaced and L is at or above target** for 5 years; (e) phase two at **double** pace (m 0.2) as a bracket. Report, per case and x: political success and the P14a to P14d measures; the paths of D, receipts (M1a, M1b, M1c), net M1 and L (median, p10, p90, share of paths with L at zero by decade); T(six, 0.5), T(six, 0.9); the share of the nine replaced at year 100; the year net M1 first turns negative. Say how much of the drain is phase two, and where the 75% boundary x sits in (b) and (c) against 2.24% now.

## Touches
`results/phase-two/` (driver, report, small csv). Nothing under `model/`.

## Acceptance criteria
- Case (a) equals 217c (0 differences); (b) to (e) each have the full table.
- The report answers: with the six only, does L still reach zero at the median, at which x, and where is the 75% boundary.
- Limits of the study listed (one seed, 200 paths, household arm approximate).

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; reversal; wealth growth cases (237c, 247c); the legacy arm.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** Blocks 0 to 3: driver `results/phase-two/run.py` (25 runs: 5 cases x x of 1, 2, 3, 5, 10), `tables.py`, `report.md`, equality check (two code states), `tests/project` (102 passed), PR opened.
- **Next:** author or guru: decide whether the equality criterion for case (a) is met (see Decisions 4); then merge.
- **Decisions:** (1) x of 1, 2, 3, 5, 10 at E0, n 3, p 0.75, o 20. (2) (d) is a latch (Phi_six >= 0.9 and L >= L* for 5 years, tested at the end of a year, effective the next). (3) (a), (c), (e) use the unmodified hook; m by row I-D8p. (4) Case (a) equals the stored 217c, 233c and 240c results with 0 differences on the code before 241c, but not on current main: one dust path differs since 241c changed the dead-line tolerance (no failure share changes). Not merged for that reason.
- **Gotchas:** `NPY_DISABLE_CPU_FEATURES=X86_V4`; parse arguments before loading `sweep_series3.py`; `sweep_series4.py` and the series4 file do not exist before 240c (a worktree at an older commit needs them copied).
- **Resume:** `git checkout brief/246-phase-two`.
- **Not run:** a re-closing gate or other thresholds for (d); the three phase-two taxes separately; more than 200 paths; x between grid points.
- **State:** done, not merged (NEEDS THE AUTHOR: equality criterion)
<!-- progress:end -->

```
Change report
- Task: 246c does phase two drive the L drain? (study, no model change)
- Files changed: results/phase-two/run.py (driver), tables.py, report.md, boundary.csv, by_case_x.csv, series_by_case_x.csv, equality.json, phase_two_points.json, phase_two_paths.npz, phase_two_series.npz; this brief.
- What is different now: the inference that phase two is the main drain does not hold. At x 5% the political failure share is 75% as now and 51% with the six only (phase two is 32% of the failures; 27% to 30% at x 3 and 10, 14% at x 2). With the six only the median L reaches zero only at x 10% (year 61, against 37 now); the 75% boundary moves from 2.24 to 2.51 (half pace 2.32). By pace (m 0, 0.05, 0.1, 0.2) failure at x 5% is 51, 62, 75, 85%. Gating phase two on the six being 90% replaced and L at target for 5 years changes almost nothing (74% against 75%).
- New or changed interfaces: none (run.py: `python -I results/phase-two/run.py`).
- Acceptance criteria: five cases at x 1, 2, 3, 5, 10 with 200 paths: met. Measures P14a to P14d, L by decade, net M1 and boundary x: met. Equality of (a) with 217c: met on the code before 241c (0 differences in all counts), not met on current main (one path differs since 241c; one headline measure, D_over_3A_max_median, 1.6108 to 1.6104; no failure share changes).
- Deviations from the brief: none in method. Equality is reported for two code states.
- Risks / follow-ups: 200 paths and one grid (boundary bracketed at x 2 to 3 in every case). The stored 217c, 233c and 240c files predate 241c; the guru may want them regenerated. Net M1 first turns negative in the same year as the first unmet commitment on 198 or more of 200 paths; not explained.
- Instruction friction: none
- Verification: `tests/project` 102 passed; check_agent_docs and build_lane_plan --check run clean; equality as above; every figure in the report checked against the saved outputs. Not run: `rough` (no model code touched); CI `fast` starts on the pull request, not read.
- Overview sections likely needing an update: the phase-two drain (about a third of failures, not most).
- Merge: NOT merged, NEEDS THE AUTHOR (equality criterion on current main)
- Commit / branch: brief/246-phase-two
```
