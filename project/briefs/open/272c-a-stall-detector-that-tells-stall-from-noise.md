# 272: A stall detector that tells a real stall from noise (256c follow-up)

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 256c (done); 265c if landed (same driver family)
- **Read:** `results/council-stall/report.md`, `results/council-stall/stall.py` (stall.py loads its own copy of the council driver as module `ct`; reuse an already loaded one, or a study that loads both patches the wrong copy)

## Hypothesis
256c's S1 detector (5-year growth of payer wealth over GDP below 0.5%) fires in about 100% of paths with no stall, so every stall rule slows replacement 2 to 4 times. A detector with a lower false-alarm rate that still catches A1 to A4 would keep the fund safe without the slowdown.

## Design
Same inputs as 256c (corrected shares, household arm, E0, n 3, p 0.75, o 20 bp, seed 20261118). Detectors: **D1** longer windows (10, 15 years) on trend; **D2** level versus trend (wealth over GDP below its own 20-year trend by more than k sd); **D3** hysteresis (enter below a, leave above b, b larger); **D4** two signals together (wealth growth and receipts slope); **D5** a persistence rule (m of the last n years below threshold). Sweep thresholds. For each: false-alarm share in the none scenario; detection delay and miss rate in A1 to A4; fund failure; years to complete the six; reversals. 200 paths for the sweep, 1,000 for the best two.
**Falsify:** if no detector has a false-alarm share under 20% with fund failure under 0.5% in A1 to A4, say so and state the trade-off curve.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/stall-detector/` (driver, tables, report, workflows). Nothing under `model/`.

## Acceptance criteria
- Five detector families swept; false alarms, delay, misses, fund failure and completion time in one table.
- A trade-off curve (false-alarm share against fund failure) and a plain verdict on the best detector.

## Out of scope
Changing the waterfall draw order (model/); papers.

## Report back
Change report as in `AGENTS.md`.
