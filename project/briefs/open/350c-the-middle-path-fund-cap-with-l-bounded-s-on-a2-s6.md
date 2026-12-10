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
- **Done:** S1 (merged): driver, 28 cells, workflow, no new lever. S2 driver: `line_anchor: external` in every cell, `--x` (pace x 5, 10, 20, 30), workflow one job per x and situation (8 jobs); smoke at x 10 green (run 48642460026, both situations, anchor external read in the headers). The study started by the `[run]` commit that carries this note: started, not read.
- **Next:** read the 8 jobs (tables_{a,b}_x{5,10,20,30}.md); write `results/fund-middle-path/report.md` (each x on its own, the best cell per x, whether one setting holds across all four, one proposed headline fund setting naming its x, labelled the guru's) and the change report.
- **Decisions:** the cap flag is off in the 24 cells (E0); four comparisons (base, A2 s 6 alone, cap flag on, cap flag on and l_bound 2); x is a council parameter swept, not picked; no cell trimmed (run budget not yet known: tell the guru if a job times out).
- **Gotchas:** per-job output only (the artifact host is blocked): read the printed `tables_*.md`; at x 5 the nine never finish, read the cells over the years that exist.
- **Resume:** read the study run, then S2's report.
- **Not run:** the headline run.
- **State:** S2 study started, not read
<!-- progress:end -->
