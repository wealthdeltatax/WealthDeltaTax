# 426c S3 amended: the diagnostic table and the two commitment bases

Run 49782446157 (commit 259126df; 798 runs = 14 cells x 19 settings x 3 seeds, 500 paths, 300 years, seeds 20261118 to 20). Settings: unconstrained; `as_built` at (1-in-20, 1y, 0.5) and (1-in-200, 5y, 1.0); `full` and `incremental` x {1-in-20, 1-in-200} x {1y, 5y} x {0.5, 1.0}. Tables: `tables_sweep.md` (outcomes, diagnostics, fund against a and T0); the first S3's tables are in `tables_sweep_first.md`. Not widened: no backstop or gate arm (431c).

## Which promise the rule fails
**The replacement promise, not the refund promise.** In all 798 runs no path has an unpaid refund or an unpaid cost after S and L (0.0% of paths, every arm, every cell). L backstops S for 0.03 to 0.65 years on average (unconstrained 0.08 to 0.65). The fund holds at least the accrued provisions a in 99.8% or more of path-years in every arm and decade. What fails is the replacement: political ever-breached is 99.4 to 100% of paths for `as_built` and `incremental` (every one of the 140 cell-setting means is 99.9 to 100%), and 19.5 to 100% for `full`, against at most 0.6% unconstrained.

Caveat on the refund side: the fund is below the joint-stress requirement T0 in many path-years in the 1-in-200, 5-year arms (fund at or above T0 in 72 to 99.6% of path-years in decade 2, 37 to 88% in decade 10 for `as_built` and `incremental`; `full` 60 to 99%), yet no refund went unpaid in these 500-path draws. T0 is a tail requirement, so a shortfall against it is not an observed failure; it is the margin the rule leaves.

## Result by basis
| | breach | fund at year 100 (median, % GDP) | nine, median years (arm medians) | binding term |
|---|---|---|---|---|
| unconstrained | 0 to 0.6% | 218 to 3,494 | 92 to 222 | none |
| `as_built` | 99.9 to 100% | 23 to 95 (11% of unconstrained) | 42 to 98 | c in decade 1, then c or d |
| `incremental` | 100% in all 112 | 23 to 97 (12%) | 41 to 98 | c in decade 1, then c 60 / d 40 |
| `full` | 19.5 to 100%, median 83 to 95% by setting; none at or under 5% | 37 to 203 (32%; 2 to 78% by cell) | 28 to 84 (arm medians 38 to 64) | d in every decade (90 to 100% of T) |

- **Breach at or under 5%: no setting of the 16 rule arms, no cell.** `full` is best and falls with speed (a, 1-in-20 1y 0.5: 100% at x 5, 79% at x 20, 41% at x 70; b stays 91 to 100%), but it does not reach 5%.
- **Range of fund sizes with breach at or under 5%: none exists.**
- **The nine** come sooner than unconstrained in every rule arm (by 20 to 180 years), and `full` sooner than the others. The share that never reaches the nine falls (full 0 to 24%, median 0.2 to 0.6%; unconstrained median 25%). This is reached with the replacement not raised in most path-years (political annual 17 to 44% of path-years in cell a x 5), so it is not a success; I have not traced why the nine come sooner with a smaller fund (the first S3 showed the same).
- **Skipped reversal years**: 0.1 to 12% of years (median 1%).

## Predictions against the result
| # | prediction | result |
|---|---|---|
| 7 | `as_built` fails the political promise, not refunds; refunds unpaid under 5%; L backstop at most 5 years; fund at least T0 in 95% of path-years from decade 2; political ever at least 99% | held except T0: refunds unpaid 0%, backstop at most 0.65 years, political 99.9 to 100%. T0: failed for the 1-in-200 5y arms (72% at the lowest in decade 2) |
| 8 | `full` is nearly inert (within 15% of the unconstrained fund at x 20 to x 70; breach within 1 point) | **failed.** The fund is 2 to 78% of the unconstrained one (median 32%) and breach 19.5 to 100%. I took the commitment base as several times GDP to tens; the fund follows T at 0.4 to 2 times GDP, with d 90 to 100% of T. I have not traced why the base is that small |
| 9 | `incremental` is in between: fund 1 to 5 times GDP, breach at most 5% at share 1 | **failed.** Fund 23 to 97% of GDP and breach 100%, the same as `as_built` (within 3 points of fund and 5 years of the nine in every pair) |
| 10 | c in decade 1, d from decade 2 for `full` and `incremental` | `incremental` held (c in decade 1; later c 60%, d 40%); `full` failed (d binds in decade 1, as it is counted from launch); a and b never bind |
| 11 | if `incremental` at share 1 breaches above 5%, the guard is too weak | **true**: it breaches in every cell. The guard keeps one step's commitment; the shortfall is the schedule's, so it frees almost everything |

## Reading
- The first S3 reading holds for `as_built` and `incremental`: a rule that sizes the fund by the commitment already built releases the early surplus and cannot rebuild it. Guarding one step does not change that.
- Counting the whole schedule from launch (`full`) cuts breach from 100% to 20 to 100% and keeps the fund at 0.4 to 2 times GDP, but never to the 5% line. It also leaves the fund at 2 to 78% of the unconstrained council's, so the unconstrained council is the only arm here with breach near 0.
- The sizing terms (confidence, horizon, share) move the result by little: in `full` 1-in-200, 5y, share 1.0 is best (breach 19.5% at the lowest) and 1-in-20, 1y, share 0.5 worst.
- This is a diagnosis of this rule, not a verdict on actuarial sizing, and not on who bears each risk (431c).

## Open
- Why `full`'s T is about 1 times GDP (my base estimate was far larger): the terms by decade are in the run's records; worth a look before 431c reuses the commitment.
- The nine arriving sooner while breach is near 100% is unexplained.
