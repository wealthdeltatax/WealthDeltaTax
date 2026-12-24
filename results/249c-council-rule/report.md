# 249c: fixed parameters, a slow start for the wealth tax, and a stylised council rule

**State of this report (2026-12-03): the 65 runs finished (Actions run 47097439863, green, read) and the results are below.** Nothing under `model/` changed. The tables are in full in `tables.md` and `table_all.csv`; `results.json` is the run's own file with every measure. The agent could not reach the artifact store, so the three files were read through a small workflow that prints the artifact in its log (run 47105604675); `tables.md` was rebuilt from that `results.json` by `tables.py` (the same code the study run uses). `series.npz` and `paths.npz` (by-year quantiles and per-path fill, start and unmet) stay in the artifact of run 47097439863 (90 days).

**Limits (read first).** A stylised rule, not a model of a council (its own calibration cannot be modelled). One seed (20261118), 200 paths: directional only. The household arm is approximate. Base point: `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), n 3, p 0.75, o 20 bp, case E0, x of 1, 2, 3, 5, 10% a year. No units, no adjustment of A, no reversal of replaced taxes (out of scope).

## Files
| file | what |
|---|---|
| `council.py` | the driver (the method is in its docstring); `--all` runs the 13 cases at 5 values of x, saves each run when it ends |
| `tables.py` | `results.json` and `series.npz` into `tables.md` and `table_all.csv` (no model run) |
| `../../.github/workflows/council-rule.yml` | the Actions run (starts on a push to the brief's branch or by hand; 4 workers); added by this brief, outside its `Touches`, at the author's request of 2026-12-03 |
| `results.json`, `tables.md`, `table_all.csv` | the study's results (committed); `results.json` holds every measure of every run, the checks and the boundaries |
| `../../.github/workflows/council-rule-read.yml` | prints the artifact of a study run in its log (the agent's network does not reach the artifact store); starts only when this file changes |
| artifact `council-rule-results` of run 47097439863 | the same files plus `series.npz` (by-year quantiles of L over L*, L at zero, M1a, L over GDP, mu, xm), `paths.npz` (per-path fill, start, T(six), unmet) and `run.log` |

## How the study reaches into the model without editing it
- **The wealth tax rate.** The schedule is a function of wealth made once per run. Scaling tau_0 and tau_m by one factor mu scales the marginal rate by exactly mu ((tau_m - tau_0) / tau_0 does not change), so the driver multiplies the function's value by a multiplier per path and year. The function does not know the year, so the household hook's `pre(book, t, g)` (called at the start of every year) is wrapped to record it. Both are put back after each run.
- **B, the phased start,** is open-loop: mu(t) = min(1, r0 + (1 - r0)(t - 1) / N) on every path (year 1 at r0, full rate from year N + 1). One run per case and x.
- **C, the rate rule,** needs L, which the waterfall computes after the receipts of all years. The walk runs forward and the waterfall is causal, so a run on the first Y rows gives the same receipts and L for years 1 to Y - 1 (the runner's `short_m1` relies on the same property). Year k's multiplier is decided from the L of the years before it: run on k rows with the multipliers known so far, apply the rule to year k - 1, go on one year at a time (about 50 full-run equivalents per case and x, hence the Actions run).
- **C2, the rule on the pace,** sits in the replacement hook (a subclass put in its place for the run): one run.
- **The rule** (per path and year, from the first year after the path's fill): L above (1 + a) L* for k = 3 years running, mu falls by the share d; L below p L* (p = 0.75) for k years running, mu rises by the share d; otherwise unchanged. The tests use the year's closing L and target of the waterfall record. They are not restarted after a step, so the rule can move every year once a run has reached k. d of 2% and 5%, a of 0.5 and 1.0 (four cases per variant). C2 is the same test on a multiplier xm of the pace x: xm times (1 + d) when high, times (1 - d) when low, floor 0, no cap (the largest value is reported).

## Checks (all in the artifact's `results.json`, `checks`)
| check | result |
|---|---|
| a constant multiplier of 0.5 against the schedule with tau_0 and tau_m halved: per-path fields differing | 0 of 41 (in the Actions run too) |
| a run on 40 rows against the full run, years 1 to 39 (waterfall record and M1a), with a multiplier that varies by year and path | 0 arrays differ |
| rate-function calls whose length is not a multiple of the paths | 0 |
| rate rule: cells (year, path) where the final run's own L does not give back the multiplier path | 0 in all 20 runs |
| **no rule, full rate against the stored 217c point** | **not 0, see next paragraph** |

**The equality with 217c is not 0 at the model of today, and the cause is not this study.** The no-rule run (the wrapper switched off, and also a plain run of the unchanged `sweep.py` path) differs from the stored 217c per-path records in four fields (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`) on one path of 200, at each of x of 1, 2, 3, 5, 10. Every aggregate measure of the stored points is identical, except `D_over_3A_max_median` at x = 5. The commit before 241c ("dead-line floor at the cap's tolerance", `aa8458a`) reproduces the stored file with 0 differences (checked in a worktree of `aa8458a^`, with `results/217c-screening/sweep.py` as it stands); 241c changed the model after 217c and 240c, so the stored 217c points are one path out of date. The study's base case is the model as it is, and the comparisons below are against that base, not against the stored file. Brief suggestion appended.

