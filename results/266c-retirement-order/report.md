# 266c: does the order of retirement matter for growth and for the boundary?

Driver `ro.py` (a subclass of the 256c council hook plus a driver-level growth patch; nothing under `model/` changes), tables `tables.py` → `tables.md`, `table_all.csv`, `boundary.csv`, `breakeven.csv`, `success_curves.csv` (study run 47488855154, green, read with run 47491787892). Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, scenario none, corrected reinvestment (255c: s 68.64% for 1.1% a year, "code 1", and 98.17% for 2.1%, "code 2"). 200 paths in stage 1 and the growth runs, 1,000 paths for the extreme orders at the three x nearest each boundary. Boundary = x at which success crosses 75%, linear between grid points, interval = paired path bootstrap (1,000 resamples) of the whole curve. The six-only check (`six-only/`, run locally in 108 s, 200 paths) switches phase two off.

## What the model does today (read from the code, not from the lever)

`levers.json` `retirement_order: ascending_by_receipts` is read by no code. The replacement rule (`core/replacement.py`) steps **every eligible tax at once** by m_k x of its own original receipts (m 1 for the six, 0.1 for income tax, NICs and VAT, which open when the six are done). "Smallest first, one tax at a time" is the M1e comparator and is not built into the rule. So "ascending, today" is not what the model runs; what it runs is **equal percentage, parallel** (`par`). The brief's five orders are therefore tested as one-at-a-time rules, and the question is split in two:

| variant | rule |
|---|---|
| `par` | the model's rule: equal percentage, parallel |
| `S-<order>` | one tax at a time, a fixed step x of that tax's original receipts a year; orders asc (smallest receipts first: iht 0.27, stamp duties 0.66, cgt 0.77, business rates 1.29, council tax 1.75, corporation tax 3.37 % of GDP), desc, prop (council tax, business rates, stamp duties, iht, cgt, corporation tax), bus (corporation tax, business rates, cgt, stamp duties, iht, council tax), trans (stamp duties, cgt, iht, corporation tax, business rates, council tax); phase two as in `par` |
| `M-<order>` | the same pounds as `par` every year, handed to the taxes in the order (a tax is finished before the next is touched) |
| `M2-vat`, `M2-it` | the six as `M-asc`; phase two at `par`'s pound pace in the order VAT, NICs, income tax or income tax, NICs, VAT |
| `S2-vat`, `S2-it` | the six as `par`; phase two one tax at a time at the spec's m 0.1 step in those two orders |
| `six-*` | the same with phase two switched off |

