# 435c: what carries the nine, the reverse hypotheses

Model focus only. Two labelled counterfactuals, run on the household arm with the proactive council (lag 1) and the lien at its default (on, net). No external figure is used; the legacy 13.8 to 15.4% of 430c is not used as T. Run 50254581038 on 1e29406b: three seeds, 1,000 paths, 300 years, 840 cells, 0 failed jobs, 10,772 s; the coarse pass (50245562836, two seeds, 500 paths) gave the same boundaries bar one cell. Tables: `tables.md`; cells: `cells.csv`; the first pass: `coarse-*`; the predictions made first: `predictions.md`.

## Supported range and how to read the breach (guru's rulings on S5)
- **Growth axis.** Trust it only up to W 3, with the label "wealth over GDP of the order of 10^3 at year 300". Above W 3 only the year-100 reading holds, and nothing about whether growth raises or lowers the breach. Rows above W 3 are marked † in `tables.md`.
- **A limit (H5).** At wealth growth above about 4 points over GDP, `raise` can scale a class gain below -100% (`mu` above about 3.3 times a market deviation of -30% or worse: 23 line-year records at W 6, lowest -1.26). That range is outside the supported range and is shown for the record only (ledger N35). Not fixed; no default or `external` cell is affected.
- **Two breach readings, together.** Every breach below is given **by year 100** and **in any year**. The any-year share includes late-horizon breaches in years 101 to 300 (the S5 finding): it is a long-horizon number. By year 100 the breach is at most 2.6% in any grid cell (fund-free) and at most 1.2% averaged over the paces; with a fund at 4.74% or more, at most 0.1%.

**Early check: met.** The base cell and `raise` at the situation's own anchor equal 433c S4's stored row in `fail_pct`, `L100_p50`, `nine_p50` and `wdt_bn`, for a and b.

