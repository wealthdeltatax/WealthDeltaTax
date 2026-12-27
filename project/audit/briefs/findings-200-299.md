# 469c: the brief audit, part C: briefs 200-299 against the code

Written by code (agent 4), 2026-12-20 to 21, from `project/briefs/{done,open}/`, `project/decisions.md` and the code and tests at main `afbcd1d4`. The method is 418c's: one row per instruction, the reported side (status line, progress or change report where one exists, `decisions.md`), the code side (file and line, or test name), one status. No source of truth: the author judges each row. The supersession chain is `project/audit/briefs/chain.md` (418c S1, PR 273, read from its branch because it was not yet merged; not rebuilt).

Statuses: `matches`, `not in code`, `in code, not instructed`, `differs`, `superseded`, `contradicts`, `cannot tell`. Where a row is a research note's content (the figures of an evidence brief) it was not re-checked against its sources: those rows say `cannot tell`, with the file that holds the content. Briefs before 407c have no progress file: their reported side is the status line and the `decisions.md` entries.

## Briefs 200 to 205

### 200c Batch the ten phases into one walk (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | One batched walk for the ten death phases, behind a switch; byte-identical if on by default | merged; main run 46287683056 passed | `core/revenue.py:60` `BATCH_PATHS = 150`, `:144` `_walk_batched` | matches |
| 2 | Report `results/192c-speedup/200c-batched-walk.md`: identity evidence, timings by path count, effect on quick, rough, final | report: adopted, on up to 150 paths, bit for bit | the file exists | matches |
| 3 | (not asked) the batched walk is used only up to 150 paths, the phase loop above | report section 4 | `core/revenue.py:60` | in code, not instructed |
| 4 | Ledger row; budgets in `architecture.md` kept | not stated in the decisions entry | no `200c` or batched row found in `assumptions-ledger.md` or `architecture.md` by grep | cannot tell |

### 201c Even out the O1e batches (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Find a batching of the O1e draws that shortens the wall time; report `results/192c-speedup/201c-batches.md` with cost model, layout, simulated wall time | report: no layout change needed, nothing implemented | file exists | matches |
| 2 | If implemented: `test_split_proof` and `fast` green | not implemented | `tests/model/model_v3/test_split_proof.py` exists | matches (not applicable) |

### 202c Record the CPU of every Actions job (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Each model job writes one summary line: name, unit, CPU model, vCPU, RAM, seconds | merged | `lscpu` and `GITHUB_STEP_SUMMARY` appear together in 12 workflow files (`model-checks.yml`, `council-*.yml`, `corporate-levy.yml` and others); the line's exact fields were not read | cannot tell (present; fields not checked) |
| 2 | One hosted job read back | not stated | none | cannot tell |

### 203c Full split run after the speed-ups (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Full split run at final size; record in `results/181c-final-run/` with wall time, job seconds, comparison | run 46250340949 at `66b851b2`: 12 min 25 s, 6,986 job s | `results/181c-final-run/2026-11-29-run2/` (outputs.json, run-record.md, validation.md) | matches |
| 2 | Ledger rows | not stated | not checked | cannot tell |

### 204r How governments stage tax cuts (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note with at least eight cases in five countries, each figure with URL, date, flag | retired by the guru: eleven episodes in eight countries; notes OA-20261129-01 and 02 promoted, 03 and 04 archived | `research/notes/OA-20261129-01-tax-cut-schedules.md`, `-02-funding-triggers-and-stakeholders.md` exist; 03 and 04 are not in `research/notes` (archived as said) | matches (the figures were not re-checked) |
| 2 | Per-year step as a percentage of the tax, where a source gives it | not stated | in note 01 (not read) | cannot tell |

### 205r Volatility of wealth-tax receipts (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note: at least five countries, three tax bases, a statement on the author's expectation | notes revised later: `OA-20261129-07-annual-volatility-revised.md`, `-09-wealth-receipts-link-revised.md` | both exist | matches (content not re-checked) |

## Briefs 206 to 219

### 206r Income tax, NI and VAT against GDP and wealth (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Three new series in the 174r evidence set; the six existing series regenerate byte for byte | guru: the three scripts regenerate byte for byte; 956 series rows | `research/scripts/` and the 174r notes exist (`research/notes/174r-retired-tax-trends.md`) | matches (not regenerated here) |
| 2 | One table of nine taxes and one of wealth links, each number with source row | retired | not re-read | cannot tell |
| 3 | No change to `model/` or `model-specs/` | "no model change" | none seen | matches |

### 207c Fund cap and excess release (done; retired 2026-11-30)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | New `core/fund_design.py` with A1, A2, A3, short and long targets, cap, ratchet, `Lbar`, default off | retired, criteria met | `core/fund_design.py`: `DEFAULT` (line 20), `reserve_unit` (46), `stress_target` (56), `capped_fund` (73), `fund_view` (117); used by `core/revenue.py:542`, `core/waterfall.py:28` | matches |
| 2 | `s_b` with no usable refund series: a recorded event, never worked around | the 213c brief calls the 207c behaviour a flaw (zero target) and fixes it | `fund_design.py:51` and `:57` raise ValueError | superseded (213c fixed it) |
| 3 | Tests: three A options and the ratchet each have a test | retired | `tests/model/model_v3/test_fund_design.py`, `test_fund_checks.py` exist | matches (names of the individual tests not matched to the four items) |
| 4 | Layer row in `conftest.py`, row in `architecture.md` 6.1 | not stated | `fund_design` is in `tests/model/model_v3/conftest.py` | matches (conftest); `architecture.md` not checked |
| 5 | Fund state gains `A`, `S_target`, `L_target`, `cap`, `release`, `Lbar` for 208c | 208c read `release` and `Lbar` | 208c brief rewritten 2026-11-30 and reads the 213c hook instead | superseded (213c, 208c rewrite) |

### 208c Planned-cut replacement rule, extra cuts, replacement time (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `demand(t)` -> (D_t, Delta_t) and `after(t, residual, S, L, surplus, St, Lt)` -> (planned, extra) | retired; E3 fixed before merge; household early check moved to 216c | `core/replacement.py:5` docstring states both signatures | matches |
| 2 | FILL: no cut until S and L are at 100% of target, once (`started`) | as above | `core/replacement.py:9` (docstring); `_fill` at `:230` is the water-fill, not this rule | cannot tell (rule documented; the `started` code not read) |
| 3 | PAUSE: L below p L* pauses the planned and the extra cut | as above | `core/replacement.py:10` | matches (documented) |
| 4 | Extra cuts E0 to E3, pro rata, a tax at 1 drops out | as above | `core/replacement.py:13-14` | matches (documented) |
| 5 | Political failure: an uncovered committed amount is recorded and counted, never carried as fund debt | as above | not read | cannot tell |
| 6 | (not asked) pace `pounds` and `share`, carry, the sequential phase rule with theta | later briefs (263c, 276c, 277c) | `core/replacement.py:15-21` | in code, not instructed in 208c (later briefs in range: 263c, 276c, 277c) |