**Deviation from the brief: the cap of mu is 1/tau_m = 1.111, not 1.5.** A multiplier above 1.111 puts the top marginal rate above 100% of the gain (tau_m 0.9 times 1.5 is 1.35); `schedule.rate_function` refuses tau_m above 1, and a constant mu of 1.5 fails the model's I1 check (found while building the check above; mu of 1.3 also fails in a run with a varying multiplier). The floor is 0.25 as written. The artifact reports the share of paths that hit the floor and the cap.

## A. Audit: what the screen holds fixed for 100 years
Where each is set, what the specification lets a council do with it, and whether the model lets it vary within a run.

| setting | value in the screen | set in | what the specification says the council may do | varies in the model within a run? |
|---|---|---|---|---|
| wealth tax schedule: tau_0, tau_m, k_ln, ratio | 0.04, 0.9, 1.0, 0.5 (the 217c schedule) | `results/217c-screening/sweep.py` (`SPEC`); family in `model/model_v3/levers.json` (`schedule_family`) | `swf-redesign.md` gives the council the replacement of other taxes, not the wealth tax's own rates; the author's hypothesis (rates cut until the fund stabilises) is outside it | no: one rate function per run (`schedule.rate_function`), fixed for 100 years. Here: a multiplier on its value (B, C) |
| threshold W_min and its index | ratio 0.5 of the reference (grid 0.25, 0.5, 1); W_min moves with GDP per head (`index='gdp_pc'`) | `levers.json` (`threshold_ratio`); `core/revenue.py` `run_lines` | not stated | the index moves it with GDP per head; the ratio is fixed. Not varied here |
| replacement step x (I-D8o) | 1, 2, 3, 5, 10% of the original receipts a year | `runner/fund_switches.py` `repl`; `core/replacement.py` | the author's rule: a fixed percentage a year; the council may add an extra cut (cases E1 to E3, section 6) | no: a constant per run. Here: C2 scales it per path |
| council vector m_k (I-D8p) | 1 for the six taxes of phase one; 0.1 for income tax, NI and VAT (a labelled placeholder for NI and VAT) | `runner/fund_switches.py` `repl` (register row I-D8p) | the council option table of section 6 | no |
| phase rule (I-D8t) and threshold theta (I-D8r) | sequential; theta 1 | register rows I-D8t, I-D8r | section 6: sequential or simultaneous; theta a grid value | no |
| pause level p (I-D8q) | 0.75 of L* | register row I-D8q | the author's rule: pause when L is below a threshold, resume when it recovers | no (the pause itself switches within the rule) |
| L multiple n (I-D8l) and l (I-D8h) in L* = max(l A, n (D + Delta)) | n 3, l 3 | `runner/fund_switches.py` `kw`; `core/waterfall.py` | l is the rule of 2026-11-25; n a grid value | no |
| running cost o (I-D8m) | 20 bp of fund assets a year | register row I-D8m | not a council variable (a setting) | no |
| the fund's return | the household arm's market-return path of the paths (221c); safe share 0 (I-D14f) | `runner/runner.py` (`ar.safe`, `theta['I-D14f']`) | not stated | the return varies by year and path; the safe share is fixed |
| retired-tax rule | a fixed share of GDP (the retired-tax switch off: no `retired_tax_wealth` in the arm) | `runner/flow_switches.py` `tax_eta` | section 8: a switch, with an elasticity of the tax to wealth over GDP | no |
| A, the reserve unit (I-D8d, I-D8e) | A2, window 5 | register rows I-D8d, I-D8e | the council adjusting A is not modelled (section 3, deferred) | no |


