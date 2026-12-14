# 400c S2: the design stage

Written by `code`, 2026-12-14. Run 49222128091 (commit 759183a8, 3 parts, no failed cell): 256 Sobol rules and 10 reference points x 14 cells x 300 paths, seed 20261118, over x, end, k_ln, lag, cap, bands, ewma, path, tau_0. Cells: `data/design_cells.csv`. These are search-seed figures; the fresh seeds have not run. No rule is chosen.

## The non-dominated set
Objectives: breach share, severity (share of paths with a largest gap of 20% or more), years to replace six from launch; each taken per situation (a and b are not pooled), once as the mean over its 7 cells and once as its worst cell. All four sets are the same three rules.

| rule (others at the reference) | no-shock: years / breach %, a | b | 7-cell mean: years / breach %, a | b | worst cell breach %, a / b |
|---|---|---|---|---|---|
| x 35, end 103k, k_ln 1.5, lag 1, tau_0 0.06, cap 1x GDP | 15 / 45 | 13 / 43 | 15.0 / 44 | 13.1 / 46 | 54 / 71 |
| x 48, end 169k, k_ln 2.2, lag 3, tau_0 0.08, cap 2x GDP | 21.5 / 3.7 | 18 / 5.3 | 21.9 / 5.7 | 17.9 / 5.8 | 10 / 10 |
| x 70, pace-only council (a reference point) | 25 / 0 | 22 / 0 | 25.0 / 0 | 22.0 / 0 | 0 / 0 |

## Reading
- Severity is near zero on all three, so the front is in effect breach against speed.
- The second rule comes closest to about 20 years with breach under 5% without a shock: it meets it in a, and is 0.3 points over in b.
- The pace-only council at x 70 breaches on no path in any cell, and its slowest cell is 26 years. It sits on the upper bound of x (70, approved). Whether a higher x reaches 20 years with no breach is not known from this run: it needs the guru to widen the range.
- Three points is under the guru's limit of 10, so the refinement is CMA-ES.
- The design is thin where the front is: about 8 rules in 10 have a cap and 8 in 10 a descending threshold.

## The refinement
CMA-ES (`cma` 4.6.0), 4 parts of 8 generations of 10 rules, each from the best design rule of its own objective, all 14 cells. Each figure is the worse of a and b. Lower is better: years, plus half the severity, plus 2 years a point of breach over the limit.

| part | cells read | breach limit % |
|---|---|---|
| 0 | no shock | 0.5 |
| 1 | no shock | 4.9 |
| 2 | mean of 7 | 20 |
| 3 | worst of 7 | 5 |

It varies x, end, k_ln, tau_0, cap (1 to 5, above that off), path (fixed, or a descent over 20 to 200 years), lag and bands inside the approved ranges; ewma is fixed at 1.
