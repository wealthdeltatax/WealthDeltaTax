# 227c: does population change the 217c boundary? (sensitivity test, no model change)

**EXPLORATORY. Not an official run. No model file touched.**

## Block 1: adult population at four dates (held ONS file)

**Source and read mark.** Read directly from the held workbook `data/uk-wealth-tables/098r/gb1/gb_ppp_machine_readable.xlsx`, sheet `Population` (ONS 2024-based national projections, published 28 April 2026, **Great Britain**, **principal projection**), single year of age, both sexes, by `results/227c-population/block1.py` (run `python -I`). Read mark: **R** = read from the held file; **n/h** = not held. The workbook reaches 2124, so all four dates are read. Age cells are single years to 104, then `105 - 109` and `110 and over` (summed; lower bound used). Dates are mid-year. Shares use the 16+ denominator unless stated.

| Date (mid-) | Total pop | Adults 16+ | Adults 18+ | 65+ | 80+ | 65+ share of 16+ | 80+ share of 16+ | 65+ share of 18+ | 80+ share of 18+ | Mark |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|:-:|
| 2024 | 67,353,582 | 55,142,140 | 53,529,934 | 12,812,472 | 3,498,312 | 23.2% | 6.3% | 23.9% | 6.5% | R |
| 2049 | 70,501,303 | 60,250,156 | 58,941,518 | 17,351,218 | 6,479,198 | 28.8% | 10.8% | 29.4% | 11.0% | R |
| 2074 | 69,673,441 | 60,601,904 | 59,374,625 | 20,832,982 | 8,397,621 | 34.4% | 13.9% | 35.1% | 14.1% | R |
| 2124 | 63,387,658 | 55,380,454 | 54,316,086 | 21,567,439 | 10,192,465 | 38.9% | 18.4% | 39.7% | 18.8% | R |

**Migration variants: n/h.** Only the principal (`ppp`) workbook is held. The other variants (high `pph`, low `ppl`, zero net `ppz`, and the rest listed in `gb1/NPP codes.txt`) were recorded in 098r as living on branch `brief/098r-was-tables-population`; that branch is not on origin, so no variant figure is given here and none is invented. GB is not UK: the UK totals in `research/notes/226r-uk-adult-population-evidence.md` are larger (Northern Ireland) and are not mixed in.

Read: adults 16+ grow 9% to 2049, flat to 2074, then fall to about the 2024 level by 2124; the 65+ share rises from 23% to 39% and the 80+ share triples (6% to 18%). Ageing is the large movement; adult headcount is not.

## What was run

- Driver `results/227c-population/driver.py` (calls `core_run` as `results/217c-screening/sweep.py` does: its `setup`, `per_path`, `agg`, `series`; no model file touched); results `results.json` (every measure, every case, both arms); tables `tables.py` -> `tables.md`.
- The one 217c point: x 2%, n 3, E0, p 0.75, o 20 bp, `median_mid` (household arm), 200 paths, seed 20261118, the sweep's schedule (tau_0 0.04, tau_m 0.9, k_ln 1.0, ratio 0.5) and phase-two taxes. Both arms. Run time 59 s for both arms (11 cases each). Commit of the run: the one this report is in.
- **How population enters the model.** Only through the pack: household counts (thousands), wealth totals and GDP (GBP bn) in `wealth_distribution`, read by `core/base.py` `build_base` (`adults_k`, `weights`) and `runner.context` (`gdp0`). Everything else is a ratio or per adult. `adults_k` is one fixed stock for all 100 years; there is no age on a payer line and no entry flow (`kernel-wiring-design.md`: the generation clock `G = 30` is not an age).
- The cases edit a copy of the pack (and `ctx.gdp0`, and for one variant two register rows) and nothing else.

## Case 1: uniform growth (invariance test)

Households, wealth totals, gain-bearing wealth and GDP times f; per-adult wealth and output unchanged. Tested at f = 2 and f = 1.25.

