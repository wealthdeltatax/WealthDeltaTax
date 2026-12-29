# 550c: what one outcome per group hides

Run 52605747284 (brief 550c, commit 31b17fa7), artifact sha256 fc613443024ff715f67db26b34a7b2163470b03193110a4cf0f29cebf81543ef. Method and spread sources: `plan.md`. Every cell: `tables.md`, `cells.csv`.

## Recommendation
- **Lasting differences: build them in, as a scenario lever, off by default.** The single representative understates net receipts in years 1 to 30 by a factor of 1.3 to 4 across the sourced spreads. That is too large to ignore.
- **Keep the central figure as it is for now.** The size of the gap rests on Norwegian spreads, a normal tail, returns independent of wealth and nobody changing behaviour under a 90% ceiling.
- **Yearly luck alone: not needed for receipts** (net up 1 to 14%). It does matter for gross refunds (below).

## Zero spread
The driver with no spread equals the model's own walk: array for array with fixed gains, to 1e-12 on market paths. Checked at the start of the run.

## Net receipts, years 1 to 30
GBP bn a year; ratio to the representative.

| spread (SD, points) | end-point, fixed | end-point, market | area, fixed | area, market |
|---|---|---|---|---|
| representative | 97.1 | 110.6 | 83.4 | 96.1 |
| persistent 3.0 | x1.32 | x1.29 | x1.34 | x1.32 |
| persistent 5.5 | x2.40 | x2.28 | x2.52 | x2.39 |
| persistent 7.0 | x3.79 | x3.52 | x4.09 | x3.78 |
| heir keeps the draw, 5.5 | x2.70 | x2.48 | x2.94 | x2.67 |
| yearly 4 (no source) | x1.01 | x1.02 | x1.01 | x1.02 |
| yearly 8 (no source) | x1.06 | x1.07 | x1.05 | x1.07 |
| yearly 12 (no source) | x1.12 | x1.14 | x1.11 | x1.14 |

## By group, years 1 to 30, end-point
Each cell: representative / persistent 5.5 / yearly 8.

Fixed gains:

| measure | D1-D5 | D6-D9 | D10 | rich list | all |
|---|---|---|---|---|---|
| net receipts, bn a year | 0.70 / 8.9 / 0.96 | 23 / 84 / 25 | 51 / 111 / 54 | 22 / 29 / 23 | 97 / 233 / 103 |
| refunds, bn a year | 0 / 0.03 / 0.10 | 0 / 0.6 / 4.7 | 0 / 1.4 / 14 | 0 / 0.3 / 5.2 | 0 / 2.3 / 24 |
| refunds lost to the caps, bn over 30 years | 0 / 0 / 0 | 0 / 14 / 12 | 0 / 121 / 91 | 0 / 99 / 69 | 0 / 235 / 173 |
| payer share, % of adults | 8 / 12 / 7 | 100 / 92 / 98 | 100 / 100 / 100 | 100 / 100 / 100 | 54 / 53 / 53 |
| adult-years with a bill, % | 8 / 12 / 6 | 100 / 79 / 67 | 100 / 76 / 64 | 100 / 59 / 57 | 54 / 45 / 36 |

Market paths:

| measure | D1-D5 | D6-D9 | D10 | rich list | all |
|---|---|---|---|---|---|
| net receipts, bn a year | 1.5 / 9.8 / 1.8 | 28 / 92 / 31 | 58 / 120 / 62 | 23 / 30 / 23 | 111 / 252 / 118 |
| refunds, bn a year | 0.14 / 0.15 / 0.24 | 4.2 / 3.5 / 7.2 | 6.9 / 5.5 / 16 | 1.0 / 0.7 / 5.0 | 12 / 10 / 28 |
| refunds lost to the caps, bn over 30 years | 0 / 0 / 0 | 6.6 / 24 / 21 | 25 / 136 / 115 | 5.5 / 101 / 78 | 37 / 260 / 214 |
| payer share, % of adults | 9 / 14 / 10 | 99 / 91 / 95 | 100 / 100 / 100 | 100 / 100 / 100 | 54 / 53 / 53 |

- **Receipts** rise most in D6 to D9 and D10, in money. A household that draws a high return compounds for decades and reaches higher rates.
- **Refunds and caps.** Households that draw low returns, or a bad early year, have paid too little to be refunded. Refunds lost to the caps rise from 37 to about 210 to 260 bn on market paths.
- **Yearly luck** raises gross refunds (from 0 to 24 bn a year with fixed gains, 12 to 28 on market paths) while net receipts hardly move. These refunds are spread evenly over time, unlike a market crash.
- **Bill payment.** In years 1 to 30, liens, unpaid bills and bills above net financial assets are about zero with and without spread (under 0.05% of line-years; unpaid under GBP 1bn).

The area rule's group figures are in `tables.md`.

## Years 31 to 100: do not quote the levels
With persistent spread the means are set by the few highest draws: receipts reach thousands of bn a year, and on market paths doubling the households moves them from 3,112 to 1,724. Nothing in the model slows a high-return household but the tax. The yearly arms are stable: net receipts within about 15% of the representative.

On market paths the liens and bill payment do differ here: line-years with a lien go from 1.5% to 3.6% (persistent 5.5, end-point) and bills above net financial assets from 0.04% to 0.09%.

**Seen in passing:** the representative itself, on market paths in years 31 to 100, ends with about 2,000 bn of `unpaid_D` (the Route D balance that the units cannot cover; `unpaid_B` is zero; session check, end-point). The spread does not cause it. Logged in `project/brief-suggestions.md`.

## Run-time cost of building it in
The full study took 13 minutes. In the main model each household type multiplies the line axis, so cost and memory would grow about in proportion (an estimate, not measured on a fund cell, which is about 300 s and 7 GB today). Few types under-state the effect, because the top draws are missing (end-point, fixed, years 1 to 30, net receipts as a share of the 1,000-household figure; session check):

| households per line | SD 3.0 | SD 5.5 | SD 7.0 |
|---|---|---|---|
| 5 | 92% | 74% | 63% |
| 10 | 97% | 87% | 80% |
| 20 | 97% | 88% | 82% |
| 50 | 99% | 96% | 94% |

A lever would want uneven quantiles (more in the top tail) to do better with about 10 types. That has not been tried.

## Limits
- Within a group every household opens with the same wealth. A real group also differs in wealth, which would matter for payer shares near the threshold.
- Returns are independent of wealth; the sources say they rise with it.
- No behaviour. Pension returns are not spread.
- "Bill above net financial assets" is net of debt, not cash.
- Today's lever defaults (no threshold floor, annual Route D, refunds as today). Entry 4%, ceiling 90%, k 1, threshold half the median house price.
- The yearly spreads have no source.
- The bill is the tax taken at the assessment; the assessed tax gives the same shares (checked at 100 households).
- Doubling the households moves years 1 to 30 receipts by under 2% (persistent 5.5 and yearly 8, the two arms tried).
