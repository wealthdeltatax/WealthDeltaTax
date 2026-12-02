# 230: Dashboard v2: household only, a glossary, a fund-balance view and a revenue view

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 228c (retired; `results/dashboard/`), 217c data in `results/screening/`
- **Read:** `research/notes/OA-20261202-01b-dashboard-v2-visualisation-review.md` (OpenAI's review; section 3 and 4 are folded in below); `results/dashboard/report.md` and `build.py`; `results/screening/report.md` ("Yearly series for the dashboard"); `model-specs/metrics.md` (M1, M1a to M1c, P1, P6, P9, P10 to P13); `model-specs/swf-redesign.md` (the fund, the extra-cut cases); `project/briefs/open/231c*.md` (series that will appear later; this page must show them when present)

## Goal
Author, 2026-12-02: the legacy arm is redundant and inaccurate, the page is full of unexplained abbreviations, and the fund balances and revenue are not shown. Fix those four things on the data that exists now.

## Design
1. **Household arm only.** Remove the legacy arm from every view, the legend, the data embedded in the page and the builder's reading (the legacy files stay in the repo, untouched). The header says "household arm (approximate: the state's class returns are replaced by the fund's asset return, 216c)". Page size should roughly halve; report it.
2. **Glossary, easy to reach and never in the way.** One source file `results/dashboard/glossary.json`: for each term its plain name, one-line definition, and a reference (register id or spec section, for example `model-specs/swf-redesign.md` section 9). Terms at least: x, n, p, o, S, L, L*, D, T(q) with "six" and "all nine", fill year, E0 to E3, fund failure, political failure, paused years, backstop draw, M1 and its parts, relief, refunds due, paid and unpaid, GDP index, market return, the 75% line, p10, median, p90, "limit case". The page (a) shows plain names in place of codes wherever there is room ("extra cut: all surplus" for E1, "no extra cut" for E0, and so on) with the code in the hover note, (b) shows a dotted underline on every term that has an entry and a small note on hover or keyboard focus (full name, definition, reference), (c) has a Glossary button that opens a searchable side panel that can be closed with Escape and does not cover the chart. The builder fails if a term used on the page has no entry (a list of terms used is in the builder).
3. **Fund balance view (new tab).** S and L over the 100 years for the selected point: median with the p10 to p90 band, S and L and S plus L, a toggle between percent of GDP and real pounds (billions), a marker at the fill year and a note where cuts begin. Beside it a readout "is it rising or falling": S, L and S plus L at years 10, 25, 50 and 100 (median, p10, p90), the change from year 50 to year 100, and the share of paths (from the five full-path points; say "five points only" otherwise) in which the balance at year 100 is above year 50.
4. **Revenue view (new tab).** M1 net fiscal effect over time with its parts M1a (wealth tax net of refunds), M1b (corporate levy), M1c (fund income) as stacked areas or lines with the p10 to p90 band on M1, percent of GDP; the replaced revenue D against relief; refunds due, paid and unpaid.
5. **Series from 231c are saved now** (`household*_series2.npz`; read these, falling back to the older files only for points that lack them): `cover_S`, `cover_SL`, `cover_n`, `tax_wealth_pct_gdp` (= M1a), `tax_corp_pct_gdp`, `tax_fund_pct_gdp`, the nine `tax_<tax>_pct_gdp` heads, `tax_rest_pct_gdp`, `tax_total_pct_gdp`. Build both views for real, not as placeholders: **refund cover** (S and S plus L, years of cover; label them "years of this year's gross refunds due, from the opening balance: a one-year stress ratio, not a solvency guarantee"; show `cover_n`, the share of paths with no refund due, beside; the p90 is unreliable where refunds due are tiny, so say so and cap the axis with the cap stated) and **tax mix** (total tax over GDP and the split by head; label the wealth line "net of refunds (M1a)"; keep it a separate chart from M1 and from D against relief).
7. **Tightenings from the OpenAI review (2026-12-02), using only what is saved.**
   - Fund view: the p10, median, p90 minimum over the 100 years of S and of L and the year it falls (a trough statistic beside the year-10/25/50/100 readout, since a dip between those years is otherwise hidden). Keep S plus L as context, and say beside it that it can hide S being empty. Target lines S* and L*, shading for years below target, first-event markers, L backstop draws and longest below-target period are **not in the saved series**: show them as labelled placeholders ("needs 233c") that switch on when a point holds `S_target_pct_gdp`, `L_target_pct_gdp`, `L_backstop`, `first_S_empty`, `first_L_below`, `first_unpaid`, `first_political`.
   - Failure: fund failure and political failure always shown as two separate measures; the 75% line only on fund failure (the closure test), never on political failure; no combined "failure" figure.
   - Revenue view: show M1d (`D_pct_gdp`, the receipts forgone from taxes already replaced, a negative part) and the net M1 line so that M1a + M1b + M1c - M1d visibly equals M1 (equation in the tooltip). Component lines are medians, only net M1 carries the p10 to p90 band: say so on the chart. Do not stack the parts as if all were positive (M1a and M1c can be negative); use lines, or a diverging bar.
   - Units: the percent of GDP and real pounds toggle is remembered separately per tab (default for the fund view: real pounds).
   - The five full-path points: label their traces "illustrative paths, not a tail sample"; say on the page that the 200-path sweep is exploratory.
   - Tooltips explain the meaning in the chart, not only the expansion: "L below target" says L backs S and protects committed replacement; "political failure" says it is not fund failure.
   - Flag, do not explain: in the base point's tax mix M1a is 0.70% of GDP at year 50 and 4.64% at year 100 (231c report); put a note on the tax-mix view ("year-100 wealth tax jumps; not yet traced") and list the point in the report.
6. Everything else stays: labels, the boundary chart first, filters on saved points only, no model rerun, no network.

## Touches
`results/dashboard/` (index.html, build.py, glossary.json, report.md, screenshots), `tests/project/tools/test_dashboard_build.py` (update; add: the builder fails on a term without an entry, and the page holds no legacy points), `project/lane-plan.html` and `project/STATUS.md` only if a link changes (generated blocks untouched). Nothing under `model/` or `results/screening/`.

## Acceptance criteria
- No legacy point, label or legend appears in any view or in the embedded data; page size reported before and after.
- Every abbreviation visible on the page has a hover note, and the Glossary panel lists all entries and searches them; checked headless (screenshots of a hover note, the open panel and each new view in light and dark).
- The fund view's year-10/25/50/100 values for one point equal the saved series (listed in the report, with `P6` for years 10, 25, 50, 100 as a cross-check against the sweep's own measure).
- The revenue view shows M1, its three parts and M1d for one point equal to the saved series, and the parts reconcile to M1 (listed in the report); the refund-cover and tax-mix views show for a point from `series2` and equal the saved values (three values listed); the placeholders for 233c show and switch on in a test copy that holds the extra series.
- `tests/project`, `check_agent_docs` and `build_lane_plan.py --check` pass; no console error headless.

