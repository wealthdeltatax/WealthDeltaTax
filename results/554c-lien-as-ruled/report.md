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
