# 478c S2: the tolerant zone and the revenue distortion, on the model of record

Run 50804157006 (Actions, 12 jobs, success), driver `measure.py`, tables `tables-measure.md` (base), `tables-measure-unreactive.md`, `tables-measure-lien0.md`; data `measure*.csv`. 428c's curves are beside in every table, labelled OLD. 200 paths, one seed (20261118), as 428c; not run 11's three seeds of 1,000. Not run: the burden pair (see Limits). Nothing here is S3.

**Settings (the author's S1 answers).** Base: proactive council lag 1 (run 10 arm C, x 10), lien on (`net`), 30 death phases, tranche levy N1, 217c schedule, £150,000 `gdp_pc`, 4.74 fund return, 300 years. Labelled arms: unreactive council (428c's), lien off. Mixes: UK with business wealth (28/40/5/27, "business"), register (50/25/8/17), all self-declared (0/0/33/67, "full_self"). Epsilon 1, 2, 5%. Persistent and one-shot bookends, grandfathered and honest opening, haircut grid 0 to 20%.

## What it shows

1. **The zone does not move.** Against 428c, every bound is within 0.1 in α at ε 1, 2 and 5%, except two upper bounds: the honest-opening rich line at ε 1% in situation a (1.19 against 1.11) and the all-self-declared deciles at ε 2% in situation a, grandfathered (2.24 against 2.07). Grandfathered, the rich zone is 0.98 to 1.02 (ε 1%), 0.97 to 1.03 (2%), 0.92 to 1.09 (5%) in both. The deciles stay inside ε at every α on the grid (0.1 to 5) in the business and register mixes: the tolerant zone is the rich lines' constraint. With all self-declared, the deciles' zone narrows to 0.50 to 1.39 at ε 1% (situation a), as in 428c. The register mix, new here, sits with business: rich 0.98 to 1.02, 0.96 to 1.04, 0.91 to 1.10.
2. **The revenue distortion is small and nearly the same.** Business mix, situation a, grandfathered, persistent: safe-rate 300-year PV against honest 0.998 at α 0.1, 0.999 at 0.8, 1.001 at 1.25, 1.002 at 2.0 (OLD 0.998, 0.999, 1.001, 1.003). Fund-rate PV moves more (1.040 at α 0.1, 0.993 at 1.25), as in OLD (1.038, 0.993). The distortion is in timing, not total: under-declaring front-loads (safe 30-year PV 1.26 at α 0.5 in full_self, OLD 1.25) and over-declaring back-loads (0.68 at 2.0, OLD 0.67). Undiscounted % GDP in years 1 to 30: 4.28 honest (OLD 4.32).
3. **The lien, not the council, is what moved.** Honest nine-retired median year is 236 in the base, 229 with the lien off (OLD 229.5): the lien delays completion by about 7 years. Haircut grid: PV is 1 - haircut at every rate, the nine median 236 to 238 and never-complete 14% to 22% (OLD 14% to 18%, from 229 to 230 years).
4. **The council arm changes nothing here.** Base and unreactive agree to six digits in every revenue column (only the honest `borrow_paths` differs, 0.5% against 0). Either the proactive council at x 10 hardly acts even without declaration (its honest row matches the unreactive one: 236 and 4.277 in both), or the declaration enters the receipts after the council has decided, so it cannot react to them. I did not test which: it needs a pace at which the council acts (a 30-pace cell) and a look at whether the council reads the misdeclared receipts. Treat the council row of S1 as untested on its main question, not as settled.
5. **Persistence.** One-shot against persistent: α 0.5, business, situation a, safe 300-year PV 0.999 against 0.999 and fund 1.027 against 1.022 (OLD 1.026): the bookends are close.

## Limits

- Burden pair not done: per unit of wealth and of income needs 442c's R1 extract, not in this measure. I propose a small follow-up stage to add it; your call.
- One seed, 200 paths: differences in the third decimal are not distinguishable from path noise. The zone bounds interpolate on a grid with steps of 0.05 to 0.25 in α.
- Pace is x 10 only (the 428c point cell). The brief's "own chosen pace" is the council's choice within arm C, which at x 10 hardly leaves its first level (finding 4). Paces 20 to 100 are not run.
- Unreactive and lien-off arms run the `grid` set only (business, register, full_self), not persistence or haircut.
- Reported numbers are from the run's log, decoded and sha-checked; I did not recompute them elsewhere.
- The discount rates are 428c's (safe 2.40, fund 4.74, social 3.0 / 2.5 / 2.25).

## Decision for the author

S2's headline: the zone and the revenue distortion survive the repin. Before S3, do you want (a) the burden pair added, (b) a pace at which the council acts (x 30), and (c) three seeds of 1,000 paths? S3 still waits for run 12 (461c).
