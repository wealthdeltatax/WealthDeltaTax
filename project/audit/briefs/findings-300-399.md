# Brief audit, part D: briefs 300 to 399 against the code (470c)

Written by code, 2026-12-21, for brief 470c, by the method of 418c: one row per instruction, the reported side (the progress block, change report or `decisions.md` entry; briefs before 407c have no progress file), the code side (file and line, or a test name), one status per row. The supersession chain is `project/audit/briefs/chain.md` and `depends-on.md` (on main). No source of truth: the differences are listed and the author judges each. Code at main `92231974`.

Statuses: `matches`, `not in code`, `in code, not instructed`, `differs`, `superseded`, `contradicts`, `cannot tell`. `cannot tell` rows say what was not re-opened.

## Briefs 300 to 305

Status lines of retired briefs were corrected by the guru on 2026-12-21 (commit `92231974`); rows about stale status lines are not repeated here.

### 300c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Transition burden as an output: peak and cumulative extra burden on payers, net of retired taxes; no compensation design | decisions: retired (agent 2) | `results/300c-transition-burden/`; `core/support.py` holds the burden support (M17 name found in `levers.json` and `support.py`); `tests/model/model_v3/test_burden.py`, `test_out_burden.py` | matches |

### 301c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Levy phase-in lever, default `fixed` bit for bit | retired | `levers.json:97` `levy_phase_note` (301c): `fixed` default, ramp with `levy_phase_years`; `tests/model/model_v3/test_levy.py` | matches |
| 2 | No refund or carry-forward in a loss year | author decision 2026-12-06 | `tests/model/model_v3/test_levy.py` (levy credited and net); the loss-year test was not named | cannot tell |
| 3 | Explain the 33 to 37 percent fund failure | decisions entry | `results/293c-corporate-levy-tranche/` | cannot tell |

### 302c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Rough run as a step of `standard-checks`; no agent dispatches `rough-run` | decisions 2026-12-06 (night) | `model-checks.yml:205` step "Lever smoke (302c)" | matches |
| 2 | A committed `model/model_v3/lever_smoke.json`, a 2-path run of each non-default lever | decisions entry | `tests/project/tools/test_one_item_a_line.py:77-78` asserts the file does not exist; the list is the folder `model/model_v3/lever_smoke/` (65 files, one per brief) | superseded (407c, named in the test) |
| 3 | `run.py --lever name=value` | decisions entry | not re-opened | cannot tell |

### 303c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | M16 and M17 read the payer set that follows `threshold_path: descending` | retired | `core/support.py:264,275` (M16 per year and path from `phi`); the descending branch of the bloc was not opened | cannot tell |
| 2 | Lever smoke entry | brief names `model/model_v3/lever_smoke.json` | folder `lever_smoke/` | superseded (407c) |

### 304c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Levers `fund_cost`, `gov_cooperates`, `gov_cost_floor`, `gov_cost_share`, `gov_cost_years` | retired | `levers.json:62,84-87` (`fund_cost` `own` default, `gov_cooperates` true, floor 0.0, share 1.0, years 10) | matches |
| 2 | Rule in `waterfall.py` | retired | `core/waterfall.py:228` cost paid from the government's grant first (verified earlier in 469c) | matches |
| 3 | `model-specs/swf-redesign.md` step 3 | brief S1 | note at `levers.json:63` cites it | matches |
| 4 | Default `own` leaves outputs unchanged | brief | not re-run | cannot tell |

### 305c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Five stylised households at the end state | decisions: run 47897585699, minimum wage with no wealth saves the retired taxes | `results/305c-stylised-households/` (`run.py`, `report.md`, `table26.csv`) | matches |
| 2 | The reported figure of +£11,680 a year | decisions | not found in `report.md` by grep | cannot tell |

## Briefs 306 to 311

### 306c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The pace identity written in `model-specs/pace.md` | retired | `model-specs/pace.md` exists | matches |
| 2 | Study of what sets the pace | decisions (7 entries) | `results/306c-pace-of-replacement/` (`run.py`, `report.md`, `tables.md`, `stage1-run47817844343`) | matches |

### 307c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Explain the jump between x 16.6 and 16.94 at K 0, situation a, 3,000 paths | retired | `results/307c-pace-rule-anomalies/report.md:9` (intended behaviour, a rounding step of one-at-a-time); `:17` "the step is at x = 100/6, not between 16.6 and 16.94" | differs (the premise "between 16.6 and 16.94" was corrected by the study; the brief text is unchanged) |
| 2 | Two 298c anomalies (`fixed` reaches 100 percent of adults) | retired | `report.md` rows 2 and 3 not re-read | cannot tell |

### 308c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Run the current system through the same draws | retired | `results/308c-current-system-comparator/` (`report.md`, `report-378.md`, two run folders, `inputs-real.csv`) | matches |
| 2 | Later rerun with real inputs | `report-378.md` | file exists | superseded (378c, from the file name) |

