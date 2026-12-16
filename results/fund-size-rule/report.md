# 426c S1: where the fund's size comes from, against four actuarial terms

Run 49708440342 (commit 5e6a8030, 1,000 paths, 105 years, seed 20261118; all 16 cells pass: S_short + L = the fund, and a + b + c + share x d = T on every path to 1e-9). Tables: `tables.md` (all confidences and horizons), `terms.csv` in the artifact. Terms and constants: `model-specs/fund-size-rule.md`. Analysis only: no default, lever or number of the model moved.

## Early check
The brief's fund of "18 to 31 times GDP in the council cells at x 20 to x 70" is the **unreactive** council at x 10 (401c, 398c), not the proactive council of run 9 at x 20 to x 70. Both are here, with no fund cap and the rule off:

| cell, year 100 | fund P50 (% GDP) | mean | P90 |
|---|---|---|---|
| unreactive council, x 10, situation a | 1,820 | 3,438 | 7,757 |
| unreactive council, x 10, situation b | 3,156 | 5,176 | 11,140 |
| proactive council (run 9), x 5, a / b | 2,153 / 3,687 | 3,846 / 5,815 | 8,505 / 12,147 |
| proactive council, x 20 to x 70, a | 234 to 659 | 841 to 2,111 | 973 to 5,149 |
| proactive council, x 20 to x 70, b | 403 to 1,314 | 995 to 3,233 | 1,866 to 7,949 |

The unreactive cell reproduces 401c's 18 and 31 times GDP (1,810% and 3,140%). The proactive council spends the fund: at x 20 to x 70 its year-100 median is 2.3 to 13 times GDP; only x 5 stays at 21 and 37 times. The 409c S1 tables stop at year 50, so they cannot show year 100. The cells carry no `fund_cap` (read from the cell).

## The four terms (% of GDP, median over paths, proactive council, confidence 1-in-20, horizon 1 year)
| situation, x, year | fund P50 | S* + L* | a | b | d (full commitment) | T at share 0 | 0.5 | 1 |
|---|---|---|---|---|---|---|---|---|
| a, 20, year 20 | 133 | 39 | 0.0 | 0.6 | 0 | 5 | 5 | 5 |
| a, 20, year 50 | 385 | 43 | 0.0 | 1.8 | 73 | 7 | 47 | 87 |
| a, 20, year 100 | 659 | 90 | 0.0 | 3.0 | 422 | 7 | 234 | 461 |
| a, 70, year 100 | 247 | 60 | 0.0 | 1.7 | 195 | 5 | 110 | 216 |
| b, 20, year 100 | 1,314 | 158 | 0.0 | 4.4 | 524 | 9 | 300 | 580 |
| b, 70, year 100 | 403 | 145 | 0.0 | 2.6 | 348 | 7 | 195 | 383 |

- **a, the accrued refund provisions** are 0 at the median (the model settles refunds in the year; a is the unpaid carried plus half a year of claims, and claims are small).
- **b, 12-month liquidity** is 0.5 to 10% of GDP. The fund is 100 to 1,000 times it.
- **c, joint-stress capital**: the 1-in-20 one-year loss share is 0.07 to 0.09 and the claims shock 1.6 to 4.5% of GDP; at 1-in-200 over 5 years the loss is 0.28 to 0.33 and the shock 11 to 36% of GDP. At share 0 the target is mostly c: 5 to 10% (1-in-20, 1 year), 17 to 70% (1-in-200, 5 years).
- **d, the replacement commitment** is zero before the council has replaced anything (year 20) and 73 to 524% of GDP by years 50 to 100 at x 20 to x 70; at x 5 the council has replaced little (d is 0 to year 100).

## Which one the unconstrained fund exceeds, and by how much
- It exceeds **a, b and the stress capital at share 0 in every cell and decade**: the median fund is 29 to 143 times the 1-in-20, one-year T at share 0 (years 50 and 100, x 20 to x 70, both situations).
- With the commitment at half (`commit_share` 0.5) and 1-in-20, 1 year: the median fund is 1.8 to 8.1 times T at x 20 to x 70 in years 50 to 100 and 79 to 99% of paths hold more than T; at x 5 it is 36 to 147 times (the council has not drawn).
- At the most demanding setting shown (1-in-200, 5 years) the median fund is 1.1 to 3.7 times T at share 0.5 (0.6 to 2.5 at share 1) in the x 20 to x 70 cells in years 50 to 100, with 55 to 96% of paths above T at share 0.5 and 30 to 85% at share 1: the rule would still release on most paths at share 0.5, and on well under half of the x 40 to x 70 paths at share 1 in the tail.
- By decade the binding term is **c (the stress capital) in the first decades** (a and b are under 3% of GDP; d is 0 until the council replaces), and **d (the commitment) from about year 50** whenever `commit_share` is above 0.2 or so. a and b never bind.
- The fund also keeps S* + L* (32 to 158% of GDP): the rule releases L only above L*, so T below that is not reachable.

## Notes and limits
- The model settles refunds in the year, so a is small by construction; the half-year lag is an assumption, shown not tuned.
- The stress is the cross-path distribution of the draws (the hook cannot see a path's own future). The loss share at 1-in-200 over 5 years is cut at 0.9 (not reached).
- Confidence is a council decision; none is chosen here. The sweep (S3) waits for 425c to be merged.
