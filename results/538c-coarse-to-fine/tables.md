# 538c S1 tables

From 488c's and 489c's rows (no model run). Written by `backtest.py`. Model results under named scenarios, not forecasts.

## Seed spread: highest less lowest of the three seeds of 1,000 paths, over 488c's 111 cells

| column | median | P90 | largest | cells above zero |
|---|---|---|---|---|
| tier 2, % of paths | 0 | 0.1 | 0.3 | 13 of 111 |
| tier 1, % | 1.3 | 4.4 | 6.2 | 111 of 111 |
| short >0.5% GDP, % | 0.2 | 1.1 | 2.5 | 92 of 111 |
| unfinished, % | 0.1 | 1.4 | 3.4 | 61 of 111 |
| retired P50, year | 3 | 6 | 9 | 111 of 111 |
| retired P90, year | 4 | 8 | 22 | 111 of 111 |
| fund y100 P50, % GDP (smallest) | 67.87 | 213.89 | 531.19 | 111 of 111 |

## Policy differences on the same scenario and seed

| pair | column | median size | spread over seeds: median | P90 | largest |
|---|---|---|---|---|---|
| fast-T2 less fast-T2-band40-80 | short >0.5% GDP, % | 2.96667 | 0.8 | 1.5 | 2.5 |
| fast-T2 less fast-T2-band40-80 | unfinished, % | 0 | 0 | 0.1 | 0.2 |
| fast-T2 less fast-T2-band40-80 | retired P50, year | 0 | 0 | 1 | 1 |
| fast-T2 less fast-T2-band40-80 | fund y100 P50, % GDP (smallest) | 33.1767 | 17.745 | 63.94 | 94.59 |
| light75-T2 less fast-T2-band40-80 | short >0.5% GDP, % | 0.1 | 0.2 | 0.4 | 0.5 |
| light75-T2 less fast-T2-band40-80 | unfinished, % | 0.5 | 0.3 | 1.8 | 2.2 |
| light75-T2 less fast-T2-band40-80 | retired P50, year | 63.6667 | 2 | 3 | 4 |
| light75-T2 less fast-T2-band40-80 | fund y100 P50, % GDP (smallest) | 432.933 | 65.551 | 231.43 | 286.25 |

## Backtest on 488c: cost and misses (range over the three screen seeds)

Full run: 333 cell-seeds. Screen: 111. Each refined cell adds 2.

| rule | cells refined | cell-seeds | of full % | rounds | worst five found | most-short scenario found | policy order pairs changed | unrefined cells with tier 2 |
|---|---|---|---|---|---|---|---|---|
| A conclusions | 6 | 123 | 37 | 1 | 5 of 5 | 3 of 3 seeds | 6 to 9 of 42 | 13 |
| B chase the worst | 34 to 45 | 179 to 201 | 54 to 60 | 3 | 5 of 5 | 3 of 3 seeds | 0 to 5 of 42 | 4 to 8 |
| C frontier exact | 90 to 94 | 291 to 299 | 87 to 90 | 2 to 3 | 5 of 5 | 3 of 3 seeds | 0 of 42 | 1 to 5 |
| any rare outcome | 99 to 105 | 309 to 321 | 93 to 96 | 1 | 5 of 5 | 3 of 3 seeds | 0 of 42 | 0 |
| short 1%, unfinished 5% | 93 to 97 | 297 to 305 | 89 to 92 | 1 | 5 of 5 | 3 of 3 seeds | 0 to 1 of 42 | 0 to 1 |
| short 2%, unfinished 10% | 64 to 69 | 239 to 249 | 72 to 75 | 1 | 5 of 5 | 3 of 3 seeds | 0 to 1 of 42 | 1 to 4 |

### The frontier (worst over scenarios, 3 policies x 2 situations = 6 values a column): largest error (how many of the 6 differ), worst screen seed

| column | A conclusions | B chase the worst | C frontier exact | any rare outcome | short 1%, unfinished 5% | short 2%, unfinished 10% |
|---|---|---|---|---|---|---|
| tier 2, % of paths | 0.167 (3) | 0.133 (2) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| tier 1, % | 0.767 (6) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| short >0.5% GDP, % | 0.867 (6) | 0.5 (1) | 0 (0) | 0 (0) | 0.0667 (1) | 0.0667 (2) |
| unfinished, % | 1.3 (4) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0.167 (1) |
| retired P50, year | 7 (3) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| retired P90, year | 11 (4) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |
| fund y100 P50, % GDP (smallest) | 29.1 (6) | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 (0) |

### Largest error of any one unrefined cell, worst screen seed

| column | A conclusions | B chase the worst | C frontier exact | any rare outcome | short 1%, unfinished 5% | short 2%, unfinished 10% |
|---|---|---|---|---|---|---|
| tier 2, % of paths | 0.167 | 0.133 | 0.1 | 0 | 0.0333 | 0.0333 |
| tier 1, % | 3.67 | 3.67 | 3.4 | 1.07 | 1.1 | 3.4 |
| short >0.5% GDP, % | 1.6 | 1.6 | 1.6 | 0.133 | 0.233 | 0.867 |
| unfinished, % | 2.17 | 2.17 | 0.7 | 1.23 | 0.5 | 2.17 |
| retired P50, year | 7 | 6 | 6 | 5 | 5 | 6 |
| retired P90, year | 22 | 22 | 10 | 5 | 5 | 22 |
| fund y100 P50, % GDP (smallest) | 413 | 327 | 92 | 203 | 208 | 235 |

### 488c's policy statements: scenarios where the statement fails, extra against the full run (worst screen seed)

| statement | full run | A conclusions | B chase the worst | C frontier exact | any rare outcome | short 1%, unfinished 5% | short 2%, unfinished 10% |
|---|---|---|---|---|---|---|---|
| band short share above Fast | 0 | +0 | +0 | +0 | +0 | +0 | +0 |
| band retired P50 over 1 year from Fast | 0 | +0 | +5 | +7 | +1 | +1 | +6 |
| band unfinished over 0.1 point from Fast | 0 | +2 | +3 | +8 | +1 | +1 | +3 |
| Light-75 not slower than band | 0 | +0 | +0 | +0 | +0 | +0 | +0 |
| Light-75 has tier 2 paths | 0 | +0 | +0 | +0 | +0 | +0 | +0 |

## 489c: what stopping at three seeds would have missed (6 scenarios, paths with the event)

| scenario | event | three seeds | ten seeds | by seed |
|---|---|---|---|---|
| X1-1929-y5-a | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| X1-1929-y5-a | short >0.5% | 11 of 3,000 | 26 of 10,000 | 5 3 3 4 2 3 2 2 2 0 |
| X2-y30-a | tier 2 | 4 of 3,000 | 11 of 10,000 | 1 3 0 3 1 2 0 1 0 0 |
| X2-y30-a | short >0.5% | 7 of 3,000 | 19 of 10,000 | 2 3 2 4 2 3 1 1 1 0 |
| X5-y30-a | tier 2 | 0 of 3,000 | 4 of 10,000 | 0 0 0 2 0 0 0 0 2 0 |
| X5-y30-a | short >0.5% | 2 of 3,000 | 6 of 10,000 | 2 0 0 2 0 0 0 0 2 0 |
| res10-a-r3.5 | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r3.5 | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r4.74 | short >0.5% | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | tier 2 | 0 of 3,000 | 0 of 10,000 | 0 0 0 0 0 0 0 0 0 0 |
| res10-a-r5.5 | short >0.5% | 1 of 3,000 | 1 of 10,000 | 0 0 1 0 0 0 0 0 0 0 |
