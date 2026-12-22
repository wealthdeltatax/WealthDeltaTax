# 485c: Run 1 of the council design, the scenario screen

Run 51025376211, brief 485c, commit ca8ac3e. The baseline council (pace only, x 30), 140 scenarios at seeds 20261118, 20261125, 20261201, 1,000 paths, 300 years, 30 death phases: 420 cell-seeds, all finished, none failed, no unsettled paths. About 6.7 runner-hours (14 jobs of 18 to 39 minutes; planned about 8). Data: `rows.csv`, `series.csv` (yearly shortfall, fund and completion percentiles), `manifest.json`, `jobs.json`; `ranked.csv` and the tables here from `rank.py`. The block share was off.

A share is of 3,000 paths (the three seeds pooled). A zero is "0 of 3,000 (at most 0.1% at 95%)" (design.md 3.4). A year percentile is the middle seed's.

## The eight scenarios

Two central (the annual window, fund return 4.74, lag 1, situations a and b: this report's reading of "central"), the four worst of the grid and resampled cells, and the two worst stresses, by the brief's rule.

| rank | scenario | tier 2 % (paths of 3,000) | tier 1 % | shortfall paths % over 0.01 / 0.1 / 0.5 / 1 / 2% of GDP | nine retired P50 / P90 | unfinished % |
|---|---|---|---|---|---|---|
| 67 | W0-a-r4.74-l1 | 0.00 (0) | 32.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 227 / over 300 | 39.1 |
| 108 | W0-b-r4.74-l1 | 0.00 (0) | 1.2 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 105 / 185 | 0.3 |
| 2 | W2-a-r3.5-l3 | 0.07 (2) | 40.7 | 0.63 / 0.63 / 0.63 / 0.57 / 0.53 | over 300 / over 300 | 52.1 |
| 3 | W5-a-r3.5-l3 | 0.07 (2) | 39.0 | 0.57 / 0.57 / 0.57 / 0.50 / 0.30 | over 300 / over 300 | 51.8 |
| 4 | W3-a-r3.5-l3 | 0.07 (2) | 34.0 | 0.57 / 0.57 / 0.57 / 0.47 / 0.40 | over 300 / over 300 | 53.3 |
| 5 | W1-a-r3.5-l3 | 0.03 (1) | 39.3 | 0.50 / 0.50 / 0.43 / 0.40 / 0.30 | over 300 / over 300 | 52.2 |
| 1 | X5-y30-a | 0.17 (5) | 77.5 | 0.53 / 0.53 / 0.53 / 0.53 / 0.43 | over 300 / over 300 | 65.1 |
| 9 | X3-a | 0.03 (1) | 31.4 | 0.17 / 0.17 / 0.13 / 0.07 / 0.03 | 232 / over 300 | 38.1 |

## What to know before using them

- **The rule's first key is nearly empty.** Tier 2 appears in 14 of 140 scenarios, on at most 5 paths of 3,000. The order among the four worst rests on 2, 2, 2 and 1 paths, with tier 1 breaking the tie. These counts do not separate the scenarios from each other or from ranks 6 to 14.
- **The four worst are close copies.** All are situation a, fund return 3.5%, lag 3, and differ only in the window. So seven of the eight are situation a, and situation b has its central cell alone: 486c's b frontier is one scenario.
- **Resampled history is not among them** (tier 2 on 0 paths), although it has the highest tier 1 of the grid and resampled cells: 71% in a at blocks of 10, 45% at blocks of 3, against 32% annual. Ranked by tier 1 first, the four worst would all be resampled or W2 cells.

The eight above are what the rule gives, and 486c uses them. A different set (for example one resampled cell and one b worst case) is the author's to order.

## What the grid says

- **Fund return.** Every tier-2 path in the grid is at 3.5%. Shortfall above 0.5% of GDP is also mostly there (a: 0.21% of paths at 3.5, 0.002% at 5.5; b: 0.55%, 0.002%).
- **Lag.** Tier 2 and the shortfall rise from lag 1 to lag 3 (tier-2 paths, a: 0, 2, 8 over the grid). Tier 1 does not move with the lag (36.3% in a at each).
- **Situation.** Tier 1 is about 36% in a and 1.2% in b. The shortfall share is higher in b.
- **Window.** It moves tier 1 in a (32 to 41%; W2 highest) and little in b. No window stands out on tier 2 (0 to 3 paths).
- **Completion.** In a at 3.5%, about half the paths or more (49.5% at the least) have not retired all nine by year 300.

## The sixteen highest

| rank | scenario | tier 2 % (paths of 3,000) | tier 1 % | shortfall paths % over 0.01 / 0.1 / 0.5 / 1 / 2% of GDP | nine retired P50 / P90 | unfinished % |
|---|---|---|---|---|---|---|
| 1 | X5-y30-a | 0.17 (5) | 77.5 | 0.53 / 0.53 / 0.53 / 0.53 / 0.43 | over 300 / over 300 | 65.1 |
| 2 | W2-a-r3.5-l3 | 0.07 (2) | 40.7 | 0.63 / 0.63 / 0.63 / 0.57 / 0.53 | over 300 / over 300 | 52.1 |
| 3 | W5-a-r3.5-l3 | 0.07 (2) | 39.0 | 0.57 / 0.57 / 0.57 / 0.50 / 0.30 | over 300 / over 300 | 51.8 |
| 4 | W3-a-r3.5-l3 | 0.07 (2) | 34.0 | 0.57 / 0.57 / 0.57 / 0.47 / 0.40 | over 300 / over 300 | 53.3 |
| 5 | W1-a-r3.5-l3 | 0.03 (1) | 39.3 | 0.50 / 0.50 / 0.43 / 0.40 / 0.30 | over 300 / over 300 | 52.2 |
| 6 | W3-a-r3.5-l2 | 0.03 (1) | 34.0 | 0.07 / 0.07 / 0.07 / 0.07 / 0.07 | over 300 / over 300 | 54.6 |
| 7 | W4-a-r3.5-l3 | 0.03 (1) | 33.4 | 0.43 / 0.43 / 0.43 / 0.43 / 0.43 | over 300 / over 300 | 52.6 |
| 8 | W4-a-r3.5-l2 | 0.03 (1) | 33.4 | 0.07 / 0.07 / 0.07 / 0.07 / 0.07 | over 300 / over 300 | 54.7 |
| 9 | X3-a | 0.03 (1) | 31.4 | 0.17 / 0.17 / 0.13 / 0.07 / 0.03 | 232 / over 300 | 38.1 |
| 10 | W2-b-r3.5-l3 | 0.03 (1) | 1.2 | 1.07 / 1.07 / 1.03 / 1.03 / 0.93 | 141 / 224 | 1.7 |
| 11 | W3-b-r3.5-l3 | 0.03 (1) | 1.0 | 0.90 / 0.90 / 0.90 / 0.87 / 0.80 | 144 / 225 | 1.8 |
| 12 | W4-b-r3.5-l3 | 0.03 (1) | 1.0 | 0.90 / 0.87 / 0.87 / 0.80 / 0.70 | 142 / 222 | 1.8 |
| 13 | W4-b-r3.5-l2 | 0.03 (1) | 1.0 | 0.37 / 0.37 / 0.33 / 0.30 / 0.27 | 146 / 230 | 2.1 |
| 14 | W3-b-r3.5-l2 | 0.03 (1) | 1.0 | 0.33 / 0.33 / 0.30 / 0.27 / 0.20 | 145 / 226 | 2.0 |
| 15 | res10-a-r3.5 | 0.00 (0) | 71.4 | 0.03 / 0.03 / 0.03 / 0.03 / 0.03 | over 300 / over 300 | 59.7 |
| 16 | res10-a-r4.74 | 0.00 (0) | 70.9 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 248 / over 300 | 40.4 |

## Resampled history

| rank | scenario | tier 2 % (paths of 3,000) | tier 1 % | shortfall paths % over 0.01 / 0.1 / 0.5 / 1 / 2% of GDP | nine retired P50 / P90 | unfinished % |
|---|---|---|---|---|---|---|
| 15 | res10-a-r3.5 | 0.00 (0) | 71.4 | 0.03 / 0.03 / 0.03 / 0.03 / 0.03 | over 300 / over 300 | 59.7 |
| 16 | res10-a-r4.74 | 0.00 (0) | 70.9 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 248 / over 300 | 40.4 |
| 17 | res10-a-r5.5 | 0.00 (0) | 70.5 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 146 / over 300 | 24.0 |
| 19 | res3-a-r3.5 | 0.00 (0) | 44.7 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | over 300 / over 300 | 60.7 |
| 20 | res3-a-r4.74 | 0.00 (0) | 44.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 261 / over 300 | 43.3 |
| 21 | res3-a-r5.5 | 0.00 (0) | 43.9 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 155 / over 300 | 26.9 |
| 76 | res10-b-r3.5 | 0.00 (0) | 6.6 | 0.60 / 0.60 / 0.60 / 0.60 / 0.50 | 143 / 215 | 1.4 |
| 77 | res10-b-r4.74 | 0.00 (0) | 6.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 100 / 178 | 0.3 |
| 78 | res10-b-r5.5 | 0.00 (0) | 5.7 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 75 / 144 | 0.0 |
| 80 | res3-b-r3.5 | 0.00 (0) | 3.6 | 0.07 / 0.07 / 0.07 / 0.07 / 0.07 | 143 / 224 | 2.3 |
| 81 | res3-b-r4.74 | 0.00 (0) | 3.5 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 100 / 183 | 0.3 |
| 82 | res3-b-r5.5 | 0.00 (0) | 3.5 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 77 / 151 | 0.0 |

## Stresses

| rank | scenario | tier 2 % (paths of 3,000) | tier 1 % | shortfall paths % over 0.01 / 0.1 / 0.5 / 1 / 2% of GDP | nine retired P50 / P90 | unfinished % |
|---|---|---|---|---|---|---|
| 1 | X5-y30-a | 0.17 (5) | 77.5 | 0.53 / 0.53 / 0.53 / 0.53 / 0.43 | over 300 / over 300 | 65.1 |
| 9 | X3-a | 0.03 (1) | 31.4 | 0.17 / 0.17 / 0.13 / 0.07 / 0.03 | 232 / over 300 | 38.1 |
| 18 | X2-y30-a | 0.00 (0) | 57.8 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | over 300 / over 300 | 51.1 |
| 46 | X4-1929-y30-a | 0.00 (0) | 38.0 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 189 / over 300 | 33.3 |
| 64 | X1-1929-y5-a | 0.00 (0) | 32.2 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 191 / over 300 | 34.5 |
| 71 | X1-2007-y30-a | 0.00 (0) | 31.6 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 229 / over 300 | 40.1 |
| 72 | X1-2007-y5-a | 0.00 (0) | 31.5 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 225 / over 300 | 39.3 |
| 73 | X1-1929-y30-a | 0.00 (0) | 31.2 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 188 / over 300 | 33.1 |
| 74 | X1-2007-y100-a | 0.00 (0) | 31.0 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 230 / over 300 | 40.2 |
| 75 | X1-1929-y100-a | 0.00 (0) | 30.2 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 196 / over 300 | 33.4 |
| 79 | X3-b | 0.00 (0) | 5.4 | 0.03 / 0.03 / 0.03 / 0.03 / 0.03 | 188 / 264 | 4.6 |
| 86 | X4-1929-y30-b | 0.00 (0) | 1.7 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 81 / 173 | 0.1 |
| 93 | X5-y30-b | 0.00 (0) | 1.3 | 0.43 / 0.43 / 0.43 / 0.40 / 0.40 | 129 / 192 | 0.2 |
| 94 | X1-1929-y30-b | 0.00 (0) | 1.2 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 81 / 173 | 0.1 |
| 118 | X2-y30-b | 0.00 (0) | 1.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 118 / 170 | 0.0 |
| 122 | X1-1929-y5-b | 0.00 (0) | 1.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 81 / 172 | 0.1 |
| 123 | X1-1929-y100-b | 0.00 (0) | 1.1 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 105 / 169 | 0.1 |
| 138 | X1-2007-y100-b | 0.00 (0) | 1.0 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 106 / 181 | 0.2 |
| 139 | X1-2007-y30-b | 0.00 (0) | 0.7 | 0.03 / 0.03 / 0.03 / 0.00 / 0.00 | 107 / 179 | 0.1 |
| 140 | X1-2007-y5-b | 0.00 (0) | 0.7 | 0.00 / 0.00 / 0.00 / 0.00 / 0.00 | 104 / 180 | 0.1 |

The 1929 and 2007 replays (X1) leave tier 1 within about 2 points of the central cell. X5 (W4, X2, 3.5%, lag 3) is the worst scenario of the screen on tier 2 and tier 1.

## Limits

- The bound on a share is about this model's paths, not the world. Behaviour is off (475c).
- A resampled past holds no shock worse than its own years; the stresses cover only those named.
