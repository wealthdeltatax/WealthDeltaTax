# 409c: what limits the nine, and a two-phase council

Brief 409c. Drivers: `run.py` (S1), `sweep.py` and `report.py` (S3). Tables: `data/s1-tables.md`, `data/s3-tables.md`, all S3 cells `data/s3-cells.csv`. Runs: S1 49534798480; S3 sweep 49535668954 (4 parts, no failed cell, 300 years). The two-phase lever is the keys `phase2_f` with `phase2_year` or `phase2_cover` of `council_control` (S2, off by default, `tests/model/model_v3/test_council_phases.py`).

## S1: the binding constraint by decade (years 1 to 50, proactive council lag 1, levy N1, 1,000 paths, 14 cells)
All checks held: the decade sums equal the 50-year sums (relative error under 1e-9), the shares of D sum to one on every path, the sources identity and the 383c stock identity close.

- **Years 1 to 10: nothing is replaced** in any cell (D is 0 % of GDP); the fund grows to 57 % (a) and 73 % (b) of GDP. The cuts start in the second decade.
- **The binding constraint is the pace x in nearly every decade and cell.** The control sits at its top level in all started years up to x 30, and in 70 to 80 % of years in the decades from year 31 at x 40 and above, where it is throttled in about 10 % of years. Label `pace`; `mixed` in situation b at x 50 (decades 31 to 50) and x 70 (31 to 40). The fund's runway throttles only a tenth of the years, late, at the fast paces.
- **Who funds D.** In decade 11 to 20 the take carries D (10 to 95 % of it, more the slower the pace), the fund's net income is negative (the fund retains more than it earns) and the return is 4 to 90 % of D. By decade 31 to 40 at x 30 and above the take is under 1 % of D and the fund's net income is positive: the return carries the replacement, as 398c found and run 9's prediction 14 says. The levy is 0.1 to 15 % throughout.
- **The nine replaced at year 50** (median): a 0.02 (x 5), 0.05 (x 10), 0.19 (x 20), 0.34 (x 30), 0.31 (x 40), 0.25 (x 50), 0.22 (x 70); b up to 0.53 (x 40) and 0.52 (x 30). Faster than x 30 does not replace more by year 50 in a: D is 8 to 9 % of GDP at x 40 and above and the fund and take do not grow with it.
- **Limit of S1:** it reads years 1 to 50 only. The nine takes 100 to 300 years, so the slow end is not in these tables; the S3 cells carry it.

## S3: the two-phase council against the single-phase council
40 rules on 400c's 14 cells; the table is the no-shock cell on the two held-out seeds (20261125, 20261201), 500 paths each; a never counts as 301 (the horizon + 1). Breach is 0.0 to 0.2 % in the no-shock cell and at most 0.8 % in any of the 14 cells for every rule, far under 5 %.

- **The two-phase council shortens the nine against the council as it stands.** At the reference x 34: a 296.5 and b 113.5 for the single phase; a 158.5 and b 121.5 for `p2_f` 0.5 (the cap held from year 10 on). In a the single phase never reaches the nine on 50 % of the paths and the capped one on 32 %; with `p2_f` 0.25, 17 %. In b the nine takes longer (121 to 229 against 113.5). Ten of the 36 two-phase rules beat the single-phase x 34 in both situations (the column `qualifies vs x 34`).
- **Against the single phase at the same fast pace x, four rules shorten the nine in both situations:** x 50, `p2_f` 0.5, switch at year 10 or at any of the three covers: a 205 to 208 against 267, b 102 against 108.
- **No two-phase rule beats the single phase at x 70** (a 190.8, b 94.2): its best are a 162 and b 120 (`p2_f` 0.25), or a 185.5 and b 100.5 (`p2_f` 0.5). So what helps is a faster pace, not the second phase itself; the second phase helps only when the fast phase is slower than x 70, and only in a.
- **The six slows** under a deep cap: six from launch 83 to 105 years against 23 to 29 for the single phase at x 34 (p2_f 0.25, year 10 or cover); about 44 to 56 (p2_f 0.5). The guru's line, the six in about 20 years, holds for the single phases and for `p2_f` 0.5 only with the switch at year 20 or 30 and x of 50 to 70.
- **Payers at year 100 do not move** (56.1 % a, 77.2 % b in every rule): the end threshold and the schedule fix them, not the pace.
- **The cover switch does not discriminate.** Covers of 2, 3 and 5 years of D give the same numbers as the switch at year 10: the fund (57 % of GDP) already covers many times the small D of the first cuts, so the second phase starts with the cuts. A switch that waits for the fund needs a cover of tens of years, or the fund-to-GDP switch of the brief (not built: the control reads no GDP, the 364c pin, and `test_council.py` holds that).

## Answer to the acceptance line
Yes, against the council as it stands (x 34): two-phase rules shorten the nine in both situations with breach at most 0.2 % (far under 5 %), at the cost of a slower six when the cap is deep. Against a plain faster single-phase council (x 70) they do not. The binding limit of the nine over the first 50 years is the pace, not the runway.

## Not done, for the guru
- A cover or fund-to-GDP switch that is not degenerate (covers 20 to 100 years, or L over GDP, which needs the control to read GDP).
- Why the single phase at x 34 and x 50 fails to reach the nine on a half of the paths in a, yet x 20 is better (205): the S1 tables stop at year 50.
- Ledger row: none added (the 33-row pin of `test_dashboard_build`, as in 410c).