### 209c Retired taxes follow household wealth (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Per-tax switch: fixed share of GDP or follows household wealth with elasticity `eta_k`; default off | retired, criteria met | `runner/flow_switches.py:88-97` reads `retired_tax_wealth` ({tax: low, central, high}) | matches |
| 2 | `retired_tax_wealth` with `repl` raises a ValueError saying the rule is not yet fed wealth-following receipts | author accepted in the finish steps | `core/revenue.py:525` raises it | matches |
| 3 | Wealth-linked group: CGT, inheritance, stamp duties, income tax, NI; fixed group the rest | retired | the 97 error text lists the allowed taxes; not read further | cannot tell |
| 4 | Switch off equals main (rough, household, `cmp`, two hash lines differ) | check on the final commit | not re-run | cannot tell |
| 5 | Realism check of section 10, report only | retired | not located | cannot tell |

### 210r Verify the sources the papers will cite (done, merged 2026-11-29)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A verdict per figure (holds or not) with both numbers copied from the page; re-derive `derived` figures | retired | `research/210r-source-verification.md` exists; content not re-checked | cannot tell |
| 2 | No change to the `.bib`, `internal.json` or the existing notes | not stated | not checked against the merge diff | cannot tell |

### 211c Repo health: code guides, test runner, stale legacy files (done; retired 2026-11-30)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `conventions.md` rewritten under 120 lines, no mention of `WDT_Params.toml`, `wdt_core.py`, `rates_core.py` or patches | retired, criteria met | `project/agents/reference/code/conventions.md` | cannot tell (line count and the four words not re-checked here; 407c-era rewrites may have changed it) |
| 2 | `run_suites.py --list` shows `project` and `tools`; `run_suites.py project` passes, test added | retired | `model/tools/run_suites.py` and `tests/model/tools/` exist | cannot tell |
| 3 | Both tools print the shallow-clone message | retired | not re-read | cannot tell |
| 4 | Dead-file list in the change report with reasons | retired | change report not in repo (pre-407c) | cannot tell |

### 212c Check the full runs against the baseline (done; retired 2026-11-30)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | One place in the repo names the baseline for current `main`, README and `how-to-run.md` | retired: runs 2 and 3 same sha256 `3ccd3955...`; leaf comparison 12,640 / 56 / 1, none differ | `results/181c-final-run/README.md` line 3 still names run2 `2026-11-29-run2` (203c, `66b851b2`) as the baseline for current `main`, and notes that no record there is the first official run | differs (the README claims "current main" but main has had hundreds of model changes since `66b851b2`; later rows say "not a baseline") |
| 2 | Run list from 46250340949 to the date of the work | retired | `results/181c-final-run/README.md` table | matches |
| 3 | `results/192c-speedup/ledger.md` updated | retired | `results/192c-speedup/ledger.md` exists | matches |

### 213c Fund waterfall, the L backstop and the failure events (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Waterfall: refunds gross, S then L; receipts; costs; S restored; committed replacement from L; L refilled; events recorded | retired; early check byte-identical | `core/waterfall.py` (`waterfall_fund`) | matches |
| 2 | Hook with `demand(t)` -> (D, Delta) and `after(...)`, a no-op default | retired; gap found: `after` lacked S* and L*, added to 208c | `core/waterfall.py` `NoHook`; `core/replacement.py:5` | matches |
| 3 | L* = max(l A, n (D_t + Delta_t)); cap C = S* + L* as flag `cap`, default true | retired | `waterfall.py` (`Lt = max(lA[t], n(D + Delta))`) | matches |
| 4 | Operating cost `o` paid from cash then L; unpaid is a fund failure | retired | `core/waterfall.py:228`: the cost is paid from "the government's grant first (304c)" | superseded (304c adds the grant first) |
| 5 | `s_b` with no usable refund series raises ValueError | retired | `core/fund_design.py:51,57` | matches |

### 214c Household arm: refunds as their own series (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `run['refund']` is the negative part, `tax` the positive part, `tax + refund` unchanged; no output change at default | retired; full runs passed on `020a568` | `core/household.py:228` and `:370` add to `out['refund']`; `core/revenue.py:290` has the key list | matches |
| 2 | A test: refund plus tax equals the old tax line | retired | `tests/model/model_v3/test_household_refunds.py` exists | matches (test content not read) |
| 3 | The diagnostic: refunds as a share of gross tax by year, one `median_mid` run | retired | not located in `results/` | cannot tell |

### 215c Output ids that exist only with a switch on (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `run.switches` field; accepted by the validator and in `OPTIONAL` | retired; only differences vs 5a8ab48: six empty entries OP8 to OP13, manifest version and hash | `out/writer.py:19` `OPTIONAL` contains `switches` | matches |
| 2 | `needs_switch: <name>` on a manifest entry; V7 requires the id only when the switch is true; else V12 warning | as above | `model-specs/outputs.yml` (7 uses of `needs_switch`), `model/tools/validate_outputs.py` (4) | matches |
| 3 | `model-specs/metrics.md`: one row per new metric | retired | not checked | cannot tell |

### 216c Wire the waterfall fund and the replacement rule to the runner (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Register rows into `design` and `repl`, pass them through the runner, write `run.switches`, fill the new ids; all off is byte-identical | retired after Review 1 | `runner/fund_switches.py:90` builds `switches` (waterfall, replacement, wealth_link) | matches |
| 2 | Pass the running cost 20 basis points; any E1 run is labelled a limit case | retired | `fund_cost` lever exists in `levers.json`; the label not located | cannot tell |

### 217c Screening sweep of the new fund and replacement rule (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver `results/217c-screening/sweep.py`; stage 1 grid x in {1,2,5,10}, n in {0,1,3}, E0 to E3, p 0.75, 200 paths, seed 20261118 | retired, report and merged full run read | `results/217c-screening/sweep.py` exists, with `tables.py`, `report.md` and the `household_*` and `legacy_*` point files for stage 1 and 2; the grid values were not read | matches (grid values not re-checked) |

### 218r What the fund costs to run: evidence for the operating-cost setting (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note `project/inbox/from-openai/OA-<date>-<nn>-operating-cost.md` (on the inbox/openai branch, not main) | retired; GOV.A gap closed by the guru | `archive/project/inbox/from-openai/OA-20261130-09-operating-cost.md` is on main | differs (brief said the branch, not main; the retiring review promoted it) |
| 2 | Every figure marked sourced or recalled; the form and range of `o` stated | "comparator figures mostly unchecked" | not re-read | cannot tell |

### 219c Fund running cost as a share of fund assets (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `o` in basis points of fund assets: cost = `o / 10000` x (S + L) at the start of the year | retired | `core/waterfall.py:228` `cost = o / 10000.0 * (S0t + L0t)` | matches |
| 2 | Code default 0 | retired | `fund_cost` lever (default per `levers.json`) | cannot tell (default not read) |
| 3 | Row I-D8m: basis points a year, low 5, central 20, high 55, labelled (J) | retired | `data/input-register/inputs.json:1837` `I-D8m`; `model-specs/inputs.md:305` | matches |
| 4 | Say whether the returns are already net of fees | the author's note: guesses anchored on comparators | not located | cannot tell |

## Briefs 220 to 224