## Checks to run
`tests/project`; the headless check. No model tests.

## Out of scope
New data (233c holds the target, backstop and event series; 232c); any model or sweep change; the headline-run tab (232c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** builder (household only, marks, glossary check, 231c series), page (glossary, fund balance, revenue, coverage and tax-mix placeholders), tests, screenshots, report
- **Next:** CI, merge
- **Decisions:** S plus L is the sum of medians off the five full-path points; pounds use median GDP; P6 is not a saved measure
- **Gotchas:** an apostrophe inside a single-quoted JS string broke the page once
- **Resume:** branch brief/230-dashboard-v2
- **Not run:** model tests (none needed)
- **State:** done, in review
<!-- progress:end -->

Change report
- Task: 230c dashboard v2
- Files changed: `results/dashboard/{index.html,build.py,glossary.json,report.md}` and screenshots; `tests/project/tools/test_dashboard_build.py`; this brief
- What is different now: household arm only; glossary with hover notes and a side panel; Fund balance and Revenue tabs; Refund coverage and Tax mix placeholders that switch on with the 231c series; page 9.5 MB to 8.3 MB; coverage and tax mix are live (231c and 233c landed) and read the corrected `cover_*_fix` series
- New or changed interfaces: builder reads `*_series2.npz` when present and fails on a term without a glossary entry
- Acceptance criteria: no legacy in page or data (test); hover notes, glossary panel and search checked headless, screenshots in light and dark; fund readout and M1 parts equal the saved series (report.md); placeholders show and a test copy with the series switches them on; tests/project (83), check_agent_docs and build_lane_plan --check pass; no console error. Not met as written: P6 is not saved as a sweep measure, so the P6 cross-check is against the series files
- Deviations from the brief: S plus L has no percentiles off the five full-path points (sum of medians); pounds use median GDP; no links changed
- Risks / follow-ups: the p90 of S and L reaches 1000% of GDP at x=5 E0 (paths split); the author may want to read this before using the view
- Instruction friction: none
- Verification: tests/project, Playwright headless (full page, a stage-1-only copy earlier, a copy with invented 231c series); no model tests
- Overview sections likely needing an update: none
- Commit / branch: brief/230-dashboard-v2