## The start and the fill, base (full rate from year 1, no rule)
The wealth tax is at full rate from year 1. The first replacement step waits until S and L have both filled once, and **the fill year does not depend on x: median year 6 (P10 to P90: 5 to 8), no path fails to fill, and the first replacement step is year 6 at every x.** What x changes is the time to replace: the six taxes of phase one are half replaced in year 55 at x of 1%, 30 at 2%, 22 at 3%, 15 at 5%, 10 at 10%, and 90% replaced in year 95, 50, 35, 23, 14. Phase two (income tax, NI, VAT; m 0.1) never reaches 90% within 100 years at any x. L is above its target at year 10 at every x (median L over L* of 2.54 at x 1% down to 2.04 at 10%).

## Does L grow, and where does it run dry? (base, from `tables.md`)
Median L over L*, and the share of paths with L at zero, by year:

| x | L over L*, year 10 | 30 | 50 | 70 | 100 | paths with L at zero, year 50 | 70 | 100 |
|---|---|---|---|---|---|---|---|---|
| 1% | 2.5 | 12.9 | 35.3 | 46.8 | 66.7 | 0% | 0% | 1% |
| 2% | 2.5 | 11.1 | 16.4 | 16.7 | 25.8 | 1% | 6% | 18% |
| 3% | 2.4 | 8.9 | 8.4 | 6.9 | 4.3 | 7% | 23% | 42% |
| 5% | 2.3 | 4.4 | 2.0 | 0.0 | 0.0 | 33% | 55% | 67% |
| 10% | 2.0 | 0.7 | 0.0 | 0.0 | 0.0 | 70% | 87% | 81% |

(The "L at zero in some year" column of `tables.md` reads 100% everywhere because L is zero before the first fill; use the decade shares, which start at year 10.) L over GDP at year 100 at x of 1% is a median of about 1,500%: with no cap in case E0 the surplus stays in L above its target, and L keeps growing while replacement is slow.

## B: a phased start (r0 of 0.25 and 0.5, N of 5 and 10 years)
Political success against the base, per x (1, 2, 3, 5, 10): base 99, 82, 54, 25, 5%; B at N 5, r0 0.25: 99, 81, 53, 23, 4%; N 10, r0 0.25: 99, 77, 52, 21, 4%; N 5 and 10 at r0 0.5: 99, 80, 52 to 53, 22 to 23, 4%. The 75% boundary moves from x of 2.24 to 2.08 to 2.21. Fund failure stays at 0 to 3%. The slow start lowers L early (median L over L* at year 10, x 1%: 2.54 base against 2.09 to 2.31; at x 5%: 2.31 against 1.90 at N 10, r0 0.25), because the rate and the receipts are lower for the first N years; by year 50 the medians are within about 10% of the base and in the long run they stay slightly below it (x 1%, year 100: 66.7 base against 61 to 64). **The slow start changes the first decades, not the long run, and it does not help the hypothesis: L is lower, never higher, and the boundary falls a little.** The fill year at x of 2 (B, N 10, r0 0.25) is 6 as in the base.

## C: the rate rule (d 2% and 5%, a 0.5 and 1.0, k 3; mu in [0.25, 1.111])
- **Whether L settles.** It does not, in either direction. At x of 1% and 2% L is far above its target and stays there: at year 100 the median L over L* is 66.7 (base) against 51.6 to 57.7 under the four rules at x 1%, and 25.8 against 12.4 to 16.9 at x 2%. The rule cuts mu to the floor of 0.25 (at the floor in year 100 in 97 to 98% of paths at x 1% and 64 to 72% at x 2%; 99 to 100% and 79 to 99% at it in some year), and L over L* is still far above 1 + a (1.5 or 2). A rule that needs a mu below its floor is not stabilising: here it needs one. At x of 3% the median L over L* at year 100 falls to 0.02 to 0.6 against 4.3 in the base, and 47 to 49% of paths have L at zero (42% in the base); mu ends at the floor in 41 to 48% of paths and at the cap in 20 to 42%. At x of 5% and 10% the rule raises mu to the cap (at the cap in year 100 in 52 to 72% of paths at x 5% and 89 to 93% at x 10%), and the share of paths with L at zero is as in the base or higher (68 to 70% against 67% at x 5%; 79 to 80% against 81% at x 10%: within two points of the base).
- **What it gives up.** Receipts: with mu at the floor the individual wealth tax net of refunds is about half the base's from year 40 on at x of 1% (median 0.29% of GDP at year 40 against 0.47%; 1.75% against 4.64% at year 100, the 30-year settlement years being the high ones). Political success falls at every x from 2%: 82 to 72/73 (d 2%) and 64/66 (d 5%) at x 2%; 54 to 48 and 42 at x 3%; 25 to 20 and 15/16 at x 5%. The 75% boundary falls from x of 2.24 to 1.90 and 1.92 (d 2%), 1.68 and 1.72 (d 5%). The unmet-years measures worsen at x of 2% (P14a median among failing paths 21.2 base against 31 and 35; P14d share of the last 30 years unmet 0.71 against 0.97).
- **Why.** The rule reacts to L after the fact and cuts the rate while L is high, which lowers receipts for the replacement that comes later; once the replacement has drawn L down, L falls through the pause level and the rule's rate rise is limited by the cap and by a lag of years.

