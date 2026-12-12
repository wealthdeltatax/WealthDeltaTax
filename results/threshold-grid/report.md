# Threshold grid (385c, S2)

Study: 385c, three seeds (20261118, 20261125, 20261201) x 1,000 paths per grid cell (3,000 paths); the four point cases in block E are 10,000 paths on seed 20261118. Runs: part 0 and parts 1 to 3 (run 49000147667), all green, 228 of 228 cells; cells in `cells.csv`, per-decade rows in `decades.csv`. Descents start at £10m and fall log-linearly to the end threshold over 20, 50, 100 or 200 years; `fixed` is the unchanged threshold. Every descent cell sits beside the `fixed` cell on the same paths and seeds. Failure is the three axes of 382c (no new definition); `breach` is the share of paths with any year of shortfall above 0.01% of GDP. No threshold is chosen here (OA-20261212-01 found no size threshold).

**Sampling error.** With 3,000 paths a share near 50% has a standard error of about 0.9 points, so differences under about 2 points are not read.

## Reproduction check (block E)
The fixed cases at 10,000 paths on seed 20261118 equal run 8's point: (a) x 10 breach/political failure 16.5% (run 8: 16.5%), six median 95, nine median 222; (b) 1.2% (1.2%), six 78, nine 195. The grid reproduces run 8 exactly, so the descents are comparable to it.

## Answer in one paragraph
Of the 128 descent cells in block A, 6 have a breach share more than 2 points below the `fixed` cell at the same end threshold; the other 122 are equal within sampling error or worse. The three in (a) are all the 200-year descent to £600,000: x 10 24.6% against 35.3% fixed, x 20 and x 30 about 8.6 and 3.4 points lower. The three in (b) are the 50-year descents to £300,000 and £600,000 at x 20 (50.4% against 54.7%, 63.7% against 67.0%) and the 20-year one to £75,000 at x 20 (27.0% against 29.6%). Elsewhere a descent from £10m raises the breach share, and the shorter the descent the more at the low ends: at (a), N1, x 10, end £150,000 it is 15.4% fixed against 26.7%, 41.5%, 40.5%, 32.9% for 20, 50, 100, 200 years. The mechanism is not tested here: the starting threshold of £10m is far above the fixed one, so the early years bring in less. The 200-year descent to £600,000 that does best still breaches in a quarter of paths at x 10 and its maj50-never share is 7.2% (fixed 9.9% at the same end), so it does not remove the failure. No threshold is chosen.

## Situation (a), N1: breach share (% of paths), by end threshold and descent length

x 5

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 0.2 | 0.2 | 0.8 | 2.0 | 1.4 |
| 150,000 | 0.4 | 1.1 | 2.4 | 2.3 | 1.2 |
| 300,000 | 1.3 | 2.7 | 3.5 | 2.3 | 1.2 |
| 600,000 | 1.5 | 2.3 | 2.9 | 1.6 | 0.8 |

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 6.6 | 13.2 | 31.7 | 38.9 | 35.0 |
| 150,000 | 15.4 | 26.7 | 41.5 | 40.5 | 32.9 |
| 300,000 | 27.1 | 40.9 | 48.3 | 41.4 | 29.6 |
| 600,000 | 35.3 | 44.0 | 48.5 | 40.1 | 24.6 |

x 20

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 44.8 | 65.5 | 85.4 | 89.9 | 87.0 |
| 150,000 | 63.6 | 80.0 | 88.8 | 90.2 | 84.7 |
| 300,000 | 78.3 | 87.5 | 91.9 | 90.2 | 82.1 |
| 600,000 | 84.5 | 90.7 | 92.9 | 88.7 | 75.9 |

x 30

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 71.4 | 87.5 | 95.3 | 97.2 | 96.6 |
| 150,000 | 83.9 | 94.3 | 97.0 | 97.9 | 95.8 |
| 300,000 | 92.8 | 96.6 | 97.9 | 97.7 | 94.3 |
| 600,000 | 95.1 | 97.7 | 98.2 | 96.9 | 91.7 |

## Situation (b), N1: breach share (% of paths), by end threshold and descent length

x 5

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 150,000 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 300,000 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| 600,000 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 1.3 | 0.8 | 0.3 | 0.0 | 2.0 |
| 150,000 | 0.7 | 0.4 | 0.2 | 0.1 | 3.4 |
| 300,000 | 0.6 | 0.6 | 0.2 | 0.3 | 4.9 |
| 600,000 | 1.7 | 1.7 | 1.0 | 0.9 | 6.1 |

