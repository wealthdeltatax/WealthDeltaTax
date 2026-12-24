# 499: Share-route refunds in cash or units: the cap and the floor

- **Status:** unassigned; after 505c merges its lever
- **Agent:** none
- **Needs:** 505c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** 505c S1
- **Read:** `model/model_v3/core/kernel.py` (module docstring, `_refund_cash`, `_route_tax`, `verify_C`, `rebase`); `papers/legacy/5_Valuing_Wealth.md` sections 4.3, 5.2; `7b` appendix B.3 and E.7 (the Custodian rotates handed-over shares out); `OA-20261224-04` sections 2.4A and 3.1

## Goal
Build and test the author's refund rule for self-declared shares, so that a declared spike gains nothing and the fund never pays cash against value it did not receive.

## Decisions (author, 2026-12-24)
- The fund will sell handed-over shares to take correlated liabilities off its balance sheet. Refunds are paid in cash or SWF units; shares the fund still holds may be returned.
- **Cap:** a refund never exceeds what the fund got for the holder's shares (plus any it still holds and returns). Holder and fund both want them sold high.
- **Floor, as well:** the fund keeps at least the tax owed on the gain still left over the starting value, F(now) - F(start). This is what an honest holder owes under the area rule.
- No authority judges whether a valuation or a crash was real.

## Design
1. Lever `share_refund`: `units` (today, default, byte-identical) or `proceeds` (cap and floor). Built for `assessment_rule area`; say what it does under `endpoint` or refuse it.
2. The fund's sale of shares: a lag in years (0, 1, never) and a discount on the sale price (0 and a stated range), study settings. Unsold shares are returnable in kind. A sale realises the true value, never a declared one the market will not pay.
3. Define mechanically and report: "start" (entry, or the low before a rise), several rises and falls, a fall below the start, part sales, dilution and splits (work in fractions of the holding), death and the heir.
4. **Cases:** true 5 then 8, declared 8, 15, 50, 150 for one year; a real 10, 100, 10 sold at the top and unsold; with verification 0 and 5%. Then the largest gain over honest declaration on a grid of spike size and true growth.
5. The guru's figures to check against (reconstructed schedule): uncapped cash refunds give 14.1 (declared 50) and 34.4 (150) against 6.8 honest; the cap alone gives 8.0; cap and floor 6.8.

## Touches
`results/499c-share-refunds/`, a workflow named `499c-*` if a run exceeds 2 minutes; `model/model_v3/core/kernel.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: reproduce the cases on today's rule and on uncapped cash. Push. S2: the lever, the grid, report, pull request.

## Acceptance criteria
- Lever off byte-identical.
- With the lever on, the fund's cash refunds to a holder never exceed what it realised from that holder's shares; a test.
- The largest advantage over honesty stated, and where.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default; an auction on Route C (not asked for under this rule); the papers.

## Open questions
None at the start. Put to the author what the report finds about "start" and unsold shares.