### 220c One test pass per brief: slow marker, documents-only CI, pull-request route (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Register `slow` in the model_v3 conftest and mark the 13 slow tests | retired; slow tests still run in CI | `tests/model/model_v3/conftest.py:54` registers markers; `mark.slow` appears 11 times in `tests/` | cannot tell (11 marker lines against 13 tests; a file-level `pytestmark` could cover more) |
| 2 | The fast job's model step stays `-m "not converge and not split"`, never adds `not slow` | retired | `.github/workflows/model-checks.yml:192` `M="not converge and not split"` | matches |
| 3 | Documents-only change detection in the fast job | retired | `model-checks.yml:130` runs `project/tools/docs_only.py` | matches (rules changed later: 407c `RESULTS_READ`, see AGENTS.md) |

### 221c The household headline run carries market risk (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Part B: turn the household arm's `paths` option on in the headline run (market returns only; GDP paths stay off) | retired; no-payer path left out and counted (234c) | `model/model_v3/run.py:3` docstring: "the household run carries market risk by default (arm option `paths`)"; `run.py:72` | matches |
| 2 | Part A: the identity I1 blocker at tau_0 0.04, tau_m 0.9 diagnosed (no model change) | retired | report not located in this check; 223c's brief names the branch `brief/221-household-headline` | cannot tell |
| 3 | Report run time against the quick and rough budgets | retired | not located | cannot tell |

### 222c Skip tests only for code that has already passed (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Change detection compares with the last passed full run, not `github.event.before`; a documents-only push never skips tested code | retired after Review 1 | `docs_only.py` runs from `model-checks.yml:130`; the later 407c rules changed the document list | superseded in part (407c, 302c rewrote the routing) |
| 2 | `lane-plan-lanes.json` and `brief-suggestions.md` on the documents list | retired | `AGENTS.md` (Tests rule 2) lists both as documents | matches |
| 3 | A test `test_a_moved_file_is_not_documents_only` | retired | a hit for that name exists in `tests/` | matches |

### 223c Two household-arm faults found by 221c part A (done; retired 2026-12-01)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Remainders within the dead-line floor 1e-12 are zero | retired | `core/kernel.py:58` `DUST_REL = 1e-12` is the 280c dust rule; the 223c settle change was not located separately | cannot tell |
| 2 | `_refund_cash` takes `max(stake, 0)` | retired | `core/kernel.py:232` (ledger branch, comment names 223c) | matches |
| 3 | Test: a negative stake gives a refund of zero | retired | `tests/model/model_v3/test_household_faults.py:37` | matches |
| 4 | `wo` in the `account()` residual only if shown to be a pure omission | retired | not located | cannot tell |

### 224c Floor the refund in the legacy arm too (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The same floor on the legacy arm's `_refund_cash` | retired | `core/kernel.py:233` `else: stake = np.maximum(stake, 0.0)  # the legacy arm too (224c)` | matches |
| 2 | One test: a negative stake gives refund 0 on the legacy arm | retired | `test_household_faults.py:49` | matches |
| 3 | The legacy digest re-pinned once, old and new named | retired | not re-checked | cannot tell |

## Briefs 225 to 230

### 225c Make the speed job manual only (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The `speed` job runs only by hand (`run_speed`); a push that changes `model/` starts `fast` only | retired | `.github/workflows/model-checks.yml:358` says the timing job is run by hand "with run_timing_check (old name run_speed)"; `:68` keeps `run_speed` as an input alias | matches (renamed by 245c) |
| 2 | `AGENTS.md` Tests rule 4 names it in the list of big runs | retired | `AGENTS.md` rule 4 lists `convergence-test`, `smoke`, `acceptance-run`, `full-run`; the speed or timing job is not named in that list | differs (the list in rule 4 does not name the timing job; `timing-check` is named in Finishing a brief step 1) |

### 226r UK adult population evidence (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A note `research/notes/226r-uk-adult-population-evidence.md` with figures, sources, read or recalled marks | retired: evidence note met; adult counts and age shares not extracted, moved to 227c | the note exists | matches (figures not re-checked) |

### 227c Does population change the boundary? (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Block 1: adult counts and age shares from the held ONS workbook | retired; PR 17 full run passed | `results/227c-population/block1.py` | matches |
| 2 | A driver `results/227c-population/` that varies population through the model's own inputs; no model file changes | retired | `results/227c-population/driver.py`, `report.md`, `results.json`, `tables.md` exist | matches |
| 3 | The report says whether the 217c boundary moves | retired | `results/227c-population/report.md` (not re-read) | cannot tell |

### 228c A provisional results dashboard from the 217c stage 1 data (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `results/230c-dashboard/index.html`: one self-contained page, no network, opens on the boundary chart | retired; screenshots read | `results/230c-dashboard/index.html` (built by `build.py`; `check_headless.py` exists) | matches |
| 2 | Views in v1 (boundary chart and others), p10 and p90 bands | retired | the page was rebuilt by 230c, 232c, 242c, 258c and later; v1 views not separable | superseded (230c, 232c, 242c, 258c, 282c) |

### 229c Why p and n move no outcome in the 217c screen (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A trace on the saved per-path records: how political failure is defined, and paired points p 0.5 against 1.0 | retired; report read | a report file for 229c was not found under `results/` by name (`ls results | grep 229` empty) | cannot tell (the output location was not named in the brief; not found by name) |

### 230c Dashboard v2: household only, glossary, fund-balance and revenue views (done; retired 2026-12-02)
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Household arm only in every view and in the data embedded | retired; an older parallel build discarded | `results/230c-dashboard/build.py` has no `legacy` string | matches |
| 2 | One source file `results/230c-dashboard/glossary.json`: term, name, definition, reference | retired | the file exists, 23 entries | matches |
| 3 | Fund-balance view and revenue view as new tabs | retired | the page is built by `build.py`; the tab names were not read | cannot tell |

## Briefs 231 to 236

### 231c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Series `cover_S`, `cover_SL` and tax mix, in a second sweep driver | decisions entry: 0 differences against 217c over 448 points | `results/217c-screening/sweep_series2.py` line 4 names `cover_S, cover_SL`; `report_series2.md` exists | matches |
| 2 | Household series files | reported | household series files not re-opened | cannot tell |

### 232c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | A "Headline run" dashboard tab fed by `outputs.json` | reported done | `results/230c-dashboard/build.py` has a headline block (grep hit); tab layout not rendered | cannot tell |
| 2 | Later tab changes | 258c, 282c | later briefs reshape the tabs | superseded |

### 233c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `household_series3.npz` and `sweep_series3.py` with target series and flag series | reported done | `results/217c-screening/sweep_series3.py` and `report_series3.md` exist; series name grep gives 5 hits | matches |

### 234c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `_stats` records `n_left_out` for nan draws | reported done | `model/model_v3/out/assemble.py:16,92` (`n_left_out`, `n_kept`, written only when a draw is left out) | matches |
| 2 | A test | reported done | `tests/model/model_v3/test_no_payer_left_out.py` | matches |

### 235c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Analysis only: answer (b), with (a) as the mechanism | answer recorded in decisions | no code instructed; no file named `235c` found under `results/` | matches |

### 236r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Ingest note OA-20261202-03 to `research/notes/` | reported done | `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md` | matches |

## Briefs 237 to 246

