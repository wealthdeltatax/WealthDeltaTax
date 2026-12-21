# The chart generator (463c): S1, the grammar, the house style and the gaps

Status: S1, for the guru. The renderer is `project/tools/chart_build.py`; specs are `results/charts/specs/*.json`, the scenario is `results/charts/scenarios/default.toml`, outputs are `results/charts/out/` (SVG and PDF; the interactive HTML is S3).

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I project/tools/chart_build.py results/charts/specs/fund-fan-run11.json [--scenario FILE] [--out DIR] [--commit SHA]

## The spec grammar (JSON, one file per figure)
| key | meaning |
|---|---|
| `id`, `title` | file stem of the output, the figure title |
| `source.kind` | `schedule` (the exact function `core/schedule.py tau`, no run), `fan` (a 342c-style `fan.csv`), `series` (`series.csv.gz` of the 442c export); S2 adds `cells` (the cell table, `r1.csv.gz`) |
| `source.panel_by` | one panel per value of a column; situations a and b are never pooled |
| `source.quantities` / `filters` | which quantity or metric rows are read |
| `x`, `y` | label, unit, `range`, `scale` (`log`, `symlog` with `linthresh` and `ticks`) |
| `bands` | the columns drawn as the band, the median line and the band label (P10 to P90 across paths; never a confidence interval) |
| `annotations` | `hline` and `vline` at a value, with a label (the break-even fund, thresholds, the 100% cap) |
| `caption` | a template; fields `{scenario_id}`, `{run_id}`, `{commit}`, `{status}`, `{cell_text}`, `{n_paths}`, `{schedule_text}` fill from the scenario and the manifest. The commit is added at the end; "Source status: provisional" comes from the scenario (S2: from the manifest) |

The scenario file (TOML) holds the schedule (form, tau_0, tau_m, k_ln, end threshold and the alternatives drawn beside it), the cell filter of the export (`arm`, `x`, `levy`, situations) and the `[[cases]]` (label, a match on cell-id keys, base or sensitivity style). Changing the scenario changes the figures with no code change (checked: the 15-phase case and the schedule alternatives come from the file).

## House style (proposal, one fixed set)
Light background only. DejaVu Sans (bundled with matplotlib; no system font), 9 pt body, 10 pt bold title, 8 pt ticks, 7.5 pt caption below the plot, 6.8 inch wide. Colours Okabe-Ito (blue `#0072B2`, vermillion `#D55E00`, green `#009E73`, dark grey), each colour also carries its own line style (solid, dashed, dotted, dash-dot) so a greyscale print keeps the order. Bands are the series colour at 18% opacity. Top and right spines off, light grey grid. SVG text as paths, no timestamps and a fixed hash salt: the same input gives the same bytes (two renders of the three figures give the same sha256 over all six files).

## Three figures on existing data (`results/charts/out/`)
1. `schedule-rate`: the exact schedule function, the scenario schedule and three alternatives; no run.
2. `fund-fan-342c`: the fund as a share of GDP from the 342c `fan.csv` (x 10, levy N1), both situations.
3. `fund-fan-run11`: F and F* from the run 11 export, arm C at pace x 30, base (10 phases) beside the 15-phase sensitivity, both situations.

