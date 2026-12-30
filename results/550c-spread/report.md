# 550c: what one outcome per group hides

Second pass: run 52744531653 (brief 550c, commit 7d0e8a35), artifact sha256 84dc81a7f8aba07e2182e586974789f95d0b9732ed04eae79e504b504f1ab1d8. It reruns the S2 arms (run 52605747284, commit 31b17fa7) beside new arms at equal total wealth. Method and spread sources: `plan.md`. Every cell: `tables.md`, `cells.csv`.

## Recommendation
- **Do not build a spread of returns into the main model for receipts.** At equal total wealth the representative's net receipts in years 1 to 30 are low by 3 to 18% across the sourced lasting spreads (8 to 12% at the central 5.5 points). State this as a limitation; its direction is that the model collects too little, not too much.
- **This replaces the S2 recommendation** (a lever, off by default). S2's factor of 1.3 to 4 was mostly extra wealth: with equal mean yearly returns, lasting differences compound and the group grows richer than its representative.
- **Do not use the representative for refunds lost to the caps or for late liens and unpaid balances.** There the spread matters more at equal wealth, not less. A side study like this one is enough until a claim rests on those figures.

## Equal total wealth
In each year, death phase and market path, each line's return is lowered until the households' mean untaxed wealth equals the untaxed representative's (checked to 1e-6 in the run). Taxed wealth then differs only through tax.

## Net receipts, years 1 to 30
Ratio to the representative: at equal wealth, with the S2 figure (equal mean return) in brackets.

| spread (SD, points) | end-point, fixed | end-point, market | area, fixed | area, market |
|---|---|---|---|---|
| representative, GBP bn a year | 97.1 | 110.6 | 83.4 | 96.1 |
| persistent 3.0 | x1.03 (x1.32) | x1.03 (x1.29) | x1.04 (x1.34) | x1.03 (x1.32) |
| persistent 5.5 | x1.11 (x2.40) | x1.09 (x2.28) | x1.12 (x2.52) | x1.10 (x2.39) |
| persistent 7.0 | x1.16 (x3.79) | x1.12 (x3.52) | x1.18 (x4.09) | x1.14 (x3.78) |
| heir keeps the draw, 5.5 | x1.11 (x2.70) | x1.08 (x2.48) | x1.12 (x2.94) | x1.10 (x2.67) |
| yearly 4 (no source) | x1.01 (x1.01) | x1.01 (x1.02) | x1.01 (x1.01) | x1.01 (x1.02) |
| yearly 8 (no source) | x1.06 (x1.06) | x1.05 (x1.07) | x1.06 (x1.05) | x1.05 (x1.07) |
| yearly 12 (no source) | x1.13 (x1.12) | x1.11 (x1.14) | x1.12 (x1.11) | x1.10 (x1.14) |

## Total wealth
GBP bn at the end of years 30 and 100, end-point, fixed gains (every arm and backdrop: `tables.md`, columns `wealth` taxed and `wealth_free` untaxed).

| spread | untaxed, 30 | taxed, 30 | untaxed, 100 | taxed, 100 |
|---|---|---|---|---|
| representative | 23,316 | 19,820 | 86,904 | 64,846 |
| persistent 3.0 | 27,533 | 21,732 | 186,222 | 81,180 |
| persistent 3.0, equal wealth | 23,316 | 19,283 | 86,904 | 60,191 |
| persistent 5.5 | 42,538 | 26,886 | 1,882,395 | 120,979 |
| persistent 5.5, equal wealth | 23,316 | 18,121 | 86,904 | 54,263 |
| persistent 7.0 | 64,237 | 32,163 | 12,014,440 | 158,836 |
| persistent 7.0, equal wealth | 23,316 | 17,231 | 86,904 | 52,195 |
| dynasty 5.5 | 53,405 | 30,293 | 776,128,404 | 430,421 |
| dynasty 5.5, equal wealth | 23,316 | 17,595 | 86,904 | 46,888 |
| yearly 8.0 | 23,262 | 19,558 | 87,831 | 63,993 |
| yearly 8.0, equal wealth | 23,316 | 19,592 | 86,904 | 63,658 |

