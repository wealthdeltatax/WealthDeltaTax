# 514: What could make holders take units

- **Status:** hold; agent 3 (author, 2026-12-28); after 508c and the 534c reruns
- **Agent:** 3
- **Needs:** 508c, 534c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 507c, 508c
- **Read:** `results/507c-fund-units/report.md`; `results/508c-*/`; `OA-20261225-09`; `project/WDT.md` section 7

## Goal
How many A and B holders take refunds in units moves the fund's safety a lot (507c, central a: 27.6% of paths reach tier 1 with none, 11.6% with half, none with all). That is their choice. What can the council or the rules do that makes units worth taking, and what does it cost the fund?

## Design
1. S1, design and stop: the candidate levers (dividend or retention, vesting, redemption windows, tax-payment use), which need a model change, and how a holder's value of a unit against cash can be computed. The model takes take-up as an input and cannot predict it: say what can and cannot be shown.
2. S2, after the author picks: the study.

## Added (author, 2026-12-26): S1 is merged and ruled
- Keep the price rule, receipts included, and add one arm where only the return moves it, to measure the cost.
- Levers to build for S2, each off by default with a neutrality test and smoke file: a yearly redemption cap that closes in a crash, a dividend, a small premium when units pay a bill.
- A unit is worth taking when its certainty-equivalent value is at least cash, shown over the whole grid of risk aversion and cash need.

## Touches
`results/514c-unit-takeup/`; `core/units.py`, `core/kernel.py`, `core/waterfall.py`, `levers.json`, `lever_smoke/`, `tests/model/model_v3/`, `model-specs/lever-register.md`, the budget rows in `model-specs/architecture.md`.

## Stages and session budget
S1, stop for the author. S2: build and study.

## Acceptance criteria
Each lever's value to the holder and cost to the fund, or why it cannot be stated.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
The market price (509r); wider use of units for other taxes.

## Open questions
None before S1.

## After 508c's rerun (guru with the author, 2026-12-28)

The starting figures are 507c's, from an older model. 508c changed unit refunds (the restart and lien-room fixes) and capped the pension lien. Check 507c's figures against the rerun before building on them; whether they move is not known.
