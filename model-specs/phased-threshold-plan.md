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

## A fact from 296c that changes the start
In the base, 50% of households are payers at the £150,000 threshold (every wealth line from D6 up is over it), not the 1% the guru assumed when briefing 296c. So the end state has half of households paying; a £10m start has a tiny payer set, and the whole path from £10m to £150,000 is the path from a few thousand payers to half the population. It also means the bloc test at 50% sits on the payer share itself: read the first year above 50% together with how many payers are better off (296c reports both).

## What has to exist
To be checked by the agent at S1 of the model brief, not assumed: whether `base.py` builds the payer lines for one fixed `W_min` (architecture B2 says so), so a time-varying `W_min(t)` needs the lines below the threshold to be kept and entered as the threshold passes them, with their embedded gain and basis; and whether the household arm's year loop can take a per-year threshold. This is a model change (budget table in `architecture.md`; `arm.py` is at 329 of 330 lines).

## The path to define
`W_min(t)`: start `W_hi`, end `W_policy` (£150,000), duration N years, shape (linear in `ln W`, or exponential), and the trigger: calendar, or a council rule (lower the threshold only when the six-tax replacement is on track and the fund is above a floor). A calendar path is the first study; the triggered rule second.

## Release order
1. Now: 293c (levy), 294c (relaxed cap), 295c (horizon), 296c (beneficiary bloc output). The whole system first (author).
2. Then a model brief (code): `W_min(t)` as an option, default constant, neutral check 0 differences; scoped after 296c shows where the base and arm code stand.
3. Then a study brief: calendar paths (grid of `W_hi`, N, shape), both situations, success vector (project/decisions.md, 2026-12-06), with 293c's levy regions and 294c's schedules as inputs. The triggered rule after.
4. Then 288c is redrafted and released: the headline is read from the phased design, the fixed threshold being its limiting case.

## Rulings (author, 2026-12-06)
1. Start: about £10 million, as a proof of concept; the system starts slowly and carefully and the threshold is lowered. This also removes much political risk. To be tested, not assumed. The start is swept (candidates £10m, £5m, £2m, £1m) and shown beside the fixed-threshold limiting case.
2. End: £150,000 is half the price of a house (two buyers or a dependant, no mortgage), which gives the start of a moral argument for taxing people with an assured home before people who rent and are insecure. The value is swept (suggest £75,000, £150,000, £300,000, £600,000), not fixed.
3. Coupled or decoupled retirement: the author does not know; it is a council decision. Show both, with a recommendation (below).
4. Calendar paths first, then a council-triggered rule: agreed.

## Rulings, second round (author, 2026-12-06)
- **What the early phase is for:** the fill rate of the reserves matters more than tax replacement in this period: it is the proof of the refund guarantee. The study shows the effects as the threshold is lowered, assuming political support (no stall, no reversal).
- **The choices belong to the council.** The threshold path, the retirement coupling, the steps: the author does not fix them. The council (taxpayer, government and public representatives) is designed to make the best decision it can over many variables and unknowns in the moment. The studies therefore map consequences under named rules and do not pick a path.

## What the first phase study reports (replaces success for this phase)
Per year and path, by threshold path: the fund's size and its fill rate (% of GDP a year and years to reach a stated reserve); the refund coverage ratio (fund against the refunds owed in a loss year, in the calm base and in a crash A1 to A4: the share of paths where a stated crash is fully refunded); the number of payers and the net WDT receipts by decile; the corporate levy's share of inflow; the bloc (296c) and the six's retirement only as a secondary row. With political support assumed, the stall detector is off and its absence is stated.

## Recommendation on retirement (guru; a default for the base study, not a ruling)
Decoupled for the base study: the six retire as cash allows (the 188g rule the repo already has), the threshold follows its calendar. Reasons: (a) it keeps the threshold path and the retirement path as two separate things, so the study can say what each does; (b) coupling hides which of the two causes a stall; (c) coupled retirement can spend ahead of cash, the failure the fund design exists to prevent. Show the coupled variant as the triggered rule of the second study: the threshold steps down only when the previous retirement milestone is met and the fund is above a floor. That is the council's real choice; the study shows both and the council decides.