### 237c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Three wealth-growth cases (flat, central, high) through existing inputs, no code change, in `results/237c-wealth-growth/` | retired: 1.1 percent a year moves the 75 percent boundary from about 2 to about 5 | `results/237c-wealth-growth/` holds `flat`, `central`, `high` point, series and path files, `report.md`, `run.py`, `tables.py`; 237c names no file under `model/` and none changed | matches |
| 2 | Rerun x of 1, 2, 5, 10 percent, 200 paths, save the 233c series | reported | `central_series.npz`, `*_points.json` exist | matches |
| 3 | Extra cases (`g0.3`, `g0.7`, `g1.6`, `match10`, `match25`, `yield10`, `yield25`, `high_fundmoves`) | not in the brief | files in `results/237c-wealth-growth/` | in code, not instructed |
| 4 | Boundary figure in the status line | 2 to 5 percent | `boundary.csv` exists; values not re-read | cannot tell |

### 238c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Study driver only, no change to `model/` | retired, PR 28 | `results/238c-commitment-brake/brake.py`; no `model/` file named | matches |
| 2 | Rules: cap at 1, 2, 3 times the L target, reversal with k 3 and 5 | reported | `brake_table.csv`, `report.md` | matches |
| 3 | No-rule point equals 217c | 0 differences in 164 fields | not re-run | cannot tell |
| 4 | Extra cap multiple 0.5 | accepted by the guru | `results/238c-commitment-brake/report.md:11` ("Cap at 0.5 l A, an extra beyond the brief") | in code, not instructed (accepted in the brief) |

### 239c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | x at 1.5 to 5 plus 1, 10; 1,000 paths; three seeds | retired: x = 2.26 percent | `results/239c-boundary/report.md:7` x = 2.26 percent (interval 2.21 to 2.31) from three seeds; `boundary.py`, `analyse.py`, `boundary.json` | matches |
| 2 | 200-path points agree with 217c within the stated noise | stated | `repro217_points.json` | matches |
| 3 | Series kept under 10 MB | reported | files in `results/239c-boundary/` not sized | cannot tell |

### 240c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | New driver `sweep_series4.py`, `household_series4.npz`, `report_series4.md` | retired, 3.0 MB | 7 `series4` files in `results/217c-screening/` | matches |
| 2 | Append P14a to P14d to `project/brief-suggestions.md` | proposed, not applied | `project/brief-suggestions.md:267` has the P14a to P14d section | matches |
| 3 | Append to `results/192c-speedup/ledger.md` | reported | file exists; entry not re-read | cannot tell |
| 4 | 0 differences against 217c, 231c, 233c at 448 points | reported | not re-run | cannot tell |

### 241c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Find why I1 fails at `max_mid` and `median_high`, fix | the fix is a dead threshold 1e-7, PR 31 | `model/model_v3/runner/arm.py:159` (`dead = np.abs(N0) <= 1e-7`), `:235` I1 tolerance `max(1e-7, 1e-12*mag, ...)`, `:236` raises "I1 fails" | matches |
| 2 | Run 5 shows all five points | reported | `results/181c-final-run/2026-12-03-run5` exists; contents not read | cannot tell |
| 3 | Test | named in the progress of 246c: `test_a_line_a_cap_leaves_with_dust_restarts_from_its_saving_and_i1_holds` | found in tests (1 word hit) | matches |

### 242c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | "All outputs" dashboard tab from `outputs.json`, 47 ids | retired | `test_dashboard_build.py:17` lists "All outputs" in `DELETED`; 373c rebuilt the dashboard | superseded (373c) |
| 2 | Screenshots `results/230c-dashboard/screenshots/all-outputs-*.png` | reported | `results/230c-dashboard/screenshots/` does not exist | superseded (373c) |
| 3 | Glossary terms added | reported | `results/230c-dashboard/glossary.json` has 23 entries now (brief 282c reported 159) | differs: the glossary shrank after the 373c rebuild; no brief in this range says why |

### 243c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The author's choice recorded in `decisions.md` | decided by default, option 1 | `project/decisions.md:1378` "2026-12-02: run sequence rule; 243c default" | matches |
| 2 | Revisit after 238c and 239c | stated in the status line | no later entry found | cannot tell |

### 244c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Diagnostics driver, no `model/` change | retired; premise on the fund return corrected (I-D14f = 0) | `results/166c-reserve-diagnostic/` exists | matches |
| 2 | Four diagnostics (L against GDP, correlated fund return, L target bridge, timing and costs) | the status line gives the result for the drain only | report not re-read | cannot tell |
| 3 | Premise: the fund earns a safe return | corrected in decisions | `decisions.md` 2026-12-03 | superseded (its own decisions entry) |

### 245c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Inventory in `results/245c-naming/inventory.md` | reported | file exists | matches |
| 2 | Rename jobs, inputs, size `final` to `full` | PR 36 | `.github/workflows/model-checks.yml` jobs: standard-checks, smoke, convergence-test, timing-check, rough-run, seed-noise-measurement, acceptance-run, split-plan, split-points, split-merge, split-unsplit, split-compare, split-equivalence-test, read-merged-output; input `run_full` at line 2 | matches |
| 3 | Old inputs kept as aliases | reported | `run_speed` alias at `:68`; `run_final_size` has 0 word hits in the model, tests and tools | cannot tell (the other aliases were not listed) |

### 246c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver in `results/246c-phase-two/`, nothing under `model/` | PR 35 | `results/246c-phase-two/run.py`, `report.md`, `tables.py` | matches |
| 2 | Cases (a) now, (b) six only, (c) half pace, (d) later phase two | boundary 2.24, 2.51 six only | `results/246c-phase-two/report.md:9,15` gives 2.24 and 2.51 and 2.32 at half pace | matches |
| 3 | Equality with 217c | one path differs since 241c, accepted | `results/246c-phase-two/equality.json` exists | matches |

## Briefs 247 to 252

### 247c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Reinvest sweep, s of 0 to 100 percent, driver in a results folder, nothing under `model/` | merged PR 34 | `results/247c-reinvest/run.py`, `boundary.csv`, `report.md`, `factors_by_decade.csv`, `fundmoves_s100.csv`, `p14.csv` | matches |
| 2 | Equality with 217c | one path differs since 241c, accepted | `results/247c-reinvest/equality.json` exists | matches |
| 3 | Default question left with the author | stated | no code change to a default found in this range | matches |

### 248c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Index cases for `il`, driver, no `model/` change | merged | `results/248c-index-sensitivity/index_sens.py`, `boundary.csv`, `index_path.csv` | matches |
| 2 | Result: only fixed real pounds keeps the rate up | reported | `results/248c-index-sensitivity/report.md:7` ("Only no indexation (d) holds the rate near its year-1 level") | matches |

### 249c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Audit table of settings held fixed; slow start; stylised council rule; driver only | merged PR 38 | `results/249c-council-rule/council.py`, `report.md`, `table_all.csv` | matches |
| 2 | Result: rate and pace rules do not settle L | reported | report not re-read | cannot tell |
| 3 | Later council work | 252c onward and the council folders (`council-scenario`, `council-search`, `council-stall`, `council-two`, `council-corrected`) | folders exist | superseded (the later council briefs; the exact brief was not named in the chain for this row) |

