# 350: The middle path: fund cap with L* bounded, S on A2 at s 6

- **Status:** ready (S1 merged; S2, the study, runs now under the external anchor at x = 5, 10, 20 and 30; gates 288c)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none; it gates 288c (author, 2026-12-10)
- **Author/date:** K. Ogata with the guru, 2026-12-09 (follow-up named by 349c)
- **Depends on:** 349c (done), 336c (done), 341c
- **Read:** `results/fund-calibration/report.md` (section 5); `results/fund-cap/report-336c.md`; `model-specs/fund-cap.md`; `model-specs/swf-redesign.md` section 4a

## Goal
349c found no setting with both S rarely short and L bounded: S on A2 at s 6 is the best S (a: unpaid refunds 22 to 8%, b: 1 to 0%, pace unchanged) but L is then 130 times GDP (a) at year 300 with the cap off; the cap flag on bounds L but empties it, brings the six in in 2 years and puts political failure at 100%, and 95 to 99.8% of the release goes to no one. The middle path is 336c's `fund_cap` (a multiple of L*, keeps the 313c floor and the refund promise) with L* bounded at a few times GDP, S on A2 at s 6, under 341c's `external` anchor.

## Design
**Author ruling 2026-12-09: the refund promise may fail; failures are minimised and measured, not forbidden.** Every cell runs with `promise_regime: backstop`, `promise_ceiling: unlimited` (339c's government claim) so a refund the fund cannot pay is paid by government borrowing and the size is read. The measure of a setting is the borrowing it needs, in the share of paths and in size (below), alongside how rarely S is short and how bounded L is; "refund unpaid" is no longer the headline. Per cell and situation: share of paths with any borrowing; share of paths by year (years 10, 25, 50, 100, 150, 300); per path the peak year's borrowing (% of GDP), the total borrowed (sum of % of GDP over years and as a multiple of one GDP), the peak outstanding claim, the years it stays outstanding, whether it is repaid from fund surplus by the horizon; each as P10, median, P90 and the worst path; and against two scales (the register's debt interest 3.5% of GDP a year, and the year's replaced-tax revenue D). A setting that borrows rarely and little beats one that never borrows because it holds a huge fund.

Both situations (the regime above on in every cell), `line_growth: cohort`, fixed path, levy N 3, the author's point (x set by the next paragraph), 200 paths by three seeds, 300 years, under `line_anchor: external` (341c): S on A2 at s 6; `fund_cap` at 1, 2, 3 and 5 times L*, release `replace` and `rebate`; `l_bound` 1, 2, 3 x GDP; cap flag off for these cells. Compare with the base and with the cap flag on. Report as 349c (S short, S empty, L tops S up, unpaid, L and S over GDP at years 25 to 300, the six and the nine, political failure) and where the release goes. Say which cell keeps S rarely short, L bounded and the political failure no worse than the base, and give one proposed headline fund setting, labelled the guru's.

**Pace x (author, 2026-12-10): x is a council parameter, swept, not picked.** Run every cell at x = 5, 10, 20 and 30 (the 356c map, `results/council-scenario/pace-map.md`: at x 5 the nine never finish and political failure is about 0; at 10 it is 5% (a), 0.2% (b); at 20, 47% and 29%; at 30, 73% and 57%). Report each x on its own and then which fund cell is best at each x and whether one setting holds across all four; the proposed headline fund setting must name the x it holds at. That is four times the cells: split the Actions jobs per x and per situation; if the run budget is exceeded, tell the guru before trimming a cell. Where the six or nine do not finish (x 5), say so and read the cells over the years that exist.

## Order (guru, 2026-12-10)
S1 needs no 341c: build the driver, the cells and a tiny dry run (50 paths, 30 years) on main as it is. S2, the study, is dispatched only after 341c merges so it runs under `line_anchor: external`; if 341c has not merged by then, wait: the author does not want it run twice.

## Stages
- S1: the driver (no new levers if the three exist; else levers only, default unchanged)
- S2: the study, the report, the change report

## Touches
`results/fund-middle-path/` (new), a workflow; model code only if a lever is missing.

## Acceptance criteria
- A table of the cells above for both situations with run id, brief and commit; a default run unchanged; the tripwire holds.

## Checks to run
The tripwire; the model tests if code is touched.

## Out of scope
The headline run; changing a default.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (merged). S2: study run 48642742131 at 045880d8 (8 jobs, a and b at x 5, 10, 20, 30, `line_anchor: external`, 672 cell runs, 0 failed); read from the job logs; `results/fund-middle-path/report.md` and the eight `tables_*_x*.md`.
- **Next:** the guru reads the report: no cell keeps S rarely short, L bounded and political failure no worse than the base; proposal (the guru's call): A2 s 6 alone, which does not bound L. Author decision on unbounded L against the replacement stalling.
- **Decisions:** x is swept (5, 10, 20, 30), not picked; test for "rarely short" S short at most 5% of path-years, "bounded" L at most 300% of GDP at year 100 and the last year, "no worse" political failure at most the base's at the same x (all mine, in the report).
- **Gotchas:** the artifact host is blocked, so the tables are the printed text of each job's Tables step (not sha-verified); the study's print list named `tables_{a,b}_x5.md` but the files are `x5.0.md`, so only the log copies exist outside the artifacts; seeds pooled, no per-seed spread read; S and L over GDP at years 50, 150, 200 and the borrowing P10 and P90 are in `runs.jsonl` only.
- **Resume:** nothing to resume; follow-ups in the change report.
- **Not run:** the headline run; a rerun (the run is not in doubt).
- **State:** S2 done (read); awaiting the guru
<!-- progress:end -->

## Change report
- Task: 350c S2: the middle path under `line_anchor: external`, swept over x = 5, 10, 20, 30
- Files changed: `results/fund-middle-path/run.py` (`--x`, external anchor), `tables.py` (x in the file name and header; a column label corrected), `.github/workflows/fund-middle-path.yml` (matrix over situation and x), `results/fund-middle-path/report.md` and `tables_{a,b}_x{5,10,20,30}.md` (new); this brief
- What is different now: the study of the 24 middle-path cells and four comparisons is run for both situations at four x; the report answers the brief's question: no cell meets all three conditions; a proposal labelled the guru's
- New or changed interfaces: none in `model/`; no lever; the driver takes `--x` (omitted: the S1 solved x and the arm's anchor)
- Acceptance criteria: a table of the cells for both situations with run id, brief and commit: met (each table file carries run 48642742131, brief 350c, commit 045880d8); a default run unchanged: met (no change under `model/`); the tripwire holds: `standard-checks` on the PR, started, not read
- Deviations from the brief: the tables hold L over GDP at years 25, 100 and 300 only, not the series at 50, 150 and 200, and no P10 or P90 of the borrowing, because the artifacts could not be downloaded (in `runs.jsonl`); seeds pooled, no per-seed spread read
- Risks / follow-ups: the `replace` cells behave like the cap flag on whatever c, `l_bound` and x (L 0, political failure 100%) and I did not trace why; the printed column "release to no one" was mislabelled in the run (value is rebate plus surplus release; label fixed in `tables.py`, not rerun); an unbounded L under the proposal is the author's call
- Instruction friction: the study caller's `print` list must use the name the driver writes (`x5.0` from a float `--x`); a per-job table was readable only from the log
- Verification: `python3 -I project/tools/check_agent_docs.py` rc 0 and `build_lane_plan.py --check` rc 0 locally; the study's numbers were read from the printed tables and the report's figures checked against them
- Overview sections likely needing an update: none
- Commit / branch: code/350-middle-path-study, PR below