- **First result: it does not wash out if only the pack is scaled.** The Rich List total (I-D4f, GBP 784 bn) and member count (I-D4j, 350) are absolute register inputs read by `build_base`; they stay put while the economy grows, so the named tiers shrink relative to everything else. At f = 2 the largest change in any aggregate measure is 3.4% (old arm) and 3.6% (new arm), both in the mean number of political-failure years; political failure share moves +1.0 pp (old, 34.0 to 35.0) and +0.5 pp (new, 18.5 to 19.0); the 90% replacement time never-reached share moves 7.0% to 8.5% (old). The median T(0.5), T(0.9), fill year are unchanged. This is a change in the top tail relative to the rest, not a population effect proper.
- **With the Rich List total and count also scaled by f** (the meaning of "more of everyone"): the largest change in any aggregate measure over all of T(q) (median and never-reached share), fill, failure shares, paused years, L backstop draws, unpaid and unmet amounts (GBP amounts divided by f) is **7.2e-7 (relative)** (f = 1.25, old arm) and **1.9e-7 / 8.8e-8 (f = 2, old / new)**. Every year-valued and share-valued measure is exactly equal. Stated tolerance: **1e-5 relative** on aggregate measures; met. Per-path arrays: at f = 2 (the list count 700 is an integer) at most 5.4e-7 (old) and 7.1e-6 (new); at f = 1.25 the list count 437.5 rounds to 437 and one new-arm diagnostic (the per-path maximum of D over 3A) differs by 0.158, which is that rounding, not a mechanism (its median is unchanged to 1e-6).
- **Verdict on case 1:** the model is invariant to uniform population growth at the stated tolerance once the Rich List is scaled with it. The tolerances in `replacement.py`, `waterfall.py`, `fund_design.py` (TOL = 1e-9, absolute, in GBP bn) were also tried scaled by f in a scratch diagnostic; they were not the cause. The size of the fixed-list effect above is the part a population setting would have to decide.
- Control (the test can see a change): adding adults without scaling wealth or GDP moves per-adult S by -20% (+25% adults) in both arms (table).

## Case 2: ageing (25- and 50-year old shares): needs a model change

Stopped, as the brief allows. A payer line is a representative adult with no age; deaths happen on the clock `G = 30` in 6 (old) or 10 (new) staggered phases, one fixed estate-turnover rhythm for every line. The only death inputs are `G` and `n_phase`, default arguments of `core/revenue.py` `run_lines` (`G=30`, `n_phase=6`), the constant `G` in `core/base.py`, and `N_PHASE` in `runner/switches.py`; none is a model input that the sweep driver can set, and changing them would be a proxy for turnover, not an age structure (no old-share input exists). Pointer, not a design: the change would be in `core/base.py` (an age or death-hazard field on the line, with shares to match the 65+/80+ figures in Block 1) and `core/revenue.py` `run_lines` (death timing taken from it instead of `G`). No ageing result is reported.

## Case 3: migrant dilution: the yearly inflow needs a model change; a static bound was run

- **Yearly adult inflow: stopped.** `run_lines` holds `A = base.adults_k.sum()` fixed for all T years (`core/revenue.py`, `A = base.adults_k.sum()`); there is no entry flow of new adults, with or without wealth. Pointer: `core/revenue.py` `run_lines` (time-varying adults and an entry term) and `core/base.py` (entrant wealth input). Variants low, principal, high are therefore not run as flows.
- **Null (no differential wealth)** is case 1 (migrants hold what the average adult holds): invariant at tolerance, as above. Differential wealth in the other direction is not tested.
- **Static zero-wealth stress bound (not the flow; never central).** The cumulative adults added over 25 and 50 years (UK long-term net international migration from mid-2027, ONS: low 105,000, principal 230,000, high 455,000 a year; all counted as adults; divided by the GB 16+ stock of 55.14 m from Block 1, a UK flow on a GB base) are added to decile 1 at once, with no wealth and no GDP, from year 0. This overstates early dilution (the stock arrives on day 1) and counts migrants who would not be adults. Sizes: +4.8% / +10.4% / +20.6% at 25 years, +9.5% / +20.9% / +41.2% at 50 years (low / principal / high).
- Reported separately: **aggregate** (fund balance S at year 50, GBP bn; replacement times; failure shares) and **per adult** (S per adult at year 50, GBP).
  - Aggregate, old arm: nothing moves (largest change 2.3e-15). New arm: S at year 50 is unchanged to 0.03% (23,063 to 23,069); T, fill year and both failure shares are equal to base in every bound; the L backstop draw (mean GBP bn) moves by up to 14% (9.13 to 10.45 at +41%), and one path-level diagnostic (the year S first empties) differs. The new arm is not exactly neutral to extra zero-wealth adults; the likely route is the household arm's per-adult saving and pension accrual on the added decile-1 adults (not traced).
  - Per adult: S per adult at year 50 falls with the dilution one for one (old arm 481,973 to 341,203, -29%, at +41%; new arm 442,728 to 313,509, -29%). This is arithmetic (same aggregate over more adults), which is the point of the per-adult reading.

