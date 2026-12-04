# 265: A council that trims rates only once replacement is complete (the author's hypothesis, tested in the right order)

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 249c and 253c (the rate rules that failed), 255c
- **Read:** `results/council-rule/report.md` (a stylised rate rule that cuts when L is high lowered the boundary from 2.24 to 1.7 to 1.9 and did not settle L; the cap of mu is 1.111); `results/council-corrected/report.md`

## Hypothesis
The author expects L to grow without limit once replacement stops being added, and the council to cut the rate slowly until L stabilises. 249c cut rates while replacement was still being added, which lowers the receipts the later steps need, so it did not test this. Test it in the right order: no rate cuts until the planned replacement is complete or paused; then trim.

## Design
Corrected inputs (255c, net financial and pension, 1.1% and 2.1%), household arm, the 217c schedule, 200 paths, x within the boundary (x of 2, 3 at 1.1%; 3, 4, 5 at 2.1%) so replacement completes in most paths. Rules: **T1** after phi6 reaches 1 and L over L* exceeds 3, the rate multiplier falls by a fixed share a year (2% and 5%) down to a floor of 0.25 and returns up to the cap 1.111 if L over L* falls below 1.5; **T2** the same but the multiplier is set to hold L over L* in a band of 1.5 to 3; **T3** T1 with the cut applied only to the top of the schedule (tau_m), the base rate unchanged. Against P0 and G1. Measure: does L stabilise (the band of L over L* by decade), the time until it does, the multiplier path (the rate the council ends at, as a multiple of today's, and as a mean wealth-tax equivalent and income-tax equivalent), how often it runs dry afterwards (the share of paths with L at zero after year 60), unmet commitments, fund failure, and what the cuts cost in refunds or the fund's capacity to meet a later stall (A1 and A2 applied after year 60). Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if L still grows without bound with the rule on (the median L over L* after year 80 above 10 at any x in range), or if the rule's cuts make a later stall fail where the passive base survives it, say so. State the equilibrium rate the council reaches, with p10 and p90, so the author's hypothesis can be read as a number.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/rate-trim/` (driver, report, csv, workflows). Nothing under `model/`.

## Acceptance criteria
- Three rules and two bases at both growths, each with the L band, the final rate multiple and the stall robustness.
- A plain verdict on "L grows and the council trims until it stabilises": the equilibrium reached, how long it takes, and whether it is stable under a late stall.
- Rule neutral equals the passive base (0 differences).

## Out of scope
Pace rules (263c, 256c); phase two (260c); the register.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.

## Progress

- **Done:** driver `results/rate-trim/trim.py` (imports the 256c and 253c drivers and the 254c wrapper; the 249c truncated replay gives the multiplier year by year), `tables.py`, workflow `.github/workflows/rate-trim.yml`. Corrected shares of 255c (68.64% and 98.17%), 200 paths, x of 2, 3 at 1.1% and 3, 4, 5 at 2.1%, bases P0 and G1 (and each base with no rule beside it), rules T1 (2% and 5%), T2 (proportional to the distance from the 1.5 to 3 band), T3 (2% and 5%, the cut on the part of the marginal rate above the base rate tau_0), scenarios none, A1L (zero growth years 60 to 79) and A2L (30% fall, year 70). Neutral check (a trim that never moves against the passive base, four cells): 0 differences; fixed point of the replay: 0 cells in the smoke runs. Smoke runs at 20 paths only.
- **Choices to state in the report:** the rule starts when a path's phi6 reaches 1 (complete; 'paused' is not used); T1 also returns up (to the cap 1.111) when L/L* is under 1.5, as the brief says; the wealth-tax equivalent is receipts over payers' wealth (the M2 reading), the income-side figure is receipts over GDP (M1a), because no income-tax equivalent is computed in the run; stabilisation is 10 years in the 1.5 to 3 band.
- **Run:** started on the push of this branch, not read (run id in the final message).
- **Next (restarted agent, when green):** add `rate-trim-read.yml` modelled on `council-stall-read.yml` with the run id, read `tables.md`, `table_all.csv`, `compare.csv`, write `results/rate-trim/report.md` (the plain verdict: the equilibrium multiple with p10, median, mean, p90, the time to it, the stall robustness; the falsifier: median L/L* after year 80 above 10), the change report, update the PR.
- **State:** hold (run started, not read)
