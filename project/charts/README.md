# The chart generator (463c)

Status: done (S1 to S3; guru rulings of 2026-12-21 applied). Renderer `project/tools/chart_build.py`; scenario job `project/tools/chart_scenario_job.py`; specs and scenarios here in `project/charts/`; outputs in `results/463c-charts/out/` (SVG, PDF and a standalone HTML per figure; `results/463c-charts/charts.html` lists them and is the page the dashboard's Charts tab embeds), the x 34 scenario job files in `results/463c-charts/job-x34/` (the per-job fragments are not kept) and the figures drawn from them in `results/463c-charts/out-x34/`.

    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I project/tools/chart_build.py project/charts/specs/fund-stocks.json [--scenario FILE] [--out DIR] [--commit SHA] [--y-mode symlog|clip]
    python3 -I project/tools/chart_build.py --all [--scenario FILE]      # every spec; the fund figures in both axis modes
    NPY_DISABLE_CPU_FEATURES=X86_V4 python3 -I project/tools/chart_scenario_job.py project/charts/scenarios/x34-job.toml --out results/463c-charts/job-x34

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

## The catalogue: twelve specs, what each reads
| spec | figure | source | notes |
|---|---|---|---|
| `schedule-rate` | marginal rate against wealth, scenario schedule and alternatives | `core/schedule.py` | exact function, no run |
| `fund-fan-342c` | fund share of GDP, P10 to P90, the 342c fan | `fan.csv` | both axis modes |
| `fund-stocks` | F, S, L and F* over time | series | both axis modes; F and F* carry bands; the F* note is printed |
| `receipts-refunds` | receipts, refunds paid, refunds due | series | `receipts` is net of refunds as the model reports it |
| `nine-taxes` | each of the nine taxes replaced; the nine together as a share of their revenue and of GDP | series | three rows |
| `completion` | share of paths complete by year, six and nine | series `six_complete_cum`, `nine_complete_cum` | not in the export (G3): on the grid scenario it draws three points from `cells.csv.gz` and says "three points, not a curve"; the scenario job writes the curves |
| `gap-breach` | the gap and the cumulative breach share | series | two rows |
| `beneficiary-block` | the beneficiary block | series `block_share` | only arms U, C at pace 10, 30, 100; any other cell stops with a message |
| `burden-by-line` | net burden by wealth line, share of wealth and of income | `r1.csv.gz` | lines, not individual payers; one mark per seed |
| `sensitivity-phases` | 15 death phases beside the base of 10 | series | both axis modes |
| `sensitivity-windows` | assessment windows against none | `cells.csv.gz` | pace 10 (the windows arm ran at 10, 34 and 70; 34 has no no-window 15-phase cell) |
| `small-multiples` | pace x by fund return, breach and never-nine, both situations | `cells.csv.gz` | one dot per cell-seed, nothing averaged |

Run `--all` and every spec renders on the run 11 export (default scenario: arm C, pace x 30, fund return 4.74). Changing the scenario file changes the figures with no code change.

## The scenario job
`chart_scenario_job.py` takes a scenario file's `[job]` (pace x, fund return, situations, death calendars, seeds), runs run 11's own cell function (`results/442c-run11/run.py`, imported and used unchanged) and writes, in the export's tidy format: `series.csv.gz` (`arm = scenario`; every export quantity plus `six_complete_cum` and `nine_complete_cum`), `paths.csv.gz` (the 10th, 30th, 50th, 70th and 90th percentile paths of the final fund, first seed, four quantities) and `manifest.json` (scenario id, run id = the commit, status, sha256). The checked-in scenario `x34-job.toml` is the brief's pace x 34. `block_share` is not extracted (run 10's extract is two thirds of a cell), so the beneficiary figure stays on the grid scenario.

## Rulings applied (guru, 2026-12-21)
G1 default scenario x 30 from the export, other paces by the scenario job. G2 `[[cases]]` encoding kept; run 12 adds `R` and `nph` to every cell id (461c). G3 completion curves from the job; the export has three points. G4 a clear stop for a cell without the block series. F* drawn as the table has it with the one-line note. Axis choice is the spec key `y_modes` (`symlog` default, marked in the axis label; `clip`, linear, clipped at a stated value with an arrow and the maximum). matplotlib joins the `standard-checks` pins with the S3 tests.

## Open for the author or guru
- `breakeven_fund_Fstar` is as noisy in the figure as in the table; the note says so.
- Size: `series.csv.gz` is 38.6 MB and streamed (about 5 seconds a figure; `--all` about a minute).
- The HTML page is the figure's own SVG with a tab per axis mode, a checkbox per drawn series and the plotted numbers in a table; no library, no network. The dashboard's new Charts tab is an iframe of `../463c-charts/charts.html`: it works where `results/` is published beside `results/230c-dashboard/` (opened from the repository, or a site that serves both). The dashboard's data block and `build.py` are untouched.
- Tests: `tests/project/tools/test_chart_build.py` (about 60 seconds: it renders all twelve specs). `matplotlib==3.11.2` is in `PIP_PINS` of `model-checks.yml`.
