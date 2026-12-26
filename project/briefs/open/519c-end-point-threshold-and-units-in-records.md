# 519: End-point bills stop at the threshold; units count in the records

- **Status:** ready; agent 5 (author, 2026-12-26); merge before 518c's pull request and 508c S2
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 516c
- **Read:** `results/516c-code-against-design/report.md` (findings 5 and 6, hand cases H2 and H3); `project/WDT.md` 3.6, 7.6; `core/kernel.py` (`assess`), `core/revenue.py` (the walks)

## Goal
Two faults that would distort 508c's comparisons are fixed.

## Decisions (author, 2026-12-26)
Fix these two. Windowed reset bills and liens across routes are only labelled.

## Design
1. Under `assessment_rule endpoint` with `settlement_floor on`, an ordinary bill is no larger than net worth less the threshold; the rest is written off (3.6). With the floor off, as before.
2. Units count in net worth in both walks' `payers`, `entries`, `exits`, `fall_through`, `wbase` and `wtau`. Without `fund_units`, byte for byte as before.
3. Falls below the threshold under end-point (516c finding 6, second half) stay: they follow from the rule.

## Touches
`model/model_v3/core/kernel.py`, `core/revenue.py`, `core/stepping.py` if it keeps its own records, `tests/model/model_v3/`.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
- H2: under end-point the bill is 1,000 pounds (151,000 less 150,000), net worth after 150,000.
- A holder above the threshold only through units is counted as a payer.
- Control cells (floor off, no units) byte for byte as before.

## Checks to run
The test files written here and the rough run; `standard-checks` on the pull request.

## Out of scope
Every other 516c finding.

## Open questions
None.
