# 341c: what `line_anchor: external` does

**Setting.** S1 and S2 on the 268c council, household arm, fixed threshold, seed 20261118, 200 paths (S1: run 48396648072, commit 1bc837d1, first read 48396081960; the anchored walk: run 48484562285, commit 9f83b840). S3 on 299c's base cell as 336c (tranche levy at net 1% of GDP, fixed threshold GBP 150,000, cost rule own, no opening reserve, promise floor off), 1,000 paths x seeds 20261118, 20261125, 20261201, 300 years, 24 jobs: run 48484562285, commit 9f83b840, wall 281 s. Tables: `tables_decompose.md`, `tables_anchored.md`, `tables_study.md` (every printed sha256 verified). The lever: `model-specs/line-anchor.md`. Each cell below is the mean over the seeds of the median over paths. The pace x is the one solved for the arm as it is; it is NOT re-solved under `external` (below).

## Result
`external` removes the compounding: wealth over GDP at year 300 falls from 504 to 21 to 36 times (a) and from 5,019 to 148 to 297 times (b), and the receipts from 239% and 2,606% of GDP to 2.6 to 2.8% and 3.8 to 6.2%. It does so by slowing the nine and the payer share: the nine take 6 to 9 years longer in a and 33 to 59 longer in b, and never finish in 44 to 47% (a) and 9 to 24% (b) of the paths, against 26% and 0%. At the exact evidence rate (b) is still not a credible multiple at year 300; (a) with `cohort` is.

## S1. The gap, decomposed
The arm's aggregate wealth growth over 100 years, untaxed on the mean path, points a year (`tables_decompose.md`):

| | raw | a | b |
|---|---:|---:|---:|
| class returns, year-1 weights | 1.08 | 1.11 | 4.62 |
| drift of the class weights | 0.08 | -0.03 | 0.09 |
| saving (1% of income) | 0.14 | 0.09 | 0.05 |
| pension accrual (5%) | 0.65 | 0.41 | 0.22 |
| 255c reinvested yield | 0 | 1.74 | 0 |
| **aggregate** | 1.94 | 3.31 | 4.98 |
| over the index (1.57) | 0.37 | 1.74 | 3.41 |
| anchor over the index | 0 | 1.10 | 2.10 |
| **excess over the anchor** | 0.37 | 0.64 | 1.31 |

Which parts exceed the anchor. In a the class returns and the yield together (2.82 points a year over the 100 years, 3.50 by year 100) are already above the total anchor of 2.67 from about year 40; before it the saving and the accrual (0.95 points in year 1, 0.5 by year 100) are what exceed it. In b the class returns alone (4.7) exceed the total anchor of 3.67 from year 1, and the flows add 0.3 to 0.95 on top.

Do the situation definitions intend the arm's aggregate to equal the anchor? No. 255c (and 237c) calibrated them on the kernel's taxed run: the median over paths of the growth of payer wealth over GDP, years 1 to 10 against 91 to 100. That measure reads 1.05 (a) and 2.05 (b) in the kernel run, on the anchors (`tables_decompose.md`, last two tables). The untaxed aggregate is higher by the tax the run takes (0.50 and 1.19 points) and by path volatility (0.27 and 0.16: the mean path against the median path). So the 3.24% and 4.92% of 338c were never meant to equal 1.1 and 2.1 over the index; `external` changes what the anchor means: the evidence rate applies to wealth with no wealth levy, and the tax then comes on top. The author ruled it on 2026-12-09; the consequence is that the realised taxed payer growth is no longer the situation's 1.1 and 2.1 but 0.31 and 1.09 (`tables_anchored.md`).

## What the lever does
Before tax, in every year, the lines' aggregate growth at the scenario rates equals the index plus 1.1 (a) or 2.1 (b) points. The mean-path walk reads 1.10 and 2.10 (`tables_anchored.md`); the test pins 1e-9 a year on the real lines. It scales the saving and the accrual first and, only when those at zero still leave the arm above, every class gain together (255c's yield included). Flagged by situation, read from the arm's year-by-year table:
- **a:** the flows suffice to about year 40 (they are scaled to 81% in year 1, 71% in year 10, 42% in year 25 of what they were); after it the flows are 0 and the class gains are scaled to about 76% by year 100.
- **b:** the returns case from year 1: the flows are 0 and every class gain is scaled to about 79%.

D6 to D10a and the payer set. The factors are one pair for every line of a path in a year, so a line loses the same share of its flows and of its gains. The lowest lines lose most of their growth because their growth is mostly flow: D1 to D5 grow 2.2% (a) and 3.5% (b) a year over 100 years, against 3.75% and 5.33% as the arm has them; D6 to D9 grow 2.56% and 3.67% against 3.29% and 4.99%; D10a 2.96% and 3.66% against 3.39% and 4.87%. A line is therefore a payer later: the payer share in year 100 is 60% (a) and 80% (b), against 100% and 100%.

