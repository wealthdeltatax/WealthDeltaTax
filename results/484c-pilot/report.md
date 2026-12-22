# 484c: Run 0 of the council design, the pilot

Run 51025375782, brief 484c, commit ca8ac3e, seed 20261118, 1,000 paths, 300 years, 30 death phases. 17 cells, all finished. Data: `rows.csv`, `series.csv`, `manifest.json`, `equal.json`. One seed a cell: the failure shares below show that the code runs and what it costs, not findings.

## Off equals run 11

Arm U (a, x 30) and arm C (a, x 15), 10 death phases, every design lever off, against main at 0010236 at 1,000 paths: **equal**. 148 and 201 row columns, 8 and 11 arrays, none differ (run time excluded).

## Cost by kind

One cell a runner. Peak memory is the process's high-water mark over the jobs before it, so it is an upper bound for one cell (8.0 GB for a first pace cell; full-policy cells near 12 GB).

| kind | cells | seconds | walk passes |
|---|---|---|---|
| pace only | pace, pace-b, unreactive, W2, W5, res-3, res-10, X5, fast-T1-pace | 110 to 185 | 1 |
| levy top-up | levy | 162 | 1 |
| rates | rate | 929 | 7 |
| threshold calendar | hurry / hold / agent | 438 / 1,426 / 1,836 | 3 / 13 / 17 |
| combined | 481-priority, light50-T2, fast-T1 | 466, 685, 831 | 5, 5, 9 |

**Unsettled paths: 0 in all 17 cells** (of 1,000 each). A pace cell includes 20 to 34 s of block-share extraction.

## The calendar settings

`w_start` 67, 30 years, `log_linear`, signal the runway; `engine.py` sets them, the model has no default chosen here. Median threshold, multiple of the end value:

| setting (r_low, r_high, slow, fast) | year 10 | 20 | 30 | 50 | 100 | median reaches the end value | seconds |
|---|---|---|---|---|---|---|---|
| hurry (40, 80, 1, 3) | 19 | 4.7 | 1 | 1 | 1 | year 29 | 438 |
| agent's (20, 40, 0, 2) | 25 | 25 | 19 | 4.7 | 1 | year 77 | 1,836 |
| hold (10, 25, 0, 2) | 25 | 25 | 22 | 11 | 2.7 | year 132 | 1,426 |

The plain calendar ends at year 30. The agent's setting ends 47 years later at the median: it holds more than it hurries, as 482c's report feared.

## Resampled history moves the household arm

Pace only, a, one seed.

| quantity | off | blocks of 3 | blocks of 10 |
|---|---|---|---|
| tier 1, % of paths | 31.5 | 45.4 | 71.8 |
| nine retired, P50 year | 212 | 258 | 263 |
| fund at year 100, % GDP, P50 (P10, P90) | 253 (79, 2,707) | 231 (94, 1,386) | 223 (89, 1,448) |
| net wealth tax, % GDP, years 91 to 100 | 4.24 | 3.46 | 3.28 |
| pace changes a path | 49 | 57 | 57 |
| block share at year 30, P50 | 0.78 | 0.77 | 0.79 |

Fund and receipts move; the block share barely does. So 485c runs the resampled cells.

## Budget

The design estimated about 155 runner-hours at 600 s a walk-side cell. Measured: 690 s is the middle of the three combined cells, and memory allows **one walk-side cell a runner** (two for pace-only cells without the block share).

| run | cell-seeds | seconds | runner-hours |
|---|---|---|---|
| R0 (this) | 17 | | 2.2 (planned 0.4: walk cells ran longer than the driver assumed) |
| R1 | 420 | about 130 | about 8 (two a runner) |
| R2 | 216 | 690 | 41 |
| R3 | 192 | 690 | 37 |
| R4 | 324 | 690 | 62 |
| R5 | 150 | 690 | 29 |
| **total** | | | **about 180** |

486c's parameter sweeps come on top of R2.

## B7: build it

**Recommendation: build B7 before 487c to 489c.** A walk-side cell costs 3 to 17 walks (`model/model_v3/runner/runner.py`, `_controlled`, the pass loop) and a pace-only cell one. Each level of year t reads only years before t (`core/threshold.py`, `control_levels`), so stepping the levels inside one walk should give the same numbers, which a test can require. At one walk a cell the R1 to R5 total would be about 50 runner-hours (an estimate from the pace-only time; not measured). It is size L, it is not built in this chain, and writing the brief is the guru's.

## Readings the driver makes (for the guru)

- The baseline council is pace only at x 30 (run 11's reference pace), lag 1, fixed threshold.
- "Hold" and "hurry" settings above are this agent's; only the agent's setting is 482c's.
- The block share is off in the screens (memory); the lever to turn it on stays in `engine.py`.
