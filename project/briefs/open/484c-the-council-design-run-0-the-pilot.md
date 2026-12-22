# 484c: The council design, Run 0: the pilot, about 12 cells timed once

- **Status:** ready; agent 5 (author, 2026-12-22); first of the chain 484c, 485c, 486c; mode as the session prompt names it
- **Agent:** 5
- **Needs:** none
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

## Added 2026-12-22 (guru): carried over from the 480c and 481c reports
1. **From the retired 461c, not in the 480c pull request** (it records failures and action paths only): every cell-id key a typed column with the manifest typing the outcome columns, explicit `R` and `nph`, `six_complete_cum` and `nine_complete_cum`, a wider `block_share`, 30 death-calendar phases. Build them into this driver so that 485c to 489c reuse it.
2. **Off equals run 11 at full size.** 480c measured it at 100 paths, 481c on a 20-path rough cell. Reproduce one arm U and one arm C cell at 1,000 paths with every new lever off, against main at 0010236 (the commit 480c compared with).
3. **Time the priority rule.** 481c's smoke cell with rate, threshold and levy on took 20 passes and settled only at the cap, against 5 for Fast without them. Report passes and unsettled paths.
4. **Resampled history:** run one cell with `path_resampling` 3 and one with 10, and say which quantities move (fund, receipts, households). The household arm reads the market paths only under some switches.

## Agent 5's chain (author, 2026-12-22): 484c, 485c, 486c
One agent, one branch (`code/484-council-runs`), so no run waits for a merge. Open one pull request after 485c. If it is merged while you are on 486c, carry on from `main`; if not, push 486c to the same branch. Never a second pull request on top. Each brief keeps its own progress file and change report. B7 (year-by-year stepping) is **not** built in this chain: write its recommendation and go on; a long run is split into more jobs (author, 2026-12-21).

## Rules
The run is split into **separate workflow jobs**: a matrix of cell groups, each job writes its own cells and prints its own sha256, a failed job is rerun alone, and the merge step only concatenates. Workflow named with the brief number first; results in `results/<NNN>c-<name>/`. Run `--plan` first and report the runner-hours against the design's estimate before the full run (author, 2026-12-21: a long run is fine, split it into more jobs). Mode: as the session prompt names it.

## Done when
A table of seconds per cell by kind, the unsettled-path count, the revised total, the B7 recommendation. Every claim about code cites a file and line; `check_agent_docs.py` and `build_lane_plan.py --check` pass; the full suites pass on Actions.

## Out of scope
Any change to the default model; the papers; behavioural responses (475c); a forecast in the council (the council sees only the past).
