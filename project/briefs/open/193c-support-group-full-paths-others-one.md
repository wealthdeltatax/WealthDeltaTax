# 193: Level 1 runs the return-path outputs at full paths and every other output at one path

- **Status:** review; branch `brief/193-support-full-paths`, change report below
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-28
- **Depends on:** 192c (proof, merged: O7, OD1 and OW2 read return paths; the other ids are scenario constants when the market-path switch is off), 171c (absolute 1e-9 rule), 191c and 152c (merged; build on them)
- **Read:** `results/speedup/192c-deterministic-paths.md` (the table and option B); `model/studies/run-cost/path_count_proof.py`; `model/model_v3/runner/arm.py` lines 326 to 329; `model/model_v3/runner/runner.py` (`level1`, `evaluate(only=)`); `model-specs/architecture.md` section 3 (N1 line) and 2.8

## Goal
Level 1 of one `quick` point costs about 190 s at 1,000 paths against 15 s at 1. Only the `support` group (O7, OD1, OW2) needs the paths. Run that group at the full path count and every other group at 1 path, so level 1 falls to about 110 s per `quick` point (1.7x on level 1).

## Author rulings (2026-11-28)
- Option B, then a separate noise study for option C (support group at fewer paths).
- A last-bit change in the other ids is accepted under the 171c rule; the pins are regenerated and must hold at absolute 1e-9.
- F1 stays a yes/no for the household arm (no margin test).

## Method
1. In `runner.level1`, per unit call `evaluate(only=support)` at n paths and `evaluate(only=rest)` at 1 path; merge into one result in the existing output places.
2. The 1-path rule applies only while the market-path switch is off. When `a.get('paths')` is true every group keeps n paths (test it).
3. Output ids, unit list and file layout unchanged. `run.paths` keeps its meaning (the count of the support group); say in the record what the other groups used.
4. Amend `architecture.md` section 3 ("may raise them, never lower them"): N1 may be lowered for groups that are scenario constants, never for the support group.
5. Regenerate the pins; show every changed value is within 1e-9 absolute (O7, OD1, OW2 byte-equal).
6. Time `quick` and smoke on the hosted runner (`speed` job) and lower QUICK_BUDGET_S by the saving (never raise).

## Acceptance criteria
- O7, OD1, OW2 byte-identical to a before-file; all other ids within 1e-9 absolute; split-run comparison IDENTICAL; `fast` green.
- A test that a switch-on (market paths) run keeps full paths for every group.
- Time saved reported at `quick` on the hosted runner.

## Out of scope
Fewer paths for the support group (the option C study is its own brief, after this); the S_central rule (194c); the model.
