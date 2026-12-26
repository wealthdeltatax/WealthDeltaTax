# 509: The market price of fund units

- **Status:** ready; agent 2 (author, 2026-12-26); queued after its present work
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-25
- **Depends on:** 507c
- **Read:** `OA-20261225-04`; `results/507c-fund-units/`

## Goal
What would set the traded price of a unit against its unit price, and whether the model could say anything about it.

## Decisions (author, 2026-12-25)
Arbitrage on a stale or discounted price is left to the market. This work comes after the ledger.

## Design
1. Evidence: traded funds and trusts against net asset value, redemption gates, tax credits traded at a discount. Cite what is opened.
2. Whether paying tax at the unit price holds the market price near it, when it would not (a downturn with few bills, concentrated holders), and what data a model would need.
3. Recommend: model, stress as an input, or leave out.

## Touches
`research/notes/509r-unit-market-price.md`.

## Acceptance criteria
A recommendation with sources.

## Checks to run
None beyond the document checks.

## Out of scope
Building a market model; setting issuance or vesting rules.

## Open questions
None.
