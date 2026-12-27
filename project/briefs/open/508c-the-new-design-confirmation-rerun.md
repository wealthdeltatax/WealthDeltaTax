# 508: The new design, rerun in full

- **Status:** ready; agent 6 (author, 2026-12-26); second of the chain, after 511c in the same session
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-25
- **Depends on:** 505c, 500c (merged); 499c; 507c
- **Read:** `results/488c-confirmation/`, `results/489c-tails/`, `results/505c-area-rule/`, `results/500c-deferred-bills/`

## Goal
See whether the chosen policy and its safety results still hold under the design as now ruled.

## Decisions (author, 2026-12-25)
Full reruns to check the updated assumptions are accepted: recent briefs have changed much.

## Design
1. **Two arms on current main**, so that only the design differs: today's defaults, and the new design (`assessment_rule area`, `route_d_timing reset`, `death_waiver any`, `settlement_floor on`, `lien_refunds on`, refunds in units as 499c and 507c build them). Behaviour inputs (resets, Route B payment, unit take-up and redemption) at one labelled central, with the far ends as extra cells.
2. 488c's set: the three policies, 37 scenarios, 3 seeds of 1,000 paths. Then 489c's tail size (10,000 paths) on the six worst scenarios of the new arm, re-picked.
   From 499c: `refund_start low`, A and B take-up of units half, with none and all as cells; Route D refunds as 507c builds them (the choice applies only to a proven price). From 507c: the ledger, with a loan size the author picks after 507c.
   Report the fund's loss where it refunds after a crash against shares it could not sell (an honest 10, 100, 10 ends above 10, accepted by the author).
   **Rate rule (author, 2026-12-25):** run the new design under both `area` and `endpoint` (built by 510c), so three arms with the control. The refund cap follows 510c's result, as the author rules it. The 5.5% matched cell is for the area arm.
3. **Read out** 488c's frontier and 489c's bounds for both arms, side by side; whether Fast T2 at 40 to 80 is still the recommendation; which levers move the result (one at a time on the central scenarios).
4. Rates unchanged (tau_0 4%), plus **one matched cell at tau_0 5.5%** on the central scenarios (author, 2026-12-25); report the receipt gap. No other recalibration.
5. **Behaviour inputs** (guru's proposal, the author may change them), central then extremes, extremes on the two central scenarios only:

| Input | Central | Extremes |
|---|---|---|
| Voluntary Route D resets | soft, every 5 years (`soft5`) | `death`, `fall` |
| Route B bills | `sale` | all `lien` |
| A and B refunds taken as units | half | none, all |
| Bills paid in units | half of units held | none, all |
| Vesting | 5 years | 0, 10 |
| Redemption after vesting | half | none, all, a rush in a crash |
| Forced-reset lien | off | on |

The start-up loan's size is the author's pick after 507c; 507c proposes the term, at `debt_real_rate_pct`.

## Added (author, 2026-12-26; replaces what differs above)
- New design arms: `refund_cap_shares lower`; the start-up loan is 5% of GDP, and fund top-ups and surplus releases keep back what is unrepaid.
- One added cell on the two central scenarios: Route D auctions at 20% a year. Report receipts, tiers and what 506c measured as the trade-off (smaller largest gain, smaller cost of declaring low).
- Report unit refunds sold at (1 - d), d = 0, 10, 20 and 30% (509r), computed from the saved series; the fund's books do not change (author, 26 December).

**Wait for 516c (author, 2026-12-26):** S1, the plan, may go ahead. Do not start S2's runs until 516c has reported and any fault it finds is fixed or ruled.

**Wait for 518c (author, 2026-12-26):** new arms run with `estate_refund on` (if 518c adds the lever; only a final-valuation refund, never the estate passing). The 20% auction cell is replaced by declaration cells on the two centrals, `route_d_auctions on`. Proposal (guru, the author may change): declared/true 0.5, 1 and 2, hazard 5% and 20%. Report what the honest and the misdeclaring holder pay, and receipts.

## Added (author, 2026-12-26, after 516c and 517c; replaces what differs above)
- **Run as written**, about 225 runner-hours (the S1 plan is on `code/508-new-design`).
- **Faults:** 519c is merged first. Label the windowed rows (reset bills delayed, unit refunds not) and the all-`lien` extreme (lien not reduced by other refunds).
- **Corporate levy:** on the two centrals add the levy phased in as corporation tax retires (411c's coupling), and a much smaller levy (guru's proposal: a quarter of the rates). First check the coupling runs with the top-up and the current council; if it needs a model change, stop and report. Say every other figure rests on the full levy from year 1.
- **Estates and declarations:** as 518c builds them.
- **End-point tests** (guru's reading of the qualities, the author may change them; write the figure for each, both rules side by side, before recommending): receipts in years 1 to 30; tier 1 and 2 paths; the gain from bunching a rise or declaring high before a fall; the median retirement year and fund size at year 100.

## Touches
`results/508c-new-design/`, a workflow named `508c-*`. No model change.

## Stages and session budget
- S1: plan and cost. Push. S2: the runs. S3: report, pull request.

## Acceptance criteria
- The control arm reproduces the merged studies' cells where they overlap, or the difference is explained.
- A table of both arms, and a plain list of defaults to switch for the author to rule.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Switching a default; the market price (509r); the papers.

## Open questions
None.