## C2: the rule on the pace x
Faster replacement when L is high gives L/L* medians well below the base at x of 1% (year 100: 32.5 and 33.6 at d 2%; 1.0 and 1.8 at d 5%, against 66.7), with 12 and 10% of paths at zero (d 2%) and 47 and 44% (d 5%), against 1% in the base. Political success falls at every x: at x 1% from 99 to 88/90 (d 2%) and 52/55 (d 5%); at x 2% from 82 to 54/58 and 22/23. The 75% boundary falls from 2.24 to 1.39 and 1.46 (d 2%), and below x of 1 (d 5%). The pace multiplier xm is uncapped (a path can reach 85 times the pace, in which case the step is limited by what is left of the tax): it ends at a median of 5.7 to 5.9 at x 1% (d 2%) and at about 0.2 or less at x 5% to 10% (d 5%). At x of 3% and above the pace rule drains L faster than the base (78 to 86% of paths at zero at x 5%, against 67%). It makes political success worse at every x tested.

## The plain statement on the hypothesis
The hypothesis: L never runs dry in reality; it grows, and a council that cuts the rate (or adjusts parameters) until the fund stabilises settles it. **In the base point the data support the first half only for slow replacement, and they do not support the second half for any of the rules tested.**
1. **L grows early at every x** (L over L* above 2 at year 10 and above 4 at year 30 at x of 5% or less), and at x of 1% to 2% it keeps growing: median L over L* of 67 and 26 at year 100, with a P10 of 12 and 0. It does not run dry at x of 1% (1% of paths at zero in year 100) and runs dry in 18% of paths at 2%.
2. **It runs dry once replacement is faster than about x of 3%:** 42% of paths at zero in year 100 at x of 3%, 67% at 5%, 81% at 10% (the median L is zero from year 70 at x of 5% and from year 40 at 10%). The paths that fail the hypothesis are these, and the screen's political-failure boundary (x of 2.24 at 75%) sits where L starts to run dry.
3. **A rate rule with 2 to 5% annual steps does not settle L.** Where L is too high (x of 1% to 2%) the rate falls to its floor in most paths and L stays 12 to 57 times its target; where L runs dry (x of 3% and more) the rule's rate rises are limited by the cap of 1.111 and lag the fall, and the share of paths at zero is the base's or higher. It costs receipts (half the base's at the floor) and political success (the boundary falls from 2.24 to 1.7 to 1.9). The pace rule (C2) is worse on political success at every x.
4. **A phased start does not change the long run** and lowers L and political success a little.

**What the numbers do not show.** That no council rule could stabilise L: the rule is a stylised stand-in with one family (annual steps of 2% or 5%, three years running, a floor of 0.25, a cap of 1.111), and the data show only that this family fails at the floor or the cap in the base point. A council that also sets the pace, the pause level or the target (m_k, p, n, l), or acts on the sign of L's slope rather than its level, is not tested. Nor do they show what happens at the cap of 1.5 the brief asked for: above 1.111 the top marginal rate exceeds 100% of the gain and the model's I1 check fails (see the deviation above), so a rule that needs rates above 1.111 is outside this model.

**Limits.** A stylised rule, not a model of a council; 200 paths and one seed (20261118), so the shares above carry a sampling error of several points (a share near 50% has a standard error of about 3.5 points at 200 paths) and the boundary interpolation over five values of x is coarse; the household arm is approximate; a cap of mu of 1.111, not 1.5; E0 (no extra cut) only; the pause level p 0.75, n 3, l 3 and o 20 bp fixed; the fund's return is the market-return path of the household arm; the rule's tests use the year's closing L and are not restarted after a step; the Actions run is on the hosted runner (AVX2 path forced, the same numerics path as the other runs), where the checks give the same results as the local trial (equality, constant multiplier, truncation: unchanged).

*Brief 249c, 2026-12-03. Actions run 47097439863 (read).*