## S3. The study
Wealth over GDP (all lines, a multiple), receipts (gross, % of GDP, ten-year window), fund stock (% of GDP), by year (`tables_study.md`):

| situation, value | wealth y50 / 100 / 150 / 300 | receipts y50 / 100 / 150 / 300 | fund y300 |
|---|---|---|---:|
| a arm, persons (before) | 7.8 / 14.7 / 34.8 / 504 | 5.1 / 7.1 / 8.5 / 239 | 17,977 |
| a arm, cohort | 7.1 / 12.7 / 29.6 / 425 | 4.7 / 6.3 / 7.2 / 205 | 11,434 |
| a external, persons | 6.3 / 8.0 / 11.5 / 36 | 4.0 / 3.4 / 2.5 / 2.8 | 76 |
| a external, cohort | 5.7 / 6.5 / 8.3 / 21 | 3.4 / 2.9 / 2.3 / 2.6 | 47 |
| b arm, persons (before) | 16.7 / 42.2 / 143 / 5,019 | 17.9 / 23.1 / 22.8 / 2,606 | 344,726 |
| b arm, cohort | 15.2 / 35.9 / 118 / 4,030 | 16.5 / 20.5 / 20.9 / 2,076 | 234,278 |
| b external, persons | 9.3 / 15.6 / 27.4 / 297 | 7.5 / 12.6 / 19.6 / 3.8 | 1,959 |
| b external, cohort | 8.8 / 13.8 / 21.0 / 148 | 6.8 / 10.6 / 15.4 / 6.2 | 89 |

The headline (median year to replace, share of paths that never do, share of paths with a political failure, unpaid refund):

| | six | nine | political failure | unpaid refund | payer share y100 |
|---|---|---|---:|---:|---:|
| a arm, persons | 46.8 (0%) | 108.7 (26.3%) | 52.0% | 28.4% | 100% |
| a external, persons | 50.7 (0.8%) | 115.0 (43.5%) | 57.3% | 34.1% | 60% |
| a external, cohort | 52.3 (1.2%) | 117.7 (46.6%) | 60.0% | 36.9% | 60% |
| b arm, persons | 22.0 (0%) | 49.0 (0%) | 29.7% | 0.5% | 100% |
| b external, persons | 22.0 (0%) | 108.3 (8.8%) | 83.1% | 5.7% | 80% |
| b external, cohort | 23.0 (0%) | 81.7 (23.6%) | 86.5% | 18.0% | 80% |

Seed spread (max less min): the six 0 to 1 year; the nine in a 0 to 1 year, but in b `external` 10 years (persons) and 36 years (cohort), so the b nine is not settled by three seeds.

**Do the receipts and the fund stay at a credible multiple of GDP?** In a, yes with `external`: wealth over GDP at year 300 is 21 to 36 times (from 5 now), receipts 2.6 to 2.8% and the fund 47 to 76% of GDP. In b, no: 148 to 297 times, and the fund 89% (cohort) but 1,959% (persons). The cause is the rate itself: 2.1 points a year over the index compounds to about 540 times in 300 years untaxed, and the tax takes it down only to the 148 to 297 seen here. A bounded wealth to GDP ratio needs a mean reversion of wealth to GDP; the brief puts it out of scope and the author may ask for it.

## What this does not say
- A scenario, not a forecast: the anchor holds the aggregate at a rate for 300 years in both situations; the evidence supports no rate for that long.
- The pace x was solved for the arm as it is (268c, 299c). Under `external` the base is smaller and the headline moves (political failure 52% to 57 to 60% in a, 30% to 83 to 87% in b) partly because x is too high for it. A re-solved x is a separate run: brief suggestion in `project/brief-suggestions.md`.
- The anchor is read at the scenario rates, so the median untaxed path sits 0.18 (a) and 0.09 (b) points below the anchor (volatility) and the taxed run 0.62 and 0.95 below that. Anchoring the realised median of each path would remove the market risk; not done.
- An adverse scenario that fixes the class gains in a year is not anchored in that year; the ledger's class returns and the fund's safe return are not scaled.
- The `cohort` cap acts after the anchor and caps lines at the anchored aggregate.
- The 299c cell here and the 268c council in 338c differ (338c: nine median year 90 and 43.6% never in a, `persons`; here 108.7 and 26.3%), so these numbers are not 338c's.
- Per-job rows (`runs.jsonl`) are in the run's artifact (48484562285), not in the repo: the print step listed `tables.md` and `meta.json` only.

## For 288c (the description of the point)
The headline point's levers: `line_anchor: external` with `line_anchor_pct` 1.1 in (a) and 2.1 in (b), and `line_growth: cohort`; the old arm (`line_anchor: arm`, `line_growth: persons`) is the labelled row. Before the run, x must be re-solved under these two levers, since the study above used the pace solved for the arm. Each of the two values runs at about twice the household-year cost (one extra evaluation at the scenario rates), which the 10,000-path point carries.
