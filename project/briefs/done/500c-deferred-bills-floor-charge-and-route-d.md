# 500: Route D resets and Route B liens

- **Status:** done; PR 323 merged and retired 2025-12-25
- **Agent:** 3
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24; rewritten 2026-12-25
- **Depends on:** none (505c S1 is merged)
- **Read:** `model/model_v3/core/kernel.py` (`declare`, `_route_tax`, `settle_D`, `settle_B`, `step_year`, `step_death`); `core/pension_lien.py`; `papers/legacy/5_Valuing_Wealth.md` sections 4.2, 4.4, 6.4 and 11; `OA-20261225-01` and `-02`

## Goal
Make the model do what the author and the paper describe for Route D, keep Route B liens as ordinary debts, and measure what that changes.

## Decisions (author, 2026-12-25; they replace those of 24 December)
- **Route D carries only a basis.** The owner still self-values each window, checked only as a statistical outlier. Those values create no bill.
- A bill arises at a sale, a soft reset (self-declared), a hard reset (auction, the owner may keep the asset) or death. A compulsory auction follows a valuation body flag. The bill is the change from the last basis.
- **A reset bill is due at once.** A voluntary reset cannot be deferred. There is no Route D balance and no deferral charge.
- **Death forces a reset** by inheritance auction for unreset Route D assets. A hard or soft reset within a grace period (a council parameter, such as 5 years) is taken as the basis and avoids the auction. A low soft reset is accepted: the heir is taxed and the later sale or reset collects.
- A lien on a forced reset may be considered: a council option. A state or fund liquidity facility is a service apart from the tax.
- **Route B: an existing lien is a debt** and reduces net worth in later assessments. The bill being assessed is not subtracted before it is calculated. The pension-gain lien is a Route B lien.
- Deferring or paying is the holder's choice and risk.
- Nobody goes into debt for a WDT bill: tax is taken only down to net worth at the threshold, the rest written off.

## Design
1. **S1, read and hand cases.** How the kernel and the household arm treat Route D today (it accrues `A_D` from each assessment) and the Route B and pension liens; where paper and code differ, with file and line. Hand cases for 10, 100, 10 (no reset; soft reset at the top; sold at the top), and immediate payment against Route B deferral. Report before building.
2. **S2, levers, defaults as today:**
   - `d_timing`: `annual` (today) or `reset` (basis only). Under `reset` other routes are assessed with Route D counted at its basis;
   - `death_waiver`: none, hard reset only, or any reset, within a grace period in years. The paper (§6.4) lets only a hard reset qualify; the author's words include a soft one, so run both;
   - `forced_reset_lien`: off or on;
   - a floor on deferred and forced settlements: net worth over all routes never ends below the threshold, the rest written off and recorded.
3. **Route B:** keep `lien_netting` `net`. Refunds reduce the lien first.
4. **Read-outs** on the recommended policy (two centrals, under `area`, `endpoint` beside it): receipts and their timing, the fund, the retirement year, amounts written off. Reset behaviour is an input, so run labelled cases: reset only at death; every 5 years; soft reset on a fall (the refund-seeking case).

## Touches
`results/500c-deferred-bills/`, a workflow named `500c-*`; `model/model_v3/core/kernel.py`, `core/pension_lien.py`, `levers.json`, the runner, their tests, smoke files and `model-specs/` rows. 499c edits `kernel.py` too: merge main before the pull request.

## Stages and session budget
- S1: read and hand table. Push. S2: levers, study, report, pull request.

## Acceptance criteria
- Levers at today's values: rough run byte-identical.
- Under `reset`, 10, 100, 10 with no reset owes nothing.
- At a constant value and no lien rate, a Route B deferrer and an immediate payer have the same net worth and the same later bills. With a moving value, report the difference.
- With the floor on, no hand case ends below the threshold because of a WDT bill; written-off amounts are recorded.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Changing a default; refunds in units (499c); the rate rule (505c); the papers.

## Open questions
None.
