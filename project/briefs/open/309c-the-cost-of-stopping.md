# 309: The cost of stopping: the largest promise outstanding and the taxes to restore, by year

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 299c, 303c (done)
- **Read:** `results/phased-design/report.md`; `core/waterfall.py` (S, L, refunds, the carried refund); `core/threshold.py` (the path); `model-specs/swf-redesign.md`; `results/transition-burden/report.md`

## Goal
The author designs the high start threshold so that a failure is cheap: few payers, small refund liabilities, small economic shock. Measure it. If the WDT halts at year N, what does it owe, and what has to be put back?

## Design
1. **At each year N (1, 2, 3, 5, 10, 20, 30, 50, 100), on each path:** (a) the refund liability outstanding, the unpaid and the claims that would fall due if every payer line's wealth fell as in A1 to A4, as a share of GDP; (b) the fund (S + L) against it, the coverage ratio; (c) the revenue of the taxes already cut, `D_N`, as a share of GDP: the hole if the cut taxes must be put back; (d) the number and share of households that have paid WDT; (e) the share of the lost revenue that WDT receipts would still carry.
2. **Reading.** The cost of stopping at N is (a) the promise to keep and (c) the tax to restore. Report the worst year across N and the P90, both situations, for fixed and for the descending paths of 299c (£10m over 100, £1m over 20, £2m over 100), 200 paths.
3. If the refund liability is not a stock in the code, derive it from the refund rule and the lien, and say how in the spec note.

## Touches
`results/cost-of-stopping/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), `model-specs/cost-of-stopping.md` (the definitions, before the driver), its workflow. No model code unless a stock must be exposed (one accessor and a test).

## Stages
- S1: the spec note; push. S2: the driver; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- Definitions for (a) to (e) with the code they read.
- The table for each N, path and situation, with run id, brief and commit; a statement of whether the high start shrinks (a) and (c), with the numbers.

## Out of scope
Any rule for stopping or winding down (a later brief if the table shows a need), the cost of political reversal.

<!-- progress:start -->
- S1 done: `model-specs/cost-of-stopping.md` (definitions of (a) to (e), derived from the refund rule because the code keeps no refund stock; no model change, no accessor).
- S2 done: `results/cost-of-stopping/{run.py,tables.py}`, `.github/workflows/cost-of-stopping.yml`. Run 47904257668 (stages smoke 40 paths and core 200 paths, commit 3d95142): started, not read. It appeared about three minutes after the push; an empty `[run]` commit (65f6936) was pushed meanwhile in case the first push had started nothing, so a second run may exist: read the one on 3d95142, and say if both ran.
- Run 47904257668 read: the driver ran (core: all 8 cells in 6 to 7 s; the lines' payer share equals B1a to 1e-14), `tables.py` failed on a line (`rows` unassigned; a slip of mine). The run on 65f6936 failed the same way. Fix pushed with `[run]` (the driver is unchanged, so the numbers are the same; the run's artifacts cannot be downloaded, so the tables need a rerun): new run id in the next line.
- S3 to do (next session): decode each leg of the run, fill `results/cost-of-stopping/report.md` and `tables.md`, change report, pull request.
<!-- progress:end -->
