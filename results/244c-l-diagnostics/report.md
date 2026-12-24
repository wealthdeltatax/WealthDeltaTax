# 244c: why L drains, five further diagnostics

**Analysis only; nothing under `model/`.** Driver `diag.py` (a wrapper on `waterfall_fund` and a hook subclass, both put in place for each run and restored), tables and figures by `tables.py`, all numbers in `results.json`, small tables in the `.csv` files named below, figures `fig1_L_base_x5.png` and `fig2_L_spread_x5.png`. Base point: household arm, `median_mid`, the 217c schedule, **x = 5%** (the 217c base; x = 1% beside it), E0, n 3, p 0.75, o 20 bp, 200 paths, seed 20261118, the same taxpayer paths in every run. Commit of the run: `1036bb7` plus the item 2 lag fix (section 3).

**Equality check (criterion 1).** The base points, run through the driver, against the saved `household_series.npz`, `household_series2.npz`, `household_series3.npz` and `household_series4.npz` (x = 5 and x = 1; 48 stored fields each, exact equality): **0 differences in 96 fields**.

## 1. Answers

| # | question | answer |
|---|---|---|
| 1 | Is the zero crossing of L a relative-denominator effect or real depletion? | **Real depletion.** L reaches zero in real pounds, in 148 of 200 paths at x = 5 (median path: 4.0 thousand £bn at year 40, 0.3 at year 60, zero from year 63); a zero is a zero in both units. What drains it is the committed replacement: from the peak to zero it takes **130.8 points of GDP** of the 146.1 L lost; the growth of GDP explains 28.7 points of the fall in L over GDP (a fifth) and cannot produce a zero. |
| 2 | Do the fund and the base share a downside? | **They share it fully already, and the brief's premise was wrong:** the base fund earns the taxpayers' own market path (`rr == gr`, safe share I-D14f = 0), not a safe return. Moving to a safe fund is far worse (98.5% failure at x = 5); an independent market fund is 7.5 points worse, a lagged one 4 points better. In the worst decile of taxpayer return the shared fund ends with L at 5.5% of GDP at year 30 against 59.8% for an independent fund, but at x = 5 that decile fails in every case; at x = 1 it is 2 paths of 20 (section 3). The 217c quantiles are adequate for the failure counts; they understate the joint downside of L in bad-market paths. |
| 3 | How much of the pause is target growth rather than asset loss? | **Almost none.** At the onset of a pause, L falls 28% to 60% in the year (log change -0.33 at n = 3, -0.91 at n = 0) while L* rises 3% to 6%. Counterfactually, target growth alone starts 0.6% of pauses at n = 3 (3.0% at n = 0 and 1); asset loss alone starts 77% (71% to 75%). Once paused, L sits at under 1% of L* in 87% to 93% of paused years (x = 5). n changes the pause time by under 2 years and the failure count not at all (75% for n of 0, 1 and 3). |
| 4 | Does the within-year order or a receipt lag matter? | **The order does not move failure or shortfall** (75%, 180 percent-of-GDP-years under both orders at x = 5); it removes the L backstop for refunds (8.8 £bn mean per path to 0) and S emptying (5% of paths to 0). A **one-year receipt lag** adds 1 point of failure and 6 of the 180 (186), and puts 23% of paths into an unpaid refund in the fill years (median first year 2). The receipt series is not net of a lag: it is the year's own assessments. |
| 5 | Do running costs matter? | **Modestly at x = 5, little at x = 1.** Costs off against 20 bp: failure 70% against 75%, shortfall 170 against 180; at 55 bp 78% and 194. Costs are 2.5% of the L drawdown at 20 bp (9.1% at 55) at x = 5. At x = 1 they are 15% of the drawdown at 20 bp and failure stays at 1%. |

None of the five turns the drain into a different mechanism: L drains because committed replacement draws more than the fund earns in the bad paths, as 235c and 238c found from the other side.

## 2. Item 1: L in pounds and share of GDP

Figure 1 (`fig1_L_base_x5.png`, median and mean path in both units) and `L_series_x5.csv` (every year, four cases). The median path rises to 115% of GDP at year 30 and is zero from year 64; the mean path keeps rising (a few paths hold very large L), so the mean is not the typical path. Table: `item1_cases.csv`.

