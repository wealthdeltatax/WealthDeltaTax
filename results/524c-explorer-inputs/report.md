# 524c: can the chart and the 3D explorer read 508c's results

Read from the code on `code/508-new-design` at 5edb684 (`results/508c-new-design/run.py`, the engine `results/484c-pilot/engine.py`, `488c-confirmation/measures.py`) and from 488c's rows. No 508c output row was read: the core run (52107826233) was still going on 2026-12-27.

## 1. Missing, and not rebuildable from the saved files

508c saves `rows.csv` (one row a cell-seed: cell-level figures) and `series.csv` (percentiles by report year). No per-path data is saved.

| Missing | View | What 508c keeps instead |
|---|---|---|
| Severity bands (peak shortfall 5, 10, 20% of GDP) | line | shares over 0.01, 0.1, 0.5, 1, 2% |
| Persistence bands (1-9, 10-49, 50-99, 100+ years) | line | mean years over each threshold; longest-spell percentiles |
| Lowest runway from year 50 | line | nothing |
| Still in breach at the horizon | line | shortfall percentiles |
| First year a majority is ahead (median) | line | block-share percentiles (not the same) |
| Median year six taxes are replaced | line | share complete at report years (a bracket only) |
| Breach by year 100 | 3D | nothing |
| Unpaid-refund paths, government-draw paths | 3D | `tier2_paths_pct`, which is wider |
| Kept-by-success-filter and combined-funding-met shares | 3D | nothing |

The 3D items (except breach by year 100) are already computed in every walk: run 10's `run_job` returns them in a row that the engine drops.

**Cost of getting them.** Adding columns in 508c's `work()` (or a wrap of `R.run_job`), read after the walk, before central and tails start: no extra walk, no change expected to existing numbers (not tested). New columns need an entry in `E.KEYS` or `E.OWN`, or the job exits 1. The majority-ahead series comes from the block extraction, which the engine runs in its short form; whether it is there was not checked. For core, only a rerun gives them: about 174 runner-hours on the driver's `--plan` (central 40.6; the brief's total is about 235).

## 2. Columns

### 3D explorer (`464c-3d-explorer/explorer.py`)

| Needs | 508c | Status |
|---|---|---|
| `sit`, `seed`, `paths`, `horizon` | same | present |
| `pace_x` | `x` | renamed |
| `fund_return` | `R` | renamed |
| `death_phases` | `nph` | renamed |
| `levy` | `variant` (`levy-coupled`, `levy-quarter`, else full) | derivable |
| `arm` | `arm508` | renamed |
| `window_arm` | must be empty; `window` becomes its own lever | derivable |
| `stage`, `context` | constants | derivable |
| `breach_any_year_pct` | `shortfall_paths_pct_gt_0p01` | derivable; 525c confirms 415c's threshold is 0.01% |
| `never_six_pct` | 100 - `six_complete_cum_y300` | derivable |
| `never_nine_pct` | `unfinished_paths_pct` | renamed |
| `breach_by_year_100_pct`, `unpaid_refund_paths_pct`, `backstop_paths_pct`, `kept_by_success_filter_pct`, `combined_funding_met_pct_*` | | missing |

The loader takes its outcome list from the manifest, so missing outcomes do not stop it. It does need the five lever columns filled.

### Line chart (`230c-dashboard/explorer.py`)

| Needs | 508c | Status |
|---|---|---|
| `situation` | `sit` | renamed |
| `x`, `levy` | `x`, from `variant` | present, derivable |
| `end_gbp`, `start_gbp`, `years`, `shape` | not varied | constants (end 150000, path fixed) |
| `breach_pct` | `shortfall_paths_pct_gt_0p01` | derivable (same 0.01%) |
| `max_gap_p90_all` | `shortfall_peak_p90` | renamed |
| `nine_median`, `nine_never_pct` | `retired_year_p50` (9999 = never), `unfinished_paths_pct` | renamed |
| `six_never_pct` | 100 - `six_complete_cum_y300` | derivable |
| `L100_pct_gdp_median` | `fund_pct_gdp_p50_y100` | renamed; 525c confirms both are the same stock |
| `six_median`, `maj50_first_year_median`, `still_in_breach_at_horizon_pct`, `sev_*`, `per_*`, `run_*` | | missing |
| `seeds`, `paths` | count of rows a cell, `paths` | derivable |

The page asks every study for the same tier columns (`load()` raises `KeyError` without them), so it cannot load 508c unchanged.

## 3. Do breach and the tiers mean the same under the council design

- 385c's breach is replaced revenue not raised, over 0.01% of GDP in a year. 508c records the same quantity (`unmet`), so the meaning holds.
- "Tier 1" and "tier 2" (`model/model_v3/core/record.py`) are another thing: fund-side. Tier 1: L pays a refund with nothing unpaid. Tier 2: a refund unpaid, a government draw, or a claim deferred or lost. They are not 385c's severity bands and must not share their labels.
- Show for 508c: any breach, tier 1 paths, tier 2 paths. Add 385c's severity and persistence bands if the columns are added. Runway: add only if its inputs (`L`, `D`, `dL_repl`, `repl_paid`) are present under the unit ledger (not checked).

## 4. Plan for 525c

1. One script, `results/508c-new-design/export/export.py`, reads the three blocks' rows and writes `cells.csv.gz` and `manifest.json` in 442c's format. Both views read it.
2. Names: `arm` = `arm508` (control, area, endpoint). `variant` = the driver's name (`central` for the arms). `policy` and `scenario` = the second and third parts of `cell` (`<arm or variant>|<policy>|<scenario>`). `run_size` = `paths`, so the 10,000-path tail rows never average with the 1,000-path rows.
3. Levers: `sit`, `pace_x`, `fund_return`, `levy` (full, coupled, quarter), `death_phases`, `policy`, `scenario`, `variant`, `run_size`, plus `lag`, `window`, `res_block`, `stress` for filtering.
4. One-lever cells: the `variant` selector under arm `area`, central scenarios; the matching reference is `variant = central`.
5. Outcomes: every numeric column of section 2, under 442c's names where one matches. A column not filled is named on the page.
6. Line chart: make the tier axes and required outcome columns per study; 385c and 397c keep theirs. 508c gets the axes of section 3. Opening reference: arm `area`, `fast-T2-band40-80`, the first central scenario.
7. 3D: point `--export` at the new folder; keep 442c as a second export the page still shows (today it takes one: 525c adds the choice).

## 5. Size

508c has about 1,200 cell-seeds (core 999, central 168, tails 36), fewer than the 3D page's 442c export (2,884 rows; page 2.2 MB). Exporting only the columns shown, one self-contained page each stays workable: an estimate, not built.

## Questions for the author

1. Add the section 1 columns to 508c before central and tails? (Recommended: yes.)
2. Rerun core for them, about 174 runner-hours? (Recommended: no, unless the severity and persistence bands are wanted on all 37 scenarios.)

With no to both, 525c follows section 4 and names the missing columns on the page.
