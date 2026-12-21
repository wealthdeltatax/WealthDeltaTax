# 482c: The council design, Build 3: the threshold calendar plus the council's adjustment

- **Status:** ready; agent 5 (author, 2026-12-21); Manual mode
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
B5 of design.md section 6.1.

## The work
The threshold starts at w_start times its end value (w_start 4, and 67 about ten million pounds, `core/threshold.py:10`) and falls on a calendar over 30 years (`slow_late`, `log_linear`); the council can slow or hurry the fall. `descending` and `controlled` exist; combining them is new. It is a walk-side change, so the fixed point over passes applies (`runner/runner.py:325-364`): report the cost per cell against a pace-only cell, and how many paths do not settle.

## Rules
Each new lever is **off by default**, with a neutrality test (the run 11 base and arm C cells reproduce to the digit with it off) and a smoke file. Model code only; no study run except the smoke. Do not import from `results/run10/` or `results/442c-run11/` (451c, held, may rename them): put what a driver needs in the model as a lever. Mode: Manual.

## Concurrent builds
480c, 481c, 482c and 483c can run at the same time: they edit different modules. `levers.json` and the lever register table must stay sorted by lever name; the guru resolves mechanical conflicts there. Each stops with a green PR; the pilot (484c) needs all four.

## Done when
Off, equal to today; descending alone equals the 386c result on one cell. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
