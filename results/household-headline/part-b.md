# 221c part B: the household headline run carries market risk

2026-12-02, code. Measured on one machine, one worker, `NPY_DISABLE_CPU_FEATURES=X86_V4`, `--run-date 2026-01-01`. Main is `d8a3cb90` (223c fixes in). Data: `b_moved_rough.csv`, `b_moved_quick.csv`, `b_survey_200.csv`, `survey_1000.csv`.

## What changed
- `model/model_v3/run.py` only (plus `tests/model/model_v3/test_headline_paths.py`). The household arm's `paths` option is on by default; `--fixed-gains` runs the comparator.
- The feasibility map that chooses the named schedules stays on fixed gains in both settings, so both settings run the same schedules (a choice of mine; the brief is silent. On market paths the map would read path 0 alone).
- `run_point(..., paths=False)` keeps its default, so every library call is as before; `point_unit` passes the run's setting. The file's `run.arm` block gains one line: `gains` ("market paths: ..." or "fixed class gains: no refunds (comparator)"). A split run's header marks the comparator `:fixed_gains`.
- No change in `arm.py`, the kernel, the manifest, the tripwire baseline or any fixture. The tripwire passes unchanged (it does not call `run.py`); no fixture reads a run file.

## Acceptance
- **Headline run reports refunds and S draws, no grid point raises: met.** At 200 paths 0 of 135 walks stop (`b_survey_200.csv`; largest account residual 1.5e-9). At 1,000 paths (`survey_1000.csv`, the `quick` size; about 36 minutes): 0 of 135 walks stop; largest account residual 7e-10. Refunds: at S_central, median_mid, 200 paths, the refund series is 0 under fixed gains and -406,545 bn over the 20,000 path-years with paths on (refunds are negative); total tax 502,692 bn against 1,130,714 bn. The outputs that carry them (O1a "net of refunds", O3, OP3, OP4, OP6) move below.
- **Comparator reproduces the pre-change numbers: met, with one label line.** `--fixed-gains` against main, `rough` and `quick`: `cmp` differs at one place, the added `gains` line; `diff` of the pretty-printed files shows nothing else. Byte for byte needs that line absent; I put it in so a comparator file can never be taken for a headline. If you want true bytes, the label moves to the printed line only.
- **Every moved output named, old and new side by side, spread: met below.**
- **Run time against budgets: below. `quick` is 2.0 times main.**

## Run time (one core, same session, alone on the machine)
| Run | main | market paths | comparator | New / main |
|---|---|---|---|---|
| `rough` (20 paths, median_mid) | 12.5 s | 12.4 s | 11.8 s | 0.99 |
| `quick` (1,000 paths, five points) | 567 s | 1,146 s | 584 s | 2.02 |

- The extra work is the tornado: with `paths` on the household arm reads the return rows, so the shared evaluation of 198c is lost (`flow_switches.reads_paths`), and level 1 runs every group at 1,000 paths, not 1 (`one_path_ok`, 193c).
- **The `quick` budget is 1,589 s on the 4-worker hosted runner (`QUICK_BUDGET_S`). I cannot say whether 2.02 times main fits: the last ledger row (223c) has `quick` at 788 s to 805 s on this machine, and 2.02 times that is 1,600 s, just over.** The `speed` job (manual since 225c) measures it on the runner: result below. I have not raised the budget. If it fails, the lever is the guru's: a level 1 path count below 1,000 for the other groups, or the budget. A ledger row is added (no lever; a default change).

## What moves
`quick` (1,000 paths, all five points): **29 of 47 outputs move**, 755 of 1,914 cells. Unchanged: CK1, DH1a, DH1b, DH1c, O1b, O6, O7, OD1, OF1, OH1b2, OP8 to OP13, OW1, OW2. `rough`: 27 outputs, 709 of 1,431 cells.

