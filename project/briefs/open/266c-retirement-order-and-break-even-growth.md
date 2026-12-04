# 266: Does the order of retirement matter for growth and for the boundary? (break-even test now, with 261c later)

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 246c, 255c; read 261c (the efficiency table) if it exists
- **Read:** `model/model_v3/levers.json` (`retirement_order: ascending_by_receipts`); `model-specs/swf-redesign.md` section 6 (the nine taxes, phi_k, the steps); `results/phase-two/report.md`; `results/efficiency/` if 261c has landed

## Hypothesis
The model retires the six in ascending order of receipts. Retiring the most distortionary taxes first buys more efficiency per pound of demand D, and a growth gain of even a few tenths of a point could move the boundary more than any rate setting. 261c will size the efficiency; this brief does the model side and the break-even, so it can start now.

## Design
Corrected inputs (255c, 1.1% and 2.1%), household arm, 200 paths. Retirement orders for the six phase-one taxes: ascending by receipts (today), descending, and three fixed orders chosen from the tax bases' own features (property taxes first, business taxes first, transaction taxes first); the order within phase two as well (VAT, NICs, income tax and the reverse). For each: the D path (% of GDP by year), the boundary, the success curve, delivered replacement. **Break-even growth:** for each order other than today's, the extra growth (percentage points a year, added as the 237c all-class gain for the years after each tax is retired, in proportion to the share retired) that it needs to give the same boundary as the ascending order, and what growth effect 261c's literature range implies for it (if 261c exists; otherwise leave the column empty and say so). Say which order has the best D profile, and which needs the smallest growth effect to beat the others. Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if the order changes the boundary by less than its interval and the break-even growth is above any plausible effect, say the order does not matter at this level and stop.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/retirement-order/` (driver, report, csv, workflows). Nothing under `model/` unless the order cannot be set by driver; then a default-off option with a test.

## Acceptance criteria
- Five orders for phase one (and the phase-two orders) with D path, boundary and delivered replacement.
- The break-even growth table; the 261c column filled if 261c has landed.
- A plain verdict: does the order matter.

## Out of scope
The efficiency literature (261c); the nine-tax time (260c).

## Report back
Change report as in `AGENTS.md`.