Two cautions. At £10m very few households pay, so the WDT raises little and the six cannot start retiring from it: the early years are carried by the corporate levy (293c) alone, which makes 293c's regions the first thing to read. And from £10m to £150,000 the threshold falls by a factor of about 67 (4.2 in ln W): the shape and length of the path matter more than its two ends, so the grid must include slow-early and slow-late paths and report revenue and the bloc by decade.

## The triggered rule: coupled retirement (317c, code, 2026-12-08)
Setting `threshold_path` `path: 'triggered'`, with the 298c fields `w_start`, `shape` (`log_linear`, `slow_early`, `slow_late`) and `steps` (default 14; `years` is not used), and the trigger fields `milestone`, `floor`, `dwell`. Default `path: 'fixed'` is unchanged.

**The ladder.** `w_0 = w_start > w_1 > ... > w_steps = 1` (multiples of the end threshold): `ln w_i = ln(w_start) x (1 - i / steps)^e`, e the 298c exponent of the shape. The phase in year t is `w_k(t)`, k(t) the path's level, 0 in year 1.

**The trigger.** Level k steps to k + 1 in year t (a step is decided from the state at the end of year t - 1, so it never sees its own year) only when all of: (a) the share of the six replaced, `Phi_six(t - 1)` (replacement.phi_group of the six, base-receipts weighted), is at least `milestone x k / steps` (the previous milestone: level 0 leaves with no retirement, level 1 needs 1/steps of the six, milestone 1; milestone 0 drops the condition); (b) the fund S + L at the end of t - 1 is at least `floor` times its liabilities then: the refund due plus the running cost unpaid (`due` + `cost_due` of the waterfall; 313c's `L_t` if it is merged); (c) `dwell` years have passed since the last step (the first step waits `dwell` years from year 1). Otherwise k holds. Each year's waiting is recorded with the condition(s) that failed (a, b, c), per path. The threshold never rises.

**The limit.** With `milestone` 0, `floor` 0 the rule is the staircase calendar: k steps up by one every `dwell` years. This is the exact reference of the test (the always-met trigger equals the staircase built directly from the ladder). The smooth 298c paths are the limit of many steps and are not equal to it.

**Feedback, and how it is solved.** The walk reads the threshold year by year and the retirement and the fund are computed after the walk, so the rule is a fixed point over the whole run: pass 0 uses the staircase calendar; each later pass takes the observed `Phi_six` and fund of the last pass, recomputes every path's k(t), and reruns the walk and the revenue; the run stops when no path's k changes (exact: the state is then the one the rule reads) or at `max_passes` (default 40), when the paths whose k still changes are flagged `unsettled` and counted in the run record. Cost: up to `max_passes` runs per cell. A path with k unchanged is settled.

**Reading.** Per path: the year each level was reached, the years a step waited and for which of (a), (b), (c), and "never reached in range" when k < steps at the horizon. Spending ahead of cash is read as refund or cost unpaid (310c severity) and fund failure; a stall is k < steps at the horizon.

Layers and rows (guru checklist): L1 `core/threshold.py` (the ladder and the rule, numpy only); the loop is in L3 `runner/` (the passes call `core_run`); no new register row; levers.json `threshold_path` gains the trigger fields and `lever_smoke.json` one entry; `arm.py` unchanged (the per-path phase enters `revenue.run_lines` through `threshold_path`); the tripwire is unaffected while `path` is 'fixed'.

## Index of the threshold (424c)

W_min(t) = end threshold x index(t) x phase(t). `threshold_path.index` picks the index, a labelled switch the model offers and does not choose (author, 2026-12-15): `gdp_pc` (default; every default run as before) moves with GDP per head; `asset` moves with the lines' mean wealth per adult at the start of year t over its value at the start of year 1 (weights as the walk's, read before year t's tax, so no circularity; the walk's own wealth after earlier taxes, consumption and returns, not the pack's price index); `none` holds W_min and the income allowance in pounds. Under `asset` the income allowance keeps GDP per head. It works under every path above because `phase` multiplies the index as before. 419c showed why the choice matters: a productivity gain lifts GDP more than assets, so a GDP-indexed threshold rises faster than the wealth it is tested against and fewer lines pay. Household arm only (the legacy arm refuses any threshold path). `results/424c-threshold-index/report.md` shows the three side by side.