### 309c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | At years 1, 2, 3, 5, 10, 20, 30, 50, 100: the refund liability outstanding and taxes to restore | retired | `results/309c-cost-of-stopping/` (`run.py`, `report.md`, `tables.md`, `run-47905438729`) | matches |

### 310c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Severity outputs on every fund failure (unpaid total and largest) | retired | `runner/out_revenue.py:66` `_severity`, `:86` `unpaid_year` | matches |
| 2 | The refund promise as a constraint, not a probability | author ruling 2026-12-07 | later rulings replace the 75 percent line with the vector (decisions 2026-12-06); the promise rule is tested in later briefs (`promise_regime`) | cannot tell |

### 311c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Effect levers E1 to E8, zero by default, zero case equals today (0 differences) | retired | `levers.json:26-33` `effect_asset_pass`, `effect_base_pts`, `effect_capital_share`, `effect_debt_pct`, `effect_efficiency_pct`, `effect_growth_pts`, `effect_inflow_pct`, `effect_inflow_years`; `effect_ramp_years` 20; `model-specs/effects.md` | matches |
| 2 | Break-even results per effect | retired | `results/311c-effects-stage-one/` (`be.py`, `breakeven.csv`, `cells.csv`, `checks.json`) | matches |
| 3 | Default of every effect lever is 0 | brief | `effect_asset_pass` 0.5, `effect_capital_share` 0.4, `effect_ramp_years` 20 | differs (three effect levers are not 0; they are settings of a lever that is 0 elsewhere, not the lever itself) |

## Briefs 312 to 317

### 312c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever `pace_carry: off\|on`, default `off` | retired | `levers.json:109` `pace_carry: off`, note at `:110` (read earlier); `results/312c-pace-carry/` (`cells.csv`, `checks.json`, `meta.json`) | matches |
| 2 | `core/replacement.py` `_carried` | in the note | `levers.json:110` names `core/replacement.py` (`_carried`) | matches |

### 313c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A standing coverage floor so the promise holds for the whole life of the system | decisions (17 entries); retired | `levers.json:121-122` `promise_regime: rule` and a note citing 339c (three promise regimes); `results/313c-promise-floor/`, `results/310c-promise-constraint/`, `results/339c-promise-regimes/` | superseded (339c, the promise regimes) |

### 314c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | GDP and wage draws jointly with the asset returns, in a driver | decisions: no model lever for GDP noise (guru note, 2026-12-07) | `results/314c-gdp-draws/` (`report.md`, `run-47998385202`); `levers.json` has no GDP-shock lever | matches |

### 315c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Decile incidence of income tax, NICs, VAT from ONS ETB | retired | `results/315c-decile-incidence/` (`run.py`, `report.md`, `tables.md`, `run-47998589103`); `pack/build_gbr.py:25,31` holds the decile composition file and its schema | matches |
| 2 | Visible-majority benchmark | brief | not found by name | cannot tell |

### 316c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Sweep `gov_cost_floor` in {0, 0.1, 0.25, 0.5, 1} with Y in {10, 20} | decisions (8 entries); parked 2026-12-07, later retired (PR 111, commit `b75258bb`) | `levers.json:85` `gov_cost_floor` exists (default 0.0); `git log` names "code(316c): the late claim and a floor on the government grant (#111)" | matches |

### 317c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `threshold_path: triggered` with a ladder | retired | `core/threshold.py:26` `PATHS` includes `triggered` (and `controlled`), `:56` validates `w_start` for it | matches |
| 2 | Study | retired | `results/317c-coupled-retirement/` (`run.py`, `report.md`, `run-48047826423`) | matches |
| 3 | `controlled` path | not in 317c | `core/threshold.py:26` | in code, not instructed (a later brief: the `council_control_note` cites 364c) |

## Briefs 318 to 332

### 318c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Cash reading for stylised households in `results/318c-cash-settlement/`, no model code unless one accessor | decisions: parked 2026-12-07, later in `done/` | `results/318c-cash-settlement/` exists | matches |
| 2 | Run and report | brief | folder contents not opened | cannot tell |

### 319c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Threshold map: `fixed` reference and a grid of descents against the visible-majority benchmark | decisions: queued for the headline, then done | `results/319c-threshold-map/`, `results/385c-threshold-grid/` | matches |

### 320c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Reserve targets as the council's pace lever | decisions: parked, then done | `results/320c-reserve-targets/` (`run.py`, `report.md`, `tables.md`, `runs.jsonl.gz`) | matches |

### 321c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Spending-growth scalar `effect_spend_elast`, default 1 | retired | `levers.json:38` `effect_spend_elast: 1`; note at `:40` cites 311c and 321c | matches |
| 2 | Study | retired | `results/321c-effects-spending/` (`run.py`, `report.md`, `breakeven.json`, `checks.json`) | matches |

