# 560c: 508c's full run on the switched defaults

Runs 53209584113 (core 999, central 126, tails 98 cell-seeds) and 53209595304 (peak 333, peak tails 49), commit 2b1b1cc4; runs 53267154590 (14) and 53267163875 (7), the added tail scenario, commit 247e064d. 1,626 cell-seeds, none failed. Artifact sha256: `artifacts.txt`. Rows: `rows-*.csv`, `series-*.csv.gz` (`collect.py`, from the job logs); tables: `tables.md` (`tables.py`). Model results under named scenarios, not forecasts. Peak is studied, not ruled.

## Answer

- **The recommendation holds: Fast T2 with the band at 40 to 80**, under area, end-point and peak. Worst over 37 scenarios, paths short over 0.5% of GDP (a / b): area 0.30 / 0.30, end-point 0.33 / 0.27, peak 0.33 / 0.33, control 0.37 / 0.10. Without the band Fast T2 is short in 4.7 to 6.6% of paths.
- **Tier 1 is a little higher than in 508c.** Worst scenario: area 69.9% (508c 68.8), end-point 39.0% (36.1), peak 42.9%.
- **Latest median retirement and smallest fund at year 100 are as in 508c** (area 167 years and 548% of GDP; end-point 163 and 597).
- **Receipts in years 1 to 30 in the central cases are unchanged:** area 3.74 / 5.37% of GDP, end-point and peak 4.14 / 5.94.
- **Worst six:** end-point's are 508c's. Under area `W4-b-r3.5-l3` enters, on one tier 2 path in 3,000, and `res10-a-r3.5` drops out. It was added to the tails.

## Against 508c (banded Fast T2, worst scenario, a / b)

| Figure | area, 508c | area | end-point, 508c | end-point | peak |
|---|---|---|---|---|---|
| short >0.5% GDP, % of paths | 0.30 / 0.20 | 0.30 / 0.30 | 0.33 / 0.20 | 0.33 / 0.27 | 0.33 / 0.33 |
| tier 1, % | 68.8 / 0.6 | 69.9 / 0.7 | 36.1 / 0.2 | 39.0 / 0.2 | 42.9 / 0.4 |
| tier 2, % | 0.03 / 0.00 | 0.03 / 0.03 | 0.03 / 0.00 | 0.03 / 0.00 | 0.03 / 0.00 |
| fund failure, % | 0.33 / 0.17 | 0.33 / 0.27 | 0.33 / 0.20 | 0.33 / 0.27 | 0.33 / 0.33 |
| latest median retirement year | 167 / 113 | 167 / 113 | 163 / 112 | 163 / 112 | 163 / 112 |
| smallest median fund year 100, % GDP | 548 / 831 | 548 / 831 | 597 / 886 | 597 / 886 | 594 / 885 |

The rises of about 0.1 point in situation b are within what three seeds can tell apart.

**Bounds, 10,000 paths, eight scenarios (95%, one-sided):** worst tier 2 is 4 paths for area (at most 0.092%), 3 for end-point and peak (0.078%). Worst short is 22 for area (0.314%), 21 for end-point and peak (0.302%). Worst tier 1: area 70.1%, end-point 38.8%, peak 43.4% (upper bounds). Worst unfinished at year 300: 732 paths, area, X5-y30-a.

## The two central cases against 554c

Receipts in years 1 to 30, retirement year, tier 1 and the fund at year 100 reproduce 554c (within 0.1 point and 1 point of GDP). **Net wealth tax in years 91 to 100 is higher by 0.20 to 0.45 points of GDP** (area 4.07 to 4.27 and 13.17 to 13.54; end-point 4.00 to 4.26 and 12.64 to 13.09). The likely cause is 563c's lien fix: interest on the pension lien is no longer refunded as a fall, and 563c found it moves default results at long horizons. 557c's change is off by default and 559c's fault arose only under annual timing, so neither should move these cases. No run isolates the causes.

The control is the old design (annual timing), so 559c's fix does reach it; its differences from 508c's control were not traced.

## Peak

- Receipts in years 1 to 30 as end-point; tier 1 is higher (first central case 18.2% against 16.5%; worst scenario 42.9 against 39.0). Retirement and the fund are nearly as end-point.
- **The refund floor of `WDT.md` 5.4 applies in every peak cell** (refunds are in units); it keeps the end-point form.
- **The peak arm leaves out giving in life, its main weakness** (`death_gift_share` 0). 563c: with whole estates given in life, tier 1 in the first central case is 87% under peak, 77% area, 17% end-point.

## One change at a time (area, central a / b; baseline receipts 3.74 / 5.37)

| Change | receipts y1-30, % GDP | tier 1 %, a |
|---|---|---|
| all Route B bills as liens | 2.99 / 4.41 (508c: 2.96 / 4.35) | 9.4 |
| refunds as today | 3.28 / 5.07 | 57.7 |
| Route D annual | 3.28 / 4.71 | 12.1 |
| no fund units | 3.56 / 5.15 | 36.3 |
| refunds all in units / none in units | 3.76 / 5.37, 3.72 / 5.37 | 0.0, 49.8 |
| tau_0 5.5% | 4.30 / 6.18 | 28.2 |
| levy phased in as corporation tax retires | 3.85 / 5.54 | 34.3 (retired year 105 against 87) |

Central tier 1 is 30.4%. Apart from the all-lien cell, receipts equal 508c's in every one-lever cell.

## The fund's low point after year 50 (10th percentile path, % of GDP)

| scenario | control | area | end-point | peak |
|---|---|---|---|---|
| W0-a-r4.74-l1 | 237 | 243 | 270 | 269 |
| W0-b-r4.74-l1 | 442 | 438 | 469 | 469 |
| X5-y30-a | 102 | 96 | 112 | 111 |

Read from the series, which holds 13 report years from 60 to 300: a dip between them is not seen. The `fund_low` columns of the rows show only the fund's first filling.

## What was run and what was not

- Every 508c cell was rerun except 78 central cell-seeds: 72 declaration cells (studied apart in 562c) and 6 `forced-lien` (contrary to `WDT.md` 4.10).
- Added: peak on the core and tail cells.
- All blocks were started together on the author's instruction, not one at a time.
- No headline range is computed by these runs, so `points_missing` does not arise; no cell was dropped.
- Crash-year refunds are cash only. Their size is not a column of these rows (563c: 2.44% of GDP area, 1.47 end-point, 1.63 peak).
- Not measured, as in 508c: bunching or declaring just before a fall; the fund's loss where it refunds after a crash against shares it could not sell.

## Pages

The export (`results/508c-new-design/export/`, folder name kept) now holds these 1,626 rows, with peak as a fourth rule. The chart and the 3D explorer are rebuilt from it; the "before lien fix" mark is gone. Both headless checks passed.