## By group, years 1 to 30, end-point
Each cell: representative / persistent 5.5 at equal wealth / persistent 5.5 as S2.

| measure | D1-D5 | D6-D9 | D10 | rich list | all |
|---|---|---|---|---|---|
| net receipts, bn a year, fixed | 0.70 / 2.6 / 8.9 | 23 / 32 / 84 | 51 / 54 / 111 | 22 / 19 / 29 | 97 / 108 / 233 |
| net receipts, bn a year, market | 1.5 / 3.1 / 9.8 | 28 / 38 / 92 | 58 / 60 / 120 | 23 / 20 / 30 | 111 / 120 / 252 |
| refunds lost to the caps, bn over 30 years, fixed | 0 / 0 / 0 | 0 / 23 / 14 | 0 / 198 / 121 | 0 / 169 / 99 | 0 / 390 / 235 |
| refunds lost to the caps, bn over 30 years, market | 0 / 0 / 0 | 6.6 / 31 / 24 | 25 / 200 / 136 | 5.5 / 165 / 101 | 37 / 395 / 260 |

- At equal wealth the extra receipts come mostly from D1 to D9; the rich list pays less than its representative.
- Refunds lost to the caps rise to about ten times the representative's on market paths (37 to 395 bn): more households have a low return and too little paid tax to refund from.

## Years 31 to 100
- **Net receipts at equal wealth** are x0.91 to x1.14 of the representative across the sourced spreads, and x0.72 to x0.77 where the heir keeps the whole draw (an upper bound, no source).
- **Convergence:** with persistent spread on fixed gains, doubling the households still moves the figure (end-point 133 to 115 bn a year). Read the range, not the decimals. Years 1 to 30 move by under 0.1%.
- **Liens and unpaid balances** (end-point, market): line-years with a lien go from 1.5% (representative) to 9.4% (persistent 5.5) and 12.8% (7.0); bills above net financial assets from 0.04% to 0.18% and 0.22%; unpaid at year 100 from about 2,000 bn to 3,900 and 4,300 bn. The representative's own unpaid Route D balance is logged in `project/brief-suggestions.md`.
- In years 1 to 30 these remain small: liens under 0.2% of line-years, unpaid under 3 bn.

## Zero spread
The driver with no spread equals the model's own walk: array for array with fixed gains, to 1e-12 on market paths. Checked at the start of the run.

## Run-time cost of building it in
The S2 study took 13 minutes, the second pass about 55. In the main model each household type multiplies the line axis, so cost and memory would grow about in proportion (an estimate, not measured on a fund cell, which is about 300 s and 7 GB today). Few types under-state the effect, because the top draws are missing (S2 arms, equal mean return; end-point, fixed, years 1 to 30, net receipts as a share of the 1,000-household figure; session check):

| households per line | SD 3.0 | SD 5.5 | SD 7.0 |
|---|---|---|---|
| 5 | 92% | 74% | 63% |
| 10 | 97% | 87% | 80% |
| 20 | 97% | 88% | 82% |
| 50 | 99% | 96% | 94% |

A lever would want uneven quantiles (more in the top tail) to do better with about 10 types. That has not been tried.

## Limits
- Equal wealth is one way to hold the total fixed: the same cut to every household's return in a line, year by year.
- A yearly spread alone raises gross receipts and refunds together (end-point, fixed, 8 points: refunds 0 to 24 bn a year in years 1 to 30) while net receipts move by 5 to 6%.
- Within a group every household opens with the same wealth. A real group also differs in wealth, which would matter for payer shares near the threshold.
- Returns are independent of wealth; the sources say they rise with it.
- No behaviour. Pension returns are not spread.
- "Bill above net financial assets" is net of debt, not cash.
- Today's lever defaults (no threshold floor, annual Route D, refunds as today). Entry 4%, ceiling 90%, k 1, threshold half the median house price.
- The yearly spreads have no source.
- The bill is the tax taken at the assessment; the assessed tax gives the same shares (checked at 100 households).
- Doubling the households moves years 1 to 30 receipts at equal wealth by under 0.1% (persistent 5.5 and yearly 8, the two arms tried).