**Bridge** (`item1_bridge_windows_base.csv`, `item1_peak_to_zero_bridge.csv`). The year's change of L is rebuilt from the recorded flows and the cash of the year: return on the opening balance; refunds drawn from L; running cost drawn from L; S restored from L; committed replacement drawn from L; refill from cash; the planned cut drawn from L; the cash left over, held in L (E0: no release, no extra cut). **The parts sum to the change of L within 5.5e-10** at the worst point of the runs (limit 1e-9); in the share of GDP, with the growth-of-GDP term added, within 6e-12. The recorded planned draw is rebuilt to 5e-13.

From the peak to the first zero (148 draining paths at x = 5, 22.6 years on average), mean per path, base:

| part | £bn | points of GDP |
|---|--:|--:|
| fund return | +1,077 | +16.0 |
| refunds drawn | -2 | 0.0 |
| running cost drawn | 0 | 0.0 |
| S restoration | -63 | -1.1 |
| committed replacement | **-7,104** | **-130.8** |
| refill, held above target | +40 | +1.1 |
| planned cut | -111 | -2.5 |
| growth of GDP (denominator) | | -28.7 |
| L at the peak, lost in full | 6,163 | 146.1 |

Refunds and running costs are not what drains L: replacement is. In the draining paths the return on L (+1,077 £bn from peak to zero) is a seventh of the replacement draw (-7,104). The mean path over all 200 paths (windows in `item1_bridge_windows_base.csv`) looks different because the 52 paths that never drain carry very large balances and dominate the mean.

**Fund return less GDP growth at -1, 0, +1 points** (the fund return set to GDP growth plus the spread, every path and year; Figure 2, `item1_cases.csv`). The base sits at **+3.09 points** (arithmetic mean 4.66%, GDP growth 1.57%).

| case (x = 5) | political failure | unmet, % GDP-years | L peak year (median) | L median £bn at 20 / 40 / 60 |
|---|--:|--:|--:|--:|
| base (+3.09) | 75% | 180 | 39 | 2,842 / 3,996 / 334 |
| -1 | 100% | 260 | 21 | 1,686 / 0 / 0 |
| 0 | 100% | 263 | 21 | 1,913 / 209 / 0 |
| +1 | 98% | 262 | 24 | 2,167 / 1,005 / 0 |

Raising the spread delays the zero of the median path (year 39, 42 and 46 as the spread goes -1, 0, +1; year 63 in the base) and does not prevent it: with the fund return at GDP growth plus 1 point, L still reaches zero in pounds at year 46, and the shortfall (262) is the same as at zero spread (263). At x = 1 the picture changes with the spread: -1 point fails in 34.5% of paths (L drains to zero in 69 of 200), 0 and +1 fail in none. So **real depletion at x = 5 is a matter of committed replacement outrunning any plausible spread, not of the ratio to GDP; at x = 1 the spread is what decides.** These cases are deterministic (no return risk): they remove the volatility of the market path as well as shifting its mean, so they are not the base with a lower mean.

## 3. Item 2: the fund's return against the taxpayers'

Table: `item2_fund_return.csv` (all paths and the worst decile of taxpayer return, every case, both x). **What the base is:** `rr == gr` exactly (checked in the driver): the fund earns the taxpayers' market path, correlation 1, no lag, so the brief's case (a) "safe (now)" is not the current setup; the base is case (c). The cases below are the new ones: (a) the ledger's safe return, (b) an independent market draw (same mean, SD and persistence, another stream, `level2_draws`), (d) the taxpayers' path lagged a year (year 1 at the mean).

| x = 5 | correlation (yearly mean) | political failure | unmet, % GDP-years | unpaid-refund paths | L backstop draw, £bn | fund return, 30-year geometric |
|---|--:|--:|--:|--:|--:|--:|
| shared (base) | 1.00 | 75.0% | 180 | 1.0% | 8.8 | 4.4% |
| safe | | 98.5% | 234 | 3.5% | 7.0 | 0.6% |
| independent | 0.00 | 82.5% | 192 | 0.5% | 4.9 | 4.3% |
| lagged 1 year | 0.30 | 71.0% | 169 | 0.5% | 6.3 | 4.4% |

