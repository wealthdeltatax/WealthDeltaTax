# 272: A stall detector that tells a real stall from noise (256c follow-up)

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 256c (done); 265c if landed (same driver family)
- **Read:** `results/council-stall/report.md`, `results/council-stall/stall.py`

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

## Progress

- **Done:** driver `results/stall-detector/detect.py` (imports the 256c driver; only the detector changes: the rule is 256c's S1G1, the pace governor plus hold and n raised to 4 while the flag is on), `tables.py`, workflow `.github/workflows/stall-detector.yml`. 34 detectors in five families (D1 windows 10 and 15 with five thresholds; D2 level against a 20-year trend, k 1 to 5; D3 hysteresis; D4 wealth growth with receipts falling; D5 persistence m of n), plus the references P0, G1 and 256c's S1G1. Inputs of 256c (s 68.64% and 98.17%), x of 3, 4 at 1.1% and 4, 5 at 2.1%, scenarios none and A1 to A4, 200 paths; the references and the two best at 1,000 paths (chosen by the driver: fund failure under 0.5% averaged over the stall cells, then the lowest share of path-years on in none). Neutral check (each family with a detector that never fires against G1): 0 differences in ten. Smoke runs at 20 paths only.
- **Choices to state in the report:** false alarm is read two ways, share of paths that ever fire in 100 years and share of path-years on (the first is near 100% for most detectors); a detection counts inside the stall years plus 10 (A4: its first fall, years 30 to 40); paths already on at the stall's start are reported apart; D2 leaves at k/2; D2 starts at year 25.
- **Run:** started on the push of this branch, not read (run id in the final message).
- **Next (restarted agent, when green):** add `stall-detector-read.yml` modelled on `rate-trim-read.yml`, read the tables, write `results/stall-detector/report.md` (one table, the trade-off curve, the plain verdict and the falsifier), the change report, update the PR.
- **State:** hold (run started, not read)
