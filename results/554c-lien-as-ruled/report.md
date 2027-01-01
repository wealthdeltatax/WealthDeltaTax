# 554c: the pension lien and the lien rate as ruled

Run 52834707260 (brief 554c, commit 0ffd33cd; 48 cell-seeds, none failed; artifact zip sha256 by job 0, 1, 2: c2f046e8..., a0a8d2b7..., 7c2cd9e5...). Rows: `rows.csv`, `series.csv.gz`; tables: `tables.md` (`tables.py`). Model results under named scenarios, not forecasts.

## Answer

- **With both rules on, 508c's central receipts, retirement year and failure rate do not move in any material way.** The two changes pull opposite ways and nearly cancel.
- **Tier 1 rises in situation a:** area 27.6 to 30.4% of paths, end-point 14.0 to 16.6%. This is the largest move. Situation b stays at about 0.
- **Fund at year 100** falls by 1 to 3 points of GDP (about 1,400 to 1,730%).
- **Years 1 to 30** are identical in every variant.

## Central cells, fast-T2 band 40 to 80, a / b

| Figure | 508c (area) | both on | 508c (end-point) | both on |
|---|---|---|---|---|
| receipts y1-30, % GDP | 3.74 / 5.37 | 3.74 / 5.37 | 4.14 / 5.94 | 4.14 / 5.94 |
| receipts y31-100 | 4.36 / 11.01 | 4.36 / 11.00 | 4.47 / 10.95 | 4.46 / 10.94 |
| receipts y91-100 | 4.09 / 13.20 | 4.07 / 13.17 | 4.01 / 12.67 | 4.00 / 12.64 |
| tier 1 paths, % | 27.6 / 0.1 | 30.4 / 0.1 | 14.0 / 0.0 | 16.6 / 0.0 |
| retired, median year | 87.3 / 67.3 | same | 84.0 / 65.7 | same |
| fund y100, % GDP | 1,407 / 1,720 | 1,405 / 1,718 | 1,453 / 1,734 | 1,450 / 1,731 |

## One at a time

| Change in receipts, points of GDP | y31-100 | y91-100 |
|---|---|---|
| falls first (`lien_falls_pension`) | -0.07 to -0.11 | -0.26 to -0.41 |
| lien at the path's return (`lien_rate_fund`) | +0.06 to +0.08 | +0.20 to +0.30 |

Falls first also gives most of the tier 1 rise (1.7 to 2.3 points in a).

## 552c's local check

Reproduced to the second decimal (100 paths, 100 years, seed 20261118): area r4.74 years 91-100, 7.01 as built, 6.20 falls, 7.74 lien rate (552c: 4.74% flat, 7.75), 7.03 both. **The full-size effect is less than half what 552c's 100 paths showed** (falls -0.26 area a here, -0.81 there). 552c said the change sits in the upper paths, which a small sample carries poorly.

## Death reset bill (guru's added item)

No kept cell uses `forced_reset_lien`. It is off in the default register and in both 508c new arms. The one cell that sets it is 508c's `forced-lien` sensitivity (central receipts moved 0.02 points or less). That cell is contrary to `WDT.md` 4.10, which repays a lien at death; it should not be kept or quoted as the rule. No code change.

## What the levers do

- `lien_falls_pension on`: after the Route B and D liens, the whole of a fall takes the pension lien before any route, a line with no route units included. No cash is paid for that part; no cap or floor limits it.
- `lien_rate_fund on`: every lien accrues each year at the path's return, falls included, in place of 2% real. In these cells the fund's safe share is 0 and it has no return shift, so this is the fund's return. With either set, the lever does not follow it.

## Checks

- Base rows equal 508c's `rows-core.csv` in the 12 shared cell-seeds in every column but `seconds`, `block_seconds` and `peak_rss_gb`.
- Every run passed the household hook's I1 check (0 failed jobs).

## Not run

- Only the two central scenarios. 508c's 37-scenario figures (worst tier 1, latest retirement, smallest fund), its tails and its one-lever cells were not rerun. The all-`lien` Route B cell carries far more lien than these and would move more with the rate.

## Default switch: headline figures before and after

Run 52940326198 (commit 805b1b43), quick size (1,000 paths, 5 scenario-grid points). Before is main's `levers.json` on the same code; after is the new defaults. A headline is a range over the points, lowest p10 to highest p90, with no central value where the points differ. Every moved value is in `headlines.md`; this table takes revenue (line M1) and the all-payer rows. Rows where nothing moved are left out.