### 322r to 332r (evidence notes)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 322r | UK reinvestment and saving by wealth group | retired | `research/notes/OA-20261208-01-uk-reinvestment-and-saving-by-wealth-group.md` | matches |
| 323r | UK capital share and the labour share | retired | `research/notes/OA-20261208-02-uk-capital-share-and-automation-labour-share.md` | matches |
| 324r | UK public spending, ageing and debt interest | retired | `research/notes/OA-20261208-03-uk-public-spending-ageing-debt-interest.md` | matches |
| 325r | SWF lower borrowing costs | retired | `research/notes/OA-20261208-04-swf-borrowing-costs-and-net-worth.md` | matches |
| 326r | Lower tax burden and welfare demand | retired | `OA-20261208-05-household-income-and-public-service-demand.md` | matches |
| 327r | UK tax efficiency and deadweight loss | retired | `OA-20261208-06-uk-tax-efficiency-and-deadweight-loss.md` | matches |
| 328r | Wealth tax migration | retired | `OA-20261208-07-wealth-tax-migration-and-inbound-wealth.md` | matches |
| 329r | Consumption wealth effects and refunds | retired | `OA-20261208-08-wealth-effects-and-refund-consumption-stabilisation.md` | matches |
| 330r | Taxes that began narrow and widened | retired | `OA-20261208-09-tax-base-broadening-and-political-durability.md` | matches |
| 331r | Fund seed capital and backstop precedents | retired | `OA-20261208-10-fund-seed-capital-and-backstop-precedents.md` | matches |
| 332r | UK wage series and joint income and wealth data | retired | `OA-20261208-11-uk-wages-and-joint-income-wealth-data.md` | matches |
| all | Contents and figures of each note | not re-read | not opened | cannot tell |

## Briefs 333 to 338

### 333c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `effect_shock_absorb`, spend and debt-service levers accept negative values; widen `SIZES` | retired | `levers.json:37` `effect_shock_absorb: 0`, `:29` `effect_debt_pct: 0`; the signed `SIZES` table in the effects driver was not found by grep | cannot tell |
| 2 | Zero case equals today | brief | not re-run | cannot tell |

### 334c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Writer for `point.json`, `fan.csv`, `ribbons.csv`, `cube.csv`, `levers.csv` | retired | `out/final_run.py:4,26,28` names the files and column sets | matches |
| 2 | Small dry run | retired | `results/334c-final-run-dry/` (`point.json`, `fan.csv`, `ribbons.csv`, `cube.csv`, `levers.csv`, `equality.json`, `run.py`) | matches |

### 335c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Trace why the lowest lines grow 3.2 to 6.2 percent a year; no model change by default | retired | `results/335c-threshold-growth/` (report and a small table) | matches |

### 336c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever `fund_cap`, default `off`, a cap on the fund above its target | retired | `levers.json:51-52` `fund_cap: off`, note cites 336c and `model-specs/fund-cap.md` (exists) | matches |
| 2 | `cap_release` | not named in 336c | `levers.json:12` `cap_release: replace` | in code, not instructed (the note of a later brief; 450c adds `fund_cap_gap`, default off) |

### 337r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Evidence note on D1 to D3 income and liquid assets | retired | `research/notes/337r-d1-d3-income-and-liquid-assets.md` | matches |
| 2 | `core/base.py` refuses a line at or above the threshold with no income and wealth data | brief premise | `core/base.py:9-10` describes fourteen lines D1 to D10b and RL3 to RL1; the refusal was not re-opened | cannot tell |

### 338c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Levers `line_anchor` and `line_growth`; lines keep their place in the distribution | retired | `levers.json:104,107` `line_anchor: arm`, `line_growth: persons`; `model-specs/line-anchor.md`, `line-growth.md`; `results/341c-line-anchor/`, `results/338c-line-growth/` | matches |
| 2 | Default leaves every output unchanged | brief | not re-run | cannot tell |

## Briefs 339 to 344

### 339c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever `promise_regime` with three labelled regimes, none a recommendation | retired | `levers.json:121-122` `promise_regime: rule` (default), note at `:122` cites 339c and `model-specs/promise-regimes.md` (exists) | matches |
| 2 | Study | retired | `results/339c-promise-regimes/` | matches |
| 3 | A coverage floor `promise_cover` fixes the promise (313c) | 313c found none holds in 54 of 72 cells | `levers.json` note keeps `promise_cover` and `promise_k` under the `rule` regime | superseded (313c by 339c) |

### 340c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Read-only study of how S and L are sized and why L grows | retired | `results/340c-fund-targets/` (`report.md`, `run.py`, `tables_a.md`) | matches |

