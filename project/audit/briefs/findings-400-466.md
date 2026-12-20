# 471c: brief audit, part E, briefs 400-466

Written by code (agent), 2026-12-21, from `project/briefs/{done,open}/`, `project/decisions.md`, `project/audit/briefs/chain.md` and the code, tests and stored results at main (`afbcd1d4` and later). Method: `project/briefs/open/418c-*.md`. No source of truth; the author judges each row.

**Depth of the check (read this first).** The code side was found by reading each brief's Goal, Decisions, Design and Acceptance, then by: the file or test exists and names the brief; the lever exists in `levers.json` with the stated default; the module's header comment states the brief's rule; a stored report exists and carries the stated section. A reported number was **not** re-derived from stored run data unless the row says so; `matches` on such a row means the report and `decisions.md` agree and the file exists, not that the number was recomputed. The retired briefs' own progress files are gone (only `project/progress/4*` for open briefs remain), so the reported side is `decisions.md` and the stored reports. Paths in a brief that are relative to a results folder or to `model/model_v3/` were resolved by suffix.

Statuses: `matches`, `not in code`, `in code, not instructed`, `differs`, `superseded`, `contradicts`, `cannot tell`. Briefs 417c, 418c and 471c are listed, not audited.

## S1 part 1: briefs 400-411

### 400c Searching the council rule parameters
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Search the 399c council parameters (space-filling design, then local refinement) | S1 to S3 merged (PRs 182, 204, 220) | `results/council-search/run.py`, `select.py`, `data/design_cells.csv`, `refine_cells.csv`, `screen_cells.csv`, `screen_scores.csv` | matches |
| Report the front on fresh seeds beside the search front | stated in report | `results/council-search/data/fresh_cells.csv`, `fresh_rules.csv`; `report.md` mentions fresh 7 times; `front.png` | matches |
| Pace-only council and unreactive baseline are points on the same plot | stated | `report.md` names both; the plot is `front.png` (image; whether both points are drawn was not inspected) | cannot tell |
| No rule is chosen | stated | `report.md` (not re-read for a recommendation) | cannot tell |
| Touches `results/council-search/` and a caller workflow; no model file | stated | `.github/workflows/council-search.yml` | matches |

