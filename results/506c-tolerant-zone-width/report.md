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

## S2: what moves the edges

Runs 51842152833 (24 cells) and 51910975939 (the three combinations), rows `zone.csv`, full tables `tables.md` (both openings, both scenarios, ε 1, 2 and 5%, pounds of room, receipts, largest gain). One seed, 200 paths. The control equals 478c's zone exactly. Model results, not forecasts.

### Edges at ε 1%, central a (central b is close unless said)

"Loses at 0.8" is the grandfathered holder's fall in wealth at death from declaring 0.8: the penalty. "Gain" is the largest over every declaration on the grid.

| change | grandfathered | honest opening | loses at 0.8 | gain: grandfathered / honest | verdict |
|---|---|---|---|---|---|
| control (end point) | 0.984 to 1.017 | 0.972 to 1.067 | 12.2% | 29% / 4% | |
| area rule | 0.982 to 1.019 | 0.967 to 1.079 | 10.9% | 27% / 8% | slightly wider by a **weaker penalty**; honest-opening gain up |
| D auctions 20% a year | 0.981 to 1.022 | 0.951 to 1.390 | 10.8% | 23% / 1% | wider above with smaller gains; **weaker penalty below** |
| area + D20 | 0.979 to 1.025 | 0.947 to 1.414 | 9.6% | 21% / 0.5% | the same, a little more |
| area + units + D20 | 0.980 to 1.023 | 0.946 to 1.391 | 10.0% | 23% / 0.5% | the same |
| Route D on reset only | 0.921 to 1.092 | 0.864 to 1.532 | 2.5% | 9% / 7% | **much weaker penalty; opens a gain for declaring low** |
| area + reset | 0.916 to 1.101 | 0.748 to 1.585 | 2.4% | 4% / 3% | the same |
| reset every 5 years / on a fall | 0.92 to 1.05 / 0.96 to 1.01 | much wider | 1.7% / 3.3% | 4% / 2% and 11% / 6% | the same |
| register asset mix | 0.981 to 1.020 | 0.966 to 1.083 | 10.7% | 27% / 3% | weaker penalty |
| threshold doubled | 0.982 to 1.019 | 0.970 to 1.059 | 10.9% | 27% / 7% | weaker penalty |
| all wealth self-declared | 0.986 to 1.014 | 0.977 to 1.080 | 14.9% | 33% / 4% | narrower below |
| no checks, or no D auctions | 0.985 to 1.015 | 0.978 to 1.046 | 13.6% | 28% / 18-20% | narrower; **gain opens** |
| floor, fund return, first-year-only misdeclaration, C check rate, verification at death, curve at equal revenue | within 0.003 of control | lower edge within 0.005; upper moves by up to 0.1 | | | no real change to the grandfathered zone |

### What it means
- **No lever tried widens the grandfathered zone much as pure error tolerance.** Outside Route D resets, the range stays about 0.98 to 1.02: on GBP 100m, about GBP 1.5m to 2.5m either side.
- **Where it does widen a little, the cost of declaring low falls with it.**
- **Route D resets widen it several times over, at the price of the penalty.** The declared value of a D asset then matters only for the basis at entry and for the other routes. The model also takes every reset value as true, so part of the width is built in.
- **More D auctions are the one change that lowers the largest gain without opening another.** A basis declared high at entry still gains over 20%.
- **Receipts hardly move with the declaration:** present value across alpha 0.95 to 1.05 is within 0.1% of honest in every cell. Levels differ between rules (`tables.md`).

### Not covered
- **Assessment windows:** in this model they change when cash is paid, not the holder's wealth, so they cannot move the zone.
- **Lifetime refund cap:** the model has no such setting.
- **Route C auction:** stood in for by the C check rate.
- **Discount rate:** changes receipts' present value only, not the edges.
- Under resets every 5 years some rich lines end with nothing (3.7% of death cases, central a); those are left out of that cell's ratio (`excluded_share`).
- Fund units held at death are added to the estate by the driver; the model's own death wealth omits them (`project/brief-suggestions.md`).
