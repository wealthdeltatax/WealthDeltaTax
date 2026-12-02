# 231: Save refund coverage and the tax mix in the screening sweep (household arm)

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 217c (retired)
- **Read:** `results/screening/report.md` and `sweep.py` (what is saved; `series`); `model-specs/metrics.md` (M1 and parts, M1e retired-tax receipts, P8 replaced share, P13); `model/model_v3/core/waterfall.py` and `replacement.py` (what the run keeps per year); `model-specs/country-pack.md` (baseline receipts by head, I-T rows); `project/briefs/open/230c*.md` (the page that reads these series)

## Goal
Author, 2026-12-02: wants S and L coverage of refunds due, the total tax over GDP, and the share of revenue that comes from wealth tax against income tax, over time, for every sweep point. None is saved today. Rerun the household sweep with these added.

## Design
Household arm only (the legacy arm is dropped from the dashboard). Same points, schedule, seed and 200 paths as 217c, so every existing measure must come out identical (check: all 448 points, every old measure equal to `results/screening/`).
New series per point, `q/<point>/<name>` as (3, 100) p10, median, p90 over paths, and `full/<point>/<name>` for the same five points as before:
- `cover_S`: S at the start of the year divided by that year's refunds due (years of refunds the short reserve covers); `cover_SL`: S plus L over refunds due. A year with no refunds due has no ratio: carry NaN, compute the quantiles over the paths that have one, and save `cover_n` (the share of paths with refunds due that year) so the page can say so. Say in the report how the ratio is read when due is tiny.
- Tax mix, percent of GDP: `tax_wealth_pct_gdp` (M1a, wealth tax net of refunds), `tax_corp_pct_gdp` (M1b), `tax_fund_pct_gdp` (M1c), and for each remaining tax head the baseline receipts times one minus its replaced share that year (the six retired taxes, then income tax, NICs, VAT in phase two; use the model's own per-tax replaced shares, `rpl`/P8; name the pack rows read for the baseline). `tax_total_pct_gdp` is their sum plus the heads left. The wealth tax share of revenue is a ratio of two of these; the page computes it.
- If the model's run record does not keep a per-tax replaced share by year, stop at that series, say what is missing and where, and save the rest.
Write to new files `household_series2.npz` (and the family files, same pattern) so the existing files are not changed.

## Touches
`results/screening/` (a new driver `sweep_series2.py`, new `.npz` files, `report_series2.md`; no existing file edited), `results/speedup/ledger.md`, `project/brief-suggestions.md` (append only). Nothing under `model/`.

## Acceptance criteria
- All 448 household points rerun; every old measure and every old series equals the 217c value (a count of differences, expected 0).
- The new series exist for every point (or the stop is reported), with names above, a table of the read pack rows, and a spot-check of one point: `tax_total` at year 1 equals the baseline total over GDP plus M1 at year 1.
- Report: how refund coverage behaves (the median at years 10, 25, 50, 100 for the base point), and the tax mix at years 1, 25, 50, 100 for the base point, exploratory-labelled.
- Run time and the size of the new files (state it; keep under 30 MB in all, thin the series if needed and say how).

## Checks to run
`tests/project`; the equality check. No model tests (no model change).

## Out of scope
The legacy arm; any model change; new measures in the register; the dashboard.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