### 401c A fund return that falls with the fund's size
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Lever `return_size_effect`, default off, every number as before | PR 191 merged (188 landed on a stacked base and was re-landed) | `levers.json` `return_size_effect`: off; `core/asset_base.py`, `core/waterfall.py` | matches |
| r_eff = r_floor + (r - r_floor)/(1 + (L/M)^q); M, r_floor and q are the parameters (brief names M, r_floor, q) | stated | levers are `return_size_base`, `return_size_floor`, `return_size_q` (default off); no brief names these keys (chain: orphan candidates) | differs (names only; the formula's parameters exist under other names) |
| Off equals run 8; M very large equals off within 1e-9 | stated | `tests/model/model_v3/test_return_size.py` lines 46 and 60 assert `atol=1e-9` for off against huge M | matches |
| Smoke file per lever (407c rule) | n/a | `lever_smoke/401c-return-falls-with-the-fund-against-2-x-gdp.json` | matches |
| Report reads each cell against the fixed return; no M chosen | 15.8% breach headline (401c report) | 423c found 15.8% is an old-pack number (the branch was rebased onto main after 389c and not rerun); 413c's 15.1% is main's | differs (reported number is not reproducible at main; explained by 423c, so covered by the chain only as a note, listed for the author) |

### 402r The ONS Round 8 correction and the open source questions
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Four questions (Round 8 correction, ST5 vintage, return gradient, 95 sourceless rows) each get a note with figure, source, date, difference | delivered as OA-20261213-07 to 16 and OA-20261214-01 to 10 | notes live on branch `origin/inbox/openai`, not on main; `results/wealth-reconcile/report.md` cites 402r | cannot tell (the notes were not read; the branch holds them) |
| Touches notes on `inbox/openai` only | stated | branch exists | matches |

### 403c The older study printers and the metrics rows on the three axes
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Each listed printer prints the three axes or "no axes", never the old flag as a verdict | "older study printers print no axes and label old failure columns as diagnostics" | `tests/project/tools/test_older_printers_axes.py` asserts `NO_AXES` for the printers it lists (whether the test lists all 14 printers plus `council-scenario` and the `corporate-levy*` drivers was not counted) | cannot tell |
| Re-label P10 and P11 as a diagnostic, not a verdict; add the three axes as the failure measures | stated | `model-specs/metrics.md` P11 line says "A diagnostic, not a verdict"; the P10 line does not contain the word; P15 to P17 are the three axes | differs (P10 not re-labelled in `metrics.md`; the brief asked for both) |
| `metrics.md` regenerates | stated | generated from `data/input-register/metrics.json` | matches |
| Touches `model-specs/metrics.json` | stated | that path does not exist; the file is `data/input-register/metrics.json` | differs (path only) |

### 404c The pack lines still at the old forecast
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| No 2025-26 line has `basis forecast` | S1 PR 200 and S2 PR 206 merged | `data/country-packs/GBR/receipts.csv`: the word "forecast" appears 0 times; income tax 2025-26 is `outturn` | matches |
| Each changed number has source, table and basis | stated | `pack/build_gbr.py`, `model-specs/country-pack.md`, `tests/model/model_v3/test_pack.py` name 404c | matches |
| Re-pin the tripwire | stated | `project/restructure/move-tripwire-baseline.json` (the pin was later changed by 407c: levers and pack hashes no longer pinned) | superseded (407c, `decisions.md`, tripwire option 1) |
| Neutral check: failure axes against 389c S2 | base counts 212 and 2 (a), 184 and 0 (b) | the stored 268c counts (236 and 2, 193 and 0) are the pre-389c base; studies that check 236/193 fail unless `--no-expect-reproduction` | differs (stored older counts disagree with main's base; known, decisions line 136) |

### 405c The exact cell map of the Round 8 workbook and a comparer
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Exact cell map for every exposed row | PR 201 merged | `results/round8-correction/map.md` | matches |
| `compare.py`: zero on the January 2025 workbook against itself; finds a one-cell edit | stated | `results/round8-correction/compare.py`, `tests/project/test_round8_compare.py` | matches |
| Disagreements with OA notes 03 and 04 listed | stated | listed in `map.md` | matches |
| Corrected workbook not yet published, so the comparer waits | stated | nothing to check | cannot tell (not the brief's output) |

### 406w The findings digest
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `results/findings-digest.md` in nine sections | closed with S1 only (author 2026-12-14); digest dated 2026-12-13, lacks run 9, 399c, 400c, 404c | file exists; `results/INDEX.md` line 5 links it; `project/STATUS.md` has the 406w lines | matches (S1 only; S2 not done, by the author's ruling) |
| Every number appears in its named source file; a and b never pooled | not claimed in `decisions.md` | not checked | cannot tell |
| Read line names `project/agents/agent-write.md` | n/a | file is `agent-writing.md` | differs (brief path wrong; no effect) |

### 407c Fewer merge conflicts
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Generated files out of branches (lane plan, STATUS table, provenance) regenerate on main | S1 to S4 merged (PRs 208, 214, 221, 227) | `.github/workflows/provenance.yml`, `lane-plan.yml`; `AGENTS.md` rule 407c | matches |
| One item to a line, sorted | stated | `tests/project/tools/test_one_item_a_line.py` (named in `AGENTS.md`) | matches |
| Progress out of the brief into `project/progress/<NNN><lane>.md` | stated | `project/progress/` exists, one file per open brief; the 407c progress file named in the brief is gone | matches (the file was removed at retirement) |
| Tripwire holds with no re-pin; levers and pack no longer pinned | author option 1 | `AGENTS.md` git rule; baseline holds no hash of `levers.json` | matches |
| Documents-only, results-only and model change take the expected path; a lever change runs its smoke entry | stated | `project/tools/docs_only.py`, `model/tools/lever_smoke.py`, `model-checks.yml` | matches |
| The 14 slow tests and the second digest test no longer run in a default `standard-checks`, time saved reported | stated | `model-checks.yml` selects `-m "not converge and not split"` and drops `equality` unless the runner or core changed; the count 14 was not confirmed | cannot tell |

### 408c A second reading of run 9
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Five questions each answered or given a reason | PR 234 merged | `results/headline-second-reading/report.md`: sections 1 to 5, "What it implies for run 10's axes", "Not answered, and why" | matches |
| No model run, no model code, no new levers | stated | folder holds scripts and `INPUTS.sha256`; no model file | matches |
| Read stored run data | stated | `results-out/headline-results-1000/arms.csv` (named in the brief) is not tracked in the repo | cannot tell (inputs are pinned by `INPUTS.sha256`; the data is not on main) |

### 409c What limits the nine and a two-phase council
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 names the binding constraint by decade | the pace x, not the runway | `results/limits-of-the-nine/report.md`, `data/s1-tables.md` | matches |
| Two-phase council as a swept lever, year or fund-to-GDP switch, off by default | `phase2_f` with `phase2_year` or `phase2_cover` in `council_control` | `core/council.py` lines 11 to 37: `phase2_f=None` is off; `phase2_year` or `phase2_cover` without `phase2_f` raises | matches |
| S3 says whether it shortens the nine with breach at most 5% | breach at most 0.2% at x 34; not against a plain x 70 council | `data/s3-tables.md`; `tests/model/model_v3/test_council_phases.py`; smoke `409c-two-phase-council-cover-3-then-half-pace.json` | matches |
| One lever or key, not a new top-level lever | stated | levers.json has no `phase2_*` top-level key (inside the dict) | matches |

### 410c Required taxes that fall as a share of GDP
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Sweep R 0 to 10% by N 10, 20, 30, per channel and combined | S1 to S3 merged (PR 231); later extended to R 0 to 75% by 415c | `results/required-tax-sweep/{run,tables,report}.py/md`, `.github/workflows/410c-required-tax-sweep.yml` | matches |
| Endogenous interest: paydown share 0 to 50%, off by default | stated | `levers.json`: `debt_paydown_share` 0, `debt_paydown_fund` moved; note says 0 to 0.5; `tests/model/model_v3/test_debt_paydown.py` | matches |
| No free scalar beyond the paydown share | stated | two further levers exist: `debt_real_rate_pct` 1.75 and `debt_stock_gdp_pct` 85.2 (chain: no brief names them by key) | in code, not instructed (two sourced inputs of the one mechanism; the note cites JST R6) |
| Every size labelled assumed | stated | `model-specs/effects.md` channel rules; lever note says "An ASSUMED effect" | matches |
| Base reproduces 268c's counts | "no longer reproduces 268c's stored counts" | same drift as 404c (389c rebase) | superseded (389c; decisions line 136) |

### 411c The corporate levy with the retirement coupling
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `levy_phase: with_retirement`, off by default, `fixed` bit for bit | PR 229 merged | `levers.json` `levy_phase` fixed; `core/levy.py` lines 21 and 27 `PHASES = ('fixed','ramp','with_retirement')` | matches |
| Phase scale is the share of corporation tax and business rates retired, read year by year in the waterfall | stated | `levy.py` header; `levy_phase_lines` lever (corporation_tax, business_rates); `core/waterfall.py` | matches |
| Design written before code | stated | `model-specs/corporate-levy.md` line 59 "Coupled to retirement" | matches |
| Burden table for native shares 41.2 and 46.3% and 100% native as a limit case | stated | `results/corporate-burden/report.md`, `tables.py`; text names 41.2, 46.3 and a 100 native share | matches |
| Effects layer on companies whose bill falls | productivity effect did not help the failure axes; the cause was not traced | `effect_productivity_pct` lever exists | matches (and 419c was written for the untraced cause) |
| `with_retirement` with `effect_debt_pct` | not in the brief | `levy.py` line 36 raises | in code, not instructed |