### 341c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Wealth growth anchored to the evidence rate | retired | `results/237c-wealth-growth/`, `results/335c-threshold-growth/`; the line levers `line_anchor` and `line_growth` (`levers.json:104,107`) | cannot tell (no result folder is named for 341c) |

### 342c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The selected-effects point and combined run | decisions: merged S1 PR 162, S2 setup PR 166, S2 run and report PR 168, run 48978048272 | `results/181c-final-run/2026-12-12-selected-bracket/` (`README.md:14` names 342c, run 48978048272); `model-specs/selected-effects-point.md`, `-up.md`, `-adverse.md`, `hand-picked-point-draft.md` | matches |

### 343c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Read-only review of fund, waterfall, levy and promise code | retired | `results/343c-code-review/fund-and-promise.md`, `fund-checks.md` | matches |
| 2 | Review finds nothing changed | brief says read-only | no code change attributed in the file list | matches |

### 344c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Review of replacement, runner and lever code against the register | retired | `results/343c-code-review/replacement-runner-levers.md` | matches |

## Briefs 345 to 351

### 345c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/suggestions-triage.md` (new); the agent proposes, only the guru changes a status | retired | `project/suggestions-triage.md` exists | matches |

### 346c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/decisions-index.md` (new) | retired | `project/decisions-index.md` (459 lines) | matches |
| 2 | `project/status-archive.md` (new) and a trimmed `STATUS.md` | retired | `project/status-archive.md` exists; `STATUS.md` is 121 lines | matches |

### 347c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `results/INDEX.md` and `research/notes/INDEX.md` | retired | both exist; `results/INDEX.md` has 125 lines and lists briefs with run ids (for example `fund-calibration`, 349c, run 48396531806) | matches |
| 2 | `literature/readable/` (new copies only) | retired | 65 tracked files in `literature/readable/` | matches |

### 348c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `results/348c-papers-check/report.md` (new) | retired | file exists (the only file in the folder) | matches |

### 349c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | S on the refunds, L bounded, cap on: a sweep of S rules at s 3 and 6 | retired | `results/349c-fund-calibration/` (`report.md`, `run.py`, `tables_a.md`, `tables_b.md`); `report.md:5` lists A2 and A3 at s 3 and 6 | matches |

### 350c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Fund cap with L bounded, S on A2 at s 6 | retired | `results/207c-fund-cap/` (`report.md`, `run.py`, `early_check.py`, `runs.jsonl.gz`) and `fund-cap-council`, `fund-cap-fix`, `fund-cap-trace` exist; none is named 350c in the folder list | cannot tell (which folder holds 350c) |

### 351c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Four fund checks before the headline run | retired | `results/351c-fund-checks/run.py` and `results/343c-code-review/fund-checks.md` | matches |
| 2 | The folder `results/351c-fund-checks/` has a report | brief | the folder holds only `run.py` (the report is in `results/343c-code-review/`) | differs (no report in the results folder; it is under `code-review`) |

## Briefs 352 to 358

### 352c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Small defects from the triage (groups B and C) in `core/`, `tests/`, `levers.json`, the dashboard, `results/217c-screening/`, `agent-code.md` and the tripwire baseline | retired | the list of defects is in the brief; none was re-checked one by one | cannot tell |

### 353c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Reproduce-first diagnostics, each ending in a drop or a real brief; no model change | retired | `results/353c-triage-diagnostics/` (`report.md`, `run.py`) | matches |

### 354c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Non-payer saving (M4a to M4c) covers the nine taxes, not only the six; lever | retired | `levers.json` `incidence_scope`; `core/burden.py:42` `SCOPES = ('six', 'nine')` with the comment "354c: the lever `incidence_scope`"; `results/354c-incidence-nine/` | matches |
| 2 | Brief names `lever_smoke.json` | brief text | the list is the folder `lever_smoke/` | superseded (407c) |

### 355c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | I-D4a recomputed from the pack to 6.14 (was 5.94) | retired | `data/input-register/inputs.json:5` `"central": 6.14`, id `I-D4a` | matches |
| 2 | `model-specs/inputs.md`, `project/judgement-decisions.md`, `model-specs/stock-floor-hypothesis.md` | brief touches | `inputs.md:87` carries I-D4a; the other two files exist; the text edited was not re-read | cannot tell |

### 356c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The pace map under `external`, `cohort` and the headline setting, not a 75 percent solve; argument changes only in `results/268c-council-scenario/run.py` | retired | `results/268c-council-scenario/pace-map.md`, `pace_map.csv`, `pace_map_tables.py`; also `pace_map_tranche.*` (a second map) | matches |
| 2 | Tranche pace map | not in 356c | `pace_map_tranche.csv`, `pace_map_tranche.py`, `pace-map-tranche.md` | in code, not instructed (a later brief, not named here) |

