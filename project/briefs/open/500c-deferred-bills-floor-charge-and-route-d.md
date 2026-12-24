# 500: Deferred bills: the floor, a Route D charge and what the model does

- **Status:** ready; agent 3
- **Agent:** 3
- **Needs:** ~505c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `model/model_v3/core/kernel.py` (`_route_tax`, `settle_D`, `settle_B`, `step_year`, `step_death`); `core/pension_lien.py`; `papers/legacy/5_Valuing_Wealth.md` sections 3.2, 4.2, 4.4, 6; `project/inbox/to-openai/20261224-01-deferred-bills-and-spikes.md`

## Goal
Make the deferred routes do what the author describes, and measure the choices still open.

## Decisions (author, 2026-12-24)
- Route D: the owner still self-values every window; the value is checked only as a statistical outlier. The bill is calculated then and charged only at sale.
- Net worth is taxed, not an asset. Nobody goes into debt for a WDT bill: tax is taken only down to net worth at the threshold, and the rest is written off.
- A deferral charge on Route D goes in as a lever.

## Design
1. **S1, read and hand cases.** For Route B lien, Route D and the pension lien: how the balance arises, grows, is cancelled by refunds, and is settled at sale, death and the horizon; what happens to the unpaid part (`unpaid_B`, `unpaid_D`). Say where paper and code differ. Reproduce 10, 100, 10 on each.
2. **S2, levers, all default off:**
   - a floor: a deferred settlement never takes net worth below the threshold, the rest written off and recorded. Net worth is all routes together;
   - a deferral charge on the Route D balance (a real rate; Route B's `lien_rate` is the model);
3. Under the area rule (505c) a deferred bill cancels on a round trip; run the hand cases under both rules if 505c's lever is on main. Read-outs: the hand cases under each, and on the recommended policy (Fast T2, band 40 to 80, two centrals) the amounts written off and the change in receipts, fund and retirement year.

## Touches
`results/500c-deferred-bills/`, a workflow named `500c-*`; `model/model_v3/core/kernel.py`, `core/pension_lien.py`, `levers.json`, the runner, their tests, smoke files and `model-specs/` rows. 505c and 499c edit `kernel.py` too: merge main before the pull request.

## Stages and session budget
- S1: the read and hand table. Push. S2: levers, study, report, pull request.

## Acceptance criteria
- Levers off: rough run byte-identical.
- With the floor on, no hand case ends below the threshold because of a deferred bill; written-off amounts are recorded.
- The paper against code differences are listed with file and line.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Switching a default; the papers (501w); Route C (499c); the rate rule (505c).

## Open questions
None.
