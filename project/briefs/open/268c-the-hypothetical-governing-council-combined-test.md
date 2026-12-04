# 268: The hypothetical governing council: a settled set of parameters in a stated economic situation (combined test)

- **Status:** hold
- **Agent:** none
- **Needs:** 256c, 257c, 260c, 262c, 263c, 265c, 266c, 267c, 270c
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** the briefs listed in Needs; their reports say which ideas worked
- **Read:** each of those reports; `results/final-run/` (the full split run, run 5) and `results/dashboard/` (258c's full-run slot)

## Goal
When the individual ideas have been tested or falsified, combine the most effective ones into one hypothetical scenario: a governing council that has settled on particular parameters, given a particular economic situation. The question is: what is the end state and how does it look across paths? **The four headline results of the whole scenario are the p10, median, mean and p90 over paths** (the author, 2026-12-04), for each measure below, from a full run (10,000 paths, the split run), not a screen.

## Design (to be fixed from the reports; the guru writes the final version when the Needs are done)
1. **Economic situation** (stated first): a growth case (1.1% or 2.1% on a stated asset-class reading), an adverse scenario (none, A1 to A4) and the initial conditions of the household arm.
2. **Council settings** (chosen from the winners of the individual briefs): the replacement pace and rule (fixed x, a pace governor, a funding-ratio pace), the settlement design (lien or cash, 262c), the schedule and the mean wealth-tax equivalent and income-tax equivalent it implies (260c), the corporate levy yield, timing and incidence (270c), the retirement order (266c), the phase-two pace and end state, the rate-trim rule (265c), the tolerance zone and declaration rules (267c).
3. **Outputs:** for the hypothetical council: the p10, median, mean and p90 of the time to replace the six and the nine (and the share never reached), L over GDP and L over L* by decade, fund failure, political success, P14a to P14d, delivered replacement, mean wealth-tax and income-tax equivalent, the burden on the median payer, non-payer savings, welfare (259c), and the end-state rate multiple. Comparison with the passive base and with the best single idea.
4. **Robustness:** two other economic situations and the adverse scenarios; one other seed set.
5. Dashboard: the scenario appears in the full-run slot as a labelled run.
Not to be started until the Needs have reported and the author has chosen the situation and the winners.

## Touches
`results/council-scenario/`, a full-run record under `results/final-run/`, the workflow(s) needed.

## Acceptance criteria
To be written with the final version.

## Report back
Change report as in `AGENTS.md`.