x 20

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 29.6 | 27.0 | 39.2 | 53.5 | 77.4 |
| 150,000 | 42.6 | 44.8 | 45.9 | 61.2 | 78.6 |
| 300,000 | 54.7 | 56.6 | 50.4 | 67.5 | 79.7 |
| 600,000 | 67.0 | 69.2 | 63.7 | 72.5 | 78.3 |

x 30

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 57.7 | 59.6 | 68.9 | 87.8 | 95.8 |
| 150,000 | 71.9 | 76.5 | 75.3 | 90.8 | 95.7 |
| 300,000 | 82.0 | 83.5 | 80.7 | 93.8 | 95.5 |
| 600,000 | 88.2 | 88.6 | 88.8 | 94.5 | 94.4 |

## Severity: share of paths with maximum annual gap of 20% of GDP or more (S4), (a) N1

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 3.4 | 5.1 | 8.9 | 10.0 | 10.5 |
| 150,000 | 6.3 | 7.8 | 10.3 | 10.4 | 9.9 |
| 300,000 | 8.8 | 10.9 | 10.6 | 11.2 | 9.5 |
| 600,000 | 10.0 | 10.6 | 11.6 | 10.8 | 8.1 |

x 30

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 51.7 | 44.8 | 37.0 | 43.8 | 49.4 |
| 150,000 | 48.1 | 36.7 | 37.4 | 41.4 | 48.4 |
| 300,000 | 44.2 | 36.7 | 38.5 | 42.3 | 45.8 |
| 600,000 | 42.3 | 38.6 | 37.6 | 38.7 | 48.3 |

## Persistence: share of paths with 100 or more years in breach (P4), (a) N1

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 2.8 | 7.6 | 24.1 | 29.3 | 15.6 |
| 150,000 | 9.2 | 19.6 | 31.1 | 28.1 | 13.7 |
| 300,000 | 18.6 | 29.4 | 34.2 | 25.7 | 11.3 |
| 600,000 | 23.6 | 29.7 | 30.8 | 22.2 | 9.5 |

x 30

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 69.7 | 86.2 | 92.8 | 86.5 | 72.9 |
| 150,000 | 82.2 | 92.0 | 90.8 | 84.1 | 68.8 |
| 300,000 | 88.9 | 90.2 | 86.4 | 81.2 | 65.6 |
| 600,000 | 85.1 | 84.1 | 80.3 | 76.5 | 63.5 |

## Size: median L at year 100, % of GDP, (a) N1

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 2246 | 1685 | 1021 | 625 | 555 |
| 150,000 | 1691 | 1184 | 759 | 571 | 569 |
| 300,000 | 1157 | 786 | 570 | 543 | 590 |
| 600,000 | 792 | 591 | 499 | 546 | 621 |

## Share of households at or above half of wealth never reaching the benchmark: maj50 never, % of paths, (a) N1

x 10

| end £ | fixed | 20 y | 50 y | 100 y | 200 y |
|---|---|---|---|---|---|
| 75,000 | 1.1 | 2.3 | 7.0 | 8.0 | 5.2 |
| 150,000 | 2.7 | 5.2 | 9.3 | 8.0 | 5.8 |
| 300,000 | 5.5 | 9.4 | 12.3 | 9.2 | 6.4 |
| 600,000 | 9.9 | 13.3 | 14.4 | 11.6 | 7.2 |

## Other levies (block D: N2, N3; end £150,000; 50-year descent against fixed; breach %)

| situation | levy | x | fixed | 50 y |
|---|---|---|---|---|
| a | N2 | 10 | 8.1 | 25.8 |
| a | N2 | 20 | 51.3 | 80.5 |
| a | N2 | 30 | 76.8 | 94.1 |
| a | N2 | 5 | 0.1 | 0.6 |
| b | N2 | 10 | 0.3 | 0.0 |
| b | N2 | 20 | 32.5 | 35.8 |
| b | N2 | 30 | 62.3 | 69.8 |
| b | N2 | 5 | 0.0 | 0.0 |
| a | N3 | 10 | 5.0 | 15.5 |
| a | N3 | 20 | 41.3 | 69.9 |
| a | N3 | 30 | 67.9 | 88.4 |
| a | N3 | 5 | 0.1 | 0.2 |
| b | N3 | 10 | 0.2 | 0.0 |
| b | N3 | 20 | 24.5 | 26.2 |
| b | N3 | 30 | 53.7 | 61.0 |
| b | N3 | 5 | 0.0 | 0.0 |
