# Why the fund stock L reaches thousands of percent of GDP (383c S1)

Analysis only: no model file, default or register row changed. Run [48951777468](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48951777468) on Actions (commit of the branch `code/383-fund-size`, 8 jobs, all green, tables step green; the first full run 48951332647 failed only in my tables script, a quote error, and its study step was green). Driver `results/383c-fund-size/run.py`; the cells are the headline run's own (288c, `results/292c-headline/run.py` `cell` and `run_cell`, unchanged): the 268c council, household arm, cohort lines, external anchor, backstop unlimited, `pace_carry` on, nine taxes, fund A2 s 6 with the cap flag off (a labelled choice), no `fund_cap`, running cost o 20 bp, 300 years. Situations a and b, pace x 5, 10, 20, 30, tranche levy N1, N2, N3: 24 cells of **1,000 paths, one seed (20261118)**. Every number below is from that run's log; files: `crossings.csv`, `median_L.csv` (both copied from the log tables). Run 8's own figures (10,000 paths at x 10, N1) are beside them where they differ.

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

## S2: the size against its bases (384r's evidence: no size threshold, three axes)

Run [48955843252](https://github.com/wealthdeltatax/WealthDeltaTax/actions/runs/48955843252) (the same 24 cells; 8 jobs green; the driver now also writes the bases). Full table: `bases.csv` (384 rows: for each cell the year each of 10, 30, 100, 300 and 1,000% of GDP is first passed, years 25 to 300, and the payment marks). **No threshold is set here.** 384r (answered by OA-20261212-01, status unverified, not read at its sources) found no evidence of a size at which a fund controls its government: stock against GDP is a scale measure; the evidence points to (1) stock against GDP and against annual receipts, (2) the fund's annual payments against government receipts and how discretionary they are, (3) domestic market exposure and governance safeguards. The table below reads (1) and (2) and sets (3) as a labelled assumption.

**The bases and where each comes from.**
- GDP and the fund stock L: the run's own paths (the stock identity of S1).
- Household wealth: the run's own path (the household arm's lines weighted to the adult population, as `revenue.follow`). At year 1 it is 5.65 times GDP (median over paths), against the register's I-D4a 6.14 central (low 5.80, high 7.5); I did not find why (the arm's lines are not the register's total), so read L against wealth as against the run's own wealth.
- Government receipts: the pack's total current receipts, 41.2% of GDP (`data/country-packs/GBR/receipts.csv`, 2025-26 forecast), held as a constant share of GDP (the model carries no path of it). Public expenditure: the pack's total, 36.82% of GDP (2019 outturn), constant likewise. **Government debt: not in the model or the pack**, so no ratio is given.
- The equity market: **an assumption.** The model has no equity allocation: `A2` is the reserve-target rule (a mean of the receipts-based target over five years, `swf-redesign.md`), not an allocation; the fund earns the single all-assets real return of I-D1a (housing, equity, bonds, bills; 4.74% mean), and `safe_share` is not set in these cells. The "UK listed market" column holds L against UK listed-company market capitalisation taken as 84.1% of GDP at all times (OECD Corporate Governance Factbook 2025, December 2024, as reported by OA-20261212-01 and not read at source); it is L as a multiple of that market if the whole of L were in UK listed equities, and scales linearly with any smaller share.
- Payments: the pounds the fund pays towards the replaced taxes' revenue each year (`repl_paid`, the stock identity's "cuts paid"), as a share of the receipts above. Its upper limit in these cells is the whole retired revenue: 76.4% of receipts (31.46% of GDP, the six and the nine retired, over 41.2%).

**The reference cell (a, x 10, N1; medians over the paths that reach the level, or over all paths at the year).**