## What each catalogue figure needs, against what the export carries
| # | figure | needs | in `series.csv.gz` or the export? |
|---|---|---|---|
| 1 | schedule rate against wealth | the schedule function | yes, no table: `core/schedule.py` |
| 2 | F, S, L and F* over time, P10 to P90 | `fund`, `refund_reserve_S`, `replacement_commitment_L`, `breakeven_fund_Fstar` | yes, years 1 to 100 each year, 105 to 300 every fifth |
| 3 | receipts and refunds as a share of GDP | `receipts`, `refunds_paid` (also `refunds_due`) | yes; `receipts` is net of refunds as the model reports it: say so in the label |
| 4 | nine taxes replaced, nine together as a share of their revenue and of GDP | `replaced_share_<tax>` (9), `nine_replaced_share_of_revenue`, `nine_replaced_gdp` | yes |
| 5 | completion curves for the six and the nine | the share of paths complete by year, for the six and the nine | **gap G3**: not a series quantity. `cells.csv.gz` has the never-complete share and P10, P50, P90 of the completion time only (`six_p50`, `nine_p50`, `nine_p10`, `nine_p90`; no six P10 or P90), which gives three points, not a curve |
| 6 | the gap and the cumulative breach share | `gap_unmet`, `breach_cumulative` | yes (the breach share is a share of paths, value in the p50 column) |
| 7 | the beneficiary block over time | `block_share` | **gap G4**: only arms U, C and CHK_pay at pace 10, 30, 100 (6,720 rows). Enough for the default scenario (arm C, x 30); not for other paces or arms |
| 8 | burden by wealth line, share of wealth and of income (R1) | per-line burden percentiles | in `r1.csv.gz` (stat, group, filter, p10 to p99), not a time series; read by `source.kind = cells` in S2 |
| 9 | sensitivity panel (15 phases against 10, windows against none) | cells that differ only in `nph` or `window_arm` | yes in the series for `nph` (10 and 15); the windows arm has series in 'W' cells only at the paces run for it |
| 10 | small multiples of two levers | one outcome over a grid of two axes | `cells.csv.gz` (one row per cell-seed); no series needed |

## Gaps and findings to rule on (S1 stops here)
- **G1: pace x 34 is not in the export.** The default scenario of the brief (arm C at pace x 34) cannot be read from run 11: the grid has x 5, 10, 15, 20, 25, 30, 40, 50, 70, 100. The S1 scenario uses x 30. Either the author's scenario is picked from the grid, or x 34 comes from the scenario job (design item 4), which writes the same tidy format. The brief's default stands only through the job.
- **G2: the base cells have no fund-return key.** Run 10's base cells (stage `base`, nph 0 in the cell id) carry no `R`; the 15-phase cells carry `R` 3.5, 4.74 or 5.5, and the 10-phase `ph10` cells carry 3.5 and 5.5. So "reference arm at 4.74, 10 phases" is the base cell (R is the run's own 4.74) and the sensitivity is `nph=15, R=4.74`; the scenario file encodes this in `[[cases]]`. A 442c-side fix (an explicit `R` and `nph` 10 in the base cell id) would make a filter by fund return work for every case; asking, not changing 442c.
- **G3: no completion-curve series** (row 5). A proposed addition at run 12 or a small export step: `six_complete_cum` and `nine_complete_cum` (share of paths complete by year, as `breach_cumulative` is stored). Run 11 is done, so for now the figure would be drawn from the scenario job (which has per-path times) or limited to the three points above.
- **G4: the beneficiary block** is on three arms and three paces only (row 7).
- **F\* is noisy.** `breakeven_fund_Fstar` p50 swings year to year (arm C, x 30, base: between 49% and 344% of GDP over years 50 to 100 in situation a, 0% and 501% in b) and is 0 at year 300 in both, where F is smooth. The chart draws the table; whether F* is meant to be that jagged (the 436c identity divides by `max(rg - 0.002, 0.01)`, so a small r minus g blows it up) is a question for the guru before the figure goes in a paper.
- **The uncapped fund's upper band is enormous.** At year 300 (arm C, x 30, base) F is P10 93%, P50 611%, P90 449,711% of GDP in situation a, and P10 2,096%, P50 52,178%, P90 1,671,082% in b. A linear axis shows nothing, so figures 2 and 3 use a symmetric log axis (marked in the axis label). Choice for the guru: a clipped linear axis with the band marked as running off it, or the log axis.
- **Size:** `series.csv.gz` is 38.6 MB and is committed (the author's choice, manifest). The renderer reads it by streaming, about 5 seconds a figure; a spec that needs several quantities reads once.
- **Dependencies:** the renderer needs matplotlib; the PIP pins of `standard-checks` do not list it (`council-search.yml` pins matplotlib 3.11.2). The S3 tests need a workflow change or an import skip: the author's or guru's call.
- **Where things live (proposal):** tool `project/tools/chart_build.py`, specs and scenarios `results/charts/`, tests `tests/project/test_chart_build.py` (S3). The brief names `charts/build.py`; a new top-level folder is not in the repo layout, so I did not make one.
