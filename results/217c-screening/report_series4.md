# 240c: political failure by the size of the shortfall, beside the binary measure (household arm)

**EXPLORATORY.** Same screen as 217c, 231c and 233c: household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, the 217c points; no model change. Driver `results/217c-screening/sweep_series4.py` (loads `sweep.py`, `sweep_series2.py` and `sweep_series3.py` unchanged); new files `household_series4.npz` (stage 1) and `household_2_<X|P|N|O>_series4.npz` (stage 2). No existing file was edited. Every figure below can be regenerated from the saved files with `python -I results/217c-screening/sweep_series4.py --tables`.

## Answer in four lines

1. **The binary and the size measures agree on who fails; they disagree on how much.** In none of the 400 distinct settings does a share of paths above 25% fail with a small shortfall (the lowest median unmet share of committed replacement among failing paths is 2.3%, at a setting where only 1.0% of paths fail). Pooled over 73,044 failing paths, 18 (0.02%) miss under 1% of what was committed and 66 (0.09%) miss two years or fewer.
2. **The binary saturates; the size measure does not.** 331 of 400 settings have 90% or more of paths failing, and there the mean unmet share of committed replacement runs from 35% to 60%, the median number of unmet years from 54 to 88, and the cumulative shortfall from 260 to 825 percent of GDP-years. In stage 1, every extra-cut case (E1, E2, E3) fails 100% of paths at every x, including x = 1, while the shortfall ranges from 46% to 61% of committed (E1 worst: first unmet year 11 to 13, median 83 to 88 unmet years).
3. **A late miss counted like an early one matters only near the 75% line.** Among the 19 settings that pass the line with some failure (1% to 25% of paths fail), 26% of the failing paths first miss in year 90 or later and 70% after year 70; across all settings the figure is 0.7% and 3%. Late is not small: 94% of those paths still miss 5% or more of the committed replacement.
4. **Binary and size measures rank settings differently where it matters for the choice of x.** At the base point x goes 5 to 10 and the binary moves 75.0% to 95.5%, while the median failing path's unmet share goes 39.8% to 46.3%, its first unmet year 52 to 35 and its cumulative shortfall 267 to 366 percent of GDP-years.

## Definitions (per path, from the waterfall's saved series)

The brief's `unmet` and replacement-due series are `fund['unmet']` and `fund['D']` in the run record (pounds billions, real); `fund['political_flag']` is `unmet > 1e-9` per year. In every year `unmet` is at most `D`, so the share below is between 0 and 1 (largest seen: 0.81).

| Name in the files | Definition | Units |
|---|---|---|
| `unmet_years` | years with an unmet replacement: sum over t of 1[unmet_t > 0]; equals the model's `political_n` (asserted) | years, 0 to 100 |
| `unmet_share` | cumulative unmet over cumulative committed replacement: sum of unmet_t over sum of D_t; 0 where nothing was committed (no path in the 448 points) | share, 0 to 1 |
| `unmet_pct_gdp_years` | sum over t of 100 x unmet_t / GDP_t; equals the run record's `P3` (largest difference 0.0) | percent of GDP-years |
| `first_unmet_year` | the first year with an unmet replacement (`political_year`); 0 = never | year, 1 to 100 |
| `unmet_last30_share` | share of years 71 to 100 with an unmet replacement | share, 0 to 1 |
| `committed_pct_gdp_years` | sum over t of 100 x D_t / GDP_t (context: 347 to 2,781 across paths and settings) | percent of GDP-years |

## What was saved

Five files, as in 233c: 48 + 40 + 120 + 160 + 80 = **448 points**; 48 settings occur in two files (stage 2 repeats stage 1 points; the two copies are identical, checked), so **400 distinct settings**, and one file would have needed the file name in every key. Total size **3.0 MB** (0.31, 0.27, 0.79, 1.06, 0.53 MB).