| row | paths | year | L % GDP | L % household wealth | L x receipts | L x expenditure | L x UK listed market (assumed) | payments % receipts |
|---|---|---|---|---|---|---|---|---|
| L reaches 10% of GDP | 100% | 3 | 14 | 2.6 | 0.3 | 0.4 | 0.17 | 0.0 |
| 30% | 100% | 6 | 35 | 6.3 | 0.8 | 0.9 | 0.41 | 0.0 |
| 100% | 100% | 15 | 108 | 19.7 | 2.6 | 2.9 | 1.28 | 0.1 |
| 300% | 99% | 36 | 317 | 55.7 | 7.7 | 8.6 | 3.77 | 1.3 |
| 1,000% | 91% | 70 | 1,052 | 157.0 | 25.5 | 28.6 | 12.5 | 7.0 |
| year 25 | 100% | 25 | 185 | 32.5 | 4.5 | 5.0 | 2.2 | 0.6 |
| year 50 | 100% | 50 | 452 | 80.2 | 11.0 | 12.3 | 5.4 | 3.4 |
| year 100 | 100% | 100 | 1,810 | 268.4 | 43.9 | 49.2 | 21.5 | 20.8 |
| year 200 | 100% | 200 | 16,623 | 1,633 | 403.5 | 451.5 | 198 | 63.9 |
| year 300 | 100% | 300 | 183,947 | 9,199 | 4,465 | 4,996 | 2,187 | 76.4 |

The 100%, 300% and 1,000% rows' L values are above their label because L is read in the first year it is at or above it (median over paths). N2 and N3 (and every other cell) are in `bases.csv`; at a higher levy the same levels come earlier (L reaches 1,000% of GDP at year 70, 65 and 60 at N1, N2, N3) with the same ratios to the bases at those levels, as the bases are constant shares or grow with GDP.

**Read across the 8 cells (N1; `bases.csv` for the rest).**

| cell | L % household wealth at year 50 / 100 / 300 | payments % receipts at year 100 | payments first reach 55% of receipts: share of paths, median year | peak (median over paths) |
|---|---|---|---|---|
| a, x 5 | 84 / 322 / 14,965 | 4.5 | 11%, year 292 | 47.2 |
| a, x 10 | 80 / 268 / 9,199 | 20.8 | 90%, year 177 | 76.4 |
| a, x 20 | 67 / 95 / 5.7 | 52.6 | 69%, year 94 | 76.4 |
| a, x 30 | 49 / 4.8 / 2.2 | 12.8 | 59%, year 67 | 63.9 |
| b, x 5 | 80 / 263 / 3,901 | 7.0 | 60%, year 286 | 56.2 |
| b, x 10 | 78 / 222 / 2,669 | 29.9 | 100%, year 152 | 76.4 |
| b, x 20 | 63 / 88 / 499 | 71.8 | 100%, year 83 | 76.4 |
| b, x 30 | 44 / 8.6 / 25 | 49.7 | 99%, year 61 | 76.4 |