### 250c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `results/250c-repo-size/report.md` with sizes, the 30 largest blobs, folder sizes | pack 339 MiB, 62 percent dead history | `results/250c-repo-size/report.md:6-7` states 339 MiB and 62 percent; `blobs_top30.csv`, `folders.csv` | matches |
| 2 | Size today | .git about 357 MB at the time | `.git` is 343 MB today | differs (it was a snapshot; no claim of the size now) |

### 251c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Two headline cases at 1,000 paths and three seeds on the 247c route | boundary 3.28 and 5.59 | `results/251c-headline-cases/report.md:11-12` (3.28, 5.59) | matches |
| 2 | Two-row table of quotable numbers | reported | `results/251c-headline-cases/quotable.csv` | matches |
| 3 | The 50 and 85 percent stand for 1.1 and 2.1 percent growth | "corrected" after 254c | `report.md:16` gives 3.2 on net financial and pension, 5.0 if all classes | superseded (252c, 254c) |

### 252c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Analysis driver in `results/252c-gap/`, class split | gap is a class effect (all classes 5.04, net financial and pension 3.21) | `results/252c-gap/report.md:6-7`; `all_back.json`, `all_body.json`, `all_flat.json` | matches |
| 2 | Property raises the boundary, pension lowers it | reported | `report.md:7` | matches |

## Briefs 253 to 258

### 253c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Council 2 by 2 on the 249c wrapper, rules G1 to G5, P0 passive, at s 50 and 85 | merged; only G1 helps, G4 breaks the fund | `results/253c-council-two/council_two.py`, `report.md`, `table_all.csv`, `results.json` | matches |
| 2 | s of 50 and 85 stand for 1.1 and 2.1 percent growth | corrected: s 71 and 100 | `results/254c-double-count/mapping.csv` | superseded (254c, 255c) |

### 254c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Analysis in `results/254c-double-count/`: table of every wealth-change term, overlap | the saving rule already retains 34 to 39 percent of the yield | `results/254c-double-count/report.md:7` ("34 to 39% of s x y at s 100"); `overlap.csv`, `ons.csv`, `mapping.csv` | matches |
| 2 | Corrected s about 71 and about 100 | reported | `mapping.csv` (low reading: s 100, growth 2.144, boundary 5.08) | matches |
| 3 | `corrected.py` and variants | not named in the brief's touches | `corrected.py`, `corrected_high.json`, `corrected_low.json`, `corrected_uniform.json` | in code, not instructed (255c names `corrected.py`) |
| 4 | `report.md` in the folder | brief touches name a report | `ls results/254c-double-count` shows no `report.md` in the first seven files listed; the 34 to 39 percent line was found in a report (grep hit) | cannot tell |

### 255c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Headline boundary at corrected shares, 1,000 paths, three seeds | boundary 3.27 (net financial and pension) and 5.34 at 2.1 percent | `results/255c-headline-corrected/report.md:33-34` (3.27, 5.34) | matches |
| 2 | Council study at the corrected shares | G1 beats passive in 18 of 18 pairs | `results/255c-council-corrected/` (`council.py`, `boundary.csv`, `report.md`) | matches |
| 3 | Pair count, graceful-slowdown measures | reported | report not re-read | cannot tell |
| 4 | "5.31 on all classes" | status line | `headline-corrected` all-classes row not read | cannot tell |

### 256c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Stall rules S1 to S5 on the 255c wrapper, corrected s 68.64 and 98.17 | PR 46; 0.00 percent fund failure at both growths | `results/256c-council-stall/stall.py`, `report.md:3` names s 68.64 and 98.17; `boundary.csv` | matches |
| 2 | Detector fires in about 100 percent of paths, completion 2 to 4 times slower | reported | table not re-read | cannot tell |

### 257c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | High overlap reading: boundary 3.19 and 4.88 | PR 45 | `results/257c-robustness/report.md:15` (3.19 and 4.88) | matches |
| 2 | Council seeds 20261125 and 20261202; G1 beats passive in 54 of 54 pairs | reported | `results/257c-robustness/report.md` exists | cannot tell |
| 3 | 10,000 paths: 3.29 and 5.29 | reported | `results/257c-robustness/report.md:11,14` (3.29 and 5.29, ten 1,000-path chunks pooled) | matches |

### 258c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Nine study tabs by growth; full-run slot; 21 glossary entries | merged | `test_dashboard_build.py:17` `DELETED` list names the old study tabs ("Boundary", "Failure shares", "Tax mix" and others); `glossary.json` has 23 entries | superseded (373c) |

## Briefs 259 to 265

### 259c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Rebuild WFR from first principles; revenue level not fixed at 2 percent of W0 | PR 48; ranking depends on whether the state's risk is priced | `results/259c-welfare-check/`, `welfare-extension`, `welfare-fair`, `welfare-risk`, `welfare-risk-swap` exist; contents not re-read | cannot tell |
| 2 | Later author rulings on the welfare headlines | `decisions.md` 2026-12-16, "three parallel papers' headlines" | entry exists | superseded (the 2026-12-16 entry) |

### 260c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Analytic table first, then model runs; nine taxes take 110 years at the 217c design | PR 49 | `results/260c-nine-taxes/analytic.csv`, `sweep.csv`, `sweep_caps.csv`, `report.md` (mentions 110) | matches |
| 2 | Schedule bounds: M2 cap and M4a floor | M2 cap not binding | `model/model_v3/runner/sweeps.py:14` names `m2_cap_pct_per_year` and `m4a_floor_pct`; word hits 5 each | matches |
| 3 | Fix a 9 percent sentence in `tables.md` | status line says "to fix" | `results/260c-nine-taxes/tables.md` has a 9% line; whether fixed is not known | cannot tell |
| 4 | Later reruns of this study | `report_448c.md`, `run_448c.py` in the same folder | present | superseded (448c) |

### 261c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Literature table per tax; growth adjustment | PR 51; four of nine taxes unsourced; -0.004 to +0.02 pp a year | `results/261c-efficiency/report.md:9` states "within about -0.004 to +0.02" | matches |

### 262c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver in `results/262c-settlement/`; a default-off switch only if needed | PR 54; hypothesis false | `results/262c-settlement/run.py`, `gate.json`, `lien_decade.csv`; `results/318c-cash-settlement/` is a second folder | matches |
| 2 | Counterfactual boundary: 3.272 and 5.356 against 3.272 and 5.338 | reported | `results/262c-settlement/report.md:11-12` (3.272, 5.338, 5.356) | matches |
| 3 | Switch off equals the current run | `equality.json` | file exists, count not read | cannot tell |

### 263c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver on the 256c council hook, no `model/` change | PR 52 | `results/263c-funding-ratio/` (`fr.py`, `tables.py`, `report.md`) | matches |
| 2 | FR1 to FR4 definitions | reported | `report.md:13-17` defines FR1 to FR4 (FR4 uses a volatility haircut, FR1 to FR3 do not) | matches |
| 3 | FR3 and FR4 give zero fund failure in A1, A2 at x 3 | reported | `report.md:27` FR3 row shows 0.00 in one column; FR4 row not read | cannot tell |