| output | schedule, horizon | low (p10) before → after | high (p90) before → after |
|---|---|---|---|
| O1 (net revenue, % GDP) | S_low, short | -1.31 → -1.28 | 1.42 → 1.59 |
| O1 (net revenue, % GDP) | S_low, long | -3.90 → -4.19 | 11.02 → 11.12 |
| O1 (net revenue, % GDP) | S_central, short | -1.65 → -1.08 | 1.55 → 1.47 |
| O1 (net revenue, % GDP) | S_central, long | -4.62 → -4.02 | 9.40 → 10.98 |
| O1 (net revenue, % GDP) | S_high, short | -1.04 → 0.03 | 12.62 → 16.47 |
| O1 (net revenue, % GDP) | S_high, long | -4.61 → -4.75 | 14.52 → 29.57 |
| O2 (burden in life, %/yr of wealth) | S_low, transition | 0.24 → 0.23 | 0.86 → 1.00 |
| O2 (burden in life, %/yr of wealth) | S_low, short | 0.22 → 0.23 | 0.89 → 1.09 |
| O2 (burden in life, %/yr of wealth) | S_low, long | 0.17 → 0.23 | 1.08 → 1.49 |
| O2 (burden in life, %/yr of wealth) | S_central, transition | 0.46 → 0.44 | 1.58 → 1.68 |
| O2 (burden in life, %/yr of wealth) | S_central, short | 0.41 → 0.37 | 1.48 → 1.51 |
| O2 (burden in life, %/yr of wealth) | S_central, long | 0.20 → 0.21 | 1.42 → 1.30 |
| O2 (burden in life, %/yr of wealth) | S_high, transition | 1.00 → 1.09 | 4.37 → 5.12 |
| O2 (burden in life, %/yr of wealth) | S_high, short | 0.87 → 0.75 | 4.32 → 6.08 |
| O2 (burden in life, %/yr of wealth) | S_high, long | 0.51 → 0.38 | 3.36 → 5.44 |
| O2d (burden with settlement at death, %/yr) | S_low, transition | 7.01 → 8.23 | 13.87 → 17.62 |
| O2d (burden with settlement at death, %/yr) | S_low, short | 5.94 → 6.71 | 14.63 → 19.70 |
| O2d (burden with settlement at death, %/yr) | S_low, long | 2.82 → 2.13 | 9.26 → 9.48 |
| O2d (burden with settlement at death, %/yr) | S_central, transition | 13.84 → 17.85 | 27.12 → 38.46 |
| O2d (burden with settlement at death, %/yr) | S_central, short | 11.62 → 13.75 | 29.08 → 42.28 |
| O2d (burden with settlement at death, %/yr) | S_central, long | 3.39 → 1.75 | 19.71 → 11.17 |
| O2d (burden with settlement at death, %/yr) | S_high, transition | 17.35 → 19.93 | 36.13 → 45.78 |
| O2d (burden with settlement at death, %/yr) | S_high, short | 16.37 → 16.62 | 40.46 → 53.27 |
| O2d (burden with settlement at death, %/yr) | S_high, long | 4.96 → 1.24 | 48.62 → 76.35 |
| O3 (gain-weighted lifetime rate, %) | S_low, single | 10.82 → 13.24 | 21.15 → 25.96 |
| O3 (gain-weighted lifetime rate, %) | S_central, single | 16.60 → 13.79 | 34.68 → 31.77 |
| O3 (gain-weighted lifetime rate, %) | S_high, single | 43.79 → 53.15 | 100.48 → 124.82 |
| O4a (non-payer saving, % of tax bill) | S_central, long | 12.16 → 6.34 | unchanged |
| O4a (non-payer saving, % of tax bill) | S_high, long | unchanged | unchanged |
| O4b (non-payer saving, % of income) | S_central, long | 4.08 → 2.13 | unchanged |
| O4b (non-payer saving, % of income) | S_high, long | unchanged | unchanged |

The largest moves are at the upper end under `S_high`: long-run net revenue (14.5 to 29.6% of GDP) and burden with settlement at death (48.6 to 76.4% a year). These are the edges of a range, on every switched setting together; the run does not say which setting causes each.

## Which settings move the headline ranges

Run 52963540330 (commit dba4cabb), quick size: each setting on alone (with what it needs) against all off, and left out from all on. All cells: `attribution.md`; script: `attribution.py`. The top (p90) of each `S_high` range:

