# 442c S2: the run 11 driver (design)

Approved plan: `change-list.md` and the guru's rulings Q1 to Q8 in the brief (2026-12-20). Run 11 = run 10's design on the inputs as main has them (no input moved a number since 6e4012cb; the S1 read), plus labelled arms and reporting. No model change.

## Stages (one stage a workflow job; cell-seeds)

| stage | what | cell-seeds | workers | parts |
|---|---|---|---|---|
| digit | arm C, 10 paces, a and b, three seeds: the early check against run 10's stored rows | 60 | nproc | 1 |
| base | run 10's coarse list without arm B (pace above 100 is not defined) | 1,884 | nproc | 4 |
| p2 | the refinement cells of `results/415c-run10/p2_cells.json` (no new selection) | 120 | nproc | 1 |
| ph15 | R4: arm C at 15 death phases at returns 3.5, 4.74, 5.5 (180) and arm U at 15 phases at 4.74 (60) | 240 | 2 (6 GB each) | 2 |
| ph10 | the 10-phase twins run 10 lacks: arm C at 3.5 and 5.5 | 120 | nproc | 1 |
| windows | 446c's cell function on 12 arms at 15 phases, overlay base: n1 (A0), n2, n3, n5, n7 sync, even, short, long stagger, and the labelled premium (d 2, phi1 0.5) on n3 sync, n5 sync, even stagger, long stagger; x 34 at returns 3.5, 4.74, 5.5, x 10 and 70 at 4.74; a and b; three seeds | 360 | 2 | 4 |

Order: dry, digit (stop if any column differs), base and p2, ph15 and ph10, windows. Crash shapes are not repeated (446c's stress stage stands, one seed, labelled). The late cap is not an arm (the author has not accepted a year-100 criterion).

## What the driver adds to run 10's, and how

`results/442c-run11/run.py` loads `results/415c-run10/run.py` unchanged and calls its `run_job`; it wraps two functions and reads, never writes, a number:
- `combined(r, f, gdp)` (called once a job, with the series in hand): R3. The fund (% of GDP) and F* (436c's identity, max(D - (M1a + M1b), 0) / max(rg - 0.002, RG_MIN), % of GDP, rg the median return less growth of the year) at years 30, 50, 100, 200, 300 and at each path's peak; p5, p50, p95; the multiple fund / F* where F* > 1e-6; the share of paths above 1, 1.5, 2, 3 times F* (F* zero: any positive fund is above) and above 100, 200, 300, 500% of GDP. It also recomputes run 10's per-window combined-funding flag per path and raises if its share differs from `combined`'s own to 1e-9. No threshold enters a flag.
- `hl.extract` (called on arms U and C at x 10, 30, 100, as run 10): R1, only on the base cells (no fund-return or calendar arm). The household arm's per-line flows: net WDT with refunds negative over start-of-year wealth, gross (the positive part of the year's net, before refunds), refunds, the in-life net (the death part left out), and the net over gross income; annual at years 10, 30, 100 and means of years 1 to 30 and 31 to 100; weighted percentiles (P10, P25, P50, P75, P90, P99) across the 140 lines (14 lines x 10 phases) weighted by the adults of the line and across paths, for all lines, the five bands, and each of the 14 lines, on all paths and on the paths that keep the success filter (the nine complete, combined funding met in every window, no unpaid refund). **These are lines weighted by adults, not individual payers: the model has one household a line and the within-line spread is not modelled.** Income percentages use the model's income per line (the independent line-by-decile pairing is not involved: the line's own income).
- `switches.N_PHASE` is set for a job and restored (441c's mechanism; the 15-phase arm). 446c's driver, when loaded with `--stage phases`, also checks that the phases reached the window.

## Digit check

`measures.digit_compare` pairs every row with run 10's by (arm, sit, x, levy, seed, a, n, W, R, z, gross, req, rows, coupled, thr, p2_f, p2_year, ctl_lag) and compares every numeric column both have (except seconds, job, rss). `digit.json` and the printed line give the pairs, the unpaired both ways, the largest relative difference, the columns above 1e-9 and the worst cell. The `digit` stage exits non-zero if any column differs.

## Export (R2)

`export.py` writes `cells.csv.gz` (one row per cell-seed: typed axes, the exact flags as separate columns, outcomes, R3, the paired run 10 value and change) and `manifest.json` (axes, flags, the success filter of R1, the F* definition, the pairing key, horizons, seeds per arm, `.npz` keys, failed cells, "regions outside the grid are unknown, not failed").

## Tests (`tests/project/test_run11.py`, 7)

The fund record on a toy with exact counts (including F* zero); the weighted quantile; gross less refunds equals net and the in-life net leaves the death out; R1 rows and the filter; the pairing key equal for a CSV row and a native row, a perturbation detected; the identity as 436c; the export has flags and no `success`.

## Limits stated

R1 is across lines, not payers. The windows arm is one overlay base, three seeds, no crash. The 10-phase twin of the unreactive arm at 3.5 and 5.5 is not run (U is at 4.74 only, as the guru ruled). The ONS pairing of income is not involved in R1.
