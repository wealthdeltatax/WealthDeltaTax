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
