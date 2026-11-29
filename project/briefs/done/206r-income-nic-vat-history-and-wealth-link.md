# 206: Income tax, NI and VAT against GDP and wealth, and the per-tax link to wealth (extends 174r and 175r)

- **Status:** done, merged 2026-11-29
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 174r and 175r (done: the six retired taxes, the scripts and the held IFS workbook)
- **Read:** `research/notes/174r-retired-tax-trends.md`; `research/tables/174r-evidence/retired_tax_series.py` and `retired_tax_stats.py`; `data/rates/Revenue composition spreadsheet.xlsx` (read only); the 2026-11-29 entry in `project/decisions.md`; the guru's table in the reply of 2026-11-29 (income tax 9.22 to 8.88, NI 5.20 to 6.50, VAT 3.38 to 5.57 per cent of GDP, first three against last three outturn years)

## Goal
Two things for the redesign's realism check and for the retired-tax switch: (1) put income tax (gross of credits), NI and VAT into the 174r evidence set with the same method, so all nine taxes have one table of level, trend, volatility, lowest and highest years; (2) for each tax, measure how its share of GDP relates to household wealth to GDP, house price to GDP and equity price to GDP: contemporaneous and lagged one and two years, levels and annual changes, with the sample size and the policy-break caveat stated. The aim is to say, per tax, whether "follows wealth", "fixed share of GDP" or neither fits better, so the switch can be per tax.

## Method
1. Add the three taxes to the series script (cash basis and national accounts basis where the workbook has them), same CSV layout; do not change the existing six.
2. Wealth data: held household wealth series (`data/uk-wealth-tables/`, `data/jst/`, DH1a); say which series, which years, and its basis. Where the series is short, say so and report the overlap years only.
3. Report per tax: the correlation of annual changes and the regression slope of the share on wealth to GDP, with the 95% interval and n; also the step sizes: the distribution of year-on-year changes in each share (median, 90th percentile of absolute change, and the largest policy-driven step with its year and cause where the sheet's footnotes or the OBR state it).
4. Write results into `research/notes/206r-nine-taxes-and-wealth.md` and CSVs beside the 174r evidence; checker `check_agent_docs.py` clean.

## Acceptance criteria
- The existing six series regenerate byte for byte; the three new series and the stats table are in the same layout.
- The note gives one table of nine taxes and one of the wealth links, each number with its source row and sample, and the answer per tax in one line, labelled as descriptive.
- No change to `model/` or `model-specs/`.

## Out of scope
A recommendation on indexation (the author's call); forecasts; any model code.

## Implementation notes
<!-- progress:start -->
- **Done:** blocks 0 to 3 (all of the brief: series and stats for the three taxes, `tax_wealth_links.py` and its CSVs, the note `research/notes/206r-nine-taxes-and-wealth.md`)
- **Next:** the guru reviews criteria and retires the brief; the author decides what, if anything, the per-tax answers mean for the retired-tax switch
- **Decisions:** GDP for the wealth ratio is the workbook's own implied nominal GDP (composition £bn over share, identical across rows); household wealth is ONS NBS CGRC (1997 to 2025), house and equity price from JST as in 174r; new taxes are appended after the existing rows so the six keep their bytes
- **Gotchas:** the brief branch is `brief/206-income-nic-vat-history`; `statsmodels` is not installed (HAC interval written by hand in numpy)
- **Resume:** branch `brief/206-income-nic-vat-history`; `git fetch origin brief/206-income-nic-vat-history:refs/remotes/origin/brief/206-income-nic-vat-history`; last block pushed: 3; merged
- **Not run:** nothing named by the brief was skipped; no model code or suites (research scripts only)
- **State:** complete
<!-- progress:end -->

```
Change report
- Task: 206r income tax, NI and VAT against GDP and wealth, and the per-tax link to wealth
- Files changed: research/tables/174r-evidence/retired_tax_series.py and retired_tax_stats.py (three taxes appended); retired-tax-gdp-annual-full.csv (+237 rows) and retired-tax-stats.csv (+6 rows); new tax_wealth_links.py, tax-wealth-links.csv (378 rows), tax-steps.csv, tax-step-causes.csv, gdp-implied.csv; research/notes/206r-nine-taxes-and-wealth.md; this brief's progress block
- What is different now: all nine taxes have one table of level, trend, volatility, lowest and highest years; each has a link-to-wealth table (household net worth, house and equity prices to GDP, lags 0 to 2, levels and changes, HAC interval, n) and a step-size and cause table; a one-line descriptive answer per tax
- New or changed interfaces: none
- Acceptance criteria: existing six series regenerate byte for byte: met (earlier 719 rows are a byte-identical prefix, overlap file identical, earlier 20 stats rows identical, scripts run twice with no further change); three new series and the stats table in the same layout: met (income tax 9.22 to 8.88, NI 5.20 to 6.50, VAT 3.38 to 5.57, as the guru's table); note has one table of nine taxes and one of wealth links, each number with source and sample, and an answer per tax labelled descriptive: met; no change to model/ or model-specs/: met (0 files)
- Deviations from the brief: nominal GDP growth added as a control driver (shared denominator); causes for five steps are not stated in any source read and none was inferred
- Risks / follow-ups: 14 of 81 common-window change regressions have a HAC interval excluding zero against about 4 expected by chance, so the per-tax answers are about the sign of co-movement, not size or stability; wealth series is 24 years (NBS 1997 onward); four causes rest on the 174r record of OBR statements, not re-read
- Instruction friction: none
- Verification: python -I project/tools/check_agent_docs.py exit 0; the three scripts run twice with identical output; six-series byte comparison against pre-change copies
- Overview sections likely needing an update: none
- Commit / branch: brief/206-income-nic-vat-history
```
