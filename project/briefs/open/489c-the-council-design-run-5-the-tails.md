# 489c: The council design, Run 5: 10,000 paths on the worst scenarios

- **Status:** ready; agent 4 (author, 2026-12-22); the last brief; starts when 488c is merged; Manual mode
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R5 of design.md section 6.2 and section 3.4.

## As it stands (guru, 2026-12-24)
**The recommended policy (author, 2026-12-24): Fast with T2 and the council's runway band at 40 to 80.** Light-75 and Fast at the old band are dropped. Build on 488c's driver: `short_reserve_return` 1.46 flat through the wrapped engine, stepped, the lever and `stepped` checked in each record.

## The work
The recommended policy on its five worst scenarios of `results/488c-confirmation/rows.csv` at 10,000 paths, in the most split form the runner allows. Prints 'k of N (at most 3/N)' and never 'no breach'. The bound is about this model's paths, not the world.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: Manual.

## Done when
The breach bound for the recommended policy in each scenario. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (496c); a forecast in the council (the council sees only the past).
