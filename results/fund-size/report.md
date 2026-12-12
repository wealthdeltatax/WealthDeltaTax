# Why the fund stock L reaches thousands of percent of GDP (383c S1)

Analysis only: no model file, default or register row changed. Run [48951777468](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48951777468) on Actions (commit of the branch `code/383-fund-size`, 8 jobs, all green, tables step green; the first full run 48951332647 failed only in my tables script, a quote error, and its study step was green). Driver `results/fund-size/run.py`; the cells are the headline run's own (288c, `results/headline/run.py` `cell` and `run_cell`, unchanged): the 268c council, household arm, cohort lines, external anchor, backstop unlimited, `pace_carry` on, nine taxes, fund A2 s 6 with the cap flag off (a labelled choice), no `fund_cap`, running cost o 20 bp, 300 years. Situations a and b, pace x 5, 10, 20, 30, tranche levy N1, N2, N3: 24 cells of **1,000 paths, one seed (20261118)**. Every number below is from that run's log; files: `crossings.csv`, `median_L.csv` (both copied from the log tables). Run 8's own figures (10,000 paths at x 10, N1) are beside them where they differ.

## Answer

L grows because its own return compounds, not because the rule holds the cuts back or fails to release a surplus.

1. **It fills from receipts first.** In (a) at x 10, N1 the median L is 57% of GDP at year 10 and 134% at year 20 (table below). In years 1 to 10 the receipts add 60% of the opening GDP (about 6% of GDP a year) and the return only 11%.
2. **The return takes over from the third decade and then dominates.** The return exceeds the receipts from years 21 to 30 (80 against 66, in the median row); it is 81% of the decade's change in years 31 to 40, 93% in 51 to 60 and above 100% from year 91 (the outflows take the rest). The median return rate over all path-years is 4.77% a year against GDP growth of 1.57% (the model's 1.5704%), a gap of 3.2 points, so L as a share of GDP grows about 3% a year on its own once it is large. The receipts stay at about 3 to 7% of GDP a year throughout (27 to 66 per decade) and are under 1% of the return by year 300.
3. **Nothing drains it faster than that.** The two outflows are the fund's running cost (0.2% a year of the stock, 3,721 of 151,547 in years 291 to 300) and the cost of the cuts it pays for. The cuts are a fixed schedule at pace x, priced on the taxes' receipts, so their cost does not grow with L: the column is flat at 343 a decade from year 231 (the cuts are all bought by then), under 1% of the return in the last decade. Refunds are 2 to 6 per decade.
4. **The rule's pause does not hold it back.** The pause share (path-years in which the council held the cuts) is 0% in years 11 to 110 and rises slowly to 15% of path-years at the end, and the cuts column is flat from year 231. **There is no surplus release** in these cells (`fund_cap` off; the release term is 0 in every cell, the cap being a labelled choice that 361c found fails for the `replace` and `replace_safe` uses), so the surplus is never paid out either.
5. **The pace and the levy move the size, not the cause.** Median L at year 100 in (a), N1: 2,159% at x 5, 1,810% at x 10, 616% at x 20, 30% at x 30. Year 300: 340,516, 183,947, 74, 31. The share of paths that reach 1,000% of GDP at some year: 99.8, 91.4, 53.7 and 28.7%. At x 30 the cuts finish early and L comes down (the table does not decompose that). A higher levy N raises L in every year (year 100, (a), x 10: 1,810, 2,306, 2,786%). Situation (b) is larger throughout (year 100, x 10: 3,140% at N1; at x 30, N1: 118%).

## The decomposition (a, x 10, N1; the reference cell)