### 357r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note in `inbox/openai` on what the nine taxes leave standing | retired | `decisions.md:1662` "357r ingested" (2026-12-10); `archive/project/inbox/from-openai/OA-20261210-02-nine-tax-residual-receipts.md`, `-03-...-sourced.md`, `-04-...-final.md` | matches |

### 358c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `model-specs/assumptions-ledger.md` (new), nothing else | retired | file exists (89 lines); `results/362c-ledger-sizes/` is a different folder | matches |

## Briefs 359 to 365

### 359c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Pace map and fund check under the tranche levy, N 1, 2, 3, x swept; `results/268c-council-scenario/run.py` or a new driver; not `model/` | retired | `results/268c-council-scenario/pace-map-tranche.md`, `pace_map_tranche.csv`, `pace_map_tranche.py` | matches |

### 360c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Trace the `fund_cap` `replace` cells in `results/360c-fund-cap-trace/`; no `model/` file | retired | `results/360c-fund-cap-trace/` exists | matches |

### 361c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | New `cap_release` value `replace_safe`; `replace` and `rebate` unchanged; default `replace` | retired | `levers.json:12` `cap_release: replace`; `core/replacement.py:252` `replace_safe`: the largest release X with L - X >= n (D' + Delta + X); `core/waterfall.py` and `safe_room` named in the change report | matches |
| 2 | Release X = min(L - c L*, (L - n D) / (1 + n)) | brief | `replacement.py:252` states the condition; the closed form was not compared | cannot tell |
| 3 | Trace of one `replace_safe` path | change report: "Not run" | none | not in code (an item of the brief reported as not run; no file) |

### 362c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Ledger meta fields in the run and the measured sizes | retired; decisions: the mismatch was a study bug (a dry-mode import) | `out/final_run.py:6,41` conventions and `_meta` check `missing`; `results/362c-ledger-sizes/` (`report.md`, `run.py`) | matches |

### 363r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note on severity and which assumptions lean conservative | retired: answered by OA-20261211-01 | `archive/project/inbox/from-openai/OA-20261211-01-reporting-severity-and-assumption-direction.md` | matches |

### 364c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever for one signed pace control, off by default | retired | `levers.json:17-18` `council_control: off`, note cites 364c, `model-specs/pace.md` section 3, `results/364c-proactive-council/design.md` | matches |
| 2 | Results | retired | `results/364c-proactive-council/` (`design.md`, `cells_grid.csv`, `cells_variants.csv`, `meta_grid.json`) and `results/386c-proactive-council-threshold/` | matches |

### 365c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/gates-inventory.md` (new), read-only search | retired | file exists (110 lines) | matches |

## Briefs 366 to 372

### 366c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Fix the dry-mode import horizon in the study; touch `results/362c-ledger-sizes/` and `model-specs/assumptions-ledger.md`, not `results/292c-headline/run.py`, not `model/` | PR 148 merged 2026-12-11 | `results/362c-ledger-sizes/` (`report.md`, `run.py`, `sizes.json`, `tables.md`); the ledger lists sizes (`assumptions-ledger.md:5`) | matches |

### 367c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `model-specs/limitations.md` (new) | PRs 149, 159 | file exists | matches |
| 2 | One link line in `project/OVERVIEW.md` | PRs 149, 159 | `project/OVERVIEW.md:18` names `limitations.md` | matches |
| 3 | Labels only in the ledger | PRs 149, 159 | ledger has a size column and ids; labels not read | cannot tell |

### 368c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/reproduce.md`, `project/tools/reproduce_point.py` (new) | PR 151 | both exist | matches |
| 2 | A workflow for the clean-clone test | PR 151 | `.github/workflows/reproduce.yml` | matches |

### 369r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note on held joint income and wealth data | answered by OA-20261211-03 | `archive/project/inbox/from-openai/OA-20261211-03-joint-income-wealth-evidence.md` | matches |

### 370c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A model result must not fail a run: `accept.sh` step 5 (unfilled paths at most 5 percent) becomes a warning | status "done" | `tests/model/model_v3/accept.sh:16-18` ("370c: the share of paths whose reserve does not fill by year 90 is a model result"; prints `WARNING (not a failure)`; exits 1 only on `bad`) | matches |
| 2 | `acceptance.md` | brief touches `tests/model/model_v3/acceptance.md` | `tests/model/model_v3/acceptance.md` does not exist; `model-specs/acceptance.md` does (`accept.sh:2` refers to "acceptance.md section 1") | differs (the brief names a path under `tests/`; the file is `model-specs/acceptance.md`) |
| 3 | Study scripts under `results/` get the flag only | brief | not searched | cannot tell |

### 371r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Evidence argument for the selected effects | answered by OA-20261211-04 | `archive/project/inbox/from-openai/OA-20261211-04-selected-effects-evidence-argument.md` | matches |

