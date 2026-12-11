# 366: Rerun the ledger size study with the horizon set before the context

- **Status:** ready (secondary; the sizes in the ledger are provisional until it is merged)
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (from 362c and the 288c go judgement)
- **Depends on:** 362c (done), 316c, 359c (done)
- **Read:** `results/ledger-sizes/run.py` (lines 15 to 30); `results/headline/run.py` (line 78: `cs.ARGS.horizon = H`); `results/ledger-sizes/report.md`; `model-specs/assumptions-ledger.md` (rows N10, N12, N15, N17, N19, N22, N31); `results/council-scenario/pace-map-tranche.md`

## Goal
362c's study imported the headline driver in its dry mode (horizon 30) and reset `HM.H` to 300 after the import. The council's context draws its paths at `cs.ARGS.horizon`, set at import time, so every cell ran 300-year logic on 30-year paths: the default reported 1.0% political failure (a) and "never complete" against 359c's 18.1% and a six-tax median of 87.5 years at the same x 10, N1. The seven sizes it reported are therefore wrong. Fix the study, check that its default reproduces 359c's row, and rerun the sizes.

## Design
Set the horizon (and the paths) before the council context is built: import the driver in full mode with `--mode full` arguments and a stub output, or set `cs.ARGS.horizon = 300` and rebuild the context after the reset, the way 316c's lesson says; do not edit `results/headline/run.py`. First check: the study's default case (x 10, N1, both situations, 1,000 paths, seed 20261118) reproduces `pace-map-tranche.csv`'s x 10, N1 row (political failure 18.1% a and 0.8% b, the six at a median of 87.5 and 70 years) within the seed spread; stop and tell the guru if not. Then rerun the seven rows' switched-off cells (N10, N12, N15, N17, N19, N22, N31 as before, "not measured" where no switch exists), update `results/ledger-sizes/report.md` and the ledger's Size column (replace the provisional figures; keep the explanation of the mismatch in the report).

## Stages
- S1: the fix and the reproduction check (a small run), then the full study on Actions, read, report, ledger, the change report

## Touches
`results/ledger-sizes/`, `model-specs/assumptions-ledger.md`. Not `results/headline/run.py`, not `model/`.

## Acceptance criteria
- The default reproduces 359c's x 10, N1 row; the report says so with the numbers.
- Every size is replaced or marked not measured with its reason; the ledger's Size column matches the report.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Any model change; the headline run; changing an assumption.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 fix in `results/ledger-sizes/run.py`: after the dry import the council's horizon is reset (`HM.cs.ARGS.horizon = 300`, context cache cleared); 362c reset only `HM.H`. The driver now runs the two default cells first, compares them with 359c's x 10, N1 row (medians within 5 years, shares within 3 points a and 1.5 points b) and stops with a message for the guru if they differ; `tables.py` prints the comparison. `results/headline/run.py` and `model/` untouched.
- **Next:** read the run when the author says; then `report.md` (keep the explanation of the 362c mismatch), the ledger Size column, change report.
- **Decisions:** no workflow edit (outside Touches): the study is started by `workflow_dispatch` on this branch, so its run name still reads 362c. The reproduction is part of the full run (stage 1 of the driver) and stops it before the variants if it fails; the fund-failure column of 359c is not compared (the headline aggregates give the refund-only share, a different definition).
- **Gotchas:** the reproduction compares one seed of 1,000 paths with the mean of two seeds; the tolerances are stated in `run.py`.
- **Resume:** study run 48774722885 on commit bdc0e123 started, not read; read it when the author says.
- **Not run:** nothing local (Actions only).
- **State:** S1 pushed, full study dispatched, waiting for the run
<!-- progress:end -->
