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
- **Done:** S1: the fix (`HM.cs.ARGS.horizon = 300`, cache cleared) in `results/ledger-sizes/run.py`; the study's first stage reproduces 359c's x 10, N1 row before the variants run; run 48777409346 (commit e217bd6a) read: success; the six and nine medians (88.0, 214.0 a; 70.0, 186.5 b, years from the start), never shares and political failure (16.5 a, 0.7 b) reproduce 359c within the bounds; the draw share does not (1.4 and 0.3 against 6.7 and 2.8) and is reported, not gating. `report.md`, `tables.md`, `sizes.json` and the ledger's Size column for N10, N12, N15, N17, N19, N22, N31 replaced with the measured figures (N17 and N31 not measured, with reasons). The report keeps the explanation of 362c's mismatch.
- **Next:** guru merges; the guru decides whether the draw share needs the headline's government running-cost rule on the 359c side.
- **Decisions:** no workflow edit (outside Touches), so the runs were dispatched on the branch and read 362c in their names; the draw share is reported, not gating, since the brief's measures reproduce; the rows' directions are stated as measured effects only.
- **Gotchas:** earlier runs 48774722885 (calendar years against years from the start: medians 8 to 9 years off) and 48776012631 (a repeated keyword, my edit; syntax now checked with `py_compile`) and 48777014277 (stopped on the draw share) did not produce sizes. The table's medians are calendar years from launch; the reproduction table is in years from the start of replacement.
- **Resume:** done on `code/366-ledger-sizes-horizon`.
- **Not run:** no local study run; nothing in `model/` touched, so no model suite or tripwire.
- **State:** done, waiting for standard-checks
<!-- progress:end -->