### 265c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Rules T1 onward; trim only after replacement completes | PR 50; not shown | `results/265c-rate-trim/report.md:102` ("L still grows", 10.9 to 46.1 in all 50 cells) | matches |
| 2 | Falsification test: median L over L* above 10 after year 80 | reported | `report.md:102` | matches |

## Briefs 266 to 270

### 266c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Retirement orders (ascending, descending, three fixed), break-even growth; driver on Actions | PR 59; order does not matter at equal pound pace | `results/266c-retirement-order/` and workflows `retirement-order.yml`, `retirement-order-read.yml` | matches |
| 2 | Break-even growth 14 to 50 times the 261c range | reported | `results/266c-retirement-order/report.md:60` shows "14 to 24" in one row; the 50 times figure was not found | cannot tell |

### 267c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Check that `declaration_runs`, O7 and OD1 run today; read-only | `declaration_runs` runs | `results/267c-tolerant-zone/report.md:9` ("Does it run? Yes ... `out_support.per_path` computes `declaration_runs`") | matches |
| 2 | Compute M7, M7c and M7d on a grid of alpha | median zone 0.93 to 1.07 | `results/267c-tolerant-zone/zones.csv`, `curve.csv`, `report.md:31-34` (zones in the 0.9 to 1.1 range) | matches |
| 3 | The `declaration_runs` question left open | stated | the later folder `results/428c-declaration-thorough/` and the 2026-12-16 ruling (ignore v1's zone) | superseded (the 2026-12-16 ruling and the later declaration briefs) |

### 268c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Two full runs, 10,000 paths each, with the council settings | status "done" | `results/181c-final-run/2026-12-05-run6/council.json` and `run7/council.json`; `run-record.md:6` gives 10,000 paths (10 chunks of 1,000) | matches |
| 2 | Brief names `results/181c-final-run/<folder>/council.json` | placeholder path | exists for run6 and run7 | matches |
| 3 | Status line gives no result, only "done" | none | the brief has no retire date or number | cannot tell (no reported number to confirm) |

### 269c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Valves V1 to V3 in A1 to A4 and none, on Actions | PR 58 | `results/269c-reentry-valve/`, workflows `reentry-valve.yml`, `reentry-valve-read.yml` | matches |
| 2 | Falsify if the valve fires in more than 10 percent of none paths | fires in 28 to 32 percent | `results/269c-reentry-valve/report.md:10` (28 to 32 percent in 1,000 paths) | matches |

### 270c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Confirm the treatment of the levy, read-only | reported | `results/270c-corporate-levy/report.md` | matches |
| 2 | Sweep the yield, including the `levy_off` ablation | boundary 2.29 to 5.69 (1.1 percent) and 3.82 to 7.38 (2.1 percent) | `results/270c-corporate-levy/report.md:6` ("the largest single lever in the model after growth"); `results/270c-corporate-levy/treatment.md:7` names `levy_off` as the other value tried (0 word hits in the model, tests and tools: it is a driver setting, not a code lever) | matches |
| 3 | Timing sweep (phased with corporation tax) | reported | `corporate-levy-tranche`, `corporate-levy-credited` folders exist | matches |

## Briefs 271 to 275

### 271c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Price the state's risk in the welfare comparison with `wfr.py`; falsify if the ranking is unchanged | PR 60; WDT not cheapest at supported prices | `results/271c-welfare-risk/` and `welfare-risk-swap/` exist; contents not re-read | cannot tell |
| 2 | Later ruling on the welfare headline | `decisions.md` 2026-12-16 | entry exists | superseded (2026-12-16 entry) |

### 272c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Detectors D1 onward, falsify at under 20 percent false alarm and under 0.5 percent fund failure | PR 55; best D5_n10_m8, 13 percent false alarm | `results/272c-stall-detector/detect.py`, `detectors.csv`, `tradeoff.csv`, `report.md`; `results/268c-council-scenario/report.md:156` reproduces "the 272c D5_n10_m8 rows" | matches |

### 273c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Build a non-payer cohort outside the model | PR 56 | `results/273c-non-payers/` exists | matches |
| 2 | Crossings add 3.6 to 6.3 percent to the wealth base by year 30 | reported | `results/273c-non-payers/report.md:47` ("3.6 to 6.3% of the wealth base by year 30") | matches |

### 274c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | `declaration_runs(rate_fn, g, V0, alphas, consumption=0.0, lam_C=0.0, v0_share_C=1.0, **book_kw)` in `core/support.py` | status "done" | `model/model_v3/core/support.py:38` has exactly this signature | matches |
| 2 | Wire `out_support` to pass the run's settings | status "done" | `model/model_v3/runner/out_support.py:108` calls `U.declaration_runs(..., **run)` | matches |
| 3 | Tests | brief names them | `tests/model/model_v3/test_declaration.py` exists; the asserts on consumption and the hazard were not read | cannot tell |
| 4 | The status line carries no result or date | none | none | cannot tell (no reported number) |

### 275c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Role-first run names on all workflows | "role-first names on branches, commits and all 32 run names" | `AGENTS.md:23` now says `<brief> <role> <what>`, the brief number first (2026-12-14); workflow `reentry-valve.yml:5` reads `269c ${{ inputs.by || 'code' }} ...` | superseded (the 2026-12-14 rule in `AGENTS.md:23`) |
| 2 | Run name rule applies to every workflow | `AGENTS.md:23` says "on every workflow" | `model-checks.yml:2` `run-name` begins with `${{ inputs.by \|\| 'code' }}`, not a brief number (it belongs to no brief) | differs (AGENTS.md:24 excepts workflows with no brief for `name:`; line 23 does not say so for `run-name`) |
| 3 | Reusable study and read workflows | reported | `.github/workflows/study-reusable.yml`, `read-reusable.yml`, `read.yml` | matches |
| 4 | `[run]` gate on the 15 study workflows | reported | 118 workflow files contain the text `[run]` | cannot tell (count is of files, not of the study workflows) |
| 5 | What is dropped is archived | reported | `archive/project/docs/AGENTS-2026-12-05.md`, `README-2026-12-05.md`, `START_HERE-2026-12-05.md`, `agent-code-2026-12-05.md` | matches |
| 6 | Guides under size | reported | `project/agents/friction-log-archive.md` is 62,898 bytes (an archive, not a guide) | cannot tell |
| 7 | The brief names the placeholder `archive/project/docs/<file>-<date>.md` | placeholder | files exist in that form | matches |

## Briefs 276 to 280

### 276c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Make `retirement_order` a real option in `core/replacement.py`, default `parallel`, default output identical | status "done" | `core/replacement.py:16` documents ORDER; `DEFAULT ... order='parallel'` at `:33`; `runner/fund_switches.py:38` reads `levers['retirement_order']`; `levers.json:133` `"retirement_order": "parallel"` | matches |
| 2 | Logic taken from `results/266c-retirement-order/ro.py` | stated | `ro.py` exists | matches |
| 3 | Lever `retirement_pace` | brief and 277c keep `pounds` | `levers.json` names `retirement_pace`; value not read | cannot tell |

### 277c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Report both phase-two paces under one-at-a-time retirement; neither made the rule; `retirement_pace` stays `pounds` | status "done"; decisions 2026-12-05 | `results/268c-council-scenario/` and `results/312c-pace-carry/` exist; no result folder is named for 277c | cannot tell |
| 2 | The 268c council with 1,000 paths in situations (a) and (b) | status "done" | `results/181c-final-run/2026-12-05-run6` and `run7` | cannot tell |

### 278c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Diagnosis only, nothing under `model/` | PR 67 | `results/278c-batch-dependence/report.md`; the decisions entry names `HouseholdHook.settle` as the seed | matches |

### 279c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lien gate in `HouseholdHook.settle` is per path | retired, PR 69; 200 = 2 x 100 | `runner/arm.py:247-251` (`settle`; `own` is a per-line mask; "no lien, nothing moves") | matches |
| 2 | Status line | brief file in `done/` says `ready` | the status line was not updated at retirement; `decisions.md:1451` says retired | differs (stale status line in a retired brief) |
| 3 | Fits in `arm.py`'s 330 lines | stated | `arm.py` is 350 lines | differs (the budget moved; later briefs set 350) |

### 280c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Relative 1e-12 tolerance for route dust in `assess` | PR 72 merged 1cd9728 | `core/kernel.py:58` `DUST_REL = 1e-12`, applied at `:348` | matches |
| 2 | Test K11 | reported | `tests/model/model_v3/test_kernel.py:271` | matches |
| 3 | Kernel at 619 of 620 lines | decisions 2026-12-06 | `kernel.py` is 635 lines | differs (the budget moved after 280c) |
| 4 | Status line | brief in `done/` says `review; pull request 72 ... merge, then retire` | decisions 2026-12-06 says merged | differs (stale status line in a retired brief) |
| 5 | Bar restated as a share of paths | author ruling 2026-12-06 | decisions entry | matches |

## Briefs 281 to 286

### 281c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver `results/281c-welfare-extension/ext.py` importing `wfr.py` and `risk.py`; UK CGT with death uplift; per-system risk | brief status `underway; handover from agent 4` (file is in `done/`) | `results/281c-welfare-extension/` has `ext.py`, `betas.csv`, `flips.csv`, `report.md`, `results.json` | matches |
| 2 | Per-system risk results | author ruling 2026-12-16 (`decisions.md:109`): 429c withdraws 281c's per-system results | files still in the folder | superseded (429c) |
| 3 | Status line | `underway` in a brief that sits in `done/` | decisions 2026-12-05 hand it to agent 2; no retirement entry found in the lines grepped | differs (status line never updated; retirement not found) |

### 282c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Dashboard refresh for the studies after 258c | decisions 2026-12-06 (reported earlier in this audit): retired, PR 75, glossary 159 entries | brief status says `ready`; `results/230c-dashboard/studies.py` does not exist; `glossary.json` has 23 entries | superseded (373c rebuilt the dashboard) |
| 2 | Status line | `ready` in `done/` | | differs (stale) |

### 283r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Evidence note, about 12 figures, OA form | decisions 2026-12-05: retired, note OA-20261205-07 promoted to `research/notes/` | `research/notes/OA-20261205-07-corporate-levy-evidence.md` | matches |
| 2 | Status line | `ready` in `done/` | | differs (stale) |

### 284c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever `corporate_levy`, `constant` default, `credited` option | status `review (PR open)`; later decisions treat it as built | `levers.json:15-16` (`constant` default, note names 284c and `model-specs/corporate-levy.md`); `core/revenue.py:514` (levy dict: net and credit) | matches |
| 2 | Outputs `levy_gross`, `levy_credit` | reported | `tests/model/model_v3/test_levy.py:64`, `test_levy_retirement.py:70` | matches |
| 3 | Default leaves every output identical | brief requires 0 differences | not re-run here | cannot tell |
| 4 | Status line | `review (PR open)` | decisions 2026-12-06 and 285c depend on it | differs (stale) |
| 5 | Phase-in of the levy | later brief 301c (`levy_phase_note`) | `levers.json:97` | superseded (301c, for the timing question) |

### 285c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver `results/285c-corporate-levy-credited/run.py`, nothing under `model/` | PR 78, run 47648161003, neutral check 0 differences | `results/285c-corporate-levy-credited/report.md:3` names the run; folder exists | matches |
| 2 | Boundary pace falls from 23.3 and 48.9 to 16.7 and 36.4 | decisions 2026-12-06 | number not re-read in the report | cannot tell |
| 3 | Status line | `review (PR open)` | | differs (stale) |

### 286c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Higher net effective rate sweep; only M2 1.0 and 1.5 percent can be built | PR 79, runs 47648930696 and 47653560751 | `results/286c-effective-rate-frontier/` (`curve.py`, `run.py`, `report.md`, `stage1-run47648930696`) | matches |
| 2 | Status line | `ready` | | differs (stale) |

## Briefs 287 to 292

### 287c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Analysis only, nothing under `model/`; read `council.json` of run6 and run7 or rerun | brief status `ready`; `decisions.md` records the work | `results/287c-replaced-revenue/` (`run.py`, `lines.csv`, `person.csv`, `report.md`, `meta.json`); `report.md:3` names study run 47547597082, brief 287c | matches |
| 2 | Status line | `ready` in `done/` | | differs (stale) |

### 288c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | The headline baseline run and headline table | `done (PRs 116, 140, 141, 145, 147, 153); the numbers are provisional` | `results/181c-final-run/2026-12-11-run8/` has `headline.json`, `cube.csv`, `run-record.md`, `tables.md`, `runner-losses.md` | matches |
| 2 | Goal and Design as written | the brief says the author's 2026-12-06 decisions supersede its own Goal and Design | the 75 percent line "has outlived its usefulness"; the run 8 table uses shortfall, not the 75 percent line | superseded (the brief's own Decisions block; 373c, 442c) |
| 3 | 103 decisions lines cite the brief | a large later chain | the chain lists the follow-on briefs | superseded (see the chain) |
| 4 | Numbers provisional | stated | run 8 is the latest in `results/181c-final-run/`; the folder `results/442c-run11` is later | superseded (run 11, 442c) |

