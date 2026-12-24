> **CORRECTION (233c, 2026-12-02):** `cover_S` and `cover_SL` in this report and in the `*_series2.npz` files are wrong. `fund['S']` is the whole stock S + L, so `cover_S` is really (S + L) over refunds due and `cover_SL` is (S + 2L). The corrected series are `cover_S_fix` and `cover_SL_fix` in `*_series3.npz`; the coverage reading below (S alone covering 53 to 224 years) is wrong: S alone covers 18 to 34 years at the base point. The tax-mix series are not affected. See `report_series3.md`.

# 231c: refund coverage and the tax mix in the screening sweep (household arm)

**EXPLORATORY.** Same screen as 217c: household arm, `median_mid`, the 217c schedule, seed 20261118, 200 paths, o and the other settings as in the 217c points; no model change. Driver `results/217c-screening/sweep_series2.py` (imports `sweep.py` unchanged); new files `household_series2.npz` (stage 1, 48 points) and `household_2_<X|P|N|O>_series2.npz` (stage 2, 400 points), with `*_series2_check.json` (the equality counts). No existing file was edited. Commit: see the branch log.

## Equality with 217c

All **448 household points** were rerun. Against the stored 217c values: **0 differences** in the aggregate measures, **0** in the per-path event records, **0** in the quantile series and **0** in the five points' full per-path series (counted per point and per name; `differences_from_217c` in each check file).

## What was saved (per point `q/<point>/<name>`: (3, 100) p10, median, p90 over paths; `full/<point>/<name>`: (100, 200) for the same five points as 217c; float32)

| Name | Meaning |
|---|---|
| `cover_S`, `cover_SL` | S, and S + L, at the **start of the year** (the end of the previous year; 0 before year 1) over that year's refunds due (`fund['due']`): years of that year's refunds covered |
| `cover_n` | (100,) share of paths with refunds due that year (the quantiles of the two ratios are over those paths only) |
| `tax_wealth_pct_gdp` | M1a, wealth tax net of refunds |
| `tax_corp_pct_gdp` | M1b, the corporate (CORP delta) levy; not the retired corporation tax |
| `tax_fund_pct_gdp` | M1c, fund income net of retention (negative while the fund fills) |
| `tax_<tax>_pct_gdp`, nine taxes | baseline receipts times (1 minus the replaced share that year): the six retired (`iht`, `stamp_duties`, `cgt`, `business_rates`, `council_tax`, `corporation_tax`), then `income_tax`, `nics`, `vat` |
| `tax_rest_pct_gdp` | heads never replaced: `total_current` minus the nine baselines (a constant) |
| `tax_total_pct_gdp` | the sum of the rows above |

**Pack rows read** (`data/country-packs/GBR/receipts.csv`, `receipts`, 2025-26, percent of GDP): `income_tax` 10.6, `nics` 6.53, `vat` 6.22, `total_current` 41.2. The six retired taxes' baselines are the run's own record (`r['rec']`, from the pack through `taxes()`): `corporation_tax` 3.37, `council_tax` 1.75, `business_rates` 1.29, `cgt` 0.77, `stamp_duties` 0.66, `iht` 0.27. Rest = 41.2 - 31.46 (the nine) = 9.74 (`fuel_duty` 0.95 and the other heads of `total_current`, including non-tax current receipts). The per-tax replaced share is the model's own: `repl['phi']` by year, the same array that gives M1d, so the identity below is exact. Convention inherited from M1d: a cut counts in the receipts from the year it is made (the fund pays for it from the next year).

## Checks

- **Identity:** `tax_total = total_current + M1` (M1 = M1a + M1b + M1c - M1d): the largest absolute deviation over every point, year and path is **1.4e-14** (float64; 7.6e-6 in the saved float32), 2.8e-14 over the O family. Year 1 of the base point: `tax_total` is 41.2 in every path, and M1 at year 1 is 0 (to 1.8e-15; the fill period retires nothing), so the year-1 check is exact but weak; the all-years check carries the weight.
- **Size and time:** the new files total **8.3 MB** (limit 30; no thinning needed). Run time on 2 workers: stage 1 64 s, X 54 s, P 163 s, N 220 s, O 112 s: 613 s for all 448 points.