**The orders are my definitions of "property, business, transaction first"** (the brief says to choose from the tax bases' own features; the lists are in `ro.py`). Checks (`tables.md`): `par` with an empty rule equals the unchanged council (0 fields differ); every `M-` and `M2-` variant equals `par` (largest difference in D 1.4e-14 % of GDP, **0 paths with a different success**) at x 5, both growths.

## 1. At equal pound pace the order does not matter, by construction

The six bases are all a fixed share of GDP, so D(t) = sum of phi_k b_k depends on the pounds retired, not on which tax they came from. Given the same pound pace, every order has the same D path, the same L, the same success and the same boundary (code 1 3.17, interval 2.8 to 3.5, six done in 31.5 years; code 2 4.94, 4.2 to 5.7, 20.3 years; all `M-` and `M2-` rows). Which tax goes first can matter only through things the model does not carry: growth (section 4), incidence by decile, and the fall of each base after it is cut (the wealth-following switch is off and cannot be fed to the replacement rule yet, `core/revenue.py`).

## 2. One at a time at a fixed share step, the order does matter, through the shape of D

Same completion time, same total pounds for every order at a given x (the six take 6/x steps), different timing of the pounds. The order ranks the same way at both growths, in all three measures (success, boundary, D profile):

**Boundary x % (95% interval), phase two as now (m 0.1 x); years to complete the six at that x**

| order | code 1, 200 paths | code 1, 1,000 paths | years | code 2, 200 paths | code 2, 1,000 paths | years |
|---|---|---|--:|---|---|--:|
| asc | 14.56 (13.4 to 15.8) | 15.40 (14.9 to 15.8) | 41 / 39 | 17.24 (16.2 to 18.3) | 18.37 (17.9 to 19.0) | 35 / 33 |
| trans | 13.62 (12.7 to 14.8) | | 44 | 16.73 (15.7 to 17.9) | | 36 |
| prop | 12.83 (12.0 to 13.9) | | 47 | 16.63 (15.6 to 17.6) | | 36 |
| bus | 11.48 (10.6 to 12.5) | | 52 | 15.78 (14.6 to 16.9) | | 38 |
| desc | 11.09 (10.1 to 12.0) | 11.57 (11.1 to 12.1) | 54 / 52 | 15.11 (13.4 to 16.3) | 15.82 (15.3 to 16.4) | 40 / 38 |

Gap to ascending (paired bootstrap 95% interval), 200 paths: code 1 desc −3.46 (−4.16 to −2.85), bus −3.07 (−3.76 to −2.43), prop −1.73 (−2.41 to −1.12), trans −0.94 (−1.49 to −0.48); code 2 desc −2.13 (−3.02 to −1.54), bus −1.46 (−2.13 to −0.98), prop −0.61 (−1.02 to −0.29), trans −0.51 (−0.88 to −0.23). At 1,000 paths: code 2 desc −2.55 (−2.89 to −2.26); code 1 the two intervals do not overlap (15.40 against 11.57, about −3.8). **Every gap excludes zero.**

**Why: the early D.** At x 15, code 1 (200 paths, means): D at year 30 as % of GDP is asc 2.4, trans 3.5, prop 3.8, bus 5.8, desc 6.8; success is 0.73, 0.685, 0.635, 0.56, 0.535, in the same order. Ascending retires the small taxes first, so D is back-loaded and L is spent later; descending front-loads. The six are finished at the same year (42), by year 30 asc has retired 30% of the six, desc 84%. Delivered replacement is not traded away for it: phase-two-included replacement at year 100 is asc 0.77, trans 0.755, prop 0.74, bus 0.69, desc 0.67 of the nine (mean, receipts-weighted), and 7% (desc) and 3.5% (bus) of paths never finish the six in 100 years against none for asc. Fund failure at x 15 is 0.5% (asc, trans) to 1.0% (desc, prop, bus).

**The six only (phase two off): the like-for-like comparison with the model's parallel rule.** With phase two on, the one-at-a-time runs are not on the same footing as `par`: x applies to phase two too, and at x 15 phase two moves five times faster (m 0.1 x of three large taxes) than at x 3. With phase two off, success at about the same completion time (S x 25 = 24 years against `par` x 4 = 25 years; 200 paths, so a few points of noise): code 1: asc 0.845, trans 0.81, prop 0.80, **par 0.79**, bus 0.73, desc 0.67; code 2: asc 0.93, trans 0.905, prop 0.89, par 0.89, bus 0.845, desc 0.83. At about 12 years (S x 60, `par` x 8): code 1 asc 0.715, trans 0.665, prop 0.645, par 0.645, bus 0.585, desc 0.575; code 2 0.82, 0.82, 0.81, 0.81, 0.795, 0.76. **Ascending beats parallel; parallel is about level with property- and transaction-first and beats business-first and descending.** The six-only boundaries, and the years the six take at them (code 1, 200 paths): par 4.73 (3.6 to 6.8) 21 years; asc 50 (37 to 68) 12; trans 41 (29 to 54) 15; prop 38 (25 to 51) 16; bus 22 (17 to 36) 28; desc 17.7 (13 to 23) 34. Code 2: par and asc are above the grid (x 8 and x 100); desc 66 (37 to 93) 9; bus 83; prop 94; trans 97. The six alone are cheap at 2.1% growth; the 75% line is set by phase two, which 246c already found.

**With phase two on, `par` reaches the 75% line with the six done in 29 to 31 years (code 1; 18 to 20 at code 2) against 39 to 54 (35 to 40) for the one-at-a-time orders.** That comparison is confounded by the phase-two pace above and should not be read as a ranking of the rules; the six-only rows are the like-for-like one. A one-at-a-time rule with phase two at `par`'s own pace is not run (follow-up).

## 3. Phase two

At equal pound pace the order is irrelevant (`M2-vat`, `M2-it` equal `par`: boundary 3.17 and 4.94). One tax at a time at m 0.1 x: code 1 boundary VAT first 3.88 (3.2 to 4.6), income tax first 3.70 (3.2 to 4.3), **intervals overlap, no difference at 1.1%**; code 2 VAT first above the grid (x 8 or more), income tax first 6.77 (5.1 to 7.8): VAT first holds the line at least 1 x point higher (lower end of the interval 5.1 against above 8), the same back-loading effect as in the six. At code 1 x 5 income tax first delivers more by year 100 (0.356 against 0.317 of the nine) and fails more (success 0.605 against 0.665). These `S2` rows are confounded with pace against `par` (one tax at 0.1 x is a third of the pound pace of three), so only VAT first against income tax first is read.

## 4. Break-even growth, and what 261c's range implies

The growth patch adds gamma pp a year to every class's real gain, times the receipts-weighted share of the six retired at the end of the previous year (so gamma is the effect when all six are retired), solved with two passes. Patch check: at gamma 0.5 the 237c growth measure rises 0.35 pp (code 1) and 0.36 pp (code 2). The boundary window is five x grid points around each order's stage-1 boundary (5 apart for the one-at-a-time orders, so boundaries at gamma above 0 are coarse, and the per-order slopes in `tables.md` are noisy: read the break-even column, not the slopes).

**Boundary per +0.1 pp of growth (`par`):** +0.09 x points (code 1: 3.17 to 3.26) and +0.14 (code 2: 4.94 to 5.08); +1 pp moves it from 3.17 to 4.58 (code 1) and 4.94 to 7.79 (code 2).

**Break-even gamma: the extra growth, in pp a year once all six are retired, an order needs to reach the ascending order's boundary (phase two as now, 200 paths):**

| order | code 1 | code 2 | 261c upper bound (+0.02) as a multiple |
|---|--:|--:|--:|
| trans | 0.47 | 0.27 | 14 to 24 |
| prop | 0.65 | 0.38 | 19 to 33 |
| bus | above 1.0 | 0.60 | 30 to above 50 |
| desc | above 1.0 | 0.69 | 35 to above 50 |

**261c column.** 261c puts the growth effect of replacing the six at within −0.004 to +0.02 pp a year (upper bound from the OECD level effect over 50 to 100 years; lower bound migration only; the saving response is not quantified; low confidence). It gives no per-tax figure (only the ordinal ranking: corporation tax most harmful, council tax least), so the order-specific growth effect is not sourced. Bound by the whole range, the total effect moves the boundary by about 0.02 x points at most (0.02 pp at +0.09 to +0.14 per 0.1 pp), against intervals of 0.3 to 0.7 x points: **not distinguishable from zero at this precision**, and the differences between orders in timing of that effect are smaller still. The break-even gammas are 14 to more than 50 times the upper bound. Business-first, the order that retires the most distortionary tax (corporation tax, marginal excess burden 0.83 per £1) first, loses 3.1 (code 1) and 1.5 (code 2) x points to ascending and would need 0.6 pp or more a year.

## Verdict

- **Does the order matter? At equal pound pace, no: the model cannot tell orders apart (identical D, L, success and boundary), and the only channel left, growth, is at most 0.02 pp (261c), which moves the boundary by about 0.02 x points, far inside its interval (0.3 to 0.7).** The brief's falsification clause holds for this reading, and the hypothesis that a growth gain from the order moves the boundary more than any rate setting is not supported: even +1 pp (50 times the upper bound) moves `par`'s boundary by 1.4 to 2.9 x points.
- **When taxes retire one at a time at a fixed share step, the order matters, by 0.5 to 3.8 x points of boundary, all gaps excluding zero, through the shape of D rather than the tax: ascending by receipts has the best D profile of the five** (lowest early D, same completion year, highest success and highest delivered replacement), descending and business-first the worst. **The order that needs the smallest growth effect to beat the others is ascending: nobody beats it on the model side; the others need 0.27 to above 1.0 pp to catch up**, which is 14 to more than 50 times what the literature can support. So the efficiency argument for retiring the most distortionary tax first cannot overturn the D-profile ranking in this model.
- What this does not say: that the model's actual rule (parallel) should be replaced. With phase two off and equal completion time, ascending one-at-a-time beats parallel (0.845 against 0.79 at 24 years, code 1) and parallel is level with property- and transaction-first; with phase two on the comparison is confounded by the phase-two pace and is not run like for like.
- **Not shown.** Per-tax growth effects (not in the literature 261c read); incidence by decile and the fall of each base after it is cut (the model holds each base at a fixed share of GDP); political order (a council choosing); the orders property, business and transaction first are my groupings; 200-path boundaries and a 5-point x grid make the break-even coarse (about ±0.2 pp at best); one-at-a-time with phase two at `par`'s pace not run; the six-only check is at 200 paths and one seed; the interval is path sampling only.

## Tables

`tables.md` (checks, boundaries with intervals, gaps, break-even), `table_all.csv` (every run: success with Wilson interval, fund failure, D at years 30, 50, 100, phi6 and phi9, years to complete the six, never-done share, reversals, growth), `boundary.csv`, `breakeven.csv`, `success_curves.csv`; `six-only/` the same for the six-only variants (`results.json` not kept; reproduce with `python -I results/266c-retirement-order/ro.py --only-six --out DIR`).

## Reproduction by the model option (276c, 2026-12-05)

The lever is now real: `levers.json` `retirement_order` (`parallel`, the default, or `ascending`) and `retirement_pace` (`pounds` or `share`), read by the runner and applied in `core/replacement.py`. The statement above that no code reads it was true at 266c. `tests/model/model_v3/repro_266c.py` (50 paths, x 5 for `par` and `pounds`, x 15 for `share`, both growths, run by hand on the 276c branch; `test_retirement_order.py` runs it on Actions): the default equals `par` (0 per-path fields differ); `ascending` with `share` equals `S-asc` at x 15 and with `pounds` equals `M-asc` at x 5 (largest difference in D 0). Under the register's central extra-cut case E1, which 266c did not run, `pounds` equals `parallel` in D to 4.7e-13 % of GDP. The default run was also compared with `main` at 4c40276 (E0 and E1, both growths: 204 arrays, 0 differ). Nothing measured in 266c changes.
