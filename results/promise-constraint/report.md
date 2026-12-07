# 310c: the refund promise as a constraint, and severity on every failure mark

Run 47898140292 (code 310c promise-constraint study), brief 310c, commit 2268e980, artifact `promise-constraint-results` (the artifact download is blocked from the agent; figures are read from the run log's `tables.md`, copied beside this file, sha256 09399585d2b736e7d7ea39aa7fecb9246eb25e38d633e91237bbaa5ee087fe8b). 268c council, seeds 20261118, 20261125, 20261201 by the first 1,000 paths each (3,000 paths a row), grid of the opening short reserve 0, 0.25, 0.5, 1, 2 % of year-1 GDP; "holds" = no path with an unpaid refund in years 1 to 30.

## What was built
OP10 gains `refund_total`, `refund_peak`, `refund_share`, `refund_run`, `cost_total`, `cost_peak`, `cost_run`; OP11 gains `peak` and `run` (defaults unchanged; the neutral check is the pull request's `standard-checks` and the tripwire, not yet read). The refund share is the peak share of the refund due left unpaid: the model pays refunds in aggregate, so a share of recipients is not available.

## Smallest opening reserve that holds the promise (years 1 to 30)
Per seed in the table; pooled = the largest of the three.

| | tranche N 1, 2, 3 fixed | tranche, slowest and fastest 299c path | constant levy |
|---|---|---|---|
| situation a, calm | 0.25 (7.85 % of year-1 net take) | 0.25 (41.3 % and 24.8 %) | 0 |
| situation a, A1 to A4 (fixed path) | 0.25 | not run | 0 |
| situation b, calm | 2 (seeds 1 and 2 hold at 0.5; seed 3 needs 2); 42.6 % of take | 0.5 (seeds 1 and 2 hold at 0.25); 50.0 % and 31.0 % | 0 |
| situation b, A1 to A4 (fixed path) | 2 (same split by seed) | not run | 0 |

A grid point holds in every row, so no backstop or early refund cap cell was needed. The promise holds in 1 to 30 on the constant levy with no seed, in both situations and every crash case; the tranche levies need a seed because their take falls when the base shrinks.

## Cost rule (`fund_cost: government`, grant 1 and 0.5 for 20 years, cooperation off, fixed path, calm)
The seed that holds the refund promise is the same as under the fund paying its own cost (0.25 in a, 0.5/0.5/2 in b, 0 for the constant levy). The running cost is never unpaid in these rows (0 of 3,000 paths), where under `own` 1,244 to 1,369 of 3,000 a-paths and 341 to 389 of 3,000 b-paths on the tranche levies leave the cost unpaid at the same seed. Grants 1 and 0.5 give identical rows in every column, which I did not expect with cooperation off; I have not found the cause (open, below).

## Residual failures: what a seed in years 1 to 30 does not fix
- **The cost, own rule, tranche levies:** 1,033 to 1,369 of 3,000 a-paths and 160 to 389 of 3,000 b-paths have an unpaid running cost at the holding seed, but small: largest total 0.07 % of GDP, peak 0.06 % of GDP, longest run 9 years (a, N1 slowest path 0.56 / 0.28 / 9). The constant levy leaves 0 to 47 a-paths and 0 b-paths.
- **Refunds after year 30:** the holding seed does not hold the promise beyond year 30. On the failing paths the largest refund total is 8 to 11 % of GDP on the fixed path and up to 64.6 % (constant, slowest path) and 63.5 % (N1, slowest path) of GDP in a; peak share of the refund due left unpaid reaches 100 % on some path in most a rows; longest run up to 12 years. In b the largest is 3.8 % (N1 and N2 fixed), at most 0.9 % on the descending paths, 0 for N3.
- **Political failure** counts are those of the corresponding calm runs (e.g. a, N1 fixed 708 of 3,000; constant 674; b 586 to 682) and do not change with the seed or the cost rule; crash cases in a add 0 to 44.

Read the severity table with two cautions: its median columns are over every path with a refund or cost failure and so are diluted by cost-only paths (read the max); and the failing set includes failures after year 30, which is why a row can hold in years 1 to 30 and still show refund severity.

## Open
1. Why grants 1 and 0.5 are identical with cooperation off (a code check of `gov` in `core/waterfall.py`).
2. The brief's backstop or early refund cap was not needed for the grid; whether the beyond-year-30 refund failures need one is the author's.
3. The crash cases ran on the fixed path only, at x 10; the government rules on the fixed calm path only.