### 289r
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Evidence note | decisions 2026-12-05: note OA-20261205-08 promoted to `research/notes/` | `research/notes/OA-20261205-08-retired-tax-market-sensitivity.md` | matches |
| 2 | Status line | `ready` in `done/` | | differs (stale) |

### 290c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Driver `results/290c-welfare-risk-swap/swap.py`, on Actions only | brief status `ready`; no retirement entry found by name | `results/290c-welfare-risk-swap/` has `swap.py`, `swap.csv`, `swap.json`, `report.md`; workflow `welfare-risk-swap-read.yml` | matches |
| 2 | Status line | `ready` in `done/` | | differs (stale) |

### 291c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | One dispatch-only read workflow and a decoder on the agent's side | decisions 2026-12-06: retired, PR 73 | `.github/workflows/read.yml`, `read-reusable.yml`; `project/tools/decode_read.py` | matches |
| 2 | Agents write no read workflow; 13 hand-copied ones exist | brief | 19 `<slug>-read.yml` files exist (all last changed 2026-12-14); `dust-trace-read.yml`, `headline-cases-read.yml` and `welfare-risk-swap-read.yml` are among them | differs (the count is higher than 13; whether the instruction asked to delete them is not stated) |
| 3 | Status line | `ready` | | differs (stale) |

