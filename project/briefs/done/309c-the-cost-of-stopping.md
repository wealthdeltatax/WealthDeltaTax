# 309: The cost of stopping: the largest promise outstanding and the taxes to restore, by year

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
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
- S1, S2, S3 done: spec note; driver; run 47905438729 (smoke and core green) read; `results/cost-of-stopping/report.md` and `tables.md`; PR 97.
<!-- progress:end -->

## Implementation notes

```
Change report
- Task: 309c, the cost of stopping
- Files changed: model-specs/cost-of-stopping.md (definitions of (a) to (e) and the code they read); results/cost-of-stopping/{run.py,tables.py,report.md,tables.md,run-47905438729/}; .github/workflows/cost-of-stopping.yml (smoke and core legs); this brief
- What is different now: the cost of stopping is measured at N = 1 to 100 for fixed and three descents, both situations, 200 paths. The high start cuts the promise to keep (liab30, the carried unpaid refund plus the claim if every payer line fell 30%) by 54% to 84% to year 10 on all three descents, by 71% to 84% to year 30 and 46% to 72% at 50 on the two 100-year descents (w1m_n20 returns to +1% to +18% of fixed from year 20); at year 100 every descent owes more (+5% to +121%). The tax to restore (D) is zero to year 5 and smaller on the slow descents in years 20 to 50 (-5% to -60%); at year 100 it is -17% to -32% in a and +1.5% in b. The fund covers the 30% claim on 95% or more of fixed paths at every N and on 76% to 100% of the descents' (lowest: b, w10m_n100, N = 50). The worst year is N = 100 in every cell
- New or changed interfaces: none (no model code, no accessor)
- Acceptance criteria: definitions for (a) to (e) with the code they read: met (spec note); the table for each N, path and situation with run id, brief and commit: met (tables.md: run 47905438729, 309c, e75bd5c0); a statement of whether the high start shrinks (a) and (c), with numbers: met (report.md); the worst year across N and the P90, both situations: met
- Deviations from the brief: the refund liability is derived from the refund rule (the brief's item 3), at most, with falls of 20% and 30% for A4 and A2 and no claim for A1 and A3 (not falls in wealth); the descents are the log-linear shape
- Risks / follow-ups: the year-100 claims are large (percent of year-100 GDP, payers' wealth several times GDP) and are upper bounds: compare cells, not levels; a stock accessor for E_cash would replace the cap by the kernel's own value (a model change, a later brief if the table is wanted exact); the fund reaches 1,000 to 5,600 per cent of GDP in some year-100 cells, read as the model gives it and not checked here; a rule for stopping or winding down is a later brief
- Instruction friction: none (a push of a new study workflow started its run about three minutes late and an empty `[run]` retrigger was pushed meanwhile; it only produced a second failed run, no instruction failed)
- Verification: local doc checks pass (check_agent_docs, build_lane_plan --check); study runs 47904257668 (driver complete, tables.py slip), 47905438729 (smoke and core green, read, cells.csv sha256 matches); the lines' payer share equals B1a to 4e-14 pp; standard-checks on PR 97: not read at writing
- Overview sections likely needing an update: the phased design (299c) and the transition burden: add the cost of stopping
- Commit / branch: code/309-cost-of-stopping, PR 97
```
