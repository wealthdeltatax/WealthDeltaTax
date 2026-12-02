# 228: A provisional results dashboard, from the 217c stage 1 data

- **Status:** done; retired 2026-12-02 (guru review: criteria met as the brief allows; report, screenshots and the merged CI result read, no rerun)
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 217c (retired; on `main` in `results/screening/`: stages 1 and 2, 400 points per arm, per-path records and yearly series)
- **Read:** `results/screening/report.md`, `tables.md`, `tables_stage2.md`, `sweep.py` (what a point is and what is saved), `legacy_points.json` (settings plus measures: `p10_p50_p90`, `never_share`, shares); `project/brief-suggestions.md` entry "Screening dashboard"; `model-specs/swf-redesign.md` section 9 (the measures)

## Goal
The author needs the 217c results as pictures, for himself now; some views may become published figures after refinement. A first, provisional page on the full 217c data (stage 1 and stage 2, both arms, with the yearly series that 217c saved), built so later sweeps drop in without a rewrite. Provisional means: simple, honest labels, no polish beyond readability.

## Design (agreed with the author, 2026-12-02)
- **A file in the repo, separate from the lane plan, linked from it.** `results/dashboard/index.html` (one self-contained page: plain HTML, CSS and JavaScript with inline SVG; no network, no external library, so it opens from disk and can be published later). A builder `results/dashboard/build.py FOLDER` reads `FOLDER/{legacy,household}_points.json` (and the `.npz` where a view needs per-path values) and writes the page's data as a block between markers in `index.html`; rerunning it on stage 2 data updates the page. A link to the page goes in the header of `project/lane-plan.html` (outside the generated blocks) and in the `project/STATUS.md` header line.
- **Opens on the boundary chart.** x (the yearly cut) along the bottom, political success (100 minus political failure) up the side, one line per arm, a dashed 75% line, p10 and p90 bands where the data has them. Selectors: extra-cut case (E0 to E3; E1 labelled "limit case"), n, p, o (only the settings that vary in the data; a selector with one value is hidden or fixed).
- **Views in v1:** (1) the boundary chart; (2) replacement time by x (T for the six or all nine, at q 0.5, 0.9, 1.0; median with the p10 to p90 band and the never-reached share as a hatched bar); (3) fund health by x (fund failure share, refund unpaid, cost unpaid, L backstop share, the 75% line); (4) fill year (S, L and both, from per-path values if the `.npz` holds them; else p10, median, p90 as a bar); (5) effect of a setting (small multiples for n, p, o from the stage 2 families; note that n and p move no outcome in the data, and say so on the view); (6) a point table with the settings and the measures, filterable, with a "selected point" panel that shows its p10, median and p90 for every key output the data holds.
- **Yearly series are live (217c saved them):** `<arm>[_2_<family>]_series.npz` holds `q/<point>/<series>` (3 by 100: p10, median, p90) for every point and `full/<point>/<series>` (100 by 200) for five points; series `S_pct_gdp`, `L_pct_gdp`, `D_pct_gdp`, `relief_pct_gdp`, `refunds_due`, `refunds_paid`, `unpaid_new`, `M1` (and `M1a` to `M1c`), `gdp_bn`, `gdp_index`, `market_return`. Fans for these (S and L, replaced revenue D against relief, refunds due and paid and unpaid, M1, GDP and the market return); the drill-down shows the five full-path points as spaghetti under the band. **Total tax over GDP is not saved**: show baseline plus M1 only if the builder can read the pack baseline (name the source in the page), otherwise leave a labelled placeholder. A view with no data for a point shows "not saved for this point".
- **Labels on every view:** "exploratory, 200 paths", the arm, the schedule, the seed, and the commit of the data (the builder reads it from the file or takes `--commit`). Population: "per adult, stationary population (227c pending)". Percent as percent, years as years, units in the axis labels.
- **Interactivity** is filtering and selecting saved points only; nothing reruns the model.
- **Readable:** works in light and dark, in a laptop window, colours that survive colour-blindness, never colour alone (line styles and labels too), values on hover and in the point table. Use the `dataviz` skill if the session lists it.

## Touches
`results/dashboard/` (index.html, build.py, report.md, screenshots), `project/lane-plan.html` (one link, outside the generated blocks), `project/STATUS.md` (one link in the header line; `build_lane_plan.py --check` must still pass), `tests/project/` (one test: the builder runs on `results/screening/` and the page holds all 896 points (448 per arm)), `results/speedup/ledger.md` only if something timed. No file under `model/`; do not edit `results/screening/` (Agent 6's).

## Acceptance criteria
- `python results/dashboard/build.py <folder>` is repeatable (same input, same bytes) and `index.html` opens from disk with no network and no console error (checked headless with Playwright; screenshots of each view saved in `results/dashboard/`).
- Each v1 view shows numbers equal to `tables.md` for at least three spot-checked points (listed in the report).
- The placeholders show, and the page works with only the stage 1 files too (views with no data show the label), shown by a test run on a copy holding them.
- The link works from the lane plan; `check_agent_docs`, `build_lane_plan.py --check` and `tests/project` pass.

## Checks to run
`tests/project`; the headless check above. No model tests.

## Out of scope
Any model or sweep change; running more points; the yearly series themselves (217c stage 2 or a follow-up brief); the population question (227c); publishing.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0: branch, brief read
- **Next:** read the data (results/screening), then build.py, index.html, test, screenshots, report
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** done, in review
<!-- progress:end -->

Change report
- Task: 228c provisional results dashboard
- Files changed: `results/dashboard/{index.html,build.py,report.md}` and 7 screenshots; `tests/project/tools/test_dashboard_build.py`; one link each in `project/lane-plan.html` and `project/STATUS.md`; this brief
- What is different now: `results/dashboard/index.html` opens from disk with six views on the 217c data (896 points, 9.5 MB); `build.py FOLDER` refreshes it
- New or changed interfaces: `python -I results/dashboard/build.py FOLDER [--commit C] [--page P]`
- Acceptance criteria: builder repeatable (test, byte-equal); no network and no console error in headless Chromium, screenshots saved; 3 spot-checks equal `tables.md` (report.md); placeholder shows; stage-1-only copy opens; link in lane plan; check_agent_docs, build_lane_plan --check and tests/project pass (80 passed). Partly met: the expected "n and p move no outcome" is not true for household fund failure at n=5; the view prints the real changes
- Deviations from the brief: no p10/p90 band on political success (data holds a share only); total tax over GDP is a placeholder; yearly series thinned to every 2nd year
- Risks / follow-ups: 9.5 MB page; a later sweep with more points may need a leaner embed. Population question stays with 227c
- Instruction friction: none
- Verification: tests/project, Playwright headless on the full page and on a stage-1-only copy; no model tests (none needed)
- Overview sections likely needing an update: none
- Commit / branch: brief/228-results-dashboard
