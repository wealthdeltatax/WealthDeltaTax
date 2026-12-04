# 265: A council that trims rates only once replacement is complete (the author's hypothesis, tested in the right order)

- **Status:** ready
- **Agent:** none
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
