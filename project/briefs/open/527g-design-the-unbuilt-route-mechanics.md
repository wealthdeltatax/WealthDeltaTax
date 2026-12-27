# 527: Design route changes, Route B borrowing and Route D sales and auctions

- **Status:** review; spec written, three questions open
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** corrective auction bill timing (A11); payment choices for a kept asset's auction bill (A12); whether a part's price sets the other parts (A15)
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** none
- **Read:** `project/WDT.md` sections 3 to 5, 10 and 12; `project/WDT-attribution.md` 2.6; `model/model_v3/core/kernel.py` (`_route_tax`, `settle_B`, `settle_D`, `rebase`, `declare`, `annual`, `step_death`); `results/516c-code-against-design/report.md`; the three 516c entries in `project/brief-suggestions.md` (window delays a reset bill, liens reduced only by own route, a corrective auction can refund)

## Goal
A specification the code role can build from without asking, for the parts of WDT.md 4.2, 4.4 and 4.6 that section 12 lists as not built. Design only: no code, no model runs.

## Design
`model-specs/route-moves.md`, one section for each:
1. **Route change at a window (4.2).** What enters the change in net worth; what happens to a D basis, an unpaid lien and the refund cap (5.3) when the asset leaves or joins a route; C shares not yet sold.
2. **Route B payment (4.4).** Sale, lien, private loan, liquidity facility, move to D. The facility is still being designed (4.10): specify only what the other parts need from it.
3. **Route D events (4.6, 4.7).** Sale, voluntary auction, corrective auction (raises only; no bid means worth nothing), soft and hard reset, death. For each: the value used, the bill, when due, what refunds it first.
4. **What the model should carry.** Which of these change aggregates enough to model, which holder rule each needs (who moves, who sells) marked **[model]**, and the smallest build order. Each new behaviour is a lever, off by default.

Where WDT.md does not settle a case, do not choose: give the options, a recommendation and why, in one list for the author. Where the spec and the code differ, say which the design says is right.

## Touches
`model-specs/route-moves.md`, `project/progress/527g.md`, `project/brief-suggestions.md`.

## Stages and session budget
- S1: points 1 and 2 with their questions. Push.
- S2: points 3 and 4, the full question list, a draft build brief as `hold`. Push.

## Acceptance criteria
Every case has a worked example with numbers. Every rule cites a WDT.md point or is on the author's list. No rule that reads intent (2.1).

## Checks to run
`check_agent_docs.py` and `build_lane_plan.py --check`.

## Out of scope
Code, `WDT.md` itself, the liquidity facility's price and funding, Route C auction behaviour beyond what a route change needs.

## Open questions
Collected in the spec.
