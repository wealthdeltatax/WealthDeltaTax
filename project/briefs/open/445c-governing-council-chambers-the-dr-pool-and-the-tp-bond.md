# 445: Governing Council chambers: the DR pool and the TP bond

- **Status:** ready; assigned to agent 6 (author, 2026-12-18); split out of 444c S4
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 415c (run 10's base); 434c (the household arm's per-person net positions, merged PR 253); 443c and 444c (read only; this brief does not wait for them and is rerun on their definition if it changes)
- **Read:** `project/brief-suggestions.md` ("Governing Council chambers: what the model should measure for DR and TP", with the TP bond rulings); `results/ldw-household/report.md`; `results/headline/run.py` and `model-specs/household-arm-paths.md`; `project/coverage-gaps.md`

## Goal
Measure what the model can say about two Governing Council chambers from the household arm: who sits in the DR pool and how much of it benefits, and who the TP bond lets in and what it costs them. Measures and ranges only; no chamber design, no legitimacy rule, no paper headline.

## Decisions (author, 2026-12-18)
- DR is a random draw of adults who are neither TP nor FS (mandatory in the draw, serving optional). The DR vote share and the nay threshold are fixed, not tied to population.
- TP membership is a refundable bond: bond = max(floor, b x stated net worth), in cash, held in an index-linked government instrument, refunded at par plus the safe return at any time, cooling-off of at least one year (a council parameter). Forfeiture (harassment, intimidation, bribery, corruption, espionage) is enforced by existing watchdogs and is not modelled. A third party may fund someone's bond, with the statement disclosed at proposal time.
- Bond size, floor, b and the cooling-off are council parameters: swept, no default chosen by the model. Acceptance of drawn service is a labelled switch, no default. The individual is the unit (household net position split equally over adults). A range wherever the evidence gives no single value.

## Design
1. **S1: the grid and predictions (read only), then stop for the guru.** DR: the pool (non-TP, non-FS adults) by decile and age; its beneficiary share (net gainers under the schedule) at each rate level; acceptance as a function of the stake (a labelled switch, no default). TP: the bond grid (floor x b), TP size, its revenue share, its mean net bill, the share of TP who are net beneficiaries, carry against net position, and a flood test (a third party funding many bonds). Predictions written before the run.
2. **S2: the driver and the run** (`[dry]`, `[run]`; the caller from the current template: branch `code/NNN*`, the tag in the concurrency group). Three seeds; per-path outputs stored.
3. **S3: the report.** The measures as ranges, what is no longer comparable with the single-chamber figures, the unknowns named (the acceptance rate, the data for stated net worth), predictions scored.

## Touches
`results/chambers/` (driver, report, tables; workflow `445c chambers`); no model change.

## Stages and session budget
S1 (stop), S2, S3; each ends with a push.

## Acceptance criteria
Every measure above with seeds and ranges; the switches labelled with no default; the predictions scored; the unknowns named.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the driver's tests.

## Out of scope
Chamber design, a legitimacy rule, forfeiture, a paper headline, spouse transfers and defined-benefit schemes, political and practical implementation.