| variant | net revenue, long (O1) | burden with death, long (O2d) | lifetime rate (O3) |
|---|---|---|---|
| all off | 14.5 | 48.6 | 100.5 |
| all on (the defaults) | 29.6 | 76.4 | 124.8 |
| only `route_d_timing reset` | 32.8 | 73.0 | 128.5 |

`route_d_timing reset` makes the large moves in all three. No other setting alone moves O1 or O3 by more than 3 points.

**Do not read these as effects.** Five variants failed I1 at the point `min_mid`, and the run drops a failed point from the range without marking the range: without `death_waiver` (O2d 9.3), without `route_d_resets` (9.8), without `route_d_timing` (23.5), only `lien_refunds` and only `lien_refunds_routes` (20.5). The top of O2d is a `min_mid` figure, so those five numbers are the top of the other four points, not an effect of the setting. The defaults and all-off runs have all five points.

### Traced lines (rough size, exploratory, not run on Actions)

**Revenue** (`median_high`, 200 paths; the point that makes the top: long-run O1 mean -0.9 to 13.9% of GDP under reset timing). One household (line 1146, same path) under all off and under reset timing alone:

| year | all off: non-pension wealth, lien | reset timing: non-pension wealth, lien |
|---|---|---|
| 17 | 6,018, 0 | 6,018, 0 |
| 18, after the first death | 1,410, 0 | 556, 0 |
| 48, after the second | 229, 0 | 62, 0 |
| 91 | 160, 0 | 0, 11.3 |
| 100 | 170, 0 | 5, 27.5 |

(Non-pension wealth is the classes less the pension, model units.) Reset timing takes more at each death. The pension is untouched and grows, the tax on its growth finds nothing on any route, and it becomes a pension lien, collected later and counted as a receipt. In aggregate under `S_high` the lien balance reaches about 230% of GDP against 2% with all off, and individual receipts in years 91 to 100 are about 45% of GDP against 11.

**Burden and lifetime rate** (`min_mid`, 200 paths; the point that makes both tops). At the first death, among lines with the same wealth just before it, reset timing takes a median 14% more of that wealth than annual timing (four walks, about 630 lines each). Line 447: 40,803 before; 10,040 left under all off, 3,966 under reset timing.

## Follow-up 1: reset timing apart from 559c's fault

Run 53039028122 (commit 64844c0a), quick size, all five points in every variant: current main with and without pull request 371's `kernel.py` change (`fix371.patch`). Top (p90) of each `S_high` range; every cell in `reset-effect.md`.

| variant | net revenue, long | burden with death, long | lifetime rate |
|---|---|---|---|
| all off, main (the old figures) | 14.5 | 48.6 | 100.5 |
| all off, with the fix | 27.6 | 49.4 | 100.5 |
| only reset timing | 32.8 | 73.0 | 128.5 |
| the defaults (same with and without the fix) | 29.6 | 76.4 | 124.8 |

- **Revenue: mostly the fault.** Of 14.5 to 29.6, 13.1 points are 559c's fault going away; 2 are left. Reset timing alone adds 5.2 over the fixed baseline, and the other settings take back 3.2.
- **Burden with death and lifetime rate: reset timing.** The fault moves them by 0.8 and 0.
- This corrects the section above: its revenue trace compares against the faulty annual timing, so the lien it shows is largely what annual timing should also have collected. The larger death charge it shows stands.

## Follow-up 2: why I1 fails at `min_mid`

`HouseholdHook._pay` (`runner/arm.py`) treats every negative payment as a tax refund and, under `lien_refunds`, pays the pension lien with it. `reconcile` also calls `_pay`, with a bookkeeping correction, not a refund. On a line with no units on any route (family value 0) whose classes sum to a small negative, the correction should bring the class total to 0; instead it goes to the lien, `_cancel` has no units to raise, and the class total stays short by exactly that amount. I1 then refuses the point.

- Seen at the failing line in two variants: only `lien_refunds` (200 paths; gap 0.0015) and the defaults without `death_waiver` (1,000 paths; gap 0.0074).
- A trial change, netting only where the family value is not 0, cleared both. It is not committed: whether such a correction may ever pay a lien is a model choice, and it changes figures.
- The other three variants also have `lien_refunds on`; their lines were not traced.
- The defaults pass at quick size. Full size is not checked, and 560c runs at full size: fix this first.

A range that left a point out now names it (`points_missing` on each cell; nothing is written when no point failed).
