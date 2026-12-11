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
- **Done:** S1 fix in `results/ledger-sizes/run.py`: after the dry import the council's horizon is reset (`HM.cs.ARGS.horizon = 300`, cache cleared). First study run 48774722885 (commit bdc0e123) stopped at its own reproduction check: the shares reproduce 359c (a: political failure 16.5% against 18.1%, six never 0.9 against 0.9, nine never 15.3 against 17.1; b: 0.7 against 0.8, 0.0, 0.0 against 0.1) but the medians were 8 to 9 years later (a 96.0 and 222.0 against 87.5 and 213.0; b 78 and 194 against 70 and 186) and the draw share lower (1.4% against 6.7% a; 0.3 against 2.8 b). Cause, checked in the code: 359c counts years from the start of replacement (`years(..., from_start)` in `council-scenario/run.py`), the headline aggregates count calendar years from launch (the offset is the start year); 359c's draw is above 1e-12 in pounds, the headline's above 1e-10 of GDP. A difference in what is measured, not in the model. The driver now computes both 359c definitions beside the headline's and the check uses them.
- **Next:** read the rerun when the author says; then `report.md`, ledger Size column, change report.
- **Decisions:** no workflow edit (outside Touches): dispatched on this branch, run name reads 362c. Fund failure is not compared (different definition).
- **Gotchas:** one seed of 1,000 paths against the mean of two; the tolerances (5 years, 3 and 1.5 points) are in `run.py`.
- **Resume:** run 3 (48777014277, commit ceea0592) stopped at the check, as designed: the six median 88.0 against 87.5 and 70.0 against 70.0, nine 214.0 against 213.0 and 186.5 against 186.0, never shares and political failure (16.5 against 18.1 a, 0.7 against 0.8 b) all within the bounds; only the government-draw share does not (1.4% against 6.7% a, 0.3 against 2.8 b, both in 359c's definition, a draw above 1e-12). Not explained by the definition. Likely cause, not tested: the headline point sets the government's running-cost rule (`gov=GOV_POINT`, author 2026-12-08) and 359c's map did not. The brief's measures reproduce, so the draw share is now reported beside them and does not gate; run 4: 48777409346 (commit e217bd6a) started, not read; read it when the author says. The guru may want to say whether the draw share needs the same setting.
- **Not run:** nothing local.
- **State:** rerun dispatched, waiting for the run
<!-- progress:end -->
