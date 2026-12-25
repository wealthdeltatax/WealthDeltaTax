# 499: Refunds in fund units: the cap and the floor

- **Status:** ready; agent 6 (rewritten 2026-12-25)
- **Agent:** 6
- **Needs:** ~500c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24; rewritten 2026-12-25
- **Depends on:** 505c S1 (merged)
- **Read:** `model/model_v3/core/kernel.py` (module docstring, `_refund_cash`, `_route_tax`, `verify_C`, `rebase`); `papers/legacy/5_Valuing_Wealth.md` sections 4.3, 5.2; `OA-20261224-04` sections 2.4A and 3.1; `OA-20261225-04`

## Goal
Build and test refunds paid in fund units, with the cap and floor, so that a declared spike gains nothing and the fund never pays out value it did not receive.

## Decisions (author, 2026-12-24 and 25)
- Shares paid as Route C tax are gone: sold or moved under the fund's mandate. They are not returned.
- **Route C and D refunds are in fund units. Route A and B holders choose cash or units.** Refunds reduce any lien first.
- Units are issued and used at the **unit price**. They can pay the holder's later tax at once; selling them waits for a vesting period set by the council.
- Units, and cash refunds, count in the holder's net worth.
- **Cap:** refunds never exceed what the fund got for the holder.
- **Floor:** the fund keeps at least the tax owed on the gain still left over the starting value, F(now) - F(start).
- **Supply (author, 2026-12-25).** A fixed supply of units; splitting is allowed. The state starts with all of them: a refund passes some of the state's units to the holder, and units paid as tax come back. New issuance beyond the supply takes a vote of unit holders, separate from the council. The state running out means the fund has failed, as it would with cash refunds (guru's reading of the author; say so if the model needs otherwise).
- A stale unit price is for the market to settle; no rule is added.
- No authority judges whether a valuation or a crash was real.

## Design
1. Lever `refund_form`: `today` (default, byte-identical) or `units` as above, with cap and floor. Built for `assessment_rule area`; say what it does under `endpoint` or refuse it.
2. Study settings: the share of A and B refunds taken as units (0, half, all); vesting 0, 5, 10 years; unit price moving with the fund's return.
3. "What the fund got": cash paid; for shares, the sale proceeds, or their value when received while unsold (guru's proposal, test it). Define and report "start" (entry, or the low before a rise), several rises and falls, a fall below the start, part sales, dilution and splits, death and the heir (who inherits the units).
   The kernel today caps a refund at the current value of the state's units; 500c's hand case 2 shows it pays 7.50 of 15.59 assessed. Under this brief the cap is what the fund received.
   Keep three uses apart: paying tax at the unit price, sale to another holder (moves ownership, no fund cash), and redemption by the fund for cash after vesting (fund cash out).
4. A bill paid in units cancels units and brings in no money that year: report receipts in money and in units apart, and the fund's cover with units counted as claims.
   Report the state's share of units over time, its lowest value and whether it ever reaches zero. The market price of units is not modelled (OA-20261225-04 asks for it; the model has no market for them).
5. **Cases:** true 5 then 8, declared 8, 15, 50, 150 for one year; a real 10, 100, 10; verification 0 and 5%. Then the largest gain over honest declaration on a grid of spike size and true growth. Include a holder at the threshold after a crash, who has no later bill to use units on.
6. The guru's figures for cash refunds, to check against (reconstructed schedule): uncapped 14.1 (declared 50) and 34.4 (150) against 6.8 honest; cap alone 8.0; cap and floor 6.8.

## Touches
`results/499c-share-refunds/`, a workflow named `499c-*` if a run exceeds 2 minutes; `model/model_v3/core/kernel.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: reproduce the cases on today's rule and on uncapped cash. Push. S2: the lever, the grid, report, pull request.

## Acceptance criteria
- Lever off byte-identical.
- With the lever on, refunds to a holder never exceed what the fund got for them; a test.
- The largest advantage over honesty stated, and where.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default; an auction on Route C; Route D timing (500c); the papers.

## Open questions
None at the start. Put to the author what the report finds about "start" and unsold shares.