### 372c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/papers-bridge.md` (new): the claims the model contradicts or bounds | PR 161; the author keeps it for the paper rewrite | file exists | matches |

## Briefs 373 to 379

### 373c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Rebuild the dashboard around the failure points: `build.py`, `index.html`, `glossary.json`, `report.md`, screenshots | PRs 150, 163 | `results/230c-dashboard/` has `build.py`, `index.html`, `glossary.json`, `report.md`, `explorer.*`, `check_headless.py`, `slim.py` | matches |
| 2 | Screenshots | PRs 150, 163 | `results/230c-dashboard/screenshots/` does not exist | differs (the brief names screenshots; no folder on main) |
| 3 | `tests/project/tools/test_dashboard_build.py` | brief | exists; `:17` lists the deleted tabs | matches |
| 4 | Retire the 26 study tabs | brief | the `DELETED` list names the old tabs | matches |

### 374c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Interactive scenario explorer in `results/230c-dashboard/` | S1 PR 203, S2 PR 207, S3 PR 211; closed 2026-12-14 | `results/230c-dashboard/explorer.py`, `explorer.html`, `explorer-design.md` | matches |

### 375c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `model-specs/parameter-provenance.md` (new) | PR 152 | file exists | matches |
| 2 | A test under `tests/model/` | PR 152 | `tests/model/data/test_parameter_provenance.py` | matches |
| 3 | A csv and one link line in `OVERVIEW.md` | PR 152 | `model-specs/parameter-provenance.csv`, `-curated.csv`, `-ranking.csv` are tracked on main; workflow `provenance.yml`; the link line in `OVERVIEW.md` was not searched | cannot tell |

### 376r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Research note on reduced-form closures | answered by OA-20261212-02 | `archive/project/inbox/from-openai/OA-20261212-02-self-limiting-reduced-form-closures.md` | matches |

### 377r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Research note on real data for the income-tax comparison | answered by OA-20261212-03 | `project/inbox/from-openai/OA-20261212-03-income-tax-comparator-real-data.md` | matches |

### 378c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The same instrument on the current income tax, in `results/308c-current-system-comparator/` | decisions: S2 headline basis is the real 30.96 percent series | `results/308c-current-system-comparator/` has `report.md`, `report-378.md`, `inputs-real.csv`, two run folders | matches |
| 2 | Dashboard (373c) shows it | brief touches the dashboard | `results/230c-dashboard/` rebuilt; the comparator view was not searched | cannot tell |

### 379c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A new `model/` block: households choose saving and portfolio given the after-tax return, replacing fixed wealth growth over GDP | status: 342c's bracket read; the author decides whether a larger stress or the block is wanted; `decisions.md:293`: "379c retired: the 342c bracket is enough, no larger stress" | no block in `model/model_v3/core/` (files listed: none named for accumulation or saving choice); no `379c` string in `model/` | superseded (the author's ruling in `decisions.md:293`) |

## Briefs 380 to 386

### 380c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Make the flow means order-independent with `fsum` | PR 155 | `results/292c-headline/run.py:198` computes totals as exact Python integers (units of 2^-80); `:784` uses them; no `fsum` in `results/292c-headline/`, `out/` or `runner/` | differs (exact integers instead of `fsum`; the stated goal, the same mean under any chunking, is what the test checks) |
| 2 | A test | PR 155 | `tests/model/model_v3/test_headline_flow_totals.py:35` `test_two_chunkings_give_the_same_bytes`, `:45`, `:53` | matches |
| 3 | `headline-dry.yml` only if needed | brief | `headline-dry.yml` and `headline-dry-run9.yml` exist | cannot tell |

### 381c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A failure-share column for each ribbon row | PR 156 | `results/292c-headline/run.py:452,460` (`SHARE_COLUMNS` appended after x and levy, 381c); `out/final_run.py:28` `ribbons.csv` columns list the quantiles and `label` only | differs (the share columns are added by the study driver, not by the writer's column list in `final_run.py`, which the brief names) |
| 2 | A test | brief | not found by name | cannot tell |

### 382c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Define a failure from run 8's paths in `results/382c-failure-archetypes/`; proposals only in `gates-inventory.md` | PR 157; author's ruling pending | `results/382c-failure-archetypes/` (`analyse.py`, `run.py`, `report.md`, `data`, `tables`); `project/gates-inventory.md:9,11` carry the severity text | matches |

### 383c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Why L reaches 1,000 percent of GDP, in `results/383c-fund-size/` | status "done" | `results/383c-fund-size/` (`report.md`, `run.py`, `median_L.csv`, `reactive_L.csv`, `crossings.csv`, `bases.csv`) | matches |

### 384r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Research note on when a fund influences or controls | answered by OA-20261212-01 | `archive/project/inbox/from-openai/OA-20261212-01-fund-influence-and-government-control.md` | matches |

