# 486c: The council design, Run 2: nine policies across eight scenarios

- **Status:** underway; agent 4 (took over agent 5's chain); run 51052707731 started, not read; stops after its report for the author to choose
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (retired: the design); 442c (run 11: the model and the cells it reproduces)
- **Read:** `results/479c-council-design/{wiring,gaps,design}.md`; `project/decisions.md` (2026-12-21); `project/agents/agent-code.md`

## What
R2 of design.md section 6.2.

## The work
Fast, Light-75, Light-50, each with T0, T1 and T2 (nine policies) against the baseline, on the 8 scenarios of 485c, 3 seeds. Parameters swept per policy: x_max, the target's m or k, the lag. Reports the frontier of design.md section 5.1: the year all nine are retired (P50, P90, over 300) against tier 1, tier 2 and the shortfall curve, the median beside the worst scenario and the P99 path. It picks 2 or 3 policies.

## Added 2026-12-22 (author)
Sweep 482c's calendar settings (`r_low`, `r_high`, `slow`, `fast`) as policy parameters beside x_max, the target's m or k and the lag; no default chosen by the model. The settings 484c timed are the starting range.

## Added 2026-12-22 (author): recommend, then stop
The agent does not settle the policies. It recommends 2 or 3, with the frontier and what each rival loses, and **stops for the author**. 488c waits for that choice. This replaces "It picks 2 or 3 policies" above.

## Found while building the driver (agent 4, 2026-12-22)
Under a council policy the calendar's `r_low` and `r_high` are never read (`model/model_v3/runner/runner.py`, `_controlled`: the policy sets the levels). This replaces the sweep of those two above: the council's runway band (10 to 30 today) is swept instead, with `slow` and `fast`. The plan is 594 cell-seeds, about 114 runner-hours. **Ruled (guru, on the author's word to decide, 2026-12-22):** this is intended. A policy has one runway band (design.md 2.3); 482c's `r_low` and `r_high` belong to the calendar council with no policy. No model change and no rerun. The report says so, and reads the swept band 20-40 as 482c's numbers applied to the policy's band.

From 485c: seven of the eight scenarios are situation a, so the b frontier is one scenario, and the four worst are near-copies ranked on 1 or 2 tier-2 paths of 3,000. Say so beside the frontiers.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: as the session prompt names it.

## Done when
The frontiers, a and b apart, and the policies chosen with the reason. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
