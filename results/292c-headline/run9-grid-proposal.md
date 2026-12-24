# Run 9: grid proposal (brief 392c, S1)

By `code`, 2026-12-13. **No run is started. The guru approves the grid (and the author decides what lands) before S2.** Sizing uses the run 8 plan arithmetic in `results/292c-headline/run.py` (`make_jobs`, `unit_weights`) and the measured wall time of run 8 and of the 389c check run.

## 1. The rate to size with
`run.py --plan` estimates 70.9 minutes a part at 55 s a weight (four workers). The real part took 7,113 s for weight 315.6 (389c part 0, run 49089376567, rebased pack): **22.5 s of wall a weight, 1.64 times the plan's 13.75**. Run 8's four parts were about 6,400 to 7,550 s. The sizes below use 22.5 s a weight and a part cap of 355 minutes (21,300 s, 945 weight a part). The `SEC_PER_WEIGHT` constant should be set to 90 in S2 so `--plan` says the same (a one-line change, with the plan test).

## 2. Run 8's grid, for reference
32 cases (2 situations x x 5, 10, 20, 30 x levy N1, N2, N3, constant), 10,000 paths a case (weight 11.7), 166 ribbon cells and 120 cube cells (3 seeds x 1,000 paths, weight 3 each). Total weight 1,232, 614 jobs.

## 3. What run 9 adds, and its weight
| Block | Cells | Weight | Source brief |
|---|---|---|---|
| Pace axis x 40, 50, 70: grid cases (2 situations x 3 x 4 levies = 24 cases) | 24 | 281 | 392c |
| Pace axis: cube cells at the three new x (30 a x, 3 ends x levies, as run 8) | 90 | 270 | 392c |
| Council at lags 0, 1, 3, N1 only, x 5, 10, 20, 30, 40, 50, 70, both situations, 3 seeds x 1,000 paths | 42 | 126 | 364c |
| The unreactive cell on the same 3-seed paths beside each council pair (the pairing needs the same paths) | 14 | 42 | 364c |
| Council with the threshold as second control (lag 1, base design of 386c), same grid | 14 | 42 | 386c |
| Threshold descents kept from 385c: the 200-year descent to £600,000 and the 50-year one to £300,000, beside the fixed cell, N1, both situations, 7 x | 28 | 84 | 385c |
| **Added** | | **845** | |
| Run 8 blocks on the rebased pack | | 1,232 | 389c |
| **Total, full proposal** | | **2,077** | |

At 22.5 s a weight: four parts of 519 weight, about 3.2 hours each (cap 5.9); six parts of 346, about 2.2 hours. One part first as the checkpoint, as in run 8.

## 4. Cases dropped or merged
- **Dropped:** the other 385c descents (the 122 of 128 cells that were not better than fixed, `results/385c-threshold-grid/report.md`); council at N2, N3 and constant (364c's failure collapse held in all 24 cells at N1 to N3, so N1 carries the council arm; the levy axis stays on the unreactive grid); the council at x 5 is kept (cheap, it tests the "nothing fails either way" line).
- **Merged:** the 364c unreactive cell and run 8's unreactive grid are the same cell at different path counts; run 9 keeps run 8's 10,000-path unreactive point and adds the 3-seed cell only for pairing.
- **Not in the run:** the 20-year line (the six first-retired take at least 6 x ceil(100 / x) years; x 40 gives 18 and x 34 gives 18, so the line is drawn from the output, not run).
- **Lean option (1,704 weight, about 2.7 hours a part on four):** the new x at N1 only (6 grid cases and 36 cube cells instead of 24 cases and 90 cells): saves 373 weight.

## 5. What lands before the run (author's decision)
| Brief | State | Proposal |
|---|---|---|
| 385c, 386c, 388c, 398c, 364c, 370c | done | in (blocks above) |
| 389c | S2 running (parts 1 and 3 started; part 0 read) | in; run 9 starts from the rebased pack once 389c is read |
| 391c fund-size cap | ready, not built | **run 10**: a new council rule needs a lever, tests and a swept grid of its own; adding it here delays S2 |
| 397c schedule control map | S1 merged, S2 may start | **run 10**, unless the author wants its kept axes (the grid would grow by the axes it finds worth keeping, not sized here) |
| 399c multi-instrument council | on hold behind 397c and 386c | **run 10**, as a labelled arm |

## 6. Settings (as run 8, brief)
Three seeds of 1,000 paths, chunk 1000, three workers, a fresh process per job, one core spare, exact integer totals (380c), a peak-memory line per job (387c), one part dispatched and read before the others, the identity pair for a repeated part. Records in `results/181c-final-run/2026-12-NN-run9/`. The guru writes the run 9 predictions section first; each names its measure and axis.

## 7. Needs open
389c (S2 in progress), 391c and 397c (ready, proposed for run 10). The brief's Needs list can be held at 389c for the run.

## 8. Questions for the guru and author
1. Full proposal (2,077 weight) or the lean option (1,704)?
2. Council arm at N1 only (proposed), or across all four levies (adds about 500 weight)?
3. 397c and 391c: run 10 (proposed), or run 9 with a larger grid?