**What the numbers show (no threshold applied).**
1. **Against the household's own wealth** the stock passes the whole of household wealth between years 50 and 70 in (a) and (b) at x 10, N1 (80% at year 50, 157% at the 1,000%-of-GDP crossing at year 70; (b): 77% and 104% at year 59), and is 9,199% of it at year 300 in (a). The wealth is the households' own path, not including the fund.
2. **Against receipts and spending** L is 2.6 times annual receipts when it reaches 100% of GDP and 25 times at 1,000%. Norway's reported 9.3 times (GPFG, OA-20261212-01, 31 December 2025) is passed between years 36 and 50 of the reference cell (7.7 times at year 36, 11.0 at year 50), as is Norway's reported 385% of GDP (317% at year 36, 452% at year 50); Alaska's reported 125% of GDP is passed between years 15 and 25 (108% and 185%).
3. **Payments are the control channel the evidence points to, and they are large in the late years by design.** At x 10, N1, (a) the payments reach 55% of receipts (Alaska's reported POMV share, one of two APFC statements that do not agree) in 90% of paths, at a median year 177, and 66% in 86%, year 202; the ceiling is 76.4% (the whole retired revenue). At x 20 the same marks come at year 94 and 105 (a). Faster pace therefore brings the fiscal dependence earlier and a bounded L later (x 20, 30 in (a): L at year 300 is 74% and 31% of GDP), slower pace the opposite (x 5: 11% of paths ever reach 55% in 300 years in (a)). A caution: the payments are the replaced taxes' revenue that the proposal promises; their share of receipts is how much of the state the fund finances, not evidence of how much discretion anyone has over them. 384r's second point (legal discretion over the transfers, pause and conditioning) is a design property of the council rule and is not measured here: in these cells the rule pays by formula and pauses only when L is below its floor.
4. **Against a domestic market** (assumed 84.1% of GDP, whole stock in it) the fund is 1.28 times the UK listed market at 100% of GDP. For comparison with the company reference points OA-20261212-01 section 4 reports (notification from 3%, "significant control" above 25% of shares, mandatory offer at 30% of voting rights; company-law analogies, not state-control thresholds), a fund wholly in UK listed equities holds 3% of the market at L = 2.5%, 25% at L = 21% and 30% at L = 25% of GDP: arithmetic of the assumed market size, the 25% and 30% are reached by year 6 of the reference cell (L is 14% of GDP at year 3, 35% at year 6). Any real allocation is far below "wholly in", and is not in the model: the answer to the brief's open question is that the model has **no allocation**; the equity share of L would be a new assumption.

## Limits

- One seed, 1,000 paths a cell (the headline point has 10,000). Medians of the cells agree with run 8 where they overlap (year 100, x 10, N1, (a): 1,810 against 1,730).
- The decomposition is for the median-path statistics and three named paths; it is not a decomposition of the mean (the mean is dominated by the paths with the best returns).
- `release_and_repaid` is the model's `release` (or `extra_used` when the cap flag is off) plus the government repayment; both are zero in every cell here.
- The return rate is the fund's `rr` as the model records it (median over all path-years); the GDP growth is the realised path growth. I did not split `rr` into the asset allocation: the equity allocation of L (the brief's open question) is not read here; S2 needs it.
- **Not done:** government debt (not in the model or the pack); the council's annual spending as a separate series (the model has none; total public expenditure of the pack stands in as a constant share of GDP); S3 (after 364c's study). No threshold is chosen here: the 10% and 1,000% in the brief's question are the author's, and this report states none as a finding. The OA note's figures (Norway, Alaska, OECD market capitalisation, company-law marks) are as reported by it, unverified, and not read at source by me.

## S3: does the response council change the size? (addendum on 364c)

Source: `results/364c-proactive-council/cells_grid.csv` (364c, study run 48984589706, merged; the first 1,000 paths of seed 20261118, the unreactive cell and the reactive cells on the same paths, base control at lag 0, 1 and 3). Copied to `reactive_L.csv` (the median L at year 100 and the median and P90 of the peak, % of GDP, by situation, x, levy and council). Nothing is run here; no figure below is computed beyond reading the file.

**Where nothing failed, the response changes nothing about L.** At x 5 and x 10 (both situations) the reactive cells equal the unreactive ones to the unit: (a), N1 x 10: median L at year 100 1,782% of GDP, median peak 214,170%; (b) x 10: 3,069% and 530,650%. The council acts on the replacement pace (it reverses cuts when the runway is short), and where the runway never is, it never acts, so it neither adds to L nor takes from it. **So the growth of section "Answer" above is not touched by the response**: L's size at slow pace is the return compounding, and the proactive council is silent on it.

**Where the unreactive fund failed, the response raises L.** The unreactive fund at x 30 was drained; the reactive council keeps it. (a), N1 x 30: median L at year 100 0% unreactive against 190, 224, 298% at lag 0, 1, 3; median peak 447% against 764, 933, 1,404%. (b), N1 x 30: 16% against 344, 403, 543%. At x 20 the year-100 median is about the same (a: 591% unreactive against 603, 600, 616; b: 1,141 against 1,147, 1,150, 1,180), and the median peak is higher (a: 1,185% against 2,154, 2,511, 5,646; b: 56,314% against 93,327, 99,776, 112,550) because a council that reverses early lets the stock compound longer. A later council holds more (lag 3 above lag 0 in every cell shown).

**What this means for the question of size.** Section S2's reading holds for the reactive council as well: at x 5 and x 10 the stock passes household wealth and the receipts and payment marks at the same years. The response is a rule for the cuts and does not limit the stock; limiting L is the cap and release design, which this brief leaves to the author (361c found `replace` and `replace_safe` do not fix the collapse; `rebate` is the only bounded L). The payments' share of receipts is not in 364c's cells, so S2's payment axis is not repeated for the reactive council.

Limits: one seed and 1,000 paths, as 364c; the medians of L at year 100 in the failing cells are medians over paths that include drained and undrained ones.
