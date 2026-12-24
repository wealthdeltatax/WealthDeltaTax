# 391c: a fund-size cap as a council rule (0.5 to 5 x GDP, release `replace`)

Run 49031873345 (Actions, dispatch from `code/391-cap`, no `[run]`), driver `results/391c-fund-cap-council/run.py`: situations a and b, x 10 and 20, levy N1, 1,000 paths of seed 20261118, 300 years; each cell 12 settings (unreactive council and proactive council at 364c's base control, lag 1; cap none, 0.5, 1, 2, 3, 5 x GDP). Every row of a cell sees the same paths. Release of the excess: faster replacement (`replace`) only, by the author's ruling; the council's rules apply on top and a reversal year skips the release. Failure is read on 382c's three axes (shares of all paths; a breach is unmet replaced revenue above 0.01% of GDP; the 300-year horizon censors). Not a forecast; no cap is chosen. The data and per-cell tables are in `data/` (`tables_*.md` read each row against the uncapped row of its control and the unreactive baseline).

**Check:** the uncapped rows equal 364c's cells for the same paths in all eight comparisons (ever-breach 0.5 / 15.8, 0.2 / 60.5, 0 / 0.6, 0.5 / 41.7 % for proactive / unreactive in a x10, a x20, b x10, b x20; L at year 100 and the median six-finish year match to the printed digit). The identity of a cap above L with the cap off is a test (`tests/model/model_v3/test_fund_cap_gdp.py`).

## What it shows

1. **No cap helps the unreactive council; every cap breaks it.** At every cap from 0.5 to 5 x GDP, in both situations and both paces, 99.7 to 100% of unreactive paths breach, the 100-years-or-more persistence tier holds 80 to 100% of paths, and L at year 100 is a median of 0% of GDP (the fund is spent). The uncapped unreactive baseline breaches in 15.8% (a, x10), 60.5% (a, x20), 0.6% (b, x10) and 41.7% (b, x20) of paths. This is 361c's result for the L*-form (`results/361c-fund-cap-fix/report.md`) reproduced in GDP terms: the release buys cuts that cost the same amount every year for ever, so the stock is converted into a permanent revenue gap that the fund can no longer refill.
2. **The proactive council absorbs the cap at a price.** With it, a cap does not exhaust the fund (L settles near the cap in the median at year 100: 17.7 to 107% of GDP for caps of 0.5 to 5 in a x10, 28 to 157% in a x20), because a reversal gives the retired taxes back and skips the release (the release is skipped on 1.1 to 99.7% of paths, the small caps skipping most). But failure is still far above the uncapped proactive council, which breaches in 0.0 to 0.5% of paths in all four cells.
3. **How much failure depends on cap size and on the cell.** Ever-breach, proactive, by cap 0.5 / 1 / 2 / 3 / 5 x GDP: a x10 99.5 / 97.5 / 95.1 / 89.6 / 69.5%; a x20 96.7 / 87.6 / 42.9 / 13.8 / 2.7%; b x10 100 / 100 / 98.4 / 91.5 / 72.5%; b x20 100 / 98.7 / 62.8 / 25.2 / 6.1%. The persistence tier is mostly short here (the 100-years-or-more tier is 0 to 2.2% of paths, against 80 to 100% unreactive): the failures are short, repeated gaps in years the cap binds, not the slow permanent drain of the unreactive council. Severity is the weak point at small caps (gaps of 20% of GDP or more in 11 to 99% of paths at 0.5 and 1 x GDP).
4. **The only setting that keeps most of the uncapped council's benefit is a large cap at the faster pace:** a x20, proactive, 5 x GDP: ever-breach 2.7% (against 0.2% uncapped and 60.5% unreactive), severity 20+ in 0%, lowest runway under 5 years in 9.7% of paths, L at year 100 a median of 157% of GDP (against 600% uncapped), the six taxes retired by year 100 in 53.6% on average (against 82.3% uncapped). That is the price of the cap in this cell: about a third of the retirement given back, to hold L near 5 x GDP. At x10 the same cap breaches in 69.5% (a) and 72.5% (b), so the result does not carry across paces.
5. **The retired share falls with a cap.** At year 300 the six are retired in 78 to 100% of the taxes on average (uncapped proactive, the four cells) and 35 to 62% with a cap (proactive); the nine in 18 to 43% against 63 to 100% uncapped. The smaller the cap, the less is retired: the cap trades the 100% retirement the uncapped proactive council reaches for a smaller fund.
6. **How often the cap binds.** In every capped cell the cap binds in some years on 85.7 to 100% of paths (proactive; 71 to 100% unreactive) and in 1.0 to 12.2% of the started path-years; a council reversal skipped a release on 1 to 100% of proactive paths (the smaller the cap, the more often).

## What it does not show
One seed and 1,000 paths a cell (a 1% share is 10 paths); levy N1 and two paces only (the other levies and x 5 and 30 are not run); `replace` only; the proactive council at one setting (base control, lag 1), not tuned to the cap; the skip rule is the guru default, and a different rule for a reversal year (release anyway, or hold the council) is not tested. It does not say a cap is bad in general: it says that releasing the excess as extra replacement turns a stock into a permanent gap, and that only a large cap with the proactive council (a x20, 5 x GDP) stays near the uncapped failure rate. No threshold is chosen (OA-20261212-01: no universal size threshold).

## The cells

### Situation a, x 10

| control | cap x GDP | ever breach % | severity 20+ % | persistence 100+ yr % | runway <5 yr % | six retired y100 % | six y300 % | L y100 med % GDP | L y200 med | cap binds, % paths | release skipped, % paths |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proactive | none | 0.5 | 0.0 | 0.0 | 1.1 | 87.9 | 93.3 | 1782.2 | 16616.0 |  |  |
| proactive | 0.5 | 99.5 | 63.2 | 0.9 | 99.7 | 39.4 | 37.2 | 17.7 | 26.5 | 100.0 | 89.2 |
| proactive | 1 | 97.5 | 65.0 | 0.0 | 98.8 | 37.5 | 36.0 | 34.4 | 43.6 | 100.0 | 67.5 |
| proactive | 2 | 95.1 | 42.7 | 0.0 | 97.6 | 34.1 | 37.4 | 66.6 | 66.5 | 99.9 | 60.1 |
| proactive | 3 | 89.6 | 17.1 | 0.0 | 94.6 | 29.5 | 40.4 | 79.2 | 83.7 | 99.6 | 57.3 |
| proactive | 5 | 69.5 | 4.1 | 0.0 | 82.4 | 42.9 | 47.3 | 107.0 | 107.1 | 97.3 | 3.9 |
| unreactive | none | 15.8 | 6.7 | 9.0 | 15.8 | 88.0 | 99.8 | 1782.2 | 16616.0 |  |  |
| unreactive | 0.5 | 100.0 | 55.7 | 99.9 | 100.0 | 99.5 | 99.8 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 1 | 100.0 | 65.5 | 100.0 | 100.0 | 99.8 | 99.9 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 2 | 100.0 | 86.2 | 99.9 | 100.0 | 99.8 | 100.0 | 0.0 | 0.0 | 99.6 | 0.0 |
| unreactive | 3 | 100.0 | 94.4 | 99.9 | 100.0 | 99.4 | 99.9 | 0.0 | 0.0 | 98.9 | 0.0 |
| unreactive | 5 | 100.0 | 94.8 | 99.0 | 100.0 | 96.8 | 99.8 | 0.0 | 0.0 | 95.6 | 0.0 |

### Situation a, x 20

| control | cap x GDP | ever breach % | severity 20+ % | persistence 100+ yr % | runway <5 yr % | six retired y100 % | six y300 % | L y100 med % GDP | L y200 med | cap binds, % paths | release skipped, % paths |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proactive | none | 0.2 | 0.0 | 0.0 | 0.2 | 82.3 | 78.2 | 599.6 | 573.2 |  |  |
| proactive | 0.5 | 96.7 | 40.3 | 0.0 | 99.6 | 36.1 | 36.3 | 28.2 | 33.5 | 100.0 | 97.8 |
| proactive | 1 | 87.6 | 11.1 | 0.0 | 96.5 | 34.9 | 35.1 | 51.8 | 56.6 | 100.0 | 86.3 |
| proactive | 2 | 42.9 | 0.2 | 0.0 | 72.8 | 40.3 | 42.0 | 94.0 | 85.0 | 99.3 | 68.1 |
| proactive | 3 | 13.8 | 0.0 | 0.0 | 33.6 | 45.1 | 48.2 | 122.3 | 106.6 | 95.9 | 58.4 |
| proactive | 5 | 2.7 | 0.0 | 0.0 | 9.7 | 53.6 | 53.3 | 156.9 | 123.3 | 85.7 | 1.4 |
| unreactive | none | 60.5 | 34.2 | 56.9 | 60.5 | 99.6 | 99.9 | 590.8 | 0.0 |  |  |
| unreactive | 0.5 | 100.0 | 55.9 | 99.9 | 100.0 | 99.5 | 99.8 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 1 | 100.0 | 63.4 | 100.0 | 100.0 | 99.8 | 99.9 | 0.0 | 0.0 | 99.9 | 0.0 |
| unreactive | 2 | 100.0 | 87.0 | 100.0 | 100.0 | 99.8 | 99.9 | 0.0 | 0.0 | 96.3 | 0.0 |
| unreactive | 3 | 100.0 | 84.7 | 99.8 | 100.0 | 99.8 | 99.9 | 0.0 | 0.0 | 87.1 | 0.0 |
| unreactive | 5 | 100.0 | 77.9 | 99.4 | 100.0 | 99.6 | 99.9 | 0.0 | 0.0 | 71.2 | 0.0 |

### Situation b, x 10

| control | cap x GDP | ever breach % | severity 20+ % | persistence 100+ yr % | runway <5 yr % | six retired y100 % | six y300 % | L y100 med % GDP | L y200 med | cap binds, % paths | release skipped, % paths |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proactive | none | 0.0 | 0.0 | 0.0 | 0.4 | 99.9 | 100.0 | 3068.7 | 36116.0 |  |  |
| proactive | 0.5 | 100.0 | 99.0 | 2.2 | 100.0 | 64.6 | 46.3 | 6.4 | 28.8 | 100.0 | 96.4 |
| proactive | 1 | 100.0 | 92.7 | 0.0 | 100.0 | 62.6 | 46.2 | 30.9 | 46.7 | 100.0 | 81.1 |
| proactive | 2 | 98.4 | 55.8 | 0.0 | 99.9 | 63.6 | 46.5 | 84.6 | 83.0 | 100.0 | 64.1 |
| proactive | 3 | 91.5 | 24.0 | 0.0 | 99.6 | 61.1 | 49.1 | 150.1 | 122.4 | 100.0 | 45.6 |
| proactive | 5 | 72.5 | 7.0 | 0.0 | 92.9 | 62.7 | 54.2 | 175.0 | 205.9 | 100.0 | 1.3 |
| unreactive | none | 0.6 | 0.2 | 0.0 | 1.0 | 99.9 | 100.0 | 3068.7 | 36116.0 |  |  |
| unreactive | 0.5 | 100.0 | 99.9 | 98.4 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 1 | 100.0 | 99.5 | 96.0 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 2 | 100.0 | 99.6 | 94.6 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 3 | 100.0 | 99.7 | 93.2 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 5 | 99.7 | 99.4 | 85.7 | 99.8 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |

### Situation b, x 20

| control | cap x GDP | ever breach % | severity 20+ % | persistence 100+ yr % | runway <5 yr % | six retired y100 % | six y300 % | L y100 med % GDP | L y200 med | cap binds, % paths | release skipped, % paths |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| proactive | none | 0.5 | 0.0 | 0.0 | 9.1 | 94.6 | 98.7 | 1149.7 | 7558.9 |  |  |
| proactive | 0.5 | 100.0 | 89.6 | 0.0 | 100.0 | 59.4 | 44.8 | 17.2 | 37.8 | 100.0 | 99.7 |
| proactive | 1 | 98.7 | 44.9 | 0.0 | 100.0 | 57.8 | 45.1 | 50.7 | 63.0 | 100.0 | 94.6 |
| proactive | 2 | 62.8 | 4.7 | 0.0 | 98.7 | 64.1 | 49.9 | 111.2 | 116.2 | 100.0 | 72.6 |
| proactive | 3 | 25.2 | 0.3 | 0.0 | 78.4 | 71.6 | 56.3 | 166.5 | 160.7 | 100.0 | 42.9 |
| proactive | 5 | 6.1 | 0.0 | 0.0 | 39.2 | 77.2 | 61.9 | 231.9 | 236.9 | 100.0 | 1.1 |
| unreactive | none | 41.7 | 35.6 | 11.2 | 42.5 | 100.0 | 100.0 | 1140.6 | 5326.5 |  |  |
| unreactive | 0.5 | 100.0 | 99.9 | 98.1 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 1 | 100.0 | 99.5 | 96.0 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 2 | 100.0 | 99.0 | 93.8 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 100.0 | 0.0 |
| unreactive | 3 | 100.0 | 98.5 | 90.8 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 99.7 | 0.0 |
| unreactive | 5 | 100.0 | 96.8 | 80.3 | 100.0 | 100.0 | 100.0 | 0.0 | 0.0 | 96.2 | 0.0 |
