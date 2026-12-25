# 502: Self-declaration: check rates and smoothing

- **Status:** done; PR 326 merged and retired 2025-12-25
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 499c (and through it 505c): the rate rule and refund rule change the incentives
- **Read:** `results/478c-tolerant-zone-repinned/report.md`; `results/499c-share-refunds/`; `OA-20261224-04` sections 3.8 and 4.3

## Goal
How much the chance of a check, and the freedom to smooth a jump, favour self-declared assets over priced ones.

## Design
1. Check rates below and above 5% a year. Keep apart: the chance of a check, the chance it catches a given misstatement, the cost when caught, and a sale or death that reveals the value.
2. Smoothing: a jump declared evenly over several years or windows against the same jump assessed at once (listed assets cannot smooth). Windows 1 to 7. Route D has no periodic bill under 500c's `reset` timing, so there the choice is when to reset.
3. Strategic timing around sales. Honest declaration is the control. Under today's rules, and under the area rule with 499c's cap and floor. Under the area rule smoothing may gain little: show it.

Added 2026-12-25: `refund_start low`; the S1 design's session rulings (Route C auctions) stand.

Added 2026-12-25 (guru): one case set for the 499c floor, a holder who sells part, spends or gives before a declared spike, then recovers. Show whether `refund_start low` leaves any gain over honesty.

## Touches
`results/502c-checks-smoothing/`, a workflow named `502c-*`; a study lever only if a case needs one, with its tests and `model-specs/` rows.

## Stages and session budget
- S1: design and `--plan`. Push. S2: run, report, pull request.

## Acceptance criteria
- A table of gain against honesty by check rate, asset route, jump size and window.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default; detection technology; the papers.

## Open questions
None.
