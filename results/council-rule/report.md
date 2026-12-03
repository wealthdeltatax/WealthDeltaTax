# 249c: fixed parameters, a slow start for the wealth tax, and a stylised council rule

**State of this report: the study driver, the checks and the audit are done; the 65 runs are started in GitHub Actions (workflow `council-rule study (249c)`, artifact `council-rule-results`) and are NOT READ.** The results sections below say what the artifact holds and how it is read; the plain statement on the author's hypothesis is not written, because its numbers do not exist yet. Nothing under `model/` changed.

**Limits (read first).** A stylised rule, not a model of a council (its own calibration cannot be modelled). One seed (20261118), 200 paths: directional only. The household arm is approximate. Base point: `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), n 3, p 0.75, o 20 bp, case E0, x of 1, 2, 3, 5, 10% a year. No units, no adjustment of A, no reversal of replaced taxes (out of scope).

## Files
| file | what |
|---|---|
| `council.py` | the driver (the method is in its docstring); `--all` runs the 13 cases at 5 values of x, saves each run when it ends |
| `tables.py` | `results.json` and `series.npz` into `tables.md` and `table_all.csv` (no model run) |
| `../../.github/workflows/council-rule.yml` | the Actions run (starts on a push to the brief's branch or by hand; 4 workers); added by this brief, outside its `Touches`, at the author's request of 2026-12-03 |
| artifact `council-rule-results` | `results.json` (every measure of every run, the checks, the boundaries), `series.npz` (by-year quantiles of L over L*, L at zero, M1a, L over GDP, mu, xm), `paths.npz` (per-path fill, start, T(six), unmet), `tables.md`, `table_all.csv`, `run.log` |

## How the study reaches into the model without editing it
- **The wealth tax rate.** The schedule is a function of wealth made once per run. Scaling tau_0 and tau_m by one factor mu scales the marginal rate by exactly mu ((tau_m - tau_0) / tau_0 does not change), so the driver multiplies the function's value by a multiplier per path and year. The function does not know the year, so the household hook's `pre(book, t, g)` (called at the start of every year) is wrapped to record it. Both are put back after each run.
- **B, the phased start,** is open-loop: mu(t) = min(1, r0 + (1 - r0)(t - 1) / N) on every path (year 1 at r0, full rate from year N + 1). One run per case and x.
- **C, the rate rule,** needs L, which the waterfall computes after the receipts of all years. The walk runs forward and the waterfall is causal, so a run on the first Y rows gives the same receipts and L for years 1 to Y - 1 (the runner's `short_m1` relies on the same property). Year k's multiplier is decided from the L of the years before it: run on k rows with the multipliers known so far, apply the rule to year k - 1, go on one year at a time (about 50 full-run equivalents per case and x, hence the Actions run).
- **C2, the rule on the pace,** sits in the replacement hook (a subclass put in its place for the run): one run.
- **The rule** (per path and year, from the first year after the path's fill): L above (1 + a) L* for k = 3 years running, mu falls by the share d; L below p L* (p = 0.75) for k years running, mu rises by the share d; otherwise unchanged. The tests use the year's closing L and target of the waterfall record. They are not restarted after a step, so the rule can move every year once a run has reached k. d of 2% and 5%, a of 0.5 and 1.0 (four cases per variant). C2 is the same test on a multiplier xm of the pace x: xm times (1 + d) when high, times (1 - d) when low, floor 0, no cap (the largest value is reported).

## Checks (all in the artifact's `results.json`, `checks`)
| check | result |
|---|---|
| a constant multiplier of 0.5 against the schedule with tau_0 and tau_m halved: per-path fields differing | 0 of 41 |
| a run on 40 rows against the full run, years 1 to 39 (waterfall record and M1a), with a multiplier that varies by year and path | 0 arrays differ |
| rate-function calls whose length is not a multiple of the paths | 0 |
| rate rule: cells (year, path) where the final run's own L does not give back the multiplier path | in the artifact (`fixed_point_differences` per run; expected 0) |
| **no rule, full rate against the stored 217c point** | **not 0, see next paragraph** |

**The equality with 217c is not 0 at the model of today, and the cause is not this study.** The no-rule run (the wrapper switched off, and also a plain run of the unchanged `sweep.py` path) differs from the stored 217c per-path records in four fields (`dL_S`, `dL_repl`, `cost_paid`, `D_over_3A_max`) on one path of 200, at each of x of 1, 2, 3, 5, 10. Every aggregate measure of the stored points is identical, except `D_over_3A_max_median` at x = 5. The commit before 241c ("dead-line floor at the cap's tolerance", `aa8458a`) reproduces the stored file with 0 differences (checked in a worktree of `aa8458a^`, with `results/screening/sweep.py` as it stands); 241c changed the model after 217c and 240c, so the stored 217c points are one path out of date. The study's base case is the model as it is, and the comparisons below are against that base, not against the stored file. Brief suggestion appended.

**Deviation from the brief: the cap of mu is 1/tau_m = 1.111, not 1.5.** A multiplier above 1.111 puts the top marginal rate above 100% of the gain (tau_m 0.9 times 1.5 is 1.35); `schedule.rate_function` refuses tau_m above 1, and a constant mu of 1.5 fails the model's I1 check (found while building the check above; mu of 1.3 also fails in a run with a varying multiplier). The floor is 0.25 as written. The artifact reports the share of paths that hit the floor and the cap.

## A. Audit: what the screen holds fixed for 100 years
Where each is set, what the specification lets a council do with it, and whether the model lets it vary within a run.

| setting | value in the screen | set in | what the specification says the council may do | varies in the model within a run? |
|---|---|---|---|---|
| wealth tax schedule: tau_0, tau_m, k_ln, ratio | 0.04, 0.9, 1.0, 0.5 (the 217c schedule) | `results/screening/sweep.py` (`SPEC`); family in `model/model_v3/levers.json` (`schedule_family`) | `swf-redesign.md` gives the council the replacement of other taxes, not the wealth tax's own rates; the author's hypothesis (rates cut until the fund stabilises) is outside it | no: one rate function per run (`schedule.rate_function`), fixed for 100 years. Here: a multiplier on its value (B, C) |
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

**The start.** The wealth tax is at full rate from year 1 (r = 1). The first replacement step waits until S and L have both filled once (`start_year` is the fill year). The fill year per x (the median and P10 to P90 over the paths, and the share of paths that never fill) is the first table of `tables.md` in the artifact: **not yet read**.

## B, C, C2: what the artifact holds (not yet read)
For each of the 13 cases (base; B at N of 5 and 10 with r0 of 0.25 and 0.5; C at d of 2% and 5% with a of 0.5 and 1.0; C2 the same) and each x of 1, 2, 3, 5, 10, `tables.md` has: political success, fund failure, T(six, 0.5), T(six, 0.9), the share of paths with L at zero in year 100 and in some year, mu (median, P10, P90 by decade, where it ends, the share of paths that hit the floor and the cap), the 75% boundary of x by interpolation, L over L* and the share of paths with L at zero by decade at x of 1, 2, 5, 10, receipts (the individual wealth tax net of refunds, % of GDP, by decade), and the P14 measures (240c) at x of 2 and 5. `table_all.csv` has the same in one row per run.

## The plain statement on the hypothesis
**Not written: the runs are started, not read.** To write it, read from `tables.md`: (1) in the base point, in what share of paths and from which year L is at zero (the screen's own base case); (2) for B, whether the slow start changes the long run (the by-decade tables from year 50 on) or only the first decades; (3) for C and C2, whether the median of L over L* settles between p and 1 + a, how far mu falls and in how many paths it sits at the floor or the cap (a rule that needs mu below the floor is not stabilising); (4) the paths that fail it.

*Brief 249c, written 2026-12-03. Run id of the Actions run: in the change report of the brief.*