- `path/<point>/<name>`: (200,) float32, one value per path, for the six names above.
- `scalar/<point>/<name>`: (7,) float32 = p10, median, p90 over **all** paths; p10, median, p90 over the **failing** paths (at least one unmet year); the **never-share** (paths with no unmet year, equal to 1 minus the binary). For `first_unmet_year` the first three are NaN (a year exists only for a failing path).
- `scalar/<point>/binary_failure_share` (1,): the binary measure, the share of paths with any unmet year (P11's share, equal to the 217c `political_failure_share`, asserted). `scalar/<point>/no_commitment_share` (1,): paths that committed nothing in 100 years (0 at all 448 points).
- `check/differences` (5,) int and `check/max_abs_P3_diff` (1,): the equality check below.

Percentiles over failing paths rest on few paths where the binary is low (x = 1 base: 2 of 200 paths). Read them with the binary beside them.

## Equality with 217c, 231c and 233c

All **448 points** rerun in 941 s on 2 workers. Against the stored values, counts of differences (expected 0):

| file | points | aggregate measures | per-path records | 217c series | 231c series | 233c series |
|---|---:|---:|---:|---:|---:|---:|
| `household_series4` | 48 | 0 | 0 | 0 | 0 | 0 |
| `household_2_X_series4` | 40 | 0 | 0 | 0 | 0 | 0 |
| `household_2_P_series4` | 120 | 0 | 0 | 0 | 0 | 0 |
| `household_2_N_series4` | 160 | 0 | 0 | 0 | 0 | 0 |
| `household_2_O_series4` | 80 | 0 | 0 | 0 | 0 | 0 |
| **total** | **448** | **0** | **0** | **0** | **0** | **0** |

(NaNs compared as equal, as in 233c; the five full per-path series of each file included.)

## The base point at x = 1, 2, 5, 10 (n 3, E0, p 0.75, o 20 bp)

Binary beside the size measures. "All" is over all 200 paths, zeros included; "failing" is over paths with an unmet year. Each cell is p10 / median / p90.

| x % | binary fail % | never-share % | years unmet, all | years unmet, failing | unmet share of committed %, all | unmet share of committed %, failing |
|---:|---:|---:|---|---|---|---|
| 1 | 1.0 | 99.0 | 0.0 / 0.0 / 0.0 | 2.3 / 3.5 / 4.7 | 0.0 / 0.0 / 0.0 | 3.5 / 5.1 / 6.8 |
| 2 | 18.5 | 81.5 | 0.0 / 0.0 / 21.2 | 7.0 / 25.0 / 41.0 | 0.0 / 0.0 / 25.1 | 11.0 / 26.7 / 35.9 |
| 5 | 75.0 | 25.0 | 0.0 / 38.0 / 62.0 | 17.0 / 46.0 / 63.0 | 0.0 / 32.1 / 47.9 | 19.5 / 39.8 / 48.6 |
| 10 | 95.5 | 4.5 | 30.9 / 61.0 / 74.0 | 37.0 / 61.0 / 74.0 | 17.6 / 45.9 / 55.5 | 23.5 / 46.3 / 55.9 |

| x % | unmet %GDP-years, failing | first unmet year, failing | last-30 share %, failing |
|---:|---|---|---|
| 1 | 8.4 / 12.3 / 16.2 | 96.3 / 97.5 / 98.7 | 7.7 / 11.7 / 15.7 |
| 2 | 43.7 / 112.9 / 157.6 | 59.6 / 76.0 / 94.0 | 23.3 / 83.3 / 100.0 |
| 5 | 122.1 / 266.8 / 324.2 | 34.0 / 52.0 / 84.0 | 46.3 / 100.0 / 100.0 |
| 10 | 184.0 / 366.0 / 531.8 | 23.0 / 35.0 / 57.0 | 53.3 / 100.0 / 100.0 |

Reading it: at x = 2 the setting passes the 75% line (18.5% of paths fail) but the failing paths are not marginal: the median one has 25 unmet years, misses 27% of what was committed and first misses in year 76, after which 83% of the last 30 years are unmet. At x = 5 the line is exactly the boundary (75.0%); a failing path typically misses 46 years. At x = 1 the two failing paths of 200 first miss in years 96 and 99, for 2 and 5 years, a median 5% of the committed: here binary and size are both small and agree.

## Where the binary and the size measures disagree

Over the 400 distinct settings the rank correlation (Spearman) of the binary with the mean unmet share (all paths) is 0.77, with the median unmet share among failing paths 0.72 and with their median years unmet 0.77: they move together, but not one for one.

- **High binary, small shortfall: none.** Settings with more than 25% of paths failing and a median failing-path shortfall under 1%, 5% or 10% of committed: 0, 0 and 0 (also 0 with more than 50% failing and under 10%). The disagreement the brief looked for does not occur in this grid. Across settings with any failure, the median unmet share among failing paths runs from 2.3% to 60.9%.
- **Saturation (binary cannot separate settings).** 331 settings have binary 90% or more and 310 have 95% or more; among the 331 the mean unmet share runs 35.0% to 59.8%, median years unmet 54 to 88, mean cumulative shortfall 260 to 825 percent of GDP-years. The largest rank gaps between the two measures are all of this kind. Binary 100% with mean unmet share 59.8% (x = 1, n 0, E1: median 88 unmet years, first miss year 11) against binary 100% with mean 44.9% (x = 5 to 9, n 3, E3, o 55 bp: median 70 to 72 years); rank gaps +285 and -260.
- **Late versus early, path level.** Pooled over all distinct settings: of 73,044 failing paths, 523 (0.7%) first miss in year 90 or later, 2,234 (3.1%) after year 70, 247 (0.3%) miss under 5% of committed, 65 (0.09%) have no unmet year in the last 30. Over the 19 settings with 0 < binary <= 25%: of 352 failing paths, 92 (26%) first miss in year 90 or later, 246 (70%) after year 70, 22 (6%) miss under 5% and 15 (4%) have two years or fewer. Late first misses are the common case at the line; small shortfalls are not.
- **Stage 1 (48 points) in one view:** E0 carries all the variation in the binary (1.0%, 18.5%, 75.0%, 95.5% at x = 1, 2, 5, 10 for n 3); E1, E2 and E3 are 100% at every x. The size measure separates them: median unmet share of committed among failing paths 57.2 / 57.1 / 56.5 / 54.1% for E1 at x = 1, 2, 5, 10 (n 3), 46.4 to 48.1% for E2 and 46.6 to 48.0% for E3. n 0 and n 1 give identical numbers throughout, and larger shortfalls than n 3 at E1 to E3 (E1: 60.5 to 60.8% against 54.1 to 57.2%).

## Proposed register wording (not applied; `metrics.md` is the author's)

`metrics.md` P3 reads "Sum over years of any year in which retired receipts exceed revenue; must be zero under staged retirement", which is the pre-waterfall wording; in the code `P3` is the cumulative unmet replacement in percent of GDP-years (`raw.r['P3']`) and P11 is the share of paths with P3 = 0. The proposal keeps P11 as the headline and adds one new path metric with four parts, always reported beside P11 and its 75% line (no new line is proposed; whether a size line is wanted is the author's decision).

| ID | Name | Definition | Formula | Units |
|---|---|---|---|---|
| P14a | Unmet years | Years in which the committed replacement was not fully paid from cash and L (the political-failure flag); median, P10, P90 over failing paths and over all paths; never-share = 1 - P11 | sum over t of 1[U_t > 0], where U_t = D_t minus paid from cash and L | years, 0 to 100 |
| P14b | Unmet share of committed replacement | Cumulative unmet over cumulative committed replacement | sum U_t / sum D_t | share, 0 to 1 (reported in %) |
| P14c | Cumulative shortfall | Cumulative unmet replacement relative to GDP; this is the quantity the code already returns as P3 | sum over t of 100 x U_t / GDP_t | percent of GDP-years |
| P14d | Timing of the shortfall | First unmet year; and the share of the last 30 years (71 to 100) with an unmet replacement | min{t : U_t > 0}; mean over t = 71..100 of 1[U_t > 0] | year (never = its own share); share, 0 to 1 |

D_t is the replacement due (the revenue of taxes already cut, `fund['D']`), U_t the unmet part (`fund['unmet']`), GDP_t the path's GDP, all in the run record. Reporting rule proposed: P14a to P14d each as p10, median, p90 over failing paths and over all paths, plus the never-share, with P11 beside them. The same text is appended as a suggestion in `project/brief-suggestions.md`.

## Limits

- 200 paths, one schedule, one seed: a directional screen, not tail probabilities. Percentiles over failing paths where few paths fail (x = 1, 2 settings) rest on a handful of paths.
- "Failing" follows the model's own flag (any year with unmet above 1e-9); no materiality threshold is applied, so a path with a tiny unmet amount counts as failing. In practice the shortfall is 1% or more of committed in all but 18 of 73,044 failing paths.
- The ranks and counts in "Where they disagree" use the 400 distinct settings; the 448 points repeat 48 of them.
