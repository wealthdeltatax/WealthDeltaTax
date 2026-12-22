# 485c: The council design, Run 1: the baseline council across all scenarios

- **Status:** ready; agent 5 (author, 2026-12-22); second of the chain, after 484c in the same session; mode as the session prompt names it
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

## Added 2026-12-22 (author): resampled history and the ranking rule
- **Resampled history runs in this screen:** `path_resampling` 3 and 10, situations a and b, fund returns 3.5, 4.74 and 5.5, lag 1, annual windows, 3 seeds (36 cell-seeds). If 484c shows the lever moves nothing on the household arm, report that and go on without it.
- **"Worst" is ranked** by (1) the share of paths with tier 2 (unpaid refunds), then (2) tier 1 (the long-term fund covers a refund), then (3) the share of paths whose peak replacement shortfall exceeds 0.5% of GDP. The full curve is still printed. Resampled scenarios are ranked with the rest. The two stresses among the eight use the same rule.
- **Stress cells (guru):** X1 1929 and 2007 at years 5, 30 and 100; X2 at year 30; X3; X4 1929 at year 30; X5 at year 30; both situations.

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: as the session prompt names it.

## Done when
The ranked scenarios, with the tiers of failure and the replacement-shortfall curve for each. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