### 292c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Prove the 10,000-path council is chunk independent; build the table | decisions 2026-12-06: PR 77; byte identical, 1,260 arrays each | decisions entry only; the proof files were not opened | cannot tell |
| 2 | `run_accept` defaults to false | brief text | `tests/project/tools/test_docs_only.py:209` tests both `run_acceptance` and `run_accept`; `model-checks.yml:27` input is `run_acceptance` | differs (the input is named `run_acceptance` after 245c; the brief uses the old name) |
| 3 | Path with no payer is left out and counted | brief cites 234c | `out/assemble.py:92` `n_left_out` | matches |
| 4 | Brief names `project/briefs/open/288c-*.md` | placeholder | the file is in `done/` | differs (path stale) |
| 5 | Status line | `ready` | | differs (stale) |

## Briefs 293 to 299 (no 297c in the range)

### 293c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Corporate levy by holder tranche: recalibrate `credited`, sweep | decisions 2026-12-06: retired, PR 81 | `runner/arm.py` has tranche code; `lever_smoke/293c-corporate-levy-tranche.json`; `results/293c-corporate-levy-tranche/` | matches |
| 2 | 284c's one-rate rule replaced by the tranche structure | brief | the lever `corporate_levy` still lists `constant` as default and `credited` | differs (the brief says replace; both rules remain selectable; the default is unchanged) |
| 3 | Status line | `ready` in `done/` | | differs (stale) |

### 294c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Relax the 2 percent cap; `tau_m` above 100 percent of the gain | decisions 2026-12-07: retired, PR 87 | `decisions.md:505` (all 36 probe cells run to `tau_m` 1.5 on main); `results/411c-corporate-burden`, `results/300c-transition-burden` exist | matches |
| 2 | `levers.json` sweep `tau_m` | brief | `levers.json:7` lists `tau_m: [0.5, 0.7, 0.9]` | cannot tell (that line is a sweep list; the cap itself was not found) |
| 3 | Status line | `ready` | | differs (stale) |

### 295c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Lever for 100 to 300 years | decisions 2026-12-07: retired, PR 83 | `levers.json:88` `horizon_years: 100`; `runner/runner.py:116,187-190` (whole number from 100 to 300) | matches |
| 2 | Results folder | brief | `results/295c-horizon/` | matches |
| 3 | Status line | `review (PR open)` in `done/` | | differs (stale) |

### 296c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Output: share of households better off by year, the first year past 50 percent | decisions 2026-12-06: retired, PR 80 | `out/final_run.py:22` `FAN_METRICS` includes `bloc`, `half`, `maj50`; `results/296c-beneficiary-bloc/` | matches |
| 2 | A `bloc` entry in the output list | not named | no `bloc` file in `results/181c-final-run/2026-12-11-run8` | cannot tell |
| 3 | Status line | `ready` | | differs (stale) |

### 298c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Threshold that descends over time, default unchanged | decisions 2026-12-07: retired, PR 82 | `core/threshold.py`; `levers.json:149` `threshold_path.path: fixed` default, `descending` option | matches |
| 2 | Legacy arm | not instructed | `core/burden.py:93-94` raises `NotImplementedError` for a descending path in the legacy arm | in code, not instructed |
| 3 | Status line | `ready` | | differs (stale) |

### 299c
| # | Instruction | Reported | Code or file | Status |
|---|---|---|---|---|
| 1 | Phased design: reserve fill, refund guarantee, payers as the threshold falls | decisions 2026-12-07: retired, PR 89 | `results/299c-phased-design/` (`run.py`, `report.md`, `tables.md`, `run-47791186489`) | matches |
| 2 | Stage 3 uses 294c schedules and 301c phase-in if merged | brief | `levers.json:97` (301c phase-in) exists | matches |
| 3 | Status line | `ready` | | differs (stale) |

## Summary

98 briefs (200c to 299c; 264, 297 and the other gaps have no file), 272 rows. The author judges every difference; this file does not say which side is right.

| Status | Rows |
|---|---|
| matches | 143 |
| cannot tell | 68 |
| differs | 31 |
| superseded | 24 |
| in code, not instructed | 6 |
| not in code | 0 |
| contradicts | 0 |

`cannot tell` rows name what was not re-opened (a report cell, a count, a run record). No brief in the range was found to contradict the code, and no instructed item was found missing, apart from the retired dashboard tabs and files that a later brief (373c) deleted on purpose (these are `superseded`).

### Every `differs`

Stale status lines (19 briefs in `done/` that still say `ready`, `review` or `underway`): 279c, 280c, 281c, 282c, 283r, 284c, 285c, 286c, 287c, 289r, 290c, 291c, 292c, 293c, 294c, 295c, 296c, 298c, 299c (and 281c has no retirement entry in `decisions.md` that I found). All of these were retired in `decisions.md` or by their PRs.

Other `differs`:
- 212c row 1: `results/181c-final-run/README.md` line 3 still names `2026-11-29-run2` as the baseline for "current main".
- 218r row 1: the note went to main, not only the inbox branch.
- 225c row 2: `AGENTS.md` rule 4 does not name the timing job.
- 242c row 3: the glossary has 23 entries; 282c reported 159 and 258c reported 21 (the dashboard was rebuilt by 373c).
- 250c row 2: `.git` is 343 MB now; the brief's 357 MB was a snapshot.
- 275c row 2: `model-checks.yml` `run-name` does not start with a brief number; `AGENTS.md:23` says "every workflow".
- 279c row 3 and 280c row 3: line budgets moved (`arm.py` 330 then 350; `kernel.py` 620 then 635 lines).
- 291c row 2: 19 hand-copied `<slug>-read.yml` workflows exist, against 13 named in the brief.
- 292c rows 2 and 4: the brief uses the input name `run_accept` (now `run_acceptance`) and a path in `open/` that is now in `done/`.
- 293c row 2: the brief says replace 284c's one-rate rule; both stay selectable and `constant` is the default.

### `contradicts`
None found.

### Orphans and dead items
- `results/230c-dashboard/screenshots/all-outputs-*.png` (242c) and `results/230c-dashboard/studies.py` (282c) do not exist; the tabs were deleted by 373c (`tests/project/tools/test_dashboard_build.py:17`).
- `results/237c-wealth-growth/` holds eight cases the brief 237c did not ask for (`g0.3`, `g0.7`, `g1.6`, `match10`, `match25`, `yield10`, `yield25`, `high_fundmoves`).
- `results/281c-welfare-extension/` still holds the per-system results that 429c withdrew.
- `results/254c-double-count/` has no `report.md` in the listing I read; the 34 to 39 percent figure was found in a report that I did not locate by name (254c row 4).
- `levy_off` (270c) is a driver setting in `results/270c-corporate-levy/treatment.md`, with no lever or code hit.
- Rows not covered by the chain: the `superseded` rows cite the later brief or ruling where I found one; 249c row 3 and 275c row 1 name the ruling but the chain was not checked row by row.

### Checks not done here
No run, test or generated file was re-run. Numbers were compared with the report, table or code line they were reported from; the `cannot tell` rows are where that was not done. The chain was read from PR 273's branch (not merged when this file was written) and is not copied into the repo.
