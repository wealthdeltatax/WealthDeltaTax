# 507: Fund units in the fund and the council

- **Status:** done; PR 329 merged and retired 2026-12-26
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-25
- **Depends on:** 499c (the units paid out and paid back each year)
- **Read:** `model/model_v3/core/revenue.py` (`fund`), `core/waterfall.py`, `core/council.py`, `core/council_policy.py`, `core/stepping.py`; `OA-20261225-04`; `project/decisions.md` 2026-12-25

## Goal
Carry fund units into the fund and the council: what outside holders own, what that does to cash, the reserves and the policy.

## Decisions (author, 2026-12-25)
- The fund and its units are significant enough to model: the ledger, the council's response and holder behaviour, now. The market price is a later task (509r).
- A fixed supply, splittable; new issuance beyond it takes a vote of unit holders. The state holds all units at the start.
- A refund passes state units to the holder at the unit price; units paid as tax come back. Redemption by the fund for cash waits for a council vesting period.
- The state running out of units is the fund failing, as with cash refunds (guru's reading).

## Decisions added (author, 2026-12-25, after S1; they replace S1's report where they differ)
- Units claim **L only**: price is L's net assets over supply; redemption is paid only from L, deferred and counted if short; S never pays it. Say in S2 how the start-up loan reaches L.
- Price struck on assessment day; the government owes the start-up loan, size swept; unit growth is deducted from M1c.
- **Route D refunds (author, replaces 499c's rule for D):** after a sale, hard reset or death auction the holder chooses cash or units, at the same take-up share as A and B; after a soft reset, units only. C stays units only. Test each case.
- Unit refunds reduce the pension lien first (499c did not build this).
- Report the government's loan beside the fund's value: the opening price is not unencumbered public wealth.

## Design
1. **S1, read and plan.** How the household arm's flows reach `fund`, S and L, the waterfall and the council today; where units enter; whether the unit price can follow the fund's return with no loop back into the households (expected; say if not). Report before building.
2. **The ledger:** state and outside units per path and year, unit price, units issued, returned and redeemed. Cash not paid out as refunds and not received as tax both show.
3. **The council and reserves** count outside units as claims: the runway, cover and release read the state's share, not the whole fund. Say which of S and L gives up units.
4. **Behaviour, labelled inputs:** share of A and B refunds taken as units; share of bills paid in units; redemption after vesting (never, part, all); redemption rising in a crash; vesting 0, 5, 10 years.
5. **Read out** on the recommended policy: the state's share over time, its lowest and whether it reaches zero; receipts in money and in units; tier 1, tier 2, short paths, completion, retirement year; cash against units in the worst scenarios.

## Touches
`results/507c-fund-units/`, a workflow named `507c-*`; `core/revenue.py`, `core/waterfall.py`, `core/council*.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: read and plan. Push. S2: ledger and council. Push. S3: study, report, pull request.

## Acceptance criteria
- With no units issued, output byte-identical.
- Units are conserved: state plus outside equals the supply in every path and year; a test.
- With all refunds in units never redeemed, against cash refunds, the difference is explained line by line.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
The market price (509r); issuance votes; the household refund rules (499c); changing a default.

## Open questions
None.
