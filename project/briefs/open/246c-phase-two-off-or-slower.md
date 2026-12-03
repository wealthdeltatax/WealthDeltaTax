# 246: Does phase two (income tax, NICs, VAT) drive the L drain? Six taxes only, slower phase two, later phase two

- **Status:** ready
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
- **Done:** Block 0: branch `brief/246-phase-two`, `results/phase-two/` skeleton. Read `brake.py` (pattern), `replacement.py` (phase rule), `sweep.py`, `sweep_series4.py` (240c measures).
- **Next:** Block 1: driver `results/phase-two/run.py`: (a) plain, (b) six only and (d) gated = a `Replacement` subclass put in place for the run and restored; (c) m 0.05 and (e) m 0.2 through row I-D8p. Block 2: runs and equality. Block 3: tables, report, change report, PR.
- **Decisions:** (1) x of 1, 2, 3, 5, 10 (the brief) at E0, n 3, p 0.75, o 20. (2) (d) is a latch: phase two opens once Phi_six >= 0.9 and L >= its target for 5 years running, tested in `after`, effective the next year. (3) (a), (c), (e) use the unmodified hook (m by row), so (a) equals 217c by construction and is also compared with the saved files.
- **Gotchas:** `NPY_DISABLE_CPU_FEATURES=X86_V4`; parse arguments before loading `sweep_series3.py` (it rewrites `sys.argv`).
- **Resume:** `git checkout brief/246-phase-two`; continue at Block 1.
- **Not run:** everything.
- **State:** in progress (block 0)
<!-- progress:end -->
