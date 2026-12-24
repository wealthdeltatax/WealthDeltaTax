# 431c S3: predictions, written before the run

Code agent, 2026-12-16. Seen beforehand: the driver's smoke case (50 paths) and three full-size cells on seeds 20261118 and 20261125 (`current` and a gated arm at x 34 in a; `B_t100` at x 10 in a; `A_t100` at x 70 in b, crash A4). Those showed no Treasury draw and very large funds, so P1 and P3 are not blind.

| | Prediction | Wrong if |
|---|---|---|
| P1 | The fund pays every refund itself: no path draws on the backstop or leaves a refund unpaid in A, B, B0 and C, so B and B0 give A's results. | Any of those settings has a draw or an unpaid refund in years 1 to 100 in any cell. |
| P2 | The gate cuts the replacement shortfall: in every cell at tolerance 1.00, the share of paths with a gap year (years 1 to 100) under C is no higher than under `current`. | C is higher than `current` by more than 1 point in any cell. |
| P3 | The gate does not make the fund small: median fund at year 100 stays above 3 x GDP in every gated main setting, mean over cells. | Any is at or below 3 x GDP. |
| P4 | A stricter tolerance slows replacement: at x 34 and 70 the median year of the six is no earlier at 0.75 than at 1.00, and the share never reaching the nine is no lower. | Either moves the other way, mean over cells. |
| P5 | The ring-fence changes little: A and C differ by under 1 point in gap paths and under 5% in median fund at year 100. | Either difference is larger at any pace, mean over cells. |
| P6 | Retention matters more than architecture: the spread in the nine's never-share across m = 0, 0.25, 0.5 exceeds its spread across A, B, C. | It does not, on the no-shock cells. |
| P7 | Commitment at completion delays the six more than tolerance 0.75 does. | It does not, on the no-shock cells. |

The brief's falsifiers are read in S4: whether a fund-only arm meets both promises across the severe stresses at a plausible size, and whether any backstop claim is as implausible as the fund.
