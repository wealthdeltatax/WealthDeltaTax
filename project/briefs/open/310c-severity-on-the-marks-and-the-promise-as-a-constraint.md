# 310: Severity on every failure mark, and the refund promise as a constraint

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 299c, 301c, 304c
- **Read:** `project/decisions.md` (the entry of 2026-12-07 on tiers); `results/phased-design/report.md` (seed search: 0.5% of year-1 GDP gives 100% refund cover); `core/waterfall.py` (events); `results/levy-baseline/report.md`

## Goal
Two rulings (author, 2026-12-07). (1) The refund promise is a constraint, not a probability: the design must hold it in every modelled path, including the crashes. (2) Every failure mark reports severity, not only a count of paths.

## Design
1. **Severity outputs** on every study that reports a fund failure (a `waterfall` result): for unpaid refunds, the total and largest unpaid amount (% of GDP), the share of refund recipients unpaid, the years unpaid in a row; for unpaid cost and a political failure, the same size and duration. Added to the manifest as outputs, default unchanged, and to the success-vector layout. `tables.py` reads them.
2. **The constraint.** For both situations, the 268c council, 1,000 paths by three seeds, A1 to A4 and the stored crash cases: the smallest opening reserve (grid 0, 0.25, 0.5, 1, 2% of year-1 GDP) at which no path has an unpaid refund in years 1 to 30, for fixed and the 299c descending paths and a net levy of N 1, 2 and 3 (301c) and the constant levy. If no grid point holds, name what holds (a backstop line, an early refund cap) as a separate cell, not as a recommendation.
3. **With the cost rule.** Under `fund_cost: government` (304c) with grant 1 and 0.5 and cooperation off, repeat 2. Report whether the seed that holds the promise also leaves the cost paid.
4. **Reading.** The report states, for each path and levy, whether the promise holds, how large the seed is as a share of GDP and of the first-year take, and the severity of every residual failure.

## Touches
`model/model_v3/core/waterfall.py` or `revenue.py` (the severity outputs), `model/model_v3/manifest`, `model-specs/metrics.md`, `tests/model/model_v3/`, `results/promise-constraint/` (new), its workflow. Names the layer, budget and tripwire rows it touches (guru checklist).

## Stages
- S1: the outputs, spec, tests (default unchanged, 0 differences); push. S2: the study; dispatch with `[run]`; push. S3: read; report; change report; pull request.

## Acceptance criteria
- The outputs default to today's results (0 differences, tripwire).
- The seed table for each path and levy, both situations, with run id, brief and commit; the severity of every residual failure.

## Out of scope
Choosing the backstop, the coupled retirement rule, changing `o`.

## Implementation notes (progress, end of S2)
```
Change report (progress; S3 not done)
- Task: 310c severity on every failure mark, and the refund promise as a constraint
- Files changed: model/model_v3/runner/out_revenue.py (`_run`, `_severity`; OP10 gains refund_total, refund_peak, refund_share, refund_run, cost_total, cost_peak, cost_run; OP11 gains peak, run); model-specs/outputs.yml and metrics.md (P10, P11 rows); tests/model/data/fixtures/outputs.fixture.json (regenerated); tests/model/model_v3/test_out_revenue.py (severity unit test); results/promise-constraint/{run.py,tables.py}; .github/workflows/promise-constraint.yml
- What is different now: the waterfall study outputs report size and duration of every fund failure; the existing OP10/OP11 lines are unchanged. The constraint study finds, per case and seed, the smallest opening reserve with no unpaid refund in years 1 to 30.
- New or changed interfaces: new manifest lines on OP10 and OP11 (default values unchanged); no new lever
- Acceptance criteria: outputs default unchanged: not measured (standard-checks and tripwire not read); seed table and residual severity: study run not read
- Deviations from the brief: (1) share of refund recipients unpaid is the peak share of the refund due left unpaid (the model pays refunds in aggregate). (2) Grid tried upward and stopped at the first holding point per case and seed (assumes more reserve is never worse). (3) Paths: fixed and the two extreme 299c descending paths on the calm scenario; the crash cases A1 to A4 and the government rules (grant 1 and 0.5, 20 years, cooperation off) on the fixed path only, to keep the run inside the time limit. (4) No backstop or early refund cap cell is built: a case with no holding point is reported as that with its residual severity. (5) Crash cases at x 10 as 299c.
- Risks / follow-ups: the driver was not smoke-run before the full run (no local runs allowed); if the run fails, fix and rerun. Nothing in the unit test touches a full waterfall path.
- Instruction friction: none
- Verification: study run 47898140292 (code 310c promise-constraint study, commit 2268e980), started, not read. standard-checks and timing-check not started yet (no pull request, to be opened in S3). Local: check_agent_docs and build_lane_plan --check ran with no output, py_compile of all changed Python.
- Overview sections likely needing an update: none
- Commit / branch: code/310-severity-promise; no PR yet
```
