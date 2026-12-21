# 485c: The council design, Run 1: the baseline council across all scenarios

- **Status:** hold; agent 5 (author, 2026-12-21); waits for its Needs; Manual mode
- **Agent:** 5
- **Needs:** 484c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R1 of design.md section 6.2.

## The work
The baseline council (today's, pace only) over the full grid (6 windows or the share-vector points, 2 situations, 3 returns, 3 lags) and the stresses X1 to X5 at 3 seeds. It picks the 8 scenarios used afterwards: two central, four worst, two stresses.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: Manual.

## Done when
The ranked scenarios, with the tiers of failure and the replacement-shortfall curve for each. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
