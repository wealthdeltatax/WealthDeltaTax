# 489c: The council design, Run 5: 10,000 paths on the worst scenarios

- **Status:** hold; agent 2 (author, 2026-12-21): the last brief and nothing depends on it, so the agent with the fewest tokens takes it; waits for 488c; Manual mode
- **Agent:** 2
- **Needs:** 488c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R5 of design.md section 6.2 and section 3.4.

## The work
Three policies on their five worst scenarios at 10,000 paths, in the most split form the runner allows. Prints 'k of N (at most 3/N)' and never 'no breach'. The bound is about this model's paths, not the world.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: Manual.

## Done when
The breach bound for each recommended policy and scenario. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