## How the refund coverage is read, and when due is tiny

The ratio is S (or S + L) divided by **that year's** refunds due, not by a running need, so it is years of that single year's refund. Refunds are only due in loss years: at the base point only **31 to 38%** of paths have refunds due in a given year (`cover_n`: 0.38, 0.33, 0.31, 0.34 at years 10, 25, 50, 100); the other paths have no ratio that year (NaN, not zero or infinity). The ratio has no cap, so when due is tiny it is huge; across all points the share of path-years with refunds due that are under 0.1 pounds bn is **1.3%**. The median is robust to that; **the p90 is not** (values in the thousands below) and the page should not draw it as a coverage level without saying so.

## Base point (x = 5%, n = 3, p = 0.75, o = 20 bp, E0): refund coverage

Median over the paths that have refunds due (p10 to p90 in brackets); `cover_n` is the share of paths that have one.

| Year | cover_S, years | cover_SL, years | cover_n |
|--:|---|---|--:|
| 10 | 52.8 (17.9 to 630) | 87.8 (30.7 to 1,033) | 0.38 |
| 25 | 224 (56 to 1,208) | 413 (101 to 2,118) | 0.33 |
| 50 | 144 (18.9 to 2,922) | 261 (19.2 to 4,681) | 0.31 |
| 100 | 52.5 (6.4 to 3,149) | 52.5 (6.8 to 3,222) | 0.34 |

Reading: where refunds are due, S alone covers that year's refund by a median of 53 to 224 years at every year shown; the spread is wide (p10 6.4 years at year 100, the lowest), and S + L equals S at year 100 on the median, which fits L being near zero by then (not checked separately for this point). This says how large the reserve is against one year's refund; it does not say whether refunds are paid (see `refund_unpaid_share` in the 217c files).

## Base point: tax mix, percent of GDP (median over paths; per-path series)

| Year | Wealth tax (M1a) | Income tax | NICs | VAT | Retired six (each 0 after replaced) | CORP levy (M1b) | Fund income (M1c) | Rest | **Total** | Wealth / total | Wealth / (wealth + income tax) |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | 1.69 | 10.60 | 6.53 | 6.22 | 8.11 | 2.82 | -4.51 | 9.74 | 41.20 | 4.1% | 13.8% |
| 25 | 0.82 | 10.60 | 6.53 | 6.22 | 0.00 | 2.82 | 4.40 | 9.74 | 41.45 | 2.0% | 7.2% |
| 50 | 0.70 | 9.33 | 5.75 | 5.47 | 0.00 | 2.82 | 5.65 | 9.74 | 41.37 | 1.7% | 6.3% |
| 100 | 4.64 | 9.01 | 5.55 | 5.29 | 0.00 | 2.82 | -1.68 | 9.74 | 37.04 | 13% | 36.5% |

(Retired six at year 1: 8.11 = 3.37 + 1.75 + 1.29 + 0.77 + 0.66 + 0.27, none replaced yet. The ratios are the median of the per-path ratio, so a column does not equal the ratio of the medians. Year 25 to 100 income tax falls as phase two replaces it: 10.60, 9.33, 9.01.) The wealth tax is a small and falling part of revenue to year 50 and a larger one at year 100 (13% of the total at the median), where M1a is 4.64 and fund income is negative: M1c is negative again at year 100 (fund income below what is retained). This is the base point only, exploratory; no x is named central.

## Not done / limits

The legacy arm was not run (out of scope). The pack's `total_current` includes non-tax current receipts, so the "total tax" is total current receipts over GDP, the pack's own broadest total. `cover_S` uses S at the start of the year, before that year's return; S after the return (what actually pays) would be larger in good years. Which is the better reading for the page is left to the page's brief.
