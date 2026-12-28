# 508: The new design, rerun in full

- **Status:** underway; agent 6 (author, 2026-12-28); first core run done (991 of 999); the diagnosis run passed all eight failed cells; next: fix into the model, merge `main`, full rerun
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-25
- **Depends on:** 499c, 500c, 505c, 507c, 510c, 511c, 516c, 518c, 519c (all merged)
- **Read:** `results/508c-new-design/plan.md` (on `code/508-new-design`); `results/516c-code-against-design/report.md`; `results/488c-confirmation/`, `results/489c-tails/`, `results/505c-area-rule/`, `results/500c-deferred-bills/`

## Goal
See whether the chosen policy and its safety results still hold under the design as now ruled.

## Decisions (author)
- Full reruns are accepted: recent briefs have changed much (2026-12-25). Run as written; S1 put it at about 225 runner-hours (2026-12-26).
- Area against end-point is open: run both (2026-12-26).
- **Soft resets stay the central behaviour (2026-12-27).** The death auction is the most disruptive route for a family and is likely to be planned around. The declaration cells run with `soft5` only.

This brief replaces S1's plan where they differ (the plan predates 518c and 519c).

## Design
1. **Three arms on current main**, so that only the design differs: control (today's defaults); new-area; new-endpoint. New arms: `route_d_timing reset`, `route_d_resets soft5`, `death_waiver any`, `settlement_floor on`, `lien_refunds on`, `estate_refund on` (only a final-valuation refund, never the estate passing), `refund_form units`, `refund_start low`, `refund_cap_shares lower`, the unit ledger with a start-up loan of 5% of GDP (20 years at `debt_real_rate_pct`; fund top-ups and surplus releases keep back what is unrepaid), and the central inputs below.
2. **488c's set:** the three policies, 37 scenarios, 3 seeds of 1,000 paths. Then 489c's tail size (10,000 paths) on the six worst scenarios of the new-area arm, re-picked, both new arms.
3. **Behaviour inputs** (guru's proposal apart from the resets; the author may change them). Extremes on the two central scenarios only:

| Input | Central | Extremes |
|---|---|---|
| Voluntary Route D resets | `soft5` | `death`, `fall` |
| Route B bills | `sale` | all `lien` |
| A and B refunds taken as units | half | none, all |
| Bills paid in units (`bill_share`: share of each bill) | half | none, all |
| Vesting | 5 years | 0, 10 |
| Redemption after vesting | half of vested units a year, half in a crash | none, all, a rush in a crash |
| Forced-reset lien | off | on |

4. **One lever at a time**, from new-area, central scenarios: Route D `annual`; `death_waiver none`; `settlement_floor off`; refunds `today`; cap `received`; `fund_units off`.
5. **Rate:** tau_0 4%, plus one matched cell at 5.5% (area arm, central scenarios); report the receipt gap. No other recalibration.
6. **Declaration cells** (replace the old 20% auction cell; guru's proposal, the author may change the values), on new-area, central scenarios: declared/true 0.5, 1 and 2, hazard (`I-D14b`) 5% and 20%, `route_d_auctions on`; each cell one ratio for all holders. Report what the honest and the misdeclaring holder pay, and receipts.
7. **Corporate levy**, central scenarios: the levy phased in as corporation tax retires (411c's coupling), and a much smaller levy (guru's proposal: a quarter of the rates). First check the coupling runs with the top-up and the current council; if it needs a model change, stop and report.
8. **Read out** 488c's frontier and 489c's bounds for all arms, side by side; whether Fast T2 at 40 to 80 is still the recommendation; which levers move the result.
   - The fund's loss where it refunds after a crash against shares it could not sell (an honest 10, 100, 10 ends above 10, accepted by the author).
   - Unit refunds sold at (1 - d), d = 0, 10, 20 and 30% (509r), computed from the saved series; the fund's books do not change.
9. **End-point tests** (guru's reading of the qualities, the author may change them): the figure for each, both rules side by side, before recommending: receipts in years 1 to 30; tier 1 and 2 paths; the gain from bunching a rise or declaring high before a fall; the median retirement year and fund size at year 100.

## Labels the report must carry
- With `soft5` and `death_waiver any` there is almost no death auction: the declaration cells rest on the yearly auctions, not on what death reveals.
- Under `reset`, saving enters the basis at the true price for a misdeclarer too.
- Under `annual` with no auctions on (the one-lever cell) a corrective auction can lower a value and refund; no holder there declares falsely.
- Windowed rows: Route D reset bills are delayed, unit refunds are not.
- All-`lien` extreme: the lien is not reduced by refunds on other routes.
- The "refunds today" cell also drops the floor, the lower-of cap, the unit ledger and the loan.
- Every figure outside the levy cells rests on the full corporate levy from year 1.

## For the charts (author, 2026-12-27: add, then restart core)
Add the missing columns of `results/524c-explorer-inputs/report.md` section 1 (branch `code/524-explorer-inputs`, PR 342) to all blocks, core included, in the driver's `work()`, with `E.KEYS` or `E.OWN` entries. No model change: leave out any that needs one and say so. On one cell, check that the existing numbers are unchanged and the new columns are filled. Push without starting a run; **the author cancels core run 52107826233 and restarts it.**

## Touches
`results/508c-new-design/`, a workflow named `508c-*`. No model change beyond the fixes the author agreed (the I1 check and restart) and those of S3 point 2.

## Stages and session budget
- S1: plan and cost. Done.
- S2: merge `main` into `code/508-new-design`, write the driver, time and test one cell, then the runs. That first cell has declaration with all the new-arm levers together; stop and report if it is refused or wrong. Push.
- S3 (author, 2026-12-28), replaces "central, tails" after the first core run:
  1. Let core run 52176463481 finish; start no central or tails from it. Commit its rows as `rows-core-first.csv`.
  2. Diagnose every failed cell (I1) and fix the cause, not only the check. A fix that leaves every passing cell's numbers as they were goes ahead. One that adds a rule or bound to the model, or moves passing cells, stops for the author first. Test each fix.
  3. After 540c is merged, merge `main`, so both speedups and the fix are in one commit.
  4. Rerun core, central and tails in full from that commit (tag as before). Tails: the union of the worst six scenarios of the area and of the end-point arm, both arms, 489c's new seeds (538c's ruling, applied here by the guru).
  5. Compare every rerun core cell-seed with `rows-core-first.csv`: identical apart from what the fix moves, each difference listed.
- S4: report, pull request. The report labels the auction cells: the model holds a lower bid's value high (fixed in 534c).

Cost, scaled from S1's plan (rough): 28 central cells instead of 21, about 235 runner-hours in all.

## Acceptance criteria
- The control arm reproduces the merged studies' cells where they overlap, or the difference is explained.
- A table of all arms, and a plain list of defaults to switch for the author to rule.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Switching a default; the market price (509r); the papers.

## Open questions
None.
