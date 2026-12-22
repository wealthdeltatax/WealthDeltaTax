# 487c: The council design, Run 3: add one, leave one out

- **Status:** hold; agent 6 (author, 2026-12-22); waits for 485c on main; runs beside 486c; mode as the session prompt names it
- **Agent:** 6
- **Needs:** 485c, ~491c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R3 of design.md section 6.2 and section 4.

## The work
The six instruments (pace, rates both ways, threshold, levy, release, the target signal) added one at a time to the pace-only baseline and left one at a time out of the full stack, 12 arms, for Fast and Light-75, on the 8 scenarios, 1 seed. Reads the six expected interactions of design.md section 4 and counts actions and reversals. The step gate (431c) runs as one extra comparison arm.

## Added 2026-12-22 (guru)
If 491c (year-by-year stepping) has merged, run with it on; do not wait for it.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: as the session prompt names it.

## Done when
What each instrument adds or costs, and whether the six expected interactions appear. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