## What was run
- **Wealth growth.** `line_anchor: raise` (new in this brief; `model-specs/line-anchor.md`): the lines grow at the index plus W points a year, also where the arm's own growth (1.74 a, 3.41 b) is below it, by scaling the class gains. W = 0.5, 1, 1.5, 2, 3, 4, 5, 6. Crossed with the fund's mean return 2.5, 3.5, 4.74, 5.5% and the fund-free cell (r = g = 1.5704%, the 413c shift on the fund's mean only), the paces x 10, 34, 70 and situations a and b.
- **R.** 410c's single channel: the nine's receipts requirement is cut by R% of D, ramped linearly over 20 years (10 and 30 at R 25, x 34). R = 0, 5, 10, 25, 50, 75, at the situation's own wealth growth and the fund mean 4.74%.
- **Viability is a vector, not a number.** V1: the model's own breach share (unmet replacement above 0.01% of GDP in some year (`BREACH` = 0.01 in `results/364c-proactive-council/run.py`, percent of GDP)) at most 5%. V2: the combined-funding condition `T + (r - g) L >= D` in at least 95% of paths at the year 100, 200 or 300 (T the net individual WDT, L the fund stock, D the nine's required receipts, all as percent of GDP; r the cell's fund return, g = 1.5704%). V3: `T >= D` likewise (no fund). A boundary is the smallest grid value from which the test holds for every larger value.

## Results
**1. With a fund, the fund (not wealth growth) is what carries the nine, and its return decides whether it can.**
- At r 4.74 and 5.5% the breach test V1 holds on the whole grid, in both situations and at all three paces, from W 0.5 (breach by year 100: 0.0 to 0.1%; in any year: 0.0 to 1.0% up to W 3, 3.3% at most at W 6 †).
- V2 at year 100 holds from W 0.5 only at x 10 (a, both returns; b, both). At x 34 and 70 it fails at year 100 at the lowest W because D arrives before the fund has grown: about half of the paths meet it at R 0 (`tables.md` section 3), and the boundary is W 4 to 6 or none. V2 at year 300 holds from W 1 (a) or W 0.5 (b) at every pace.
- At r 3.5%, V2 at year 300 holds from W 1 (a, b); at year 100 it holds only at x 10 (a from W 6, b from W 3) and fails at x 34 and 70. At 2.5% V1 never holds on the grid, and V2 holds at year 300 from W 1 (a) or W 0.5 to 1 (b).
- The identity's direction shows in the table: L at year 100 rises with r and W (a, x 10: 223 to 3,669% of GDP fund-free, 1,014 to 9,030% at r 3.5, W 0.5 to 6), and the years to nine fall with W from 301 (censored) to about 190 (a x 10, W 4 to 6).

**2. Without a fund (r = g), the WDT alone carries the nine only late, and the model's breach test never passes on the grid.**
- V1: none on the grid in either situation: the breach is 0.1 to 41.9% in any year (0.1 to 38.3% up to W 3) and 0.0 to 2.6% by year 100. The any-year figure is a late-horizon number (S5).
- V3 at year 100: none (the WDT take is 0.8 to 18.6% of GDP at W 0.5 to 6 in a, and the nine's D at year 100 is 4.5 to 10.8%).
- V3 at year 300: W* = 1 to 1.5 (a, 88% at W 0.5, 97% at W 1) and all of the grid in b (98% at W 0.5, x 34). The WDT carries the nine in 95% of paths at year 300 once wealth grows about 1 point or more over GDP; before that the transition years breach.
- So the answer to "what wealth growth does the WDT need without the fund's return" is: at least about 1 to 1.5 points over GDP in a (b: the arm's own 3.4 suffices) to cover the nine in the long run, and no tested growth covers it within 100 years, or avoids the early breaches.

**3. R acts on D only and, alone, does not make the WDT carry the nine.**
- R leaves T unchanged at 1.6 (a) and 6.0 (b) of GDP at year 100; D at year 100 falls from 7.9 to 2.0 (a, x 10) and 11.7 to 2.9 (b, x 10) as R goes 0 to 75.
- V3 at year 100: none on the R grid, either situation. V3 at year 300: none in a (78 to 92% at R 0, 88 to 90% at R 75), all of the grid in b.
- At x 34 and 70, R raises the V2 share at year 100 from about 50% to 90% (a, R 75) and 99% (b, R 75); R 50 gives 64 and 81%. It also pulls the nine's years-to-nine p50 down from 224 (a x 34) to 80 at R 75, 109 to 65 in b.
- The ramp length does not matter at this horizon: N 10, 20 and 30 give D at year 100 of 13.2, 13.2, 13.1 (a) and 19.2 (b), and breach 0.0 to 0.7% in any year (0.0% by year 100).
- So the spending the nine fund must grow slower than GDP: the reverse hypothesis is not met in a at year 300 even at R 75 (88 to 90%); in b it is met at R 0.

**4. Interactions and uncertainty.**
- **Breach does not fall with W (traced in S5: `s5-report.md`).** In any year it rises with W (fund-free, a, x 10: 8.3% at W 0.5 to 28% at W 1.5); by year 100 it is at most 2.6% in any cell. The rise is a late-horizon event: first breaches fall in years 101 to 300, when the nine's replacement must be met from a lumpy take and the fund's buffer. It is not the scaling of market shocks (a mean-only variant breaches as often or more). Above W 3 the growth axis is outside the supported range (†): only the year-100 reading holds.
- **Unexplained, and not claimed:** the sign of scaled against kept at W 6 (scaled lower) and at W 1.0 to 1.5 (415c's cells, scaled higher by 3 to 4 points); and why the fund's buffer is largest at W 2.0 in 415c's cells (the dip). The trace did not identify either.
- **Pace and R interact with the fund:** the faster paces (x 34, 70) fail V2 at year 100 unless W is high or R is at least 50.
- **Seeds:** boundaries are from the mean over three seeds; where a boundary moved between the coarse and full pass (a x 10, 3.5%: V2 y100 from none to 6) the share is within a few points of the 95% line.

## Claim table
| claim | status |
|---|---|
| The fund at r 4.74% or more carries the nine on V1 at the arm's own growth, both situations, all paces | measured |
| V2 at year 100 fails at x 34 and 70 at low W (about 50% of paths) | measured |
| Fund-free, the WDT covers the nine (V3) by year 300 from W 1 to 1.5 in a, from W 0.5 in b | measured |
| No tested W lets the WDT cover the nine by year 100, or avoids the early breach | measured |
| R alone makes the WDT cover the nine in a | not met on the grid (88 to 90% at R 75, year 300) |
| R matters through D only, not through T | measured |
| Breach falls as W rises | contradicted: in any year it rises with W; by year 100 it is at most 2.6% in any cell |
| Why breach rises with W | traced (S5): late-horizon (years 101 to 300), not the scaling of shocks; the sign of scaled against kept at W 6 and 1.0 to 1.5 and the buffer at W 2.0 are unexplained, not claimed |
| The ramp length N changes the year-100 result | not at this horizon |
| W of 5 to 6 points over GDP for 300 years is a credible path | not claimed: wealth over GDP of the order of 10^7; an arithmetic limit, outside the supported range (H5) |

## Against the predictions (`predictions.md`)
1. Fund with r 3.5 to 5.5%, V2 at year 100 from the lowest W: right only at x 10 and r 4.74 and above; wrong at x 34 and 70. Breach falling with W: wrong.
2. Fund-free V3 boundary 3 to 5 at year 100: wrong; none at year 100, 1 to 1.5 at year 300.
3. V1 against V2: V1 is the stricter at year 300 (V1 fails where V2 holds), as predicted.
4. R* of 50 to 75% for V3 at year 100: wrong; none on the grid.
5. Ramp moves D by a few tenths at year 100: wrong; it does not move at all, because the ramp is over by then.

## Limits and open
- The model has no wealth/GDP output in this run; the identity's `l*` is read through T, D and L, not computed from the guru's 3.7 x GDP (not extracted).
- The condition uses the cell's fund return for r and a fixed g; the fund's own draw is not measured separately.
- No age or class split; the council reacts to unmet and the paces are the headline's, so D at year 100 depends on pace and on the fund.
- Ledger row for `line_anchor: raise` and for this result: the guru. The breach rise with W is traced (S5); the W axis above 3 is outside the supported range.
