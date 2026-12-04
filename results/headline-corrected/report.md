# 255c, headline boundary at the corrected reinvestment shares

Household arm, E0, n 3, p 0.75, o 20 bp, the 217c schedule. 1,000 paths per seed, seeds 20261118, 20261125, 20261202, pooled 3,000 paths. Code at commit `8341a09e`; study run 47201458878, read run 47283796941 (tables taken from its log). Tables: `tables.md`; data: `quotable.csv`, `boundary.csv`, `by_s_x.csv`, `growth.csv`, `series_by_decade.csv`, `headline_factors.csv`, `solve.json`, `equality.json`.

## What was run

The 254c corrected reinvestment: per line and year the extra credit is `max(s·y·W − R, 0)`, with R what saving already retains (pension: acc × income; net financial: 0.1333 × sav × income, the 'low' reading of 254c). The regime yield y is 4.26115%. Class returns of the ledger and the fund's safe return are held at their 217c values. Two readings per growth:

- **net financial and pension (corrected):** s solved by secant at seed 1, x 5%, 1,000 paths, to a median growth of payer wealth over GDP of 1.1% and 2.1% a year.
- **all four classes (237c/252c route):** one extra gain on every class, every line, every year, the fund's safe return held. Extra gain 1.794 pp for 1.1% and 3.509 pp for 2.1%.

Plus the s = 0 reference.

## Growth match

| case | s or extra gain | realised median growth (3 seeds, x 5%) | miss |
|---|--:|--:|--:|
| no extra gain | 0 | −0.058% | n/a |
| net financial and pension, 1.1% | s = 68.64% | 1.085% | −0.016 pp |
| net financial and pension, 2.1% | s = 98.17% | 2.072% | −0.028 pp |
| all four classes, 1.1% | 1.794 pp | 1.091% | −0.009 pp |
| all four classes, 2.1% | 3.509 pp | 2.077% | −0.023 pp |

The solve itself hit the target within 0.0002 pp at seed 1 (`solve.json`). The three-seed medians sit 0.01 to 0.03 pp below target, inside the 0.05 pp tolerance.

**2.1% on net financial and pension needs s = 98.17%.** That is below 100%, so under this reading the regime yield alone, nearly all of it reinvested, can carry the 2.1% case. The margin to 100% is 1.8 points. The 247c route reached about 2.1% at s = 85% because it double counts (254c: the overlap is 34 to 39% of s·y at s = 100); the corrected s at 2.1% is higher.

## Boundary x at the 75% line

| case | x* % | 95% (path bootstrap, 4,000) | seeds 1 / 2 / 3 | years to replace a tax at x* |
|---|--:|--:|--:|--:|
| no extra gain | 2.26 | 2.20 to 2.31 | 2.32 / 2.21 / 2.24 | 44.3 (43.3 to 45.4) |
| net financial and pension, 1.1% | 3.27 | 3.17 to 3.38 | 3.38 / 3.20 / 3.26 | 30.6 (29.6 to 31.6) |
| net financial and pension, 2.1% | 5.34 | 5.13 to 5.56 | 5.54 / 5.18 / 5.30 | 18.7 (18.0 to 19.5) |
| all four classes, 1.1% | 5.31 | 5.17 to 5.46 | 5.47 / 5.22 / 5.28 | 18.8 (18.3 to 19.3) |
| all four classes, 2.1% | none up to x 10 | success 97.9% at x 10 | | |

## The range, net financial and pension against all classes

- **1.1%:** x* is 3.27 (3.17 to 3.38) on net financial and pension and 5.31 (5.17 to 5.46) on all classes. The all-class reading puts 1.79 pp of extra gain on every class, so the same growth is bought with much less pressure on fund failure: fund failure at x 5 is 0.77% (0.51 to 1.15) against 0.00% (0.00 to 0.13).
- **2.1%:** x* is 5.34 (5.13 to 5.56) on net financial and pension. On all classes every x from 1 to 10 passes the line (success 97.9%, 97.3 to 98.3, at x 10), so there is no boundary in range.
- The intervals do not overlap at 1.1%. At 2.1% the net financial and pension boundary is about the same as the all-class 1.1% boundary (5.34 against 5.31).

## At x 5%, by case

| case | success % (95%) | fund failure % (95%) | share of paths with L at zero in year 100 | L over L* median, decade 1 / 5 / 10 |
|---|--:|--:|--:|---|
| no extra gain | 24.3 (22.8 to 25.9) | 0.73 (0.48 to 1.11) | 66.6% | 1.01 / 2.28 / 0.00 |
| net fin. and pension, 1.1% | 56.5 (54.8 to 58.3) | 0.77 (0.51 to 1.15) | 19.8% | 1.00 / 5.90 / 5.47 |
| net fin. and pension, 2.1% | 77.4 (75.8 to 78.8) | 0.67 (0.43 to 1.03) | 4.1% | 1.00 / 7.93 / 21.89 |
| all classes, 1.1% | 78.3 (76.8 to 79.7) | 0.00 (0.00 to 0.13) | 2.6% | 1.01 / 9.00 / 14.98 |
| all classes, 2.1% | 100.0 (99.9 to 100.0) | 0.00 (0.00 to 0.13) | 0.0% | 1.00 / 11.34 / 42.27 |

Fill year (p10 / median / p90) is 5 / 6 / 8 in every case. P14a to P14d, L by decade and the rate trace by decade are in `tables.md` and `series_by_decade.csv`; the factors are in `headline_factors.csv`. Not repeated here.

## Equality

The s = 0 reference equals the 239c 1,000-path run, and so the 251c s = 0 point: 24 points compared, headline measures differing 0; 600 per-path arrays compared, 0 differ; 624 series compared, 0 differ (`equality.json`).

## What this shows

Under the corrected reading, the yield reinvested to the extent that growth reaches 1.1% moves the boundary from 2.26% to 3.27%, and to 2.1% from 2.26% to 5.34%, on net financial and pension. The author's range at 1.1% is 3.3 to 5.3 and at 2.1% is 5.3 to above 10. No pace is recommended.

What is not shown: that either reading is the right one (the 'low' 0.1333 share is one reading of 254c; 'high' = 1.0 was not run here); that the fund's safe return stays at its 217c value if the yield is reinvested at this scale; other seeds beyond three.
