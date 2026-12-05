# 276: Wire `retirement_order` into the model as a real option (266c follow-up)

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 266c (done)
- **Read:** `results/retirement-order/report.md` and `ro.py` (the one-at-a-time and pound-matched rules as driver code); `model/model_v3/core/replacement.py`; `levers.json` `retirement_order`; `model-specs/` entries for M1e and the replacement rule; the register checklist in `project/agents/agent-code.md`

## Goal
`levers.json` says `retirement_order: ascending_by_receipts`, but no code reads it: the model steps every eligible tax in parallel by the same share of its own receipts. Make the lever real: `parallel` (today's rule, the default, outputs unchanged) and `ascending` (one tax at a time, smallest receipts first, the best order in 266c), with the pace defined so the two are comparable (266c found the one-at-a-time rule at the same x is confounded by phase two; define the option at equal pound pace or state the pace rule explicitly and test both).

## Design
1. Add the option in `core/replacement.py` behind the lever; the default is `parallel` and must leave every existing output identical (0 differences, same test as the neutral checks in `ro.py`).
2. Take the logic from `results/retirement-order/ro.py` (`Ordered` with modes `seq` and `matched`); do not change what 266c measured.
3. Fix the lever's description and the register row so the document says what the code does; follow the register-row and lever checklists (hashes in the tripwire, `levers_sha256`).
4. Tests: default equals the old output on 50 paths; `ascending` reproduces 266c's `S-asc` and `M-asc` on the same paths (largest difference in D below 1e-12 % of GDP); timing check unchanged.
5. A small dashboard or table note is not needed; report the new option and the 266c numbers it reproduces.

## Touches
`model/model_v3/core/replacement.py` (and its callers if needed), `levers.json`, `data/input-register/` (generated), `model-specs/`, `tests/model/`, `results/retirement-order/` (a reproduction note only).

## Acceptance criteria
- Default outputs identical; `ascending` equals 266c's S-asc and M-asc; lever and register describe the code.
- `standard-checks`, `timing-check` and `rough-run` pass on Actions; the tripwire hashes re-pinned.

## Out of scope
Changing the default order; the council scenario (268c uses the order the guru chooses); per-tax growth effects.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes
```
Change report
- Task: 276c, wire `retirement_order` into the model as a real option. NEEDS THE AUTHOR (no auto-merge).
- Files changed: core/replacement.py (the order and pace); runner/fund_switches.py and runner/runner.py (the lever reaches the rule through Ctx); levers.json (retirement_order, retirement_pace, retirement_note);
  model-specs/inputs.md (I-D8o text), swf-redesign.md, metrics.md, architecture.md; data/input-register/inputs.json and the outputs fixture (regenerated); project/restructure/move-tripwire-baseline.json (inputs and levers hashes);
  tests/model/model_v3/ (test_replacement.py, test_fund_switches.py, new test_retirement_order.py and repro_266c.py); results/retirement-order/report.md (reproduction note); friction-log.md; this file.
- What is different now: levers.json `retirement_order` is read. `parallel` (default) is the old rule. `ascending` cuts the six one at a time, smallest base receipts first; phase two stays parallel.
- New or changed interfaces: lever `retirement_order` = parallel | ascending (was the unread value ascending_by_receipts); new lever `retirement_pace` = pounds (lever value) | share, read only under ascending; spec keys `order`, `pace`;
  `Ctx.order`; the run label gains `retirement_order` only when ascending.
- Acceptance criteria:
  1. Default outputs identical: met on 50 paths (against 266c `par`: 0 per-path fields differ; against main 4c40276, E0 and E1, both growths: 204 arrays, 0 differ; run by hand).
  2. `ascending` equals 266c S-asc (share, x 15) and M-asc (pounds, x 5): met, largest difference in D 0, per tax 0, success paths differing 0, both growths (50 paths, by hand; the test repeats it on Actions).
  3. Lever and register describe the code: met (there is no register row for the order itself; the I-D8o text, which the order changes the meaning of, was edited).
  4. standard-checks, timing-check, rough-run on Actions, hashes re-pinned: rough-run passed (run 47516859455, job 145664235014); timing-check 47516935918 started, not read; standard-checks on pull request 64 started, not read; hashes re-pinned by sha256, the tripwire not run locally.
- Deviations from the brief: (a) under `pounds` the extra cut is also handed over in the order. 266c's `Ordered` orders only the planned step and ran E0 only; the register's central case is E1. At E0 the two are the same; at E1 `pounds` equals `parallel` in D to 4.7e-13 % of GDP.
  (b) `ascending` refuses a multiplier of 0 on one of the six (it would hold back the order). (c) The check driver sits in tests/model/model_v3/, since Touches allows only a note under results/retirement-order/.
- Choice made, for the author: the lever's pace is `pounds` (comparable with parallel: same D, so switching to ascending changes which tax goes when and nothing in D or success). 266c's finding that ascending is best belongs to `share`, whose comparison with parallel is confounded by the phase-two pace.
- Risks / follow-ups: the M1e trigger (no replacement rule) stays smallest first whatever the lever says; the split-run header's `arm` string does not name the order (the levers sha256 in it does); studies that put their own hook class in place of the rule (e.g. `Council`) override `demand` and ignore the `pounds` pace.
- Instruction friction: one entry (the tripwire baseline is outside Touches; the lever checklist names a builder entry a top-level lever does not need).
- Verification: tests/model/model_v3/repro_266c.py run by hand (all checks hold); budget, layer, orphan and country checkers called by hand (no errors); check_agent_docs.py and build_lane_plan.py --check passed; no pytest suite run locally. Runs: rough-run 47516859455 passed (its standard-checks job cancelled by the timing-check dispatch, as expected); timing-check 47516935918 started, not read; standard-checks on pull request 64 started, not read.
- Overview sections likely needing an update: model v3 replacement rule and levers.
- Commit / branch: code 51eadc6, branch code/276c-retirement-order, pull request 64 (open, not merged).
```