Moved at `quick`, with the number of cells: O1 33, O1a 9, O1c 9, O1d 22, O1e 1, O1f 1, O2 33, O2b 99, O2c 95, O2d 33, O3 3, O4a 44, O4b 44, O5 45, O8 2, OB1 80, OH1b 4, OH1c 5, OL1 16, OM1 27, OP1 3, OP3 3, OP4 3, OP5 18, OP6 12, OR1 5, OS1 6, OT1 57, OW3 43. Every cell, old and new: `b_moved_quick.csv`, `b_moved_rough.csv` (columns old and new for mean, p10, p90, lo, hi).

Headline cells, S_central, `quick` (P10 and P90 over the 1,000 level 1 draws, each draw an input draw; under market paths each also has its own return path, so the spread now includes market risk):

| Cell | Fixed gains (main) | Market paths |
|---|---|---|
| O1 M1, short, p10 / p90, % GDP | -0.55 / 1.13 | -1.70 / 1.53 |
| O1 M1, long | -1.86 / 2.22 | -4.70 / 9.04 |
| O1a individual WDT net of refunds, short | 1.48 / 2.87 | 1.05 / 5.29 |
| O2 burden in life, overall, short, % a year | 0.219 / 0.469 | 0.410 / 1.48 |
| O3 lifetime rate on gains, % | 23.0 / 50.9 | 16.6 / 34.7 |
| OP1 reserve fill years | 7 / 7 | 6 / 8 |
| OP3 cumulative shortfall, % GDP | 0 / 134 | 30.1 / 349 |
| OP4 long over short revenue | -7.16 / 3.40 | -9.00 / 16.1 |
| OP6 public wealth, year 10, % GDP | 28.4 / 41.9 | 23.5 / 58.3 |

The tornado (OT1, 57 cells) and OS1 (capitalisation on against off) move too; their lo and hi are in the CSV.

## Spread at the run size
- `rough` is 20 paths. O2 overall, short, S_central: p10 0.55, mean 0.84, p90 1.10 at 20 paths; 0.41 to 1.48 at 1,000. O3, S_central: 18.0 / 22.4 / 27.8 at 20 paths; 16.6 to 34.7 at 1,000. The width at 20 paths is about half that at 1,000 (part of the gap is that `quick` spans five points and `rough` one). **A `rough` run is for refining by eye; its P10 to P90 must not be read as the headline's.**
- `quick` and `final` use 1,000 paths. Means are not reported at `quick` ("no_central": a range across grid points).

## Finding for the guru: a path with no payer makes a cell empty, and a final run would refuse
With `paths` on, **12 `quick` cells are empty** (null p10, mean, p90): O2 overall, transition, S_low and S_central, and O5 `diff`, transition, for the five comparators, S_low and S_central. `rough` has none.
- **Cause (traced).** `median_mid`, tau_m 0.7, k_ln 1, ratio 1: path 712 of 1,000 has a market return of -4.5% in year 1 and -5.6% a year over years 1 to 5 (median path: +4.6%). In the transition window, years 1 to 8, none of its 1,120 lines pays: the year's net is zero or negative (a refund). `core.burden.m2` returns nan "where no one paid", so the path's burden is nan. One such path in 1,000 occurs in 2 of the 10 walks I checked at 1,000 paths (the other 8: none).
- `out/assemble._stats` takes `np.percentile` of the draws, drops the cell to null if any is non-finite in a provisional run, and **raises `AssembleError` for a non-finite value in a final run**. Fixed gains never had a nan path.
- Not changed: `assemble.py` and the burden rule are outside this brief's Touches, and the treatment of a path with no payer (left out and counted, as out_sweeps does for "a draw with no root"; or reported as zero) is a design choice. Until it is made a final run with market paths will refuse.
- Whether the same holds for other outputs at 1,000 paths in the other three horizons and the other schedules: I looked at the 12 cells that came out empty in the `quick` file only.

## Not run
- The full or `final` size, the split run, and the convergence tests.
- The legacy arm (`--fixed-gains` is a household option; the legacy `quick` is not compared).
- A `bench.py` comparison (timed with `run.main` directly, one run each).
- GDP paths and the fund switches with `paths` on (the survey has GDP and switches off).