At x = 1: shared 1.0% failure, safe 47%, independent 0.5%, lagged 1.0%.

**Joint lower tail** (the 20 paths in the worst decile of the taxpayers' compounded market return over years 1 to 30). Receipts are low there (M1a 180 against 265 percent-of-GDP-years for all paths) and refunds are low too (1,770 against 3,080 £bn); the backstop is not drawn in this decile; unpaid refunds are none. **What is lost is L itself:** the shared fund's 30-year return in these paths is 0.5% and L at year 30 is 5.5% of GDP (median), against 114.7% for all paths and 59.8% for an independent fund. At x = 5 these paths fail in all four cases (the whole screen fails 75%+ anyway); the unmet share of commitments is 0.35 shared against 0.40 independent. At x = 1 the worst decile fails in 2 of 20 paths shared (and lagged), none independent, 9 of 20 safe: two paths do not carry a verdict on correlation, and the safe case is the clear one.

**Verdict.** The fund and the base share the downside fully, and that is built in. It is not what makes L drain (an independent fund drains too, and a safe fund drains far more). **The 217c failure counts are adequate; the 217c quantiles of L in the worst-return decile understate how thin L is when the market is bad**, because L and receipts fall together. Lag: the lag-1 case is better than shared by 4 points at x = 5; I did not trace why and do not read it as an effect (one seed, a correlation that falls from 1 to 0.3).

## 4. Item 3: L against L*

Table: `item3_target_bridge.csv`. L* = max(l A, n (D + Delta)) is rebuilt with Delta kept from the hook each year and equals the recorded L* to 1e-9. n = 0, 1, 3; x = 5 (x = 1 in the csv, with 2 onsets).

| x = 5 | n = 0 | n = 1 | n = 3 |
|---|--:|--:|--:|
| paused years per path (mean) | 35.8 | 35.8 | 37.6 |
| political failure | 75% | 75% | 75% |
| years with the n term binding (L* above 3A), share of years after the fill | 0 | 20% | 83% |
| median L* at year 40, £bn (3A; n (D + Delta)) | 598 (598; 0) | 598 (598; 402) | 1,206 (598; 1,206) |
| pause onsets: mean log change of L; of L* | -0.91; +0.06 | -0.81; +0.04 | -0.33; +0.03 |
| onsets started by asset loss alone | 70.5% | 75.3% | 76.7% |
| ... by target growth alone | 3.0% | 3.0% | 0.6% |
| ... by either alone | 17.5% | 16.3% | 11.7% |
| ... by neither alone, both together | 9.0% | 5.4% | 11.0% |
| paused years with L under 1% of L* | 93% | 93% | 87% |

The test at the onset year of each pause (L*, or L, held at its value of the last unpaused year): asset loss alone would still pause; target growth alone would still pause. **A target that grows with GDP and with the commitment is not what starts a pause: the asset stock falls through it.** After the start, L is nearly zero, so the pause lasts. n of 3 raises L* (it binds in 83% of the years after the fill) and lengthens the pause by under 2 years; the failure count is the same.

*Not read.* The count is of onsets, not of paused years: the attribution of the whole paused time to the two causes was tried over each spell and does not discriminate, because in a long spell L is near zero and any target above zero keeps it paused; the onset test and the depth row (L under 1% of L*) are the readable ones.

## 5. Item 4: timing

Table: `item4_timing.csv`; the yearly draws by use for x = 5 in `item4_L_draws_by_year_base_x5.csv`. **Receipt series check:** `run_lines` returns the year's own assessments as the year's receipts (`tax` and `refund` per year); no lag is built into the series.

- **Base order:** refunds from S, then L; then receipts; then costs, S restoration, replacement, refill.
- **Receipts before refunds:** the year's receipts pay the year's refunds first, then S, then L. Done by netting the year's receipts and refunds before the waterfall, with the reserve unit A kept from the unchanged receipts and refunds (a reserve unit built from the netted series would move S* and L* as well). It equals the receipts-first order except for a refund carried unpaid from the year before, which the netting pays from S and L first: carried refunds occur in 1% of the base paths, none under this order.
- **Receipts a year late:** the year's receipts arrive in the next year (year 1 has none); A kept from the unchanged series. The total received over the horizon is one year of receipts less.

| x = 5 | base order | receipts first | one year late |
|---|--:|--:|--:|
| political failure | 75% | 75% | 76% |
| unmet, % GDP-years | 180.3 | 180.3 | 185.9 |
| paths drawing the L backstop for refunds | 4.5% | 0% | 4.5% |
| paths with S emptied | 5% | 0% | 27% |
| paths with a refund left unpaid | 1.0% | 0% | 23% (median first year 2) |
| L draws in total, £bn per path | 17,309 | 17,315 | 17,620 |
| L median at year 40 / 60, £bn | 3,996 / 334 | 3,996 / 334 | 3,563 / 0 |

At x = 1 the failure is 1% in all three. **The order matters for what S and L pay, not for what replacement can be paid**: the refunds are small against L. The lag matters in the fill years (S is not yet funded when a year's refunds fall due) and shortens the median path's L by about 10% at year 40; it is the start-up, not the long run.

## 6. Item 5: running costs

Table: `item5_costs.csv`. o of 0, 5, 20 (base), 55 basis points of the fund's assets a year.

| x = 5 | o = 0 | 5 | 20 | 55 |
|---|--:|--:|--:|--:|
| political failure | 70% | 73% | 75% | 78% |
| unmet, % GDP-years | 170 | 172 | 180 | 194 |
| cumulative cost, £bn per path | 0 | 911 | 3,194 | 6,482 |
| over opening assets (bp, equals o: costs are paid in full) | 0 | 5 | 20 | 55 |
| over cumulative receipts | 0 | 2.1% | 7.4% | 15.1% |
| total L drawdown, £bn per path | 15,953 | 16,394 | 17,309 | 18,077 |
| cost as a share of that drawdown (the part drawn from L) | 0 | 0.1% | 2.5% | 9.1% |
| L median at year 60, £bn | 1,231 | 941 | 334 | 95 |

Costs switched off against the base: 5 points of failure and 10 of shortfall at x = 5. At x = 1, failure is 0.5%, 1%, 1% and 2% across the four; the cost is 15% of the drawdown at 20 bp. **Costs are a second-order drain**: they move the median L at year 60 from 1,231 to 334 £bn but not the nature of the failure.

## 7. What these checks cannot show

- **One seed, 200 paths, one schedule** (the 217c one), E0 only, household arm, n 3, p 0.75, o 20 bp except where varied. A difference of a few points is a few paths (0.5 point a path); the correlation cases differ by 2 to 7 points and are paired on the same taxpayer paths but one fund draw.
- **The fund-return premise.** The brief called the base a "safe-fund default"; it is the market path (section 3). The case (a) it called "now" is therefore a new, worse case, not a check of the present run. The independent draw uses one other stream (`level2_draws`); another stream would differ by sampling.
- **Spread cases are deterministic** (no return risk), so they differ from the base in variance as well as mean.
- **Timing** is the within-year order and a whole-year lag only; the netting and lag are driver devices (no change of rule) and the lag has a start-up effect in year 1 and 2 that a real settlement lag would not have at that size. A reserve unit built from the changed series was not tried.
- **The bridge is E0 only** (no release, no extra cut); the other cases need the release and extra terms.
- **The pause attribution** is at the onset year (section 4). Why the lag-1 fund does better, and why an independent fund does worse at x = 5, were not traced.
- **Shortfall size** is the register's P3 (cumulative unmet, percent of GDP summed over the years), also read through the 240c per-path measure (`size4`: unmet share, years, first year); the unmet share of commitments is in `item2_fund_return.csv`.

## 8. Reproduce

`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/244c-l-diagnostics/diag.py --items 0,1,2,3,4,5` (about 105 s), then `python -I results/244c-l-diagnostics/tables.py`.
