# 233c: reserve targets, L draws and first-event years in the screening sweep (household arm)

**EXPLORATORY.** Same screen as 217c and 231c (household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, the 217c points); no model change. Driver `results/217c-screening/sweep_series3.py` (imports `sweep.py` and `sweep_series2.py` unchanged); new files `household_series3.npz` (stage 1) and `household_2_<X|P|N|O>_series3.npz` (stage 2) with `*_series3_check.json`. No existing file was edited except one correction notice at the top of `report_series2.md` (see the next section).

## A correction to 231c (my error): `cover_S` and `cover_SL`, and 217c's `S_pct_gdp`

In the run record the key `fund['S']` is **the whole stock S + L** (`waterfall_view`, `waterfall.py` line 163); the short reserve alone is `fund['S_short']`. The 217c series `S_pct_gdp` and the 231c series `cover_S` and `cover_SL` read `fund['S']` as if it were the short reserve:

- 217c `S_pct_gdp` is **S + L** as percent of GDP, not S (`L_pct_gdp` is right).
- 231c `cover_S` is really **(S + L) over refunds due**, i.e. what `cover_SL` was meant to be; 231c `cover_SL` is **(S + 2L)** over refunds due and is wrong.
- Base point (x = 5%, E0), median years 10, 25, 50, 100: the old `cover_S` (52.8, 224, 144, 52.5) equals the **corrected `cover_SL_fix`** exactly; the corrected short-reserve cover `cover_S_fix` is **18.3, 34.4, 21.2, 19.6** years; the old `cover_SL` (87.8, 413, 261, 52.5) should be ignored. The 231c report's reading that "S alone covers a median of 53 to 224 years" is therefore wrong: S alone covers 18 to 34 years of that year's refund, and S + L 53 to 224.
- Nothing else in 231c is affected (the tax-mix series use M1a to M1c and the per-tax replaced shares; the identity check passed). The 217c measures do not use `S` (the flags, fill years and failure shares come from the waterfall's own keys), and the 229c trace did not read it.

The new files carry the corrected series under new names (`S_short_pct_gdp`, `cover_S_fix`, `cover_SL_fix`); the old files are left as they were (the brief says no existing file is edited), with a notice added at the top of `report_series2.md`. **The page (230c) and any later brief should read `cover_S_fix` and `cover_SL_fix` from the series3 files, not `cover_S`/`cover_SL` from series2, and `S_short_pct_gdp`, not 217c's `S_pct_gdp`.**

## Equality with 217c and 231c

All **448 household points** rerun. Against the stored values: **0 differences** in the aggregate measures, **0** in the per-path event records, **0** in the 217c series (quantiles and the five full per-path series) and **0** in the 231c series (NaNs compared as equal, since years with no refunds due are NaN by design; the first run counted those as 106 differences in stage 1 until the comparison was corrected, then 0 on every file). Counts per file are in `differences_from_217c_231c` of each check file.

## What was saved

Per point `q/<point>/<name>`: (3, 100) p10, median, p90 over paths, **except the three flags, saved as the share of paths** (100,) from 0 to 1: `S_below_flag`, `L_below_flag`, `S_empty_flag`. `full/<point>/<name>` (100, 200) for the same five points as before (flags as 0/1 per path). `scalar/<point>/<name>`: (4,) = p10, median, p90, and the **never-share** (paths with no such event; never is its own share, not a year). float32.

| Name | Meaning |
|---|---|
| `S_target_pct_gdp`, `L_target_pct_gdp` | S* and L* as percent of GDP |
| `L_draw_refunds`, `L_draw_S`, `L_draw_replacement` | L's draws by use, pounds billions real; `L_draw_plan` (the planned cut's first-year draw from L) is saved too, since it is the fourth use in the waterfall |
| `S_short_pct_gdp`, `cover_S_fix`, `cover_SL_fix` | corrected short reserve and coverage (above); coverage as in 231c: start of the year (end of the previous year), over the year's refunds due, NaN where none are due |
| `S_below_flag`, `L_below_flag`, `S_empty_flag` | shares of paths below target / empty (S empty with refunds due, the waterfall's `s_empty`) |
| scalars | `first_S_empty`, `first_L_below`, `first_unpaid_refund` (`insolvent_year`), `first_political` (`unmet_year`) as the model returns them; `first_S_empty_after_fill`, `first_L_below_after_fill` (only years after that reserve's own fill year); `min_S_over_target`, `min_L_over_target` (from the reserve's fill year on, over years with a positive target; paths that never fill count in the never-share); `longest_below_S`, `longest_below_L` (longest run of years below target after the fill) |

Why the `_after_fill` versions: the model's below-target flags and first-event years **include the fill period**, when a reserve starts empty, so `first_L_below` is year 1 on every path and says nothing; the after-fill versions are the informative ones.

## Spot-checks (base point x = 5%, n = 3, E0)

- L draws by use against the saved total: `L_draw_refunds` equals the waterfall's `paidL` in every year, path and point (largest absolute difference 0.0), and its path-mean total equals the 217c measure `l_backstop_draw_mean` at every point (largest difference 0.0). Base point path-mean totals of L draws over 100 years, pounds billions: refunds 8.8, to S 571, replacement 16,018, planned cut 284.
- Minimum S over S*: the scalar (p10 0.9364, median 1.0, p90 1.0, never-share 0) equals the same statistic computed from the yearly series of the full per-path files (0.9364, 1.0, 1.0, 0) to float32 rounding.

## Base point: reserves against their targets (exploratory; medians over paths unless a share)

| Year | S* (% GDP) | S, short reserve | L* | L | Share of paths with S below target | with L below target | with S empty |
|--:|--:|--:|--:|--:|--:|--:|--:|
| 10 | 20.5 | 20.5 | 20.5 | 48.1 | 0% | 0% | 0% |
| 25 | 18.4 | 18.4 | 24.3 | 101.2 | 0% | 8.5% | 0% |
| 50 | 12.3 | 12.3 | 32.7 | 64.5 | 0% | 44% | 0% |
| 100 | 14.6 | 14.6 | 35.5 | 0.0 | 0% | 77% | 0% |

(L is the 217c `L_pct_gdp`, which is correct; S is `S_short_pct_gdp`. The medians of S and S* are equal: S sits at its target.)

First events at the base point (years; the share is of paths where the event happens at all):

| Event | Paths with it | p10 / median / p90 |
|---|--:|---|
| S empty with refunds due (`first_S_empty`) | 5% | 51 / 73 / 82 |
| L below target (model flag, includes the fill) | 100% | 1 / 1 / 1 |
| L below target after its fill | 77% | 25 / 46 / 82 |
| First unpaid refund (`insolvent_year`) | 1% (2 of 200) | 80 / 87 / 94 |
| First political shortfall (`unmet_year`) | 75% | 34 / 52 / 84 |

Minimum over the years after each reserve's fill: S/S* p10 0.94, median 1.0, p90 1.0; **L/L* p10 0.0, median 0.0, p90 1.15** (so L reaches zero on more than half of the paths). Longest run below target after the fill: S median 0 (p90 1 year); **L median 44.5 years (p90 74)**.

## What the median reserve hides that the minimum shows

- **L:** at year 50 the median L is 64.5% of GDP, about twice its target (32.7%), yet 44% of paths have L below target that year; at year 100 the median L is 0 and 77% of paths are below. The median at year 50 reads "L is well above target"; the shares and the minima say that on close to half the paths it is not, and on most paths L has hit zero at some point.
- **S:** the median S is exactly at its target every year and the share of paths with S below target is 0% at the four years shown, yet 5% of paths have S empty with refunds due in some year (median year 73) and the 10th percentile of the minimum S/S* is 0.94: the median series cannot show those tails.
- **Refunds:** an unpaid refund occurs on 1% of paths (2 of 200), late (years 80 to 94); the median coverage numbers do not show it.

## Size and time

New files **7.6 MB** (growth of the screening folder under the 10 MB limit; no thinning needed). Run time on 2 workers: stage 1 66 s, X 55 s, P 162 s, N 219 s, O 111 s: 612 s for all 448 points. The model was not touched, so no model tests were run.

## Limits

Exploratory: one schedule, 200 paths, household arm only, the base point for the tables (no x named central). The below-target shares and first-event years follow the waterfall's own definitions (the share below target uses its `live` mask: years with a positive reserve unit); the after-fill versions are mine and defined above.
