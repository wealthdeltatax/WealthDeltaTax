# 272: A stall detector that tells a real stall from noise (256c follow-up)

- **Status:** done; retired 2026-12-05 (PR 55; best detector D5_n10_m8: 13% hold on in no-stall path-years, fund failure 0.0 to 0.3%, 33 years against 56; misses 30 to 49% of one-off falls)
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

## Progress

- **Done:** driver `results/stall-detector/detect.py` (imports the 256c driver; only the detector changes: the rule is 256c's S1G1, the pace governor plus hold and n raised to 4 while the flag is on), `tables.py`, workflow `.github/workflows/stall-detector.yml`. 34 detectors in five families (D1 windows 10 and 15 with five thresholds; D2 level against a 20-year trend, k 1 to 5; D3 hysteresis; D4 wealth growth with receipts falling; D5 persistence m of n), plus the references P0, G1 and 256c's S1G1. Inputs of 256c (s 68.64% and 98.17%), x of 3, 4 at 1.1% and 4, 5 at 2.1%, scenarios none and A1 to A4, 200 paths; the references and the two best at 1,000 paths (chosen by the driver: fund failure under 0.5% averaged over the stall cells, then the lowest share of path-years on in none). Neutral check (each family with a detector that never fires against G1): 0 differences in ten. Smoke runs at 20 paths only.
- **Choices to state in the report:** false alarm is read two ways, share of paths that ever fire in 100 years and share of path-years on (the first is near 100% for most detectors); a detection counts inside the stall years plus 10 (A4: its first fall, years 30 to 40); paths already on at the stall's start are reported apart; D2 leaves at k/2; D2 starts at year 25.
- **Run:** started on the push of this branch, not read (run id in the final message).
- **Next (restarted agent, when green):** add `stall-detector-read.yml` modelled on `rate-trim-read.yml`, read the tables, write `results/stall-detector/report.md` (one table, the trade-off curve, the plain verdict and the falsifier), the change report, update the PR.
- **State:** NEEDS THE AUTHOR (study read; report written)

## Implementation notes

Result (`results/stall-detector/report.md`): falsifier not escaped on the strict reading (share of paths that ever fire: minimum 39%, D2 k=5, fund failure 0.75%); escaped on path-years on (five detectors under 20% with fund failure under 0.5%). Best: D5_n10_m8 (8 of the last 10 yearly five-year growths below 0.5%): on in 13% of no-stall path-years, 33 years to complete the six (256c S1G1 56, G1 30), fund failure 0.0 to 0.3% at 1,000 paths in all 20 cells. Cost: misses 30 to 49% of the one-off falls, about 10 years late on long stalls, and political success under a stall falls below the 75% line in A1 and A3 at 1.1% x4 and 2.1% x5 (S1G1 holds about 99%). No recommended pace.

```
Change report
- Task: 272c A stall detector that tells a real stall from noise
- Files changed: results/stall-detector/{detect.py,tables.py} driver and tables; results/stall-detector/{report.md,tables.md,detectors.csv,tradeoff.csv,stage2.csv} results; .github/workflows/stall-detector.yml study run; .github/workflows/stall-detector-read.yml prints the tables; this brief
- What is different now: five detector families (34 detectors) swept against the 256c hold; trade-off curve and a verdict on the best detector
- New or changed interfaces: none
- Acceptance criteria: five families swept: met; false alarms, delay, misses, fund failure, completion time in one table: met (report Table 1; false alarm read two ways); trade-off curve: met (tradeoff.csv, efficient flag; summarised in the verdict); plain verdict on best detector: met (D5_n10_m8, with costs). Falsify clause: strict reading (ever fired) not escaped, path-year reading escaped by five detectors
- Deviations from the brief: false alarm read two ways because "ever fired" saturates near 100%; sweep 200 paths, best two plus references at 1,000; table_all.csv and results.json stay in the run artifact, not committed
- Risks / follow-ups: the best detector lets political success fall under 75% in some stall cells; a late-stall variant (A1L, A2L) was not run; draw-order change out of scope
- Instruction friction: none
- Verification: neutral check 0 differences in ten; report figures built by script from the CSVs, count of detectors under both limits checked by script; python -I project/tools/check_agent_docs.py and build_lane_plan.py --check run below
- Overview sections likely needing an update: council/stall section (256c follow-up)
- Commit / branch: brief/272-stall-detector, PR 55; runs: study 47414333803, standard checks 47414344557, read 47423632792
```
