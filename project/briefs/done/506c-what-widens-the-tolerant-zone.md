# 506: What widens the tolerant zone for the wealthiest

- **Status:** done; PR 328 merged and retired 2026-12-26
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 505c S1 (the area rule); 499c and 500c levers are read where merged
- **Read:** `results/478c-tolerant-zone-repinned/{s2b-zone.md,s3-haircut-and-zone.md,s3.py}`; `results/505c-area-rule/`; `project/decisions.md` 2026-12-24

## Goal
For the rich lines with existing wealth grandfathered, a declared value within about 0.98 to 1.02 of the true one changes lifetime wealth by at most 1% (478c). Find what sets those edges and what moves them outward.

## Decisions (author, 2026-12-24)
0.98 to 1.02 is not bad, being possibly several million pounds of room, but whatever can widen the zone is worth knowing.

## Design
1. **S1, why the edges are there.** On a few rich lines, one path set: split the cost of declaring 0.95 and 1.05 into its parts (rate read, refunds and their caps, shares handed over, verification, death and heir, compounding of the fund's stake). Say which part sets each edge. Report before the grid.
2. **S2, one lever at a time** from the recommended policy, then the best two or three together:
   - assessment rule (end point, area); the curve's parameters and threshold, at equal revenue where 505c gives a set;
   - verification and auction rates, including none; verification at death;
   - refund rule (today's, 499c's units and vesting) and lifetime refund cap; Route D timing, resets and the floor (500c);
   - assessment windows; how long the misdeclaration lasts; asset mix by route; fund return and discount rate.
3. **Read out** both edges at ε 1, 2 and 5% for grandfathered and honest opening; the pounds of room that is on 10m, 100m and 1bn; revenue inside the zone against honest; and the largest gain any declaration outside it makes.
4. **A wider zone only counts if it is error tolerance.** Mark every lever that widens it by weakening the penalty or opening a gain, with the size.

5. Use 499c's rule as built (`refund_start low`). Route C can now be auctioned (author, 2026-12-25): include it among the check rates.

## Touches
`results/506c-tolerant-zone-width/`, a workflow named `506c-*`; no model change expected.

## Stages and session budget
- S1: decomposition and `--plan`. Push. S2: grid, report, pull request.

## Acceptance criteria
- The control reproduces 478c's zone under today's rules.
- A table of edges by lever, with the revenue and largest-gain columns.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Choosing a setting; the papers.

## Open questions
None.
