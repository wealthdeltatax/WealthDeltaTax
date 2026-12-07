# 299: The phased design: reserve fill, refund guarantee and the payers as the threshold falls

- **Status:** hold
- **Agent:** 4
- **Needs:** 294c
- **Length:** 3
- **Asks:** redraft Goal and Design when 298c and 294c are merged and read; the guru does it with the author
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 293c, 296c (done), 294c, 298c
- **Read:** `model-specs/phased-threshold-plan.md` (the plan and the author's rulings); `results/corporate-levy-tranche/report.md`; `results/beneficiary-bloc/report.md`; `results/relaxed-cap/report.md` (294c); `results/threshold-path/report.md` (298c); `model/model_v3/core/revenue.py` (the fund, S and L)

## Goal
Show what happens to the reserves, the refund guarantee, the payers and the corporate levy's share as the threshold is lowered along calendar paths, assuming political support. The aim is a map for the council, not a chosen path.

## Decisions (author, 2026-12-06)
- In the first phase the fill rate of the reserves matters more than tax replacement: it is the proof of the refund guarantee. Political support is assumed (no stall detector).
- Start about £10m (proof of concept, swept); end about £150,000 (half a house, swept: £75,000 to £600,000); calendar paths first, then a council-triggered rule. Retirement coupling (coupled or decoupled) is a council decision: show both; the guru's default for the base is decoupled.

## Design (outline; to be redrafted at release)
1. **Grid:** `w_start` {£10m, £5m, £2m, £1m} x duration N {20, 40, 60, 100} x shape {log_linear, slow_early, slow_late} x `w_end` {£75k, £150k, £300k, £600k}; the 268c council, both situations, scenario none and A1 to A4; levy at the 293c K giving net 0, 0.5, 1 and 2% of GDP; schedule from 294c (central and one reshaped); retirement decoupled and coupled.
2. **Report per cell and decade:** the fund's size and its fill rate (% of GDP a year; years to a stated reserve); the refund coverage ratio (the share of paths where a stated crash, A1 to A4, is fully refunded); payers and net receipts by decile; the levy's share of inflow; the bloc (M16); tax replacement as a secondary row.
3. **Seed reserve.** For each threshold path, the smallest seed reserve at launch (% of GDP) that gives 99% and 99.9% of paths no unpaid refund in years 1 to 5 (301c found 22 to 23% of paths in (a) fail in year 2 at a full-breadth launch with an empty fund): the guarantee's cost in the early years, and how a high starting threshold shrinks it, since few payers owe few refunds.
4. **Success is the vector** (project/decisions.md, 2026-12-06), as a map, no pass line.

## Touches
`results/phased-design/` (new), `.github/workflows/phased-design.yml`, `project/agents/friction-log.md`.

## Stages and session budget
To be written at release.

## Inputs and early check
To be written at release (the early check is that a degenerate path equals the fixed-threshold 268c).

## Acceptance criteria
To be written at release.

## Checks to run
To be written at release.

## Out of scope
The council-triggered rule (a later brief); behavioural response; the headline (288c).

## Open questions
To be settled at release.

## Implementation notes
<!-- progress:start -->
- **Done:** / **Next:** / **Decisions:** / **Gotchas:** / **Not run:** / **State:** (pushed commit)
- **Resume:** branch `code/299-phased-design`, first action `git fetch origin main`
<!-- progress:end -->