## Tables (exploratory)

Cells: median year over paths that reach it (share that never reach it by year 100). old = legacy arm, new = household arm (`median_mid`). Failure shares in percent of paths; the 75% line needs political failure <= 25%.

### old (legacy arm)

| case | T six 0.5 | T six 0.9 | T all 0.9 | fill yr (median) | fund fail % | political fail % | paused yrs (mean) | L backstop draw (GBP bn, mean) | S at yr 50 (GBP bn) | S per adult yr 50 (GBP) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| base (population as held) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 481,973 |
| case 1: x2, pack scaled, Rich List fixed | 30 (0.0%) | 50 (8.5%) | - (100.0%) | 6 | 0.0 | 35.0 | 12.52 | 0.81 | 49,599 | 476,068 |
| case 1: x2, pack and Rich List scaled | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.86 | 50,215 | 481,973 |
| case 1: x1.25, pack and Rich List scaled | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.54 | 31,384 | 481,973 |
| control: +25% zero-wealth adults at once, no other change | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 385,579 |
| case 3 bound: low, 25 y (+4.8% adults) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 460,072 |
| case 3 bound: principal, 25 y (+10.4%) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 436,461 |
| case 3 bound: high, 25 y (+20.6%) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 399,552 |
| case 3 bound: low, 50 y (+9.5%) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 440,075 |
| case 3 bound: principal, 50 y (+20.9%) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 398,802 |
| case 3 bound: high, 50 y (+41.2%) | 30 (0.0%) | 50 (7.0%) | - (100.0%) | 6 | 0.0 | 34.0 | 12.14 | 0.43 | 25,107 | 341,203 |

### new (household arm)

| case | T six 0.5 | T six 0.9 | T all 0.9 | fill yr (median) | fund fail % | political fail % | paused yrs (mean) | L backstop draw (GBP bn, mean) | S at yr 50 (GBP bn) | S per adult yr 50 (GBP) |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| base (population as held) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.41 | 9.13 | 23,063 | 442,728 |
| case 1: x2, pack scaled, Rich List fixed | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 19.0 | 5.52 | 18.42 | 45,485 | 436,577 |
| case 1: x2, pack and Rich List scaled | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.41 | 18.27 | 46,126 | 442,728 |
| case 1: x1.25, pack and Rich List scaled | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.41 | 11.42 | 28,829 | 442,728 |
| control: +25% zero-wealth adults at once, no other change | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 9.83 | 23,067 | 354,244 |
| case 3 bound: low, 25 y (+4.8% adults) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.41 | 8.95 | 23,064 | 422,624 |
| case 3 bound: principal, 25 y (+10.4%) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 9.09 | 23,065 | 400,950 |
| case 3 bound: high, 25 y (+20.6%) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 9.34 | 23,066 | 367,070 |
| case 3 bound: low, 50 y (+9.5%) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 9.37 | 23,064 | 404,268 |
| case 3 bound: principal, 50 y (+20.9%) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 9.35 | 23,066 | 366,382 |
| case 3 bound: high, 50 y (+41.2%) | 30 (0.0%) | 50 (0.5%) | - (100.0%) | 6 | 0.0 | 18.5 | 5.40 | 10.45 | 23,069 | 313,509 |

### Largest change from base in any measure

