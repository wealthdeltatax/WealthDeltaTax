# 484c: The council design, Run 0: the pilot, about 12 cells timed once

- **Status:** hold; agent 3 (author, 2026-12-21); waits for its Needs; Manual mode
- **Agent:** 3
- **Needs:** 480c, 481c, 482c, 483c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R0 of design.md section 6.2.

## The work
About 12 cells, one of each kind (pace only; rates; threshold; windows; blocks; a combined policy), timed, unsettled paths counted. It decides the budget (the design says about 155 runner-hours) and whether **B7**, stepping rates and the threshold year by year in place of passes (L; the design estimates a fall to about 20 hours), is worth building: write it as a brief if so.

## Added 2026-12-22 (author)
The threshold calendar's council settings (482c: `r_low` 20, `r_high` 40, `slow` 0, `fast` 2, signal the runway) are labelled switches, no default chosen by the model. Time a few settings here (a hold-heavy one, a hurry-heavy one, the agent's), and report the cost and the net threshold path for each. 486c sweeps them.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: Manual.

## Done when
A table of seconds per cell by kind, the unsettled-path count, the revised total, the B7 recommendation. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
