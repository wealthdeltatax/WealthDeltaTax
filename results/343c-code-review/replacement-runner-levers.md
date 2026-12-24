# 344c: review of the replacement runner and lever code against the lever register

Read-only. Commit `main` at 869990f3 plus this file. Nothing under `model/` changed. Line numbers are of the files on `main` (the register's L-numbers are its own lines). Code read: `model/model_v3/core/replacement.py`, `core/waterfall.py`, `core/levy.py`, `core/threshold.py`, `core/effects.py`, `runner/runner.py`, `runner/fund_switches.py`, `runner/line_growth.py`, `out/final_run.py`; `levers.json`, `lever_smoke.json`; `model-specs/lever-register.md`, `architecture.md`.

## Answer in brief
- **Does each lever do what the register says?** Where a register row names a lever the code agrees on default and range, with the exceptions in section 2 (a stale default for the retirement order, stale effect ranges in `levers.json`, three stale statuses, and the `s`, `n` and `p` ranges). I read the validation and the stated ranges of every lever; I read the behaviour of three (`pace_carry`, `levy_phase`, `fund_cap`) against its note and found no disagreement. I did not re-derive the behaviour of the others.
- **Does `levers.csv` record every lever?** No. `final_run.register_rows` (`out/final_run.py:110 to 127`) writes the rows of the register's three tables, not the keys of `levers.json`. Of the 47 keys the register names 10 (`pace_carry`, `promise_cover`, `effect_spend_share`, `effect_debt_pct`, `effect_capital_share`, `incidence`, `line_growth`, and the three grid axes `tau_m`, `k_ln`, `tau_0`); 20 have no row of their own (section 3), and two register rows name no lever (`Opening reserve`, `Pace x`: set by drivers, not by `levers.json`).
- **Tests.** Every reader has a test except `schedule_family` and `threshold_basis` (no reader), and `gov_cost_floor` has no test of a floor above 0.
- **runner.py** (467 lines, budget 467): about 30 lines can be freed by moving lever readers next to their siblings (section 5).

## 1. The table, one row per key of `levers.json`
Columns: the default in `levers.json`; the range the code accepts; the register row that describes it (L = line of `lever-register.md`); the reader (file:line); the tests that name it (a count of files by name search; "hits" is the number of test lines that name it). The smoke row column is in the last table.

| Key | Default | Range in code | Register row | Reader | Tests |
|---|---|---|---|---|---|
| `axes.tau_m` | [0.5, 0.7, 0.9] (grid; register default 0.9) | grid values; the relaxed cap above 1.0 is a driver case | Rate ceiling `tau_m` (L26) | run.py:127, runner.py:264, sweeps.py:39, core/levy.py:43 | test_arm.py, test_comparators.py and 40 more |
| `axes.k_ln` | [0.5, 1, 2] | grid | Steepness `k_ln` (L27) | run.py:127, runner.py:264, sweeps.py:38 | test_arm_switch.py, test_comparators.py |
| `axes.tau_0` | [0.04] | one point; core/levy.py:42 refuses a levy with more than one | Anchor `tau_0` (L28) | run.py:127, core/levy.py:40, sweeps.py:45 | test_arm.py, test_levy.py |
| `axes.threshold_ratio` | [0.25, 0.5, 1.0] | grid | Threshold ratio (L29) | sweeps.py:45 | test_base.py, test_out_revenue.py (2 hits) |
| `schedule_family` | logistic_ln | none | none | none: no reader (runner.py:264 passes the string 'logistic_ln' itself) | none |
| `threshold_basis` | median house price per adult | none | Threshold ratio (L29) in words | none: no reader | none |
| `retirement_order` | parallel | parallel, ascending (core/replacement.py:43) | Retirement order, scope, horizon (L31) | runner/fund_switches.py:38, :84 | test_retirement_order.py, test_fund_switches.py, test_revenue.py |
| `retirement_pace` | pounds | pounds, share (core/replacement.py:43); read only under ascending | L31 (not named) | runner/fund_switches.py:38 | test_fund_switches.py (1 hit) |
| `pace_carry` | off | off, on (core/replacement.py:54); read only under ascending and the share pace | Smooth pace rule (L33) | runner/fund_switches.py:38 | test_replacement.py (1 hit) |
| `horizon_years` | 100 | whole number 100 to 300 (runner.py:123 to 127) | Retirement order, scope, horizon (L31) | runner.py:125 | test_horizon.py, test_overrides.py |
| `corporate_levy` | constant | constant, credited, tranche (core/levy.py:42) | Corporate levy (L34) | core/levy.py:30 | test_levy.py, test_overrides.py |
| `levy_phase` | fixed | fixed, ramp (core/levy.py:25); with_retirement refused (:33) | Corporate levy (L34) names the phase-in | core/levy.py:31 | test_levy.py |
| `levy_phase_years` | 0 | whole number 0 or more (core/levy.py:35); ramp needs credited or tranche (:38) | L34 | core/levy.py:31 | test_levy.py |
| `threshold_path` | {path: fixed} | fixed, descending, triggered; shape log_linear, slow_early, slow_late; w_start >= 1; years >= 1 (core/threshold.py:42 to 44); steps, dwell >= 1 (:55) | Threshold path (L30), Coupled retirement (L40) | runner.py:211, :265; core/threshold.py:33; runner/out_support.py:110 | test_threshold.py, test_threshold_triggered.py |
| `fund_cost` | own | own, government (runner/fund_switches.py:45) | Fund cost rule (L37) | runner/fund_switches.py:42, :45, :82 | test_fund_switches.py, test_waterfall.py:183 |
| `gov_cost_share` | 1.0 | 0 to 1 (fund_switches.py:45) | L37 (0 to 1) | runner/fund_switches.py:44 | test_fund_switches.py:74, test_waterfall.py:183 |
| `gov_cost_years` | 10 | whole number from 0 (fund_switches.py:45) | L37 (10 or 20) | runner/fund_switches.py:44 | test_fund_switches.py:74, test_waterfall.py:183 |
| `gov_cost_floor` | 0.0 | 0 to 1 | L37 (floor 0 to 1) | runner/fund_switches.py:44 | only as a dict field (test_fund_switches.py:74); no test of a floor above 0 |
| `gov_cooperates` | true | true, false | L37 (cooperation off) | runner/fund_switches.py:44 | test_waterfall.py:185 (cooperates False) |
| `promise_cover` | 0 (off) | a number from 0 (runner.py:131 to 135) | Refund promise floor (L39) | runner.py:133 | test_promise_floor.py, test_promise_regimes.py |
| `promise_fall` | 0.3 | (0, 1) (runner.py:135) | L39 (not named) | runner.py:133 | test_promise_floor.py (3 hits) |
| `promise_k` | 1 | whole number from 1; over 1 needs promise_cover above 0 (runner.py:135, core/replacement.py:61) | none | runner.py:133 | test_promise_regimes.py |
| `promise_regime` | rule | rule, backstop, capped (core/waterfall.py:89 to 97) | none | core/waterfall.py:92 | test_promise_regimes.py |
| `promise_ceiling` | unlimited | a number above 0 or unlimited, read only under backstop | none | core/waterfall.py:93 | test_promise_regimes.py (2 hits) |
| `promise_q` | 1 | above 0; at most 1 for the share form; read only under capped | none | core/waterfall.py:93 | test_promise_regimes.py (3 hits) |
| `promise_cap_form` | levy | levy, share; read only under capped | none | core/waterfall.py:93 | test_promise_regimes.py (2 hits) |
| `promise_defer` | true | true, false; read only under capped | none | core/waterfall.py:93 | test_promise_regimes.py (2 hits) |
| `fund_cap` | off | off or a number from 1 (core/waterfall.py:49 to 54) | none | core/waterfall.py:51; runner/fund_switches.py:64; runner.py:280 | test_fund_cap.py |
| `cap_release` | replace | replace, rebate (core/waterfall.py:29); validated even when fund_cap is off | none | core/waterfall.py:51 | test_fund_cap.py (3 hits) |
| `reserve_unit_gdp` | off | off or a percent above 0 (core/waterfall.py:57 to 63) | Fund reserves (L35) says 'A from net receipts' only | core/waterfall.py:59; runner.py:278 | test_reserve_unit.py |
| `l_bound` | off | off, a3, or a multiple above 0 (core/waterfall.py:65 to 74) | none | core/waterfall.py:67; runner.py:278 | test_l_bound.py |
| `effect_level_pct` | 0 | -10 to 10 (core/effects.py:16) | E1 (L47), 1 to 10 | core/effects.py:47 | test_effects.py |
| `effect_growth_pts` | 0 | -1 to 1 | E2 (L48), 0.1 to 1 | core/effects.py:49 | test_effects.py |
| `effect_productivity_pct` | 0 | -10 to 10 | E3 (L49), 1 to 10 | core/effects.py:51 | test_effects.py |
| `effect_efficiency_pct` | 0 | -10 to 10 | E4 (L50), 1 to 10 | core/effects.py:53 | test_effects.py |
| `effect_base_pts` | 0 | -2 to 2 | B1 (L51), 0.5 to 2 | core/effects.py:88 | test_effects.py |
| `effect_inflow_pct` | 0 | -2 to 2 | M1 (L52), 0.5 to 2 | core/effects.py:88 | test_effects.py |
| `effect_shock_absorb` | 0 | -1 to 1 (core/effects.py:17) | T1 (L53), 0.25 to 1 | core/effects.py:89, :102 | test_effects.py, test_effects_signed.py |
| `effect_spend_share` | 0 | -0.5 to 0.5 (core/effects.py:17); core/replacement.py:63 takes -0.5 up to but not 1 | S1 (L54) | core/effects.py:116, :121 | test_effects.py, test_effects_signed.py |
| `effect_debt_pct` | 0 | -1 to 1 | S1d (L55) | core/effects.py:107, :109 | test_effects.py, test_effects_signed.py |
| `effect_spend_elast` | 1 | 0.5 to 1.5 (core/effects.py:17); core/replacement.py:65 takes (0, 2] | Spending-growth scalar e (L56) | core/effects.py:19, :116 to 121 | test_effects.py (4 hits) |
| `effect_asset_pass` | 0.5 | 0 to 1 (core/effects.py:34) | section 4 judgement constants (named) | core/effects.py:32 | test_effects.py |
| `effect_capital_share` | 0.4 | 0 to 1 | section 4 (named) | core/effects.py:32 | test_effects.py (2 hits) |
| `effect_ramp_years` | 20 | whole number from 1 | section 4 (named) | core/effects.py:32 | test_effects.py, test_effects_signed.py |
| `effect_inflow_years` | 10 | whole number from 1 | section 4 (named) | core/effects.py:32 | test_effects.py (2 hits) |
| `incidence` | proportional | proportional, etb (runner.py:115 to 120) | Tax shares of GDP and incidence (L20) | runner.py:117 | test_burden.py, test_pack.py |
| `line_growth` | persons | persons, cohort (runner/line_growth.py:26 to 31) | Line growth (L21) | runner/line_growth.py:28, :56 | test_line_growth.py |

Smoke rows (`lever_smoke.json`): no row for `gov_cost_share`, `gov_cost_years`, `gov_cost_floor`, `promise_fall`, `effect_asset_pass`, `effect_capital_share`, `effect_ramp_years`, `effect_inflow_years` (constants set by a test or a driver), nor for the four `axes` keys (the grid). Every other key has a row.

## 2. Mismatches and stale text
Each with file and line. None is fixed here.

| # | Where | What is wrong | Code says |
|---|---|---|---|
| M1 | `lever-register.md:31` | Retirement order default "one at a time, six first then three" | `levers.json` default `retirement_order` is `parallel` (`runner/fund_switches.py:37 to 38`: parallel gives no order record). The council's runs set `ascending` in the driver. The register states the council's setting as the default. |
| M2 | `levers.json` `effect_note`, `effect_shock_absorb` | "T1 effect_shock_absorb (0 to 1)" | `core/effects.py:16` accepts -1 to 1 (333c merged) |
| M3 | `levers.json` `effect_note`, `effect_spend_share` | "S1 effect_spend_share (0 to 0.5)" | accepts -0.5 to 0.5 (`core/effects.py:17`); `core/replacement.py:63` takes -0.5 up to but not 1 |
| M4 | `levers.json` `effect_note`, `effect_debt_pct` | "(percent of GDP a year, 0 to 1 ...)" | accepts -1 to 1 (`core/effects.py:17`) |
| M5 | `lever-register.md:43` | "T1, S1 and S1d need 333c" | 333c is merged: all ten sizes accept both signs (`core/effects.py:16 to 17`) |
| M6 | `lever-register.md:53, :54, :55` | T1, S1 and S1d ranges "0.25 to 1", "0.1 to 0.5", "0.25 to 1" show only the positive side | the code range is signed (M2 to M4); the sweep is on both sides by the ruling at line 43 |
| M7 | `lever-register.md:39` | `promise_cover` status "flight (313c)" | merged: `runner.py:131 to 137`, `core/replacement.py:59` |
| M8 | `lever-register.md:30` | Threshold path "map 319c in flight" | 319c is merged (`results/319c-threshold-map/`) |
| M9 | `lever-register.md:35` | Fund reserves "n and p unranked (320c, parked)"; ranges "n 1 to 5, p 0.5 to 1, s 1 to 6 months" | 320c is built (`reserve_unit_gdp`, `core/waterfall.py:57`) and 349c too (`l_bound`); the input rows say n 0 to 5 with central 0 (I-D8l) and s 0.5 to 6 with central 3, a multiple of A and not months (I-D8f); the register text says n 1 to 5 and s 1 to 6 months; p was not checked; the 340c runs have n 3 (the council context sets it) |
| M10 | `levers.json` `pace_carry_note` and `retirement_note` | accurate, but `fund_switches.py:38` silently ignores `pace_carry` and `retirement_pace` under `parallel` | the notes say "read only under ascending": consistent, but a run with `pace_carry: on` and `parallel` is accepted with no message and no effect (a trap, not a defect) |
| M11 | `lever-register.md:38` | Opening reserve is listed as a lever (default 0, 0.25 to 2%) | there is no key in `levers.json`, no CLI option and no smoke row: it is set only in the drivers (`results/299c-phased-design/run.py` `seeded()` and its callers) |
| M12 | `lever-register.md:32` | Pace `x` is a lever (5 to 100) | likewise no key; the replacement spec's `x` is `I-D8o` (`runner/fund_switches.py:53`) or a driver value |
| M13 | `runner.py:82 to 83` (Ctx field comments) | `levy`, `thr`, `gov` share one line and one comment that names `gov` first, `levy` after | cosmetic; the comment is misread easily (the first clause belongs to `gov`) |
| M14 | `levers.json` `schedule_family`, `threshold_basis` | keys with no reader | `runner.py:264` hard-codes `'logistic_ln'`; the basis is in the pack, not read from the key. A value changed in the file does nothing |
| M15 | `core/waterfall.py:51` | `cap_release` is validated even when `fund_cap` is `off` | a bad `cap_release` with the cap off raises: strict, not a defect, but the note does not say so |

## 3. Does `levers.csv` record every lever?
`out/final_run.py:110 to 127` (`register_rows`) reads the register's sections 1 to 3 (headings `## 1.`, `## 2.`, `## 3.`) and nothing from `levers.json`. `tests/model/model_v3/test_final_run.py:80 to 85` checks that the three kinds are present and that there are at least 30 rows; it does not compare the rows with `levers.json`. So:
- **Keys with no register row (so not in `levers.csv`):** `retirement_pace`, `fund_cap`, `cap_release`, `reserve_unit_gdp`, `l_bound`, `promise_k`, `promise_regime`, `promise_ceiling`, `promise_q`, `promise_cap_form`, `promise_defer`, `promise_fall`, `gov_cost_share` and `gov_cost_years` and `gov_cost_floor` and `gov_cooperates` (the one row L37 covers them in words only), `levy_phase`, `levy_phase_years` (covered by the words of L34), `threshold_basis`, `schedule_family`. The ones a presentation ribbon would need to label are `fund_cap`, `reserve_unit_gdp`, `l_bound`, `promise_regime` (with its four parameters) and `promise_k`: each is a policy lever with a merged brief and a study (336c, 320c, 349c, 339c).
- **Register rows with no lever key:** `Opening reserve`, `Pace x` (M11, M12), the environment rows driven by the pack (Wealth stock, Income and liquid assets, Route shares, Pension and account rates) and by the driver (Situation, Crash scenario, GDP).
- **Effects constants:** the register names them in section 4 (not a table), so `levers.csv` omits `effect_asset_pass`, `effect_capital_share`, `effect_ramp_years`, `effect_inflow_years`.
- **Defaults in the CSV** are the register's words ("one at a time, six first then three"), not the file's value (M1). A page that labels a ribbon from `levers.csv` would show a default the run does not use.

## 4. Levers with no test, or a thin one
- `schedule_family`, `threshold_basis`: no reader, no test.
- `gov_cost_floor`: no test with a floor above 0 (`test_waterfall.py:183 to 185` covers share, years and cooperation).
- `promise_fall`, `effect_capital_share`, `effect_inflow_years`, `promise_ceiling`, `promise_cap_form`, `promise_defer`, `retirement_pace`, `pace_carry`: one to three test lines each; read the file to see that they test a value, not only a validation.
- `axes.threshold_ratio`: two test hits, both indirect.
- No test compares the keys of `levers.json` with the register or with `levers.csv` (section 3), and none checks that every key has a smoke row.

## 5. `runner.py` (467 lines, budget 467): tidy-ups that free lines
- **Lever readers out of the runner (about 25 lines).** `incidence_method` (`runner.py:115 to 120`, 6 lines; it checks `bd.METHODS`), `horizon` (`:123 to 128`, 6) and `promise` (`:131 to 136`, 6) are the only lever readers that live in the runner; the other levers read in their own modules (`waterfall.*_setting`, `levy.setting`, `threshold.setting`, `effects.setting`, `line_growth.setting`). Moving them to `burden.py`, `replacement.py`/`waterfall.py` and a one-function home for the horizon costs about 8 lines there and frees about 18 here. The tests call them by `R.` name, so each needs a re-export or an updated test line.
- **The three prerequisite checks (about 5 lines).** `runner.py:274 to 281` (`promise` needs the rule, `runit`/`lbound` need the waterfall, `fcap` needs the waterfall and the replacement) can be one function `wf.needs(ctx, kw)` beside `wf.attach`; 10 lines become 5.
- **One `HORIZONS`.** `runner.py:52` and `runner/out_burden.py:33` both define `('transition', 'short', 'long')`; tests read `R.HORIZONS` (`test_out_burden.py:37`, `test_pool.py:36`). Import one from the other: 1 line.
- **`context()`'s return (line 112) is 488 characters** and holds 14 keyword arguments; splitting it over lines frees nothing but is the line most often touched by a new lever (338c, 339c, 349c, 336c, 320c each added to it, which is also the merge conflict seen in 338c). A `levers`-keyed dict of the new switches (`lbound`, `runit`, `fcap`, `regime`, `lines`) built by one function would end the conflicts.
- **`Z90`, `timed`** have one use each (`runner.py:159`; `test_runner.py:135`); fine, listed only because `timed` has no model caller.

## 6. What I did not do
I did not run anything, did not re-derive the behaviour of each lever (only `pace_carry`, `levy_phase` and `fund_cap` were read against their notes), and did not check `lever_smoke.json` rows run (the standard checks do). The test column counts name hits, not coverage.
