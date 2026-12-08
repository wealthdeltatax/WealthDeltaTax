# 317: Coupled retirement: the threshold steps down only when the retirement milestone is met

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none; the council decides, both are shown
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 298c, 299c, 303c, 314c
- **Read:** `model-specs/phased-threshold-plan.md` (the rulings and the recommendation: decoupled for the base study, coupled as the triggered rule of the second study); `results/phased-design/report.md` (299c); `core/threshold.py` (the path); `core/replacement.py` (retirement as cash allows); `core/support.py` (the bloc, the burden)

## Goal
The author asks for the coupled rule to be built so the council can see both. Decoupled (built): the threshold follows its calendar and the six retire as cash allows. Coupled (new): the threshold steps down only when the previous retirement milestone is met and the fund is above a floor, so the threshold and the retirement move together.

## Design
1. **The rule** `threshold_path: triggered` with a ladder of steps `w_0 > w_1 > ... > w_end` (the 298c descending shape, `w_start`, `w_end`, `shape`, now a ladder of 14 steps) and a trigger: the threshold steps down from `w_i` to `w_(i+1)` in a year only when (a) the share of the six replaced has reached `m_i` (the milestone, a schedule such as the next 1/14 of the six, swept) and (b) the fund (S plus L) is at least `f` times its refund and cost liability (313c's `L_t` if merged, else the running cost and the refund owed) and (c) at least `d` years have passed since the last step (a dwell, swept 0, 5, 10). Otherwise the threshold holds. The calendar path is the limit when the trigger is always met.
2. **Study:** `fixed`, decoupled descents (298c shapes from 299c) and the triggered rule, both situations, 200 paths by three seeds, 300 years, tranche N 3, 2, 1 and the constant levy; the milestone and floor grid; `gdp_draw: history` (the 314c driver switch) beside `constant`. Report by decade the threshold, the payers (share and number), the six's and the nine's replaced share, the net WDT as % of GDP, fund failure and political failure, the bloc and burden (303c), the time to the end threshold (and "never reached in range"), the years a step waited and for which of (a), (b), (c).
3. **Reading.** Whether coupling avoids spending ahead of cash (the failure the fund design exists to prevent), what it costs in time to the end threshold, and whether it stalls (a threshold that never reaches £150,000): report where it does.

## Touches
`model/model_v3/core/threshold.py`, `runner/`, `levers.json`, `lever_smoke.json`, `model-specs/phased-threshold-plan.md` (the rule written first), `tests/model/model_v3/` (the always-met trigger equals the calendar path; a step never occurs while a condition fails), `results/coupled-retirement/` (new), its workflow. Name the layer, budget and tripwire rows (guru checklist).

## Stages
- S1: the spec and the rule; push. S2: the lever and tests (default unchanged, the always-met trigger equal to calendar, 0 differences); push. S3: the study; dispatch with `[run]`; push. S4: read; report; change report; pull request.

## Acceptance criteria
- Default unchanged (0 differences, tripwire); the always-met trigger reproduces the calendar descent exactly.
- The decade table for decoupled against coupled, both situations, with run id, brief and commit; the answer on spending ahead of cash and on stalling.

## Out of scope
Choosing between them (the council), the council's own capture or interference (stage 4 of the effects plan), a political trigger.

<!-- progress:start -->
- S1 done (spec, `model-specs/phased-threshold-plan.md`), S2 done (rule in `core/threshold.py`, per-path phase in `core/revenue.py`, fixed-point passes in `runner.core_run`, `levers.json`, `lever_smoke.json`, `tests/model/model_v3/test_threshold_triggered.py`, budgets 95 and 440 in `architecture.md`). Author ruling 2026-12-08: the feedback is a fixed point over whole runs.
- S3: first run 48044662255 (be8befb) failed in every triggered cell (`raw.thr` set on a frozen Raw; fixed cells ran), and two new tests had wrong expectations (a dwell wait is a legitimate wait; a floor holds the first step too): fixed. Rerun 48047826423 (90a74fa; a failed run) started, not read; standard-checks 48047833615 not read.
- Smoke failure (standard-checks 48047972318, lever smoke 317c): M13's welfare comparator in out_support.per_path passed the lever's threshold_path to the kernel Book (also true of 298c's descending path, never smoked). Fixed by leaving it out of that call (the comparators sit at the end threshold). No effect on the study run (the council path does not call it). Study rerun 48047826423: b legs finished (0 failed, up to 10 passes a cell); a legs still running when read.
- Tripwire (standard-checks 48050793281): `pack` differs only in the levers.json file hash (the threshold_path note), as in 311c and 304c; the baseline's `levers_sha256` updated to the new hash (f78b51d0). The lever smoke now passes; evaluation, inputs and legacy unchanged.
<!-- progress:end -->
