# 495c: the short reserve's return

Run 51431934772 (commit 440ccc4): 36 cells, one seed (20261118), 1,000 paths, all stepped, no unsettled path. Full table: `tables.md`. Model results under named scenarios, not forecasts.

`off`: S earns the fund's return. `flat`: S earns 1.46% real. `floor`: S earns the lower of the drawn return and 1.46%.

## Flat 1.46 against off

Three policies on W0-a, W0-b, W5 and X5:

| measure | change from off |
|---|---|
| median year all nine are retired | 3 to 7 years later |
| fund at year 100 | 4 to 19% smaller |
| paths short by over 0.5% of GDP | -0.2 to +1.0 points |
| paths unfinished at year 300 | -0.5 to +1.8 points |
| paths with an unpaid refund (tier 2) | none in either |
| coverage, year's D, at year 100 | -4.8 to +1.8 points (the large falls are Fast on W0-b) |
| coverage, year's D, at year 300 | 0.0 to -1.6 points |
| coverage, completed-plan D, at year 300 | -0.4 to -2.2 points |

A safe rate on S costs some return and therefore some time. It does not reduce short paths: the shortfall that is left does not come from S's losses, on this evidence.

## Floor against off

Worse on every cost: 5 to 16 years later, a smaller fund, up to 5.3 points more short paths (Fast on W0-b, 2.9 to 8.2), and tier 2 in 0.1 to 0.2% of paths on X5. Keeping S's losses and dropping its gains is a comparison case only.

## The policies

The band at 40 to 80 keeps short paths at 0.0 to 0.4% under all three returns, against 0.9 to 8.2% for Fast at the 10 to 30 band. The order of the three policies on retirement year and unfinished paths does not change with S's return.

## Limits

One seed, four scenarios. 1.46 is a scenario value, not a bill-rate series. The debt paydown and the architecture gate were off; what they do with the lever on is in `project/progress/495c.md`.
