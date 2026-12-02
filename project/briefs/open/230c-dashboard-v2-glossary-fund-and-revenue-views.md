# 230: Dashboard v2: household only, a glossary, a fund-balance view and a revenue view

- **Status:** ready
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 228c (retired; `results/dashboard/`), 217c data in `results/screening/`
- **Read:** `results/dashboard/report.md` and `build.py`; `results/screening/report.md` ("Yearly series for the dashboard"); `model-specs/metrics.md` (M1, M1a to M1c, P1, P6, P9, P10 to P13); `model-specs/swf-redesign.md` (the fund, the extra-cut cases); `project/briefs/open/231c*.md` (series that will appear later; this page must show them when present)

## Goal
Author, 2026-12-02: the legacy arm is redundant and inaccurate, the page is full of unexplained abbreviations, and the fund balances and revenue are not shown. Fix those four things on the data that exists now.

## Design
1. **Household arm only.** Remove the legacy arm from every view, the legend, the data embedded in the page and the builder's reading (the legacy files stay in the repo, untouched). The header says "household arm (approximate: the state's class returns are replaced by the fund's asset return, 216c)". Page size should roughly halve; report it.
2. **Glossary, easy to reach and never in the way.** One source file `results/dashboard/glossary.json`: for each term its plain name, one-line definition, and a reference (register id or spec section, for example `model-specs/swf-redesign.md` section 9). Terms at least: x, n, p, o, S, L, L*, D, T(q) with "six" and "all nine", fill year, E0 to E3, fund failure, political failure, paused years, backstop draw, M1 and its parts, relief, refunds due, paid and unpaid, GDP index, market return, the 75% line, p10, median, p90, "limit case". The page (a) shows plain names in place of codes wherever there is room ("extra cut: all surplus" for E1, "no extra cut" for E0, and so on) with the code in the hover note, (b) shows a dotted underline on every term that has an entry and a small note on hover or keyboard focus (full name, definition, reference), (c) has a Glossary button that opens a searchable side panel that can be closed with Escape and does not cover the chart. The builder fails if a term used on the page has no entry (a list of terms used is in the builder).
3. **Fund balance view (new tab).** S and L over the 100 years for the selected point: median with the p10 to p90 band, S and L and S plus L, a toggle between percent of GDP and real pounds (billions), a marker at the fill year and a note where cuts begin. Beside it a readout "is it rising or falling": S, L and S plus L at years 10, 25, 50 and 100 (median, p10, p90), the change from year 50 to year 100, and the share of paths (from the five full-path points; say "five points only" otherwise) in which the balance at year 100 is above year 50.
4. **Revenue view (new tab).** M1 net fiscal effect over time with its parts M1a (wealth tax net of refunds), M1b (corporate levy), M1c (fund income) as stacked areas or lines with the p10 to p90 band on M1, percent of GDP; the replaced revenue D against relief; refunds due, paid and unpaid.
5. **Series that arrive later** (231c): `cover_S`, `cover_SL` (refund coverage), `tax_total_pct_gdp`, `tax_wealth_pct_gdp`, `tax_income_pct_gdp` and the other `tax_*_pct_gdp` heads. Add the views now as labelled placeholders ("needs the series from 231c") that switch on when a point's `series` holds them: a refund coverage view (S and S plus L against refunds due, years of cover) and a tax mix view (total tax over GDP and the split by head, stacked).
6. Everything else stays: labels, the boundary chart first, filters on saved points only, no model rerun, no network.

## Touches
`results/dashboard/` (index.html, build.py, glossary.json, report.md, screenshots), `tests/project/tools/test_dashboard_build.py` (update; add: the builder fails on a term without an entry, and the page holds no legacy points), `project/lane-plan.html` and `project/STATUS.md` only if a link changes (generated blocks untouched). Nothing under `model/` or `results/screening/`.

## Acceptance criteria
- No legacy point, label or legend appears in any view or in the embedded data; page size reported before and after.
- Every abbreviation visible on the page has a hover note, and the Glossary panel lists all entries and searches them; checked headless (screenshots of a hover note, the open panel and each new view in light and dark).
- The fund view's year-10/25/50/100 values for one point equal the saved series (listed in the report, with `P6` for years 10, 25, 50, 100 as a cross-check against the sweep's own measure).
- The revenue view shows M1 and its three parts for one point equal to the saved series; the coverage and tax-mix placeholders show and switch on in a test copy that holds the series.
- `tests/project`, `check_agent_docs` and `build_lane_plan.py --check` pass; no console error headless.

## Checks to run
`tests/project`; the headless check. No model tests.

## Out of scope
New data (231c, 232c); any model or sweep change; the headline-run tab (232c).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** block 0 (branch brief/230-dashboard-v2)
- **Next:** builder (household only, marks, glossary check), page (glossary, fund, revenue, 231c placeholders), tests, screenshots, report
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** in progress
<!-- progress:end -->