| arm | case | largest aggregate change (relative, GBP bn amounts divided by f) | in | largest per-path array change | in |
|---|---|--:|---|--:|---|
| legacy | case 1: x2, pack scaled, Rich List fixed | 0.0345 | political_years_mean | 1.03e+03 | unmet |
| legacy | case 1: x2, pack and Rich List scaled | 1.85e-07 | l_backstop_draw_mean | 5.38e-07 | unmet |
| legacy | case 1: x1.25, pack and Rich List scaled | 7.23e-07 | political_gbp_bn_sum_mean | 2.44e-05 | unmet |
| legacy | control: +25% zero-wealth adults at once, no other change | 2.28e-15 | l_backstop_draw_mean | 5.68e-14 | dL_S |
| legacy | case 3 bound: low, 25 y (+4.8% adults) | 2.28e-15 | l_backstop_draw_mean | 1.42e-13 | dL_S |
| legacy | case 3 bound: principal, 25 y (+10.4%) | 1.17e-15 | l_backstop_draw_mean | 2.27e-13 | dL_S |
| legacy | case 3 bound: high, 25 y (+20.6%) | 1.17e-15 | l_backstop_draw_mean | 1.42e-13 | dL_S |
| legacy | case 3 bound: low, 50 y (+9.5%) | 0 | unpaid_gbp_bn_sum_mean | 2.84e-14 | dL_S |
| legacy | case 3 bound: principal, 50 y (+20.9%) | 1.21e-16 | political_gbp_bn_sum_mean | 8.53e-14 | dL_S |
| legacy | case 3 bound: high, 50 y (+41.2%) | 2.28e-15 | l_backstop_draw_mean | 5.68e-14 | dL_S |
| household | case 1: x2, pack scaled, Rich List fixed | 0.0358 | political_years_mean | 590 | unmet |
| household | case 1: x2, pack and Rich List scaled | 8.79e-08 | l_backstop_draw_mean | 7.13e-06 | dL_S |
| household | case 1: x1.25, pack and Rich List scaled | 5.74e-07 | political_gbp_bn_sum_mean | 0.158 | D_over_3A_max |
| household | control: +25% zero-wealth adults at once, no other change | 0.0766 | l_backstop_draw_mean | 0.647 | D_over_3A_max |
| household | case 3 bound: low, 25 y (+4.8% adults) | 0.0201 | l_backstop_draw_mean | 0.168 | D_over_3A_max |
| household | case 3 bound: principal, 25 y (+10.4%) | 0.00454 | l_backstop_draw_mean | 0.227 | D_over_3A_max |
| household | case 3 bound: high, 25 y (+20.6%) | 0.023 | l_backstop_draw_mean | 0.348 | D_over_3A_max |
| household | case 3 bound: low, 50 y (+9.5%) | 0.0262 | l_backstop_draw_mean | 0.14 | dL_refund |
| household | case 3 bound: principal, 50 y (+20.9%) | 0.0236 | l_backstop_draw_mean | 0.351 | D_over_3A_max |
| household | case 3 bound: high, 50 y (+41.2%) | 0.144 | l_backstop_draw_mean | 92 | s_empty_year |


## Reading (exploratory; no setting recommended)

- **Growth alone does not move the boundary.** Uniform growth with everything that is absolute scaled is a null to 1e-6. The one real sensitivity found is that the Rich List is fixed in pounds and counts, so growth that does not scale it changes the top tail: at x2, political failure +1.0 pp (old) and +0.5 pp (new), nothing else beyond a 3.6% change in the mean political-failure years.
- **Dilution by zero-wealth adults (a bound, static) does not move timing or failure shares** in either arm at this point; it moves the per-adult fund by the dilution factor, up to -29%, and the new arm's L backstop draw by up to 14%.
- **The distance to the line is larger than these shifts.** At this point the old arm is at political failure 34.0% (closed share 66.0%, under the 75% line) and the new arm 18.5% (81.5%, over it). The largest shift seen in a failure share is 1.0 pp.
- **Ageing and a true migrant flow are untested.** They are the two things the held evidence says move: the 65+ share of adults rises from 23% to 34% by 2074 and the 80+ share from 6% to 14% (Block 1), and net migration is the only source of projected growth (226r). The model cannot express either with present inputs, so whether population matters through composition is open; the tests that could be run say that adult headcount does not, at this point and to the sizes above.
- Not a probability statement: 200 paths, one schedule, one point (x 2%), exploratory; the stage 1 and 2 caveats of `results/217c-screening/report.md` apply.

## What this does not say

Migration variants of the population table (not held); GB versus UK for the inflow; any ageing result; any GDP path (out of scope); a population setting.

## Reproduce

`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/227c-population/driver.py` then `python -I results/227c-population/tables.py > results/227c-population/tables.md`; Block 1: `python -I results/227c-population/block1.py`.