Median over the 1,000 paths of each term, by decade, % of the GDP of the year before the decade (year 1: the year-1 GDP). The medians do not add (a column's median is not the median of the sum); the identity is exact per path (below). Signs: outflows negative.

| years | L open | return | receipts | refunds | costs | cuts paid | planned draw | change | L close | pause | return share of change |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1-10 | 0.5 | 11.1 | 59.8 | -3.5 | 0.0 | 0.0 | 0.0 | 65.1 | 57.0 | 73% (before the start) | 17% |
| 11-20 | 57.0 | 41.9 | 58.9 | -5.0 | 0.0 | -0.8 | -0.2 | 93.1 | 133.8 | 0% | 45% |
| 21-30 | 133.8 | 80.2 | 65.8 | -5.0 | -4.0 | -3.2 | -0.4 | 130.2 | 228.9 | 0% | 62% |
| 31-40 | 228.9 | 114.0 | 47.4 | -5.2 | -6.2 | -7.6 | -0.5 | 140.2 | 326.9 | 0% | 81% |
| 51-60 | 451.6 | 230.0 | 54.4 | -5.3 | -11.8 | -19.1 | -0.8 | 248.3 | 630.2 | 0% | 93% |
| 91-100 | 1,432.4 | 633.7 | 43.1 | -5.7 | -36.3 | -83.8 | -2.3 | 567.6 | 1,809.9 | 0% | 112% |
| 191-200 | 13,117.1 | 5,169.5 | 27.9 | -2.5 | -338.8 | -277.7 | -2.1 | 4,405.7 | 16,623.0 | 10% | 117% |
| 291-300 | 151,547.3 | 53,015.6 | 37.2 | -2.2 | -3,721.2 | -343.1 | 0.0 | 48,423.4 | 183,947.3 | 15% | 109% |

All 30 decades are in the run log (job a, x 10, `tables.md`). The release column is 0 in every decade. The per-path rows (P10, P50 and P90 paths by L/GDP at year 100) carry the exact identity: in every row the terms add to the decade's change, residual 0 to 3e-8 (percent of opening GDP, about 1e-13 relative; the maximum over every cell is 7.5e-8 % of GDP). A single path's decades are noisy (the P50 path's return is 12 in years 21 to 30 and 2,119 in years 101 to 110): the return depends on the path's market draws, so read the medians for the trend and the path rows for the identity.

## When L passes 100, 300 and 1,000% of GDP

Year each path first reaches the level (median over the paths that do; P10 and P90 in `crossings.csv`), and the share of paths that ever do, within 300 years. (a), N1: 100% at year 15 (every path), 300% at year 36 (98.9%), 1,000% at year 70 (91.4%; P10 42, P90 116). The first year of the **median path** (the year the cross-path median curve reaches the level) is 16, 37 and 76. In every cell the median first year of the 100% crossing is 11 to 16 (P90 at most 27), of the 300% crossing 24 to 35 in the cells where at least 99% of paths cross, and of the 1,000% crossing (over the paths that do) 51 to 75. The full table (72 rows) is `crossings.csv`; the median L at years 10, 25, 50, 100, 200 and 300 for each of the 24 cells is `median_L.csv`.

At x 30 in (a), N1 the median curve never reaches 300% (the median L is 273% at year 50) and 28.7% of paths reach 1,000%; at x 30 in (b), N1 the median path reaches 1,000% only at year 288 (64.5% of paths).

## What this says about the question

- "Why does it grow" has one answer in these cells: the stock earns about 3 points a year more than GDP grows, the receipts keep adding to it, and the only things taken out (a 0.2% running cost and the cuts at a fixed pace) are small against that. Run 8's 186,520% at year 300 is the same compounding (here 183,947% from 1,000 paths; year 100 is 1,810 against run 8's 1,730).
- Neither the pause rule nor an unreleased surplus is the cause. The pause is off for the whole middle of the run, and with the cap off there is no release rule to blame. What the rule does not do is spend L: it pays for the cuts at pace x and nothing else. A rule that spends L faster (the upper-runway rule of 364c) acts on the cuts' pace; S3 measures it when that study exists.
- The growth is exponential at a rate set by (return minus GDP growth), so it is sensitive to the return assumption (the model's median 4.77%, a register row) more than to the pace. The result is a stress of the rule, as run 8 labels it, not a forecast.

## Limits

- One seed, 1,000 paths a cell (the headline point has 10,000). Medians of the cells agree with run 8 where they overlap (year 100, x 10, N1, (a): 1,810 against 1,730).
- The decomposition is for the median-path statistics and three named paths; it is not a decomposition of the mean (the mean is dominated by the paths with the best returns).
- `release_and_repaid` is the model's `release` (or `extra_used` when the cap flag is off) plus the government repayment; both are zero in every cell here.
- The return rate is the fund's `rr` as the model records it (median over all path-years); the GDP growth is the realised path growth. I did not split `rr` into the asset allocation: the equity allocation of L (the brief's open question) is not read here; S2 needs it.
- **Not done:** S2 (the size against GDP, household wealth, the equity market, receipts, debt and the council's spending, with 384r's thresholds: 384r is open and its evidence is not in the repo) and S3 (after 364c's study). No threshold is chosen here: the 10% and 1,000% in the brief's question are the author's, and this report states none as a finding.