### 385c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Joint grid of coverage pace and replacement pace in `results/385c-threshold-grid/` | status "done" | `results/385c-threshold-grid/` (`cells.csv`, `decades.csv`, `grid.md`, `report.md`) | matches |
| 2 | Dashboard (S3) | brief | rebuilt by 373c | cannot tell |

### 386c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The threshold as a second control of the proactive council | status "done" | `core/threshold.py:26,54` path `controlled`; `levers.json` `council_control_note` | matches |
| 2 | `results/386c-proactive-council-threshold/` | brief | `cells_core.csv`, `cells_variants.csv`, `design.md`, `meta_core.json` | matches |
| 3 | `model-specs/pace.md` updated | brief | `pace.md` has no `controlled` hit by grep (it mentions the threshold in its lever list) | cannot tell |

## Briefs 387 to 394 (no 393c; 393w below)

### 387c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `decode_read.py` decodes a log of several jobs, one folder per job | status "done" | `project/tools/decode_read.py:12-14,38` (`job_of`; files go to `OUTDIR/<job name>/`; a one-job log is written flat) | matches |
| 2 | Timing-check group in `model-checks.yml`, numerics line in table writers, memory line | status "done" | not re-opened | cannot tell |

### 388c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Headline printers and pages on the three failure axes; no model change | status "done" | `results/292c-headline/dry_tables.py`; `tests/model/model_v3/test_headline_path_axes.py` | matches |

### 389c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Rebase the pack to the real income-tax series, 30.958 percent of GDP | S1 PR 178, S2 PR 195; decisions: 423c finds the move at commit `5100f443` (PR 178), intended | `data/country-packs/GBR/NOTICE.md`, `model-specs/comparator.md`, `model-specs/effects.md` carry a 30.96 or 30.958 figure (grep hit); the pack csv value itself was not read | cannot tell |

### 390c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Explain household wealth 5.65 x GDP against 6.14, in `results/390c-wealth-reconcile/`; no model file | status "done"; decisions 2026-12-13 "390c base ruled" | `results/390c-wealth-reconcile/` (`reconcile.py`, `reconcile.csv`, `lines.csv`) | matches |

### 391c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Fund-size cap in GDP terms as a council rule, caps 0.5, 1, 2, 3, 5 | status "done" | `levers.json:57` `fund_cap_gdp: off`; `core/replacement.py:265` ("391c: with the council on, the GDP-denominated cap (`council_ok`) adds its cuts") | matches |

### 392c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Run 9: the full suite; records under `results/181c-final-run/` (new) | S1 PR 189, S2 PRs 199, 205, 213 merged 2026-12-14 | `results/181c-final-run/` holds runs 2 to 8 and `2026-12-12-selected-bracket`; no run 9 folder; the study files are `results/292c-headline/run9-report.md`, `run9-grid-proposal.md`, `run9-predictions.md`, `run9-s2-plan.md`, `arms9.py`; workflow `headline-dry-run9.yml` | differs (the brief names `results/181c-final-run/` for run 9 and the folder is absent; the run 9 report is in `results/292c-headline/`) |
| 2 | `results/292c-headline/predictions.md` | brief | `results/292c-headline/predictions.md` and `run9-predictions.md` exist | matches |

