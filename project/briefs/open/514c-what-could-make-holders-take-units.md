# 514: What could make holders take units

- **Status:** hold; levers merged (PR 361); S2 study starts once 554c's default switch is merged
- **Agent:** 3
- **Needs:** none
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

## Released 2026-12-29: order and conflicts (author, with the guru)

- Build the levers now; run no study cell until 508c and 534c are merged and the affected 508c cells are rerun.
- Build on a branch from `code/508-new-design`, not `main`: 508c's model fixes are not merged. If 508c changes the model again, merge its branch in. Open the pull request only after 508c is merged, after merging `main`. Agent 3 builds 531c, 534c, 536c, 514c in that order, each branch stacked on the one before, and they merge in that order. `runner/runner.py` is at 671 of 675 lines: new lever readers go in the modules 531c makes, not in it.
- Possible conflict: `core/units.py`, `core/kernel.py`, the waterfall hooks and `levers.json` are shared with 534c, 536c and 543c S2.
- Check 507c's starting figures against the rerun's rows before the study.

## Fix before merge (guru, from 548c, 2026-12-29)
Finding 2: `unit_price_rule` is checked and refused without `fund_units`, as the other unit levers are. Finding 1, ruled (author, 2026-12-29): when a unit pays a bill at a premium, the refund cap (`E_cash`, `paid`) rises only by what the units are worth, not by the whole bill. Add a test from the report's case.

## Added (guru, 2026-12-30)
Baseline for runs: 508c's new arms plus 554c's two lien levers, once 554c is merged. Refunds do not yet reduce the pension lien in every case (`results/552c-rules-against-code/report.md`), which moves long-run receipts. If the author has not switched the defaults by then, set the levers in the driver.

## Added (guru, 2026-12-31): what the finished briefs change
- The levers and 536c are on `main`; the branch and merge notes above are done.
- Baseline: the defaults after 554c's switch. `unit_holders` and `units_in_base` stay study settings, so the driver sets them.
- `refund_form units` with `lien_refunds` and reset timing stopped on identity I1 without the other 508c settings (546c, `project/brief-suggestions.md`). Run one small cell of each arm before the study; stop and report if it fails.
