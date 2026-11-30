# 216: Wire the waterfall fund and the replacement rule to the runner

- **Status:** hold; waits for 213c, 208c, 214c and 215c
- **Agent:** 3
- **Needs:** 213c, 208c, 214c, 215c
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 213c, 208c, 214c, 215c
- **Read:** `model-specs/swf-redesign.md` section 14; the 207c and 208c reports (the runner passes neither `design` nor `repl`); `model/model_v3/runner/runner.py` and `out_revenue.py`; `model-specs/architecture.md` 2.5; the register rows of 213c and 208c

## Goal
No run reaches the new switches today. Read the register rows into `design` and `repl`, pass them through the runner, write `run.switches`, and fill the new ids, so a run reports replacement time.

## Design
Wiring only: no rule, no new row. Rows off by default; a run with every switch off is byte-identical. The household arm uses the gross refund series of 214c. Run time with the switches on is reported against the quick and rough budgets (the hook made the fund walk 2.3 times slower in 208c's measure).

## Touches
`model/model_v3/runner/runner.py` (396 lines: check its budget first), `runner/out_revenue.py`, `model/model_v3/core/revenue.py` (call sites only), `tests/model/model_v3/`, `results/wiring/` (report), `results/speedup/ledger.md`, `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes). Not `arm.py` or `switches.py` unless their budgets are amended by the guru first.

## Acceptance criteria
- Every switch off: byte-identical to main at rough and quick size (`cmp`, `--run-date 2026-01-01`).
- Each switch on: a smoke run at rough size validates under `--final` with the new ids present and `run.switches` set (215c rule).
- One `median_mid` run per arm with the Proposed defaults reports replacement time, the fill period and the failure shares; run time against the ledger.

## Checks to run
`tests/model/data`, `tests/model/gate`, `tests/website/cards`, `tests/model/model_v3`, `tests/project`; the two `cmp` runs; the `--final` validation.

## Out of scope
The sweep (217c); any change to a rule.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:** (branch `brief/216-wire-runner`; `git fetch origin brief/216-wire-runner:refs/remotes/origin/brief/216-wire-runner`)
- **Not run:**
- **State:** hold
<!-- progress:end -->
