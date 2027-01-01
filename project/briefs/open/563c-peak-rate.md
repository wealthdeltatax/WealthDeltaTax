# 563: Peak rate: refund a fall at the rate it fell from

- **Status:** ready; S0 merged, S1 reviewed (pull request 386); S2 next
- **Agent:** 5 (took over from agent 2, out of tokens, 2027-01-01)
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-01
- **Depends on:** 505c, 508c, 562c
- **Read:** `project/WDT.md` 3.2 to 3.6, 5; `core/kernel.py` (`assess`, `refund_claim`, the death step); `results/508c-new-design/report.md` (area against end-point); `results/562c-claim-ratios/design.md` and `report.md`

## Goal
End-point is simple and collects more early, but a rise and fall back loses money for good, most for smaller fortunes. Measure a third rule that keeps end-point's rises and removes that loss, beside area and end-point, before the author rules on `WDT.md` 3.4.

## Decisions (author, 1 January)
End-point is favoured: simpler, and more revenue early. The loss on a real rise and fall should not fall hardest on smaller fortunes. Study this rule; it is not ruled.

## Design
**The rule.** A change in net worth is rated at the marginal rate of the **higher** of the old and new net worth: rises as end-point today, falls at the rate fallen from. In code, a third value `peak` of `assessment_rule`: `tau(max(W_new, W_prev) / idx) x (W_new - W_prev)`, and in `refund_claim` the rate at the wealth before the fall. Cap, floor (the end-point form, so one thing changes), route allocation, threshold, death and the levy unchanged.

Note for the report: under end-point today the rate below the threshold is zero, so a fall to below it refunds nothing. Show what that costs now.

**Study**, area, end-point and peak side by side:
1. 508c's two central cases and its worst-case scenarios: receipts by period, refunds, tier 1 and 2, retirement year, fund, written off. Crash years apart: the refunds due at once and the fund's lowest point.
2. Single holders, on 562c's drivers: its matched paths; round trips from GBP 1m, 10m, 100m (one step, climb in steps then one fall, one jump then fall in steps), with and without tax paid from the asset and the floor.
3. **Climb slowly, drop once:** declare a rise in small steps, then the fall in one figure, repeated, by a holder with tax paid earlier. Under peak the fall can be refunded at more than was paid on the way up, out of earlier tax. Report how much, and whether the floor stops it.
4. 562c's best cheat, noisy yearly declarer and high-and-hold, re-run under peak.
5. Giving in life: the giver's fall is refunded at the old rate, so much more than under end-point. Report it on 561c's cases.

## Touches
`model/model_v3/` (`core/kernel.py`, `runner/switches.py` or where the rule is read, `levers.json`, `lever-register.md`, `lever_smoke/563c-peak-rate.json`), `model-specs/architecture.md` (budget rows), `tests/model/model_v3/`, `results/563c-peak-rate/`, a workflow named `563c-*`.

## Stages and session budget
- S0: the two lien fixes (added below), own pull request, merged before S2.
- S1: the value, tests, smoke entry, pull request. Check: hand cases and the other two rules byte-equal.
- S2: study, after 562c is merged.
- S3: report in plain words, with what peak gives up.

## Acceptance criteria
`endpoint` and `area` byte for byte as after S0. Peak equals end-point on any path that only rises. A single up-and-down returns exactly what was paid, where cap and floor allow. I1 passes.

## Checks to run
Model tests for the rule; `standard-checks` on the pull request.

## Out of scope
Changing the default; wealth-banded refund caps (the cap is not what causes the loss).

## Open questions
None.

## Added (guru, 2027-01-01): from 561c, 562c and 521c
- 561c: under end-point a whole gift refunds nothing (the rate at wealth left is zero); under area, tier 1 paths go from 30 to 77% at share 1 (W0-a). Peak rate refunds a gift at the old rate: run 561c's shares 0, 0.5 and 1 under peak and report tier 1 and the fund first.
- 561c: 508c's driver drops a lever set back to its first value; check each cell differs (560c note).
- 562c, moved here from its wording pass: trace one yearly random-spread case and say where the extra tax comes from (caps, unit refunds, bills not collected), with total tax, present value and end wealth under all three rules. Label strategies that use the true value as upper bounds; say catch figures rest on assumed look rates and errors.
- Unit prices (562c suggestion, checked by reading): without `fund_units` the price follows the holder's return path, not the fund (`WDT.md` 7.1). 508c's settings turn `fund_units` on; single-holder drivers do not. Say which is used.

## Added (guru, 2027-01-01): S0, two lien fixes (moved from 560c)
Do these first: S2 here and 560c's full run both need them. Own pull request.
- **Lien interest.** Ruling A3 (`model-specs/route-moves.md`): interest is part of the bill and left out of the change. By reading, not tested, `core/kernel.py` `step_year` accrues `LB` and `LD` before `assess` and leaves `LBp` and `LDp`, so a year's interest counts as a fall and is partly refunded. `lien_rate_fund` is on by default since 554c. Confirm with a hand case, fix, and give the size on a small run.
- **Forced reset.** `forced_reset_lien on` carries a death bill to the next death, against `project/WDT.md` 4.10 (552c). Repay it at death, or say why the lever should be removed.

## Handover (guru, 2027-01-01)
- S1 reviewed and accepted, with its `delta` window reading and its two line-budget rises.
- S2 runs from current `main` once pull request 386 is merged. Progress and both change reports: `project/progress/563c.md`.
- S2 must show by fortune size how much less than was paid a single up-and-down returns when the tax comes out of the holding (S1 hand case: 0.963 returned on 0.984 paid).
