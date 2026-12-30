# 552: The 30 December lien, auction and outside-owner rules against the code

- **Status:** done; PR 356 merged and retired 2026-12-30
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-30
- **Depends on:** none
- **Read:** `project/WDT.md` 4.4 to 4.10, 5.1, 9.6, 10.3; `project/WDT-auctions.md`; `code/508-new-design` (model)

## Goal
A list of where the model differs from the rules ruled after 508c's arms were set, and whether any difference would change a 508c headline.

## Design
- One row per rule: the rule, what the code does (file and line), the lever if any, the difference, the size of a build, and whether 508c's figures depend on it.
- Lien (4.10): what it covers, rate, refunds first, when due (change of owner, death, leaving; not a kept auction or reset), written off at the threshold, no limit.
- Auctions (`WDT-auctions.md`): retention, bids below zero, no bid, corrective fall unrefunded.
- Outside owners of unlisted companies (9.6): what the levy code would need.
- Reading and small local cases only. No model change, no runs.

## Touches
`results/552c-rules-against-code/report.md`, `project/brief-suggestions.md`.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Every row cites code. The report's first lines say which differences matter to 508c, if any.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Building anything.
