# 435c S1: definitions and check (read only)

Nothing under `model/` changed and no run was started. Branch `code/435-nine-reverse`. The guru approves before S2.

## (a) The identity in the model's terms
- The fund that carries the nine in steady state is `l* = (D - take) / (r - g)` (`results/408c-headline-second-reading/q2_schedule.py`, read at year 100; `results/431c-architecture/report.md` section 4).
- **D**: the nine's required receipts, `nine_share p50 x NINE`, a percent of GDP. `NINE` in that script is 30.958, the pack before 404c. The pack now gives 31.13, so that constant is stale. S2 reads D from the cell (`fund['D']`), not from the constant.
- **take**: the net individual WDT, `net_wdt_pct_gdp` (M1a), a percent of GDP, time-varying on the household arm. The legacy 13.8 to 15.4% of 430c is a cap upper bound and is not used as T.
- **r**: the fund's realised return. **g**: real GDP growth, 0.015704 a year. The fund-free cell is r = g, so r - g = 0 and `l*` is undefined there: viability must then be read as take >= D, not through `l*`.
- Not yet extracted: the model's own wealth/GDP and effective rate, to set against the guru's 3.7 x GDP. S2's early check reads them from the 427c lien-on base cell.

## (b) R on the nine, household arm: clean, no model change
- R is 410c's single channel (`model-specs/effects.md`, "Required-tax sweep"): `replacement.factor` is wrapped so the nine's receipts are multiplied by `G(t) = (1 - adm)(1 - R/100 x min(i/N, 1))`.
- A local probe on the household-arm headline cell (a, x 10, N1, proactive hook, 20 paths) with R 50, N 20 gave `fund['D']/GDP` at 0.75 of the R 0 value at year 10 and 0.5 from year 20 on. The WDT take was identical at R 0 and R 50. R acts on D only.
- Open: the ramp length N. 410c used 10, 20 and 30; the brief gives none. Proposed: N 20, with N 10 and 30 checked at one R, and the choice stated on every R axis.

## (c) Wealth growth: the lever cannot go up
- The lever is `line_anchor: external` with `line_anchor_pct` (points a year over the GDP index; range -5 to 10, so 6 passes the range check).
- **But the anchor is a ceiling** (`runner/line_anchor.py`, docstring): "a year in which the arm is at or below the anchor is left as it is (the anchor is a ceiling, nothing is added)". The arm's own aggregate growth before tax is 1.74 (a) and 3.41 (b) points over the index (341c S1). 413c recorded the same: above about 1.7 (a) and 3.3 (b) the anchor "does nothing".
- So the brief's grid of 0.5 to 6% over GDP is reachable only up to about 1.7 in a and 3.4 in b. Above that, every cell would repeat the arm's own growth under a higher label. **This needs a model change, which the brief says to stop and ask about.**
- Options for the author and guru:
  1. A new anchor mode `raise` (scale the saving and accrual up, then the class returns, until the aggregate equals the target): a new lever with register, provenance and smoke rows, and a cap on how far scaling is credible.
  2. Cap the axis at the arm's own growth (0.5 to about 1.7 a, about 3.4 b) and report the boundary as "not reached" where the viability boundary lies above it.
  3. Use `line_growth` or the class returns as the route: not checked; they change what the lines are, not the aggregate.
- Recommended: 1, then S2 as written. Without it the wealth-growth boundary of part 1 cannot be found, only bounded below.

## (d) Cells and cost
- Fund return: the 413c shift (`results/413c-fund-return-asset-base/run.py`, `SHIFT = (R - 4.74)/100` on the fund's mean, spread kept, households untouched). It takes any R, so 1.5704% (r = g) needs no change. 2.5, 3.5, 4.74 and 5.5 are on the same path.
- Wealth growth x fund return: 8 growth values x 5 returns (four plus the fund-free cell) = 40; x 3 paces (x 10, 34, 70) = 120; x 3 seeds = 360 cell runs per situation.
- R: 6 values (0, 5, 10, 25, 50, 75) x 3 paces x 3 seeds = 54 per situation.
- Both situations a and b: about 830 cell runs. The brief names no situation; both are assumed, so this is a question too.
- Cost, from 433c S4 (72 cells and 6 units at 1,000 paths, 300 years, 4 workers = 18 minutes, about 14 s of wall time a cell): about 3.2 hours for the full grid, inside the 350-minute limit but near it. The coarse pass (2 seeds, 500 paths) is about a quarter of that. Split into jobs by situation.
- Early check: 427c's lien-on base cell with R 0 must reproduce (the run exits non-zero after writing outputs if not).

## Questions
1. Wealth growth above the arm's own: option 1 (new `raise` mode), 2 (cap the axis) or 3?
2. Situations a and b both, or one?
3. R ramp N: 20 with a check at 10 and 30?