### 393w
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The paper rewrite from the run 9 results | cancelled by the author 2026-12-13 (`decisions.md:239-240`); status "done (cancelled ...)" | no paper change expected | superseded (the author's cancellation in `decisions.md:240`) |

### 394c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `project/tools/build_parameter_provenance.py` (new) | S1 PR 187, S2 PR 193 | file exists | matches |
| 2 | `model-specs/parameter-provenance.md` and `.csv`, ranking of the not-evidenced rows | S1 PR 187, S2 PR 193 | `model-specs/parameter-provenance.md`, `.csv`, `-ranking.csv`, `-curated.csv` | matches |
| 3 | Tests under `tests/project/` | brief | `tests/model/data/test_parameter_provenance.py` (the test found is under `tests/model/data/`) | differs (the brief names `tests/project/`; the test found is under `tests/model/data/`; a `tests/project/` test was not searched for) |

## Briefs 395 to 399

### 395r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Notes under `project/inbox/` on the `inbox/openai` branch only; re-read the sources behind the data and literature rows | `decisions.md:265` "385c and 395r retired" | `project/inbox/from-openai/OA-20261212-07` to `-12` are crosschecks of data rows (ETB, SW7, ST10, ST5, Civitas, non-payers) and `-13-remaining-source-sample-audit.md`, `-14-provenance-count-drift.md` exist on main | matches |
| 2 | "No repo file" | brief | the notes are on main in `project/inbox/from-openai/` | differs (the brief says the notes stay on the `inbox/openai` branch; they are on main) |

### 396c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Flow-limited fund rule: a spending-rule module, hook in the waterfall, lever `flow_cap`, default off | S1 PR 185, S2 PR 190, S3 PR 202 | `core/flow_rule.py`; `levers.json:41-42` `flow_cap: off`, note cites `results/396c-flow-limited-fund/design.md`; `tests/model/model_v3/test_flow_rule.py`; `results/396c-flow-limited-fund/` | matches |

### 397c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The knot form of the schedule in `core/schedule.py` | S1 PR 179, S2 PR 186 | `core/schedule.py:17` `KNOTS (397c)`, `:84` `knots_function`; `tests/model/model_v3/test_schedule.py` | matches |
| 2 | Control-authority study | S1, S2 | `results/397c-schedule-authority/` (`report.md`, `cells.csv`, `grid.md`) | matches |

### 398c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | What funds the replaced taxes by decade, in `results/398c-funding-decomposition/`; no model file | status "done" | `results/398c-funding-decomposition/` (`report.md`, `run.py`, `tables.py`) | matches |

### 399c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Multi-instrument council in `core/council.py`: pace, threshold and a rate multiplier | S1 to S3 merged (PRs 182, 194, 210, 216); retired 2026-12-14 | `core/council.py:121,125` (`ORDERS` of rate, pace, threshold; "399c: the three instruments' settings ... bands"); `levers.json:124` `rate_control_note` cites 399c and `results/399c-multi-instrument-council/design.md`; `tests/model/model_v3/test_multi_instrument.py`, `test_council.py` | matches |

## Summary

100 briefs (300c to 399c; no 393c, and 393w is the one brief that is not `c` or `r`), 162 rows (the eleven notes 322r to 332r share one table of 12 rows). The author judges every difference; this file does not say which side is right. Stale status lines of retired briefs were corrected by the guru on 2026-12-21 (commit `92231974`), so none is listed here.

| Status | Rows |
|---|---|
| matches | 110 |
| cannot tell | 30 |
| differs | 10 |
| superseded | 8 |
| in code, not instructed | 3 |
| not in code | 1 |
| contradicts | 0 |

### Every `differs`
- 307c row 1: the study found the step at x = 100/6, not "between 16.6 and 16.94" as the brief says.
- 311c row 3: `effect_asset_pass` (0.5), `effect_capital_share` (0.4) and `effect_ramp_years` (20) are not 0 by default; the brief says every effect lever defaults to 0.
- 351c row 2: `results/351c-fund-checks/` holds only `run.py`; the report is `results/343c-code-review/fund-checks.md`.
- 370c row 2: the brief names `tests/model/model_v3/acceptance.md`; the file is `model-specs/acceptance.md`.
- 373c row 2: the brief names dashboard screenshots; `results/230c-dashboard/screenshots/` does not exist.
- 380c row 1: the brief says `fsum`; the code uses exact integers (units of 2^-80) at `results/292c-headline/run.py:198`.
- 381c row 1: the brief names `out/final_run.py` for the failure-share columns; they are added in `results/292c-headline/run.py:452,460`.
- 392c row 1: the brief puts run 9 under `results/181c-final-run/`; that folder has no run 9 (the report is `results/292c-headline/run9-report.md`).
- 394c row 3: the brief names tests under `tests/project/`; the test found is `tests/model/data/test_parameter_provenance.py`.
- 395r row 2: the brief says the notes stay on the `inbox/openai` branch; they are on main in `project/inbox/from-openai/`.

### `contradicts`
None found.

### Not in code
- 361c row 3: the trace of one `replace_safe` path; the change report says "Not run".

### Superseded (named)
302c and 303c and 354c (the `lever_smoke.json` file became the folder `lever_smoke/`, 407c); 313c (339c, the promise regimes); 379c (the author's ruling, `decisions.md:293`: no block); 393w (cancelled, `decisions.md:240`).

### In code, not instructed
317c row 3 (the `controlled` threshold path, 364c); 336c row 2 (`cap_release`, `fund_cap_gap` 450c); 356c row 2 (the tranche pace map).

### Orphans and dead items
- `results/181c-final-run/` has no run 9 folder although 392c says run 9 is recorded there; run 9 exists as study files in `results/292c-headline/` and as artifacts.
- `results/230c-dashboard/screenshots/` is missing (373c); the explorer (374c) files exist.
- Not found by name: the 350c results folder (`results/207c-fund-cap`, `fund-cap-council`, `fund-cap-fix`, `fund-cap-trace` exist; `results/INDEX.md` names 207c for `fund-cap`).
- The 322r to 332r notes were matched by file name only; their contents were not read.

### Checks not done here
Nothing was re-run. `cannot tell` rows name what was not re-opened. The chain (`chain.md`, `depends-on.md`) was read at main; the `superseded` rows name the later brief or ruling where I found one, and the chain was not walked row by row.
