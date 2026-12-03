# 237: Sensitivity: wealth that outgrows GDP (screening rerun, no model change)

- **Status:** done; retired 2026-12-03 (wealth growth of 1.1 percent a year moves the 75 percent boundary from x about 2 percent to about 5 percent)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c and 236r (both retired)
- **Read:** `results/rate-trace/report.md`; `research/notes/` note from 236r; `results/screening/sweep.py`; `model-specs/inputs.md` (return and consumption rows)

## Goal
Test whether L still empties if private wealth over GDP rises at the rate recent UK history suggests. The author's question is whether the receipts side is too pessimistic.

## Design
**Settled by 235c and 236r (guru, 2026-12-02).** In the household arm wealth grows by the real holding gain (property 1.65%, net financial and pension 0.94%, physical 0) plus saving and pension accrual; **c (I-D14c) and the return mean (I-D1a) do not drive wealth over GDP in this arm** (235c), so do not vary them. The financial yield (4.26%) is not reinvested. The cases come from OpenAI's evidence note (`research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`): wealth over GDP grows by **0%** (flat, as now), **1.1%** (central, half the OBR's historical pace) and **2.1%** a year (the full historical pace; 3/4 of the past rise was revaluation). 235c's arithmetic gives the extra real gain needed on every class: about 0.16 pp for 0%, 1.26 pp for 1.1%, 2.26 pp for 2.1% a year (rounded from its table: 0.66 for 0.5%, 1.16 for 1.0%, 2.16 for 2.0%); calibrate each case so the realised median payer-wealth growth over GDP growth equals its target, and state the extra gain used. Implement it through the existing property and financial holding-gain inputs as a driver override (no `model/` change); also run the alternative of reinvesting a share of the yield (10%, 25%) as a second route to the same growth, to see whether the route matters.
Use the parameters 235c names (return mean, c, saving) to set, through the existing inputs only (no code change), three wealth-growth cases from 236r: flat (as now), central and high. Rerun the household base point and x of 1, 2, 5, 10% at E0, 200 paths, saving the series of 233c plus wealth over GDP. Report by case: wealth over GDP by decade, M1a, receipts, D, M1, L at years 10, 25, 50, 100, share of paths with L at zero, the political success share, and the boundary x at 75%. State plainly how much of the political failure is the receipts side.

## Touches
`results/wealth-growth/`; nothing under `model/`.

## Acceptance criteria
- Three cases, all five x, the base point detail, one table of boundary x by case.
- The report says whether the L drain remains in the high case and at what wealth growth it stops.
- Equality of the flat case with 217c (a count of differences, expected 0).

## Checks to run
`tests/project`; the equality check.

## Out of scope
Any model change; a new schedule; legacy arm.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** Blocks 0 to 3: driver `results/wealth-growth/run.py`, 12 runs (flat, central, high, 0.3/0.7/1.6% growth map, yield10/25 and growth-matched all-class cases, high with the fund return moving), `tables.py`, `report.md`, equality check, `tests/project`.
- **Next:** guru review after merge.
- **Decisions:** (1) Override = driver patch of `arm.household_inputs`, nothing under `model/`. (2) The fund's safe return is held at its 217c value in all cases except `high_fundmoves`. (3) x grid 1 to 10 at E0, n 3, p 0.75, o 20. (4) Growth target = median over paths of ln(R10/R1)/90, R the mean payer wealth over GDP in years 91 to 100 and 1 to 10, calibrated at x 5%. (5) Extra gains needed: 1.82 pp (central) and 3.58 pp (high), more than 235c's 1.26 and 2.26 (tax drag and saving ratios are in the run).
- **Gotchas:** shallow clone: set `NPY_DISABLE_CPU_FEATURES=X86_V4`; `sweep_series3.py` rewrites `sys.argv` at import, so `run.py` parses its own arguments first.
- **Resume:** `git checkout brief/237-wealth-growth`.
- **Not run:** central case with the fund return moving; the 1.1% route by yield reinvestment (needs most of the yield); any x finer than integer; more than 200 paths.
- **State:** done
<!-- progress:end -->

```
Change report
- Task: 237c wealth that outgrows GDP (screening rerun, no model change)
- Files changed: results/wealth-growth/run.py (driver: calibrated extra holding gain, runs one case over x 1 to 10), tables.py (tables and equality check), report.md, boundary.csv, base_point.csv, wealth_by_decade.csv, equality.json, calibration.json, <case>_points.json / _paths.npz / _series.npz for 12 cases; this brief.
- What is different now: the receipts-side question has an answer. With wealth over GDP growing 1.1% a year the 75% boundary x moves from 2 to 5 and the failure share at x 5% falls from 75% to 22%; at 2.1% it is 0%. At x 5% the paths with a political failure are exactly the paths where L empties after the fill, and D is unchanged by the cases, so the failure is the receipts side. L stops draining between 1.1% and 1.6% a year on this grid.
- New or changed interfaces: none (run.py: `python -I results/wealth-growth/run.py --case <flat|central|high|g<PCT>|yield10|yield25|match10|match25|high_fundmoves>`).
- Acceptance criteria: three cases, x 1 to 10 (includes 1, 2, 5, 10), base point detail, one boundary table: met. L drain in the high case and where it stops: met (none at 2.1%; between 1.1% and 1.6%; grid is coarse). Equality of flat with 217c: met, 0 of 340 headline measures differ, 140 of 140 shared quantile series and 410 of 410 per-path arrays identical.
- Deviations from the brief: the extra gain is 1.82 and 3.58 pp, not 235c's 1.26 and 2.26 (the calibration to the realised median growth is what the brief asks for; 235c's arithmetic omits the tax's drag). x grid is 1 to 10, wider than the brief's four. Extra cases (0.3, 0.7, 1.6%) added to locate where the drain stops.
- Risks / follow-ups: 200 paths; the 2.1% case reaches payer wealth of 39 times GDP by year 100, so late-year levels are arithmetic, not forecast. The waterfall's s_empty and L-backstop shares are not monotone across cases and were not diagnosed. Whether growth of 1.1% a year is plausible for the payers' wealth is the author's call (236r).
- Instruction friction: none
- Verification: `tests/project` 93 passed; check_agent_docs and build_lane_plan --check run clean; equality check as above; calibration realised growth within 0.01 pp of every target. Not run: `rough` (no model code touched); CI `fast` and `speed` start on the pull request, not read.
- Overview sections likely needing an update: the screening and receipts-side findings (political failure is L emptying; boundary by growth).
- Commit / branch: brief/237-wealth-growth
```
