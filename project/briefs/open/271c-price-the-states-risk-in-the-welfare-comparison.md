# 271: Price the state's risk in the taxpayer welfare comparison (WFR follow-up)

- **Status:** ready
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
