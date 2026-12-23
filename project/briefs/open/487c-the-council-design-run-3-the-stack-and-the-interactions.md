# 487c: The council design, Run 3: add one, leave one out

- **Status:** ready; agent 6 (author, 2026-12-23); 491c is on main: merge `main`, check on a small run that the cells record `stepped`, then dispatch; mode as the session prompt names it
- **Agent:** 6
- **Needs:** none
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
Replaced the same day (author): the full run waits for 491c and uses it. Since PR 305 `council_stepping` is on by default and the runner sets `ctx.step` from the levers (an earlier line here said a driver must set it; that was before the default changed). Check that each run's record says `stepped` (`raw.thr['stepping']`): a study subclass of a replacement rule falls back to passes unless it declares `row_by_row = True`.

## Added 2026-12-22 (guru): from 484c, 485c and the 486c driver
- Reuse `results/484c-pilot/engine.py` and, for the eight scenarios and the centre settings, `results/486c-policies/run.py` (`SCEN`, `policy_cell`). The eight: W0-a-r4.74-l1, W0-b-r4.74-l1, W2, W5, W3 and W1 at a-r3.5-l3, X5-y30-a, X3-a.
- Under a policy the calendar's `r_low` and `r_high` are not read. For the threshold instrument, what hurries or holds it is the council's runway band (10 to 30).
- A walk-side cell takes about 690 s and one runner each. Plan about 37 runner-hours (192 cells) and check with `--plan`.
- Seven of the eight are situation a. Do not read an interaction in b from its one cell as general.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: as the session prompt names it.

## Done when
What each instrument adds or costs, and whether the six expected interactions appear. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
