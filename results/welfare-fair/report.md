# 429c: the taxpayer welfare comparison under equal robustness

**Source of every figure:** run 49755706624, brief 429c, commit d2b123d8 (`tables.md`, `chart.svg`, `flips.csv`, `checks.md`). Certainty-equivalent wealth against no tax over 30 years, bp; negative is a cost to the taxpayer. Every system raises the same expected present value of receipts.

## Question
Which tax costs a taxpayer least for the same revenue, when no system is assumed safer or longer-lived than another?

## Two risks, one rule for all
- **theta**, the price of market risk: one price for every system (not 281c's per-system price, which charges a system's market risk twice).
- **h**, the yearly chance that the rules end and the tax is gone, with nothing in its place. Rates are reset so expected receipts are unchanged.
- **Equal robustness:** theta 0 and h 0. No system is charged for either risk.

## Headline: theta 0, h 0
| system | a, model (0.476%) | a, council (0.764%) | b, model (0.476%) | b, council (1.194%) |
|---|---|---|---|---|
| Progressive WDT | -775 | -1394 | -839 | -2495 |
| Flat WDT | -900 | -1587 | -1012 | -2913 |
| Flat WDT, refunds capped | -1000 | -1704 | -1058 | -2980 |
| Capital gains, realised in year 30 | -767 | -1241 | -745 | -1814 |
| Capital gains, 10% a year, forgiven at death | -990 | -1663 | -1030 | -2819 |
| Income tax, losses carried forward | -1022 | -1729 | -1076 | -3000 |
| Consumption tax | -1038 | -1605 | -909 | -2087 |
| Stock wealth tax | -1411 | -2276 | -1402 | -3592 |

Columns are run 10's situations (a: 1.1% growth, b: 2.1%) at the model's revenue level and the council scenario's. The percentage is receipts as a share of the taxpayer's wealth a year.

- **Unchanged in all four:** each WDT version costs less than either income tax and than the stock wealth tax. For the capped version the margin over the income tax with loss carry-forward is only 18 to 25 bp.
- **No WDT version is cheapest of all.** Capital gains taxed in full at year 30 is first in all four. That is not UK law, which forgives gains at death.
- **With the death-uplift version in its place** (the nine systems of the second chart set), the progressive WDT is cheapest in three cases and the consumption tax in b, council. The flat WDT is second in a, fourth in b.

## Across theta and h (`chart.svg`)
| flat WDT against | theta at which it stops being cheaper (h 0) | same h for both (theta 0) |
|---|---|---|
| Income tax, losses carried forward | 0.50, 0.41, 0.40, 0.32 | cheaper throughout |
| Stock wealth tax | 0.52, 0.42, 0.37, 0.25 | cheaper throughout |
| Consumption tax | 0.29, 0.03, never cheaper, never cheaper | a: cheaper throughout; b: dearer until h 4.4% and 3.7% |
| Capital gains, year 30 | never cheaper | dearer (a, model: only up to h 4.2%) |

Lists run: a model, a council, b model, b council. The h grid ends at 5%.

- **An equal hazard changes little** for taxes collected yearly. It raises the cost of late collection: at h 5% the consumption tax in a, model goes from -1038 to -1673, the flat WDT from -900 to -1122.
- **A hazard on the WDT alone:** against an income tax (loss carry-forward) that never ends, the flat WDT stays cheaper up to a yearly hazard of 3.0%, 1.5%, 1.3% and 0.33%.
- **A price on market risk moves more than the hazard does.** From theta 0.6 up the flat WDT is cheaper than neither the income taxes nor the stock tax in any case at h 0.

## If receipts are valued at the fund's return
With the state's receipts valued at 4.74% or 5.5% instead of 1%, the three WDT versions are the three cheapest systems in all four cases: late taxes need much higher rates (year-30 capital gains in a, model: -767 to -1308; flat WDT: -900 to -887). **Not a headline:** it treats a fund return above the taxpayer's own expected return (3.1% to 4.1%) as certain.

## What the result depends on
- **Theta 0 is not neutral.** It lets a tax pass risk to the state free, which the flat WDT does more than most. With a 15% return sd instead of 8.22% the flat WDT gains (+401, 259c).
- **No tested version is the design itself:** the progressive schedule with capped refunds is not modelled together.
- **The hazard measures repeal as the taxpayer feels it.** Ending a tax is partly a relief, so it does not price the state's loss of a revenue source.
- **One holder, one asset,** no portfolio choice, no consumption before year 30, no thresholds except in the progressive version.
- **Revenue levels:** 0.764% and 1.194% predate the 389c rebase and run 10. The 31.5% of GDP figure does not enter.

The rules, assumptions and paper figures checked: `findings-s1.md`.
