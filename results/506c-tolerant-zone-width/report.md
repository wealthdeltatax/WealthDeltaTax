# 506c: what widens the tolerant zone for the wealthiest

## S1: what sets the edges

Run 51787236053, rows `split.csv`, driver `run.py`. Recommended policy, end-point rule, business mix, verification 5%, one seed, 200 paths, both central scenarios. All eight zone figures equal 478c's. Model results, not forecasts.

The change in a rich line's net wealth at death against honest declaration, in % of the honest figure, central a / b:

| part | grandfathered 0.95 | grandfathered 1.05 | honest opening 0.95 | honest opening 1.05 |
|---|---|---|---|---|
| **total** | -3.06 / -3.06 | +2.88 / +3.01 | -1.77 / -1.12 | +0.81 / +0.49 |
| Route D tax at the death auction | -5.18 / -5.18 | +4.89 / +5.10 | -3.15 / -2.12 | +1.41 / +0.90 |
| inheritance tax (offsets) | +2.04 / +2.03 | -1.92 / -2.00 | +1.15 / +0.75 | -0.54 / -0.33 |
| heir's tax, Route C | +0.42 / +0.44 | -0.38 / -0.42 | +0.11 / -0.06 | +0.16 / +0.25 |
| in-life tax, Route C | -0.35 / -0.29 | +0.31 / +0.29 | -0.11 / -0.03 | -0.09 / -0.08 |
| Route A and B, life and heir | +0.09 / +0.08 | -0.09 / -0.08 | -0.13 / -0.34 | -0.02 / -0.00 |
| compounding (the rest) | -0.09 / -0.13 | +0.08 / +0.13 | +0.37 / +0.68 | -0.12 / -0.25 |

Route C rows add the change in tax assessed and the change in units handed over at the declared price; `split.csv` keeps them apart.

- **The Route D auction at death sets both edges.** A basis declared low is corrected when the asset is auctioned, and the whole gap is taxed then. A basis declared high gets the difference back.
- **Inheritance tax absorbs about 40% of it.**
- **Everything in life is small**, under 0.4 point for the grandfathered holder. Refunds lost to the caps matter only through the flows above (`refunds_lost_more`).
- **The honest-opening zone is wider** because only the years after entry are misdeclared.

**Limits.** An accounting split up to the first death, not knock-out runs. The tax base and the rate read are one part. Verification has no flow of its own: its effect is inside the taxes it triggers.
