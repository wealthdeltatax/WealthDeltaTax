# 271: Price the state's risk in the taxpayer welfare comparison (WFR follow-up)

- **Status:** done; retired 2026-12-05 (PR 60; priced state risk: WDT is not cheapest for the taxpayer at supported prices; CGT with deferral, then consumption tax)
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 259c (done)
- **Read:** `results/welfare-check/report.md` (sections 2, 3 and 6), `results/welfare-check/wfr.py`

## Hypothesis
259c ranks six tax systems at equal expected revenue, which values the state's risk at nothing. At the market price of risk the ranking reverses (stock and consumption taxes cheapest; flat WDT about -2,800 bp against -900). A fair comparison prices the risk the state takes on in a wealth-delta system (refunds in bad years, receipts in good ones) and the stabilisation cost of the systems whose revenue is volatile.

## Design
Use `wfr.py`. Add an explicit state-risk cost: (a) a risk premium on the variance of receipts at 0, a low, a central and the market price of risk; (b) the cost of a revenue buffer sized to a stated share of years (the model's L and L*). Re-rank the six systems at each pricing, at the model's own revenue level (0.476% of wealth a year) and at 2 and 3 times it. Say at what price of risk the ranking flips, and which price the evidence supports (cite sources, fetched not remembered).
**Falsify:** if the ranking is unchanged across the supported prices, say so; if it flips inside them, state the system that wins on each side.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/welfare-risk/` (driver, tables, report, workflows). Nothing under `model/`.

## Acceptance criteria
- Six systems, four risk prices, three revenue levels, with path-sampling intervals.
- The flip price stated, with the evidence for the supported range.
- A plain verdict on which system is cheapest for the taxpayer once the state's risk is priced.

## Out of scope
Papers; the old paper's corrections; non-payers.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

```
Change report
- Task: 271c, price the state's risk in the taxpayer welfare comparison
- Files changed: results/welfare-risk/risk.py (driver), tables.py, report.md, results.json, sweep.csv, flips.csv, tables.md; this brief. wfr.py imported unchanged. No model/ change; no workflow (the driver takes 141 s, so it ran in the session).
- What is different now: the six systems (ten versions) are ranked at eleven prices of the state's risk, three revenue levels and three growth cases, with a reserve cost. At the supported prices (about 0.2 to 0.9 of the asset's market price, centre 0.5) the cheapest system for the taxpayer is CGT with full deferral up to 0.3 to 0.5, then the consumption tax, then at the full market price the stock tax; the flat and progressive WDT are never cheapest at g11 or g21. With no extra growth the progressive WDT is cheapest to 0.6 to 0.7. The flat WDT beats the income and stock taxes only below about 0.4 to 0.5 and the consumption tax only below 0.29 (g11).
- New or changed interfaces: none.
- Acceptance criteria: six systems, four prices (0, 0.2, 0.5, 1), three revenue levels, with 95% path-bootstrap intervals: met (tables.md); flip prices stated with the evidence: met (report sections 3 and 4; the evidence is the Green Book Discount Rate Review 2026, Arrow-Lind, the CJBS 125-year report, fetched, summaries read); plain verdict: met (above).
- Deviations from the brief: the price is a share (theta) of the asset's own premium, not a Sharpe-ratio or variance premium, so it moves with the growth case; the mapping from the Review's premium (1%, 1.9%, 0.5%) to theta is my arithmetic. The target is fixed at the pound target of price 0, so at theta 1 the numbers differ from 259c's q (the code reproduces 259c's q at theta 1 with its own convention: flat WDT -2,800 bp). The reserve is sized from one holder's receipts (an upper bound for a pooled fund), not from the model's L and L*. No Actions run.
- Risks / follow-ups: for the author: (1) the supported range of theta is an inference from a project premium, and the evidence does not price a wealth-delta stream directly; (2) the verdict is for a one-asset representative taxpayer, so it does not show the WDT's risk-sharing is worthless, only that it is not free once priced; (3) a version with the model's pooled receipts and fund (L, L*) would size the reserve properly; (4) the Review figures come from a fetch summary, not the full PDF read end to end.
- Instruction friction: none
- Verification: driver run (141 s); receipts() equals wfr.simulate to 2e-16; the 259c q figures reproduced; one bug found and fixed during the work (the bootstrap reference for the gap to flat WDT); check_agent_docs.py and build_lane_plan.py --check: see the commit. Not run: any test, rough-run (no model change).
- Overview sections likely needing an update: the welfare comparison (259c) summary: its ranking holds only at price 0.
- Commit / branch: brief/271
```
