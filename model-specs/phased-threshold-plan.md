# Plan: a phased threshold (start high, lower slowly)

Status: plan, not built (guru, 2026-12-06). Nothing here is a brief yet. Release order is at the end.

## The question
The WDT is meant to start at a high threshold `W_min` and lower it slowly. Every study so far fixed `W_min` (policy value £150,000, author 2026-12-04; the legacy £2m is stale). 249c varied only a slow start of the rate. What the descending threshold does to revenue, pace, the fund and the beneficiary bloc is unexplored.

## What changes when the threshold descends
1. **The payer set grows over time.** `tau(W)` is anchored at `W_min` (`tau_0` there, rising to `tau_m`). Lowering `W_min` shifts the whole curve down the wealth axis: the top already pays near `tau_m`, the newcomers near the threshold pay `tau_0`. Revenue then ramps by new payers, not only by rates.
2. **Bracket creep is already there.** A fixed real threshold is overtaken as wealth outgrows GDP (237c), so the payer set grows even with no policy change. The phase-in is on top of it; the study must separate the two.
3. **The beneficiary bloc and revenue pull opposite ways.** A lower threshold turns non-payer beneficiaries into payers (smaller bloc) and raises revenue (faster retirement of the six). This is the central trade-off, and the bloc measure of 296c is what quantifies it.
4. **The corporate levy carries the early years.** It is collected from companies from day one, whatever the threshold. With a high threshold and few payers, the levy (293c) may be most of the early revenue; the tranche region found there matters most for the start.
5. **The cap and the rate shape interact.** The threshold ratio is one of the three dials of 294c's reshaped schedule; a time-varying threshold is the same dial moving. 294c's ceiling and decile tables are the end-state of the path.
6. **The fund (L) builds slowly at first.** Small early receipts give a small early fund; the 249c result (slower replacement keeps L from running dry) may now come from the threshold instead of the rate.
7. **Outside the model:** restructuring ahead of an announced path (assets moved below a coming threshold, companies, trusts), and the tranche-three opacity of paper 6a. Named as limits, as with the corporate levy.

## What has to exist
To be checked by the agent at S1 of the model brief, not assumed: whether `base.py` builds the payer lines for one fixed `W_min` (architecture B2 says so), so a time-varying `W_min(t)` needs the lines below the threshold to be kept and entered as the threshold passes them, with their embedded gain and basis; and whether the household arm's year loop can take a per-year threshold. This is a model change (budget table in `architecture.md`; `arm.py` is at 329 of 330 lines).

## The path to define
`W_min(t)`: start `W_hi`, end `W_policy` (£150,000), duration N years, shape (linear in `ln W`, or exponential), and the trigger: calendar, or a council rule (lower the threshold only when the six-tax replacement is on track and the fund is above a floor). A calendar path is the first study; the triggered rule second.

## Release order
1. Now: 293c (levy), 294c (relaxed cap), 295c (horizon), 296c (beneficiary bloc output). The whole system first (author).
2. Then a model brief (code): `W_min(t)` as an option, default constant, neutral check 0 differences; scoped after 296c shows where the base and arm code stand.
3. Then a study brief: calendar paths (grid of `W_hi`, N, shape), both situations, success vector (project/decisions.md, 2026-12-06), with 293c's levy regions and 294c's schedules as inputs. The triggered rule after.
4. Then 288c is redrafted and released: the headline is read from the phased design, the fixed threshold being its limiting case.

## Questions for the author
1. Start and end: `W_hi` as a pound figure or a multiple of the median house price per adult (the register uses the latter for `W_min`)? Candidates: 20, 10 and 5 times the policy threshold.
2. Is the end point always £150,000, or part of the swept space?
3. Do the six taxes retire in step with the threshold (coupled) or follow revenue as now (decoupled)?
4. Calendar first, then a council-triggered rule: agreed?
