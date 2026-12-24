# Run 10: the plan sized (427c S3, item 5)

Measured: one seed, 1000 paths, 300 years, the lien on, 4 cells at a time on a 4-core runner (cost.json; the wall of a cell includes the sharing of the cores).

| kind | wall of a cell-seed, median (max) s | peak memory of a worker, median (max) MB |
|---|---|---|
| council lag 1 | 53 (54) | 1734 (1739) |
| council lag 1, two phases (409c) | 53 (53) | 1734 (1734) |
| fund cap 2 x GDP (391c) | 54 (54) | 1743 (1743) |
| point, unreactive | 53 (53) | 1707 (1707) |
| threshold as second control (386c) | 827 (1180) | 4026 (4519) |
| threshold descent (385c) | 53 (53) | 1713 (1713) |

The lien overhead, the same cell (council lag 1, a, x 10), lien on [53.6] s, off [53.7] s.

## The grid

| arm | cells | seeds | paths | cell-seeds (1,000 paths) | priced as | s each | hours |
|---|---|---|---|---|---|---|---|
| grid cases: 2 situations x 10 paces x 4 levies, run 9 style (10,000 paths, 1 seed) | 80 | 1 | 10000 | 800 | point, unreactive | 53 | 11.8 |
| unreactive pair on the pace axis (N1) | 20 | 3 | 1000 | 60 | point, unreactive | 53 | 0.9 |
| proactive council, lag 1, on the pace axis (N1): the reference arm | 20 | 3 | 1000 | 60 | council lag 1 | 53 | 0.9 |
| growth by return grid, the viable boundary (415c, 2026-12-17): wealth growth 0.5 to 6% in 12 steps x fund return 2.5 to 5.5% in 7, one pace (x 34) | 168 | 3 | 1000 | 504 | council lag 1 | 53 | 7.4 |
| fund-free cells: r - g = 0 at each of the 12 growth values, one pace (a counterfactual) | 24 | 3 | 1000 | 72 | council lag 1 | 53 | 1.1 |
| lien netting gross (433c), pace axis | 20 | 3 | 1000 | 60 | council lag 1 | 53 | 0.9 |
| threshold index asset (424c), 5 paces | 10 | 3 | 1000 | 30 | council lag 1 | 53 | 0.4 |
| required-tax cut R 0, 5, 10, 25, 50, 75% (410c, 415c 2026-12-17), 5 paces | 60 | 3 | 1000 | 180 | council lag 1 | 53 | 2.6 |
| fund cap 3, 5, 10 x GDP, release replace (391c, 415c 2026-12-17), every pace of the grid | 60 | 3 | 1000 | 180 | fund cap 2 x GDP (391c) | 54 | 2.7 |
| corporate burden coupling (411c), 5 paces, 2 settings | 20 | 3 | 1000 | 60 | council lag 1 | 53 | 0.9 |
| size-dependent return z 0.2, 1, 5 (413c), 5 paces | 30 | 3 | 1000 | 90 | council lag 1 | 53 | 1.3 |
| two-phase council sweep, coarse: p2_f 4 x switch year 5 x fast pace 4 = 80, 2 seeds, 500 paths | 160 | 2 | 500 | 160 | council lag 1, two | 53 | 2.3 |
| two-phase council, refine (+25% of the coarse cells at 3 seeds, 1,000 paths) | 40 | 3 | 1000 | 120 | council lag 1, two | 53 | 1.8 |
| the 431c gate: tolerance 3 x retention 3 x commitment 2 = 18 settings, 3 paces, one gated arm | 108 | 3 | 1000 | 324 | council lag 1 | 53 | 4.7 |
| 426c rule as a reference cell, 5 paces | 10 | 3 | 1000 | 30 | council lag 1 | 53 | 0.4 |
| **total** | | | | **2730** | | | **40.0** |

Four parts at the 350-minute limit hold 23.3 runner-hours of wall; the cell walls above already share a 4-core runner 4 at a time, so the load is 40.0 runner-hours of cell wall divided by 4 concurrent cells = **10.0 hours of wall**, 0.43 of the four parts.

**Not in the count: a controlled threshold** (386c's second control) is 15 to 22 times slower and 2.4 times the memory: 827 s median (1180 s max) and 4026 MB (4519 MB max) a cell-seed, so four at a time can exceed a 16 GB runner. 415c names the threshold indexation switch (424c), not the controlled threshold; if the guru adds controlled-threshold cells, run them in their own part, two at a time (about 14 minutes a cell-seed).
