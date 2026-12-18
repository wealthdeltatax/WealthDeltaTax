# 444: The beneficiary envelope, part 2: the sweep and the report

- **Status:** hold; waits for 443c; agent 4 (author, 2026-12-18)
- **Agent:** 4
- **Needs:** 443c, 415c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 443c (the model update and the definition); 415c (run 10's base); 435c (R); 434c; 436c; 433c
- **Read:** 443c's definition and cost note; `results/run10/report.md`; `project/brief-suggestions.md` ("The beneficiary envelope"); `project/coverage-gaps.md`

## Goal
Map the space the author described: how much of the last three taxes the WDT can retire (rho) at what rate, while the funding is feasible, and how large and how durable the beneficiary block is across that space. The output is a map, not a solution: the viable region (breach at or near zero and the refund promise kept), the block's four time measures over it, and where both are good. The block is an outcome; the nine's completion is not a failure.

## Decisions (author, 2026-12-18)
The 443c decisions stand: rho a council parameter; the rate level and shape swept; failure = breach against the promised rho and the refund promise; the block time measures labelled, not a pass mark; R a separate costless arm; the individual the unit; a materiality sweep; no legitimacy rule yet. A range wherever the evidence gives no single value.

## Design
1. **S1: the grid and predictions (read only), then stop for the guru.** Axes: rho (0 to 1 on the last three), the schedule's rate level and shape (the 434c scales and shapes, cap lifted and labelled above 100%), pace x (run 10's), fund return (3.5, 4.74, 5.5) and growth (the situations a and b at their own anchors; no `raise`), R as an arm (0, 25, 50, 75), the materiality cut as a sweep. The cost from 443c; the predictions written before dispatch (the block against rho and rate; where it is not monotone; time to majority).
2. **S2: the driver and the run** (`[dry]`, `[run]`; the caller from the current template: branch `code/NNN*`, the tag in the concurrency group). Per-path outputs stored; three seeds.
3. **S3: the report.** The viable region (breach, refund promise) with the block's four time measures overlaid; the block's materiality version; the combined-funding condition by cell; **the open-loop map the council's legitimacy rule will be designed from** (which direction moves the block up where it is below 50%: say what the map shows, do not design the rule); the 432c items (the sensitivity to the fund return and the fund size; what in 430c's numbers is no longer comparable; no paper headline until the author chooses one).
4. **S4: the chamber measures** (secondary; from the note "Governing Council chambers"): the DR pool (non-TP, non-FS adults) beneficiary share with acceptance as a function of the stake (a labelled switch, no default); the TP bond grid (bond = max(floor, b x stated net worth)): TP size, its revenue share, its mean net bill, the share of TP who are net beneficiaries, carry against net position, a flood test. Forfeiture is not modelled.

## Touches
`results/beneficiary-envelope/` (driver, report, tables; workflow `444c beneficiary envelope`); no model change.

## Stages and session budget
S1 (stop), S2, S3, S4; each ends with a push.

## Acceptance criteria
The viable region and the block's time measures over it, with seeds and ranges; rho = 1 at the base reproduces 443c's check; predictions scored; the unknowns named (the pace limit, the data for thresholds).

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the driver's tests.

## Out of scope
The council's legitimacy rule; a paper headline; spouse transfers and defined-benefit schemes; political and practical implementation.

## R is a behavioural-feedback hypothesis (author clarification, 2026-12-18; OA-20261218-06)
R is not an exogenous spending cut and not a free saving. The hypothesis: lower-income households face a lower tax burden under the WDT; their disposable income rises; their need for state support falls; support spending therefore falls as a consequence of the tax relief. "Costless" describes the accounting (no separate cost is imposed on top of the tax change), not an empirical claim. Keep the R arm separate from the core results and labelled as this hypothesis. The driver wrapper (an exogenous ramp of size R) stays as the first, simple form; the report states that the real mapping from relief to reduced support (which support responds, the lag, which households, and whether it reaches expenditure) is untested and is the next question, and the R size is swept as a range, never one value.
