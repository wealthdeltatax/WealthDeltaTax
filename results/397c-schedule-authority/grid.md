# 397c S1: wiring, the knot form, the identities and the grid (for the guru's approval)

Brief 397c, S1. Nothing here is a result. The driver and the workflow are pushed; the identity checks and a smoke run are started (run ids in the brief's change report, "started, not read" until read). No threshold, rate or curve is chosen.

## How the schedule levers are wired (the decision the brief asks for)

The stored 294c solves are not needed. The council core already takes the schedule as an argument: `council_two.core(..., spec=)` hands `spec` (tau_0, tau_m, k_ln, ratio) to `runner.core_run`, and 288c's `run_cell` passes `dict(SPEC, ratio=...)`. Run 8 skipped the three levers only because its driver never changed that dict. The levy is separate: the tranche levy N1 is the net receipt M1b, set by K alone (293c), and does not read the household schedule; the household schedule sets the wealth-tax receipt M1a, the refunds, the payers and so the relief M1a + M1b + M1c. So a schedule cell is 288c's cell with `spec` changed, at the pace x given (x 10, the reference). No change to `results/292c-headline/run.py`: `results/397c-schedule-authority/run.py` wraps `council_two.core` to merge the cell's schedule into `spec` (385c did the same for the threshold).

What this does not do, and says so: the pace x is not re-solved per schedule. 294c found the 75% line (the x at which success falls under 75%) moves from about 22 to 65 to 69 as the take grows, so the pace a schedule could carry differs by cell; this study reads every cell at x 10, and the line is an option below.

## The model change (small, in the Touches)

`core/schedule.py`: `knots_function(((1, r_0), (m_1, r_1), ...), W_min)`, a curve by its rate at multiples of the threshold, straight lines in ln(W / W_min), flat beyond the last knot, 0 below the threshold; it refuses a first multiple other than 1, multiples not strictly increasing, a rate outside (0, 1] (the 249c cap) and a falling rate (R10). Continuous, no steps. `runner.py`: the one line that builds the rate takes `spec['knots']` when present (the line count is unchanged, 491 of 492). Tests S6 to S9 in `test_schedule.py`: a flat knot curve equals the logistic with tau_m = tau_0 to the last digit (the arrays are equal); lines between knots; knots sampled from the logistic follow it within 0.002; bad knots are refused. No new module and no lever: `levers.json`, the tripwire baseline, `conftest.py`, `architecture.md` budgets are not touched (schedule.py 93 of 170 lines, its test file 104 of 120). The register's policy rows are unchanged; the curve family is a driver setting, not a lever (a guru choice: it can be made a lever in a later brief).

## The identities (run on Actions, `--identity`; `--smoke` runs them at 100 paths)

1. The default schedule, written out in full and set through the driver, equals 288c's own cell for the same paths, array by array and in M1a (in-run, same commit). Run 8's stored cell is reproduced by the same code on this base (385c's block E: 16.51% political failure at 10,000 paths); the new branch is taken only when `spec` holds `knots`.
2. A flat knot curve at 0.2 equals the logistic with tau_0 = tau_m = 0.2, array by array.
3. M2 over 60 years equals M2 over the full horizon (the matched-take solve reads 60 years).

## The curves and the grid

Settings are run 8's: situations a and b, the unreactive council, N1, fund A2 s 6 cap off, horizon 300, effects 0. One seed (20261118), 1,000 paths a cell, x 10. The threshold is the end threshold of 385c, fixed (ratio = pounds / 300,000: 75k 0.25, 150k 0.5, 300k 1.0). The default is run 8's: tau_0 0.04, tau_m 0.9, k_ln 1, 150k.

| group | cells | what moves |
|---|---|---|
| default | 1 | none |
| one axis at a time (full) | 11 | tau_0 0.06, 0.08, 0.12; tau_m 0.5, 0.7, 1.0; k_ln 0.5, 2, 4; threshold 75k, 300k |
| the cross | 14 | an orthogonal array of 16 runs for tau_0, tau_m, k_ln (four levels each) and the threshold (75k, 150k, 300k, and 150k again for the fourth level); two runs equal cells above and are written once |
| flat | 3 | one rate 0.1, 0.2, 0.3 at every wealth above the threshold (knots) |
| ramp | 1 | 0.04 at the threshold rising straight in ln W to 0.9 at 1,000 times the threshold (knots) |

30 curves. Each is run **as built** (60 units, both situations) and **matched**: the curve scaled (tau_0 and tau_m, or every knot rate, times s) so that its wealth-tax equivalent M2 is 1.0 and then 1.5 % of wealth a year (the range 286c could build), s solved by secant on 200 paths over 60 years, then the cell run at that s. The three flat curves are one curve after scaling, so one flat curve is matched: 28 curves x 2 targets x 2 situations = 112 matched units, and 60 as-built units (172 in all; `--list` prints the count). The shape and not the level then differs between cells of the same M2 and threshold. A cell whose scaled curve has a rate above 1.0 (the 249c cap) is written with its largest rate and the reason, not run and not dropped; tau_m above 1.0 is out of this map.

Per cell (one row): M2 overall and by wealth band, the share of households paying (years 10 to 300), relief M1a + M1b + M1c and the retired taxes M1d (% of GDP, median, years 10, 30, 100), the median time to replace the six and the nine (and the share never), and 382c's three failure axes (severity, persistence, lowest runway) with the old flags as labelled `diag_` columns. The report's answer is the control-authority table: for each axis the range of M2, of relief and of the replacement time it spans, and where it saturates.

## Cost (from 385c's measured rate)

385c's timing part: weight 179.7 (one weight is 1,000 paths for 300 years) in 4,965 s at three workers, so about 83 CPU-seconds a weight. Here: 60 as-built units of weight 1.0, 112 matched units of weight 1.25 (a solve of about five 200-path runs over 60 years is about 0.25, then 1,000 paths), 200 in all: about 16,600 CPU-seconds, 92 minutes at three workers, four parts of about 23 minutes. The identity run is about 12 minutes of CPU at 1,000 paths.

## For the guru to decide before S2

1. The grid above (30 curves, as built and matched), or more: three seeds a cell would triple the cost (about 4.6 hours, four parts of about 70 minutes) and put the cells on the same footing as 385c.
2. The pace. As written every cell is read at x 10. The brief also asks for the times "at the pace x solved for the cell": that is the 75% line per cell, a search over x at 200 paths (about six runs a cell), about +1.2 weight a cell: +220 weight for all 180 cells (the as-built and matched), or +35 for the default, the one-axis cells and the two matched ramps and flat. The proposal: the line for the 12 axis cells, the default, the flat, the ramp and the matched version of each, both situations; the rest at x 10 only.
3. The ramp's top (1,000 times the threshold, 150 million pounds at 150k) and the flat levels 0.1, 0.2, 0.3.
4. The 249c cap and the curve family stay as the guru's defaults (the brief's Open questions); nothing here overturns them.
