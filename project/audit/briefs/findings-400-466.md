# 471c: brief audit, part E, briefs 400-466

Written by code (agent), 2026-12-21, from `project/briefs/{done,open}/`, `project/decisions.md`, `project/audit/briefs/chain.md` and the code, tests and stored results at main (`afbcd1d4` and later). Method: `project/briefs/open/418c-*.md`. No source of truth; the author judges each row.

**Depth of the check (read this first).** The code side was found by reading each brief's Goal, Decisions, Design and Acceptance, then by: the file or test exists and names the brief; the lever exists in `levers.json` with the stated default; the module's header comment states the brief's rule; a stored report exists and carries the stated section. A reported number was **not** re-derived from stored run data unless the row says so; `matches` on such a row means the report and `decisions.md` agree and the file exists, not that the number was recomputed. The retired briefs' own progress files are gone (only `project/progress/4*` for open briefs remain), so the reported side is `decisions.md` and the stored reports. Paths in a brief that are relative to a results folder or to `model/model_v3/` were resolved by suffix.

Statuses: `matches`, `not in code`, `in code, not instructed`, `differs`, `superseded`, `contradicts`, `cannot tell`. Briefs 417c, 418c and 471c are listed, not audited.

## Rows by brief

## S1 part 1: briefs 400-411

### 400c Searching the council rule parameters
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Search the 399c council parameters (space-filling design, then local refinement) | S1 to S3 merged (PRs 182, 204, 220) | `results/400c-council-search/run.py`, `select.py`, `data/design_cells.csv`, `refine_cells.csv`, `screen_cells.csv`, `screen_scores.csv` | matches |
| Report the front on fresh seeds beside the search front | stated in report | `results/400c-council-search/data/fresh_cells.csv`, `fresh_rules.csv`; `report.md` mentions fresh 7 times; `front.png` | matches |
| Pace-only council and unreactive baseline are points on the same plot | stated | `report.md` names both; the plot is `front.png` (image; whether both points are drawn was not inspected) | cannot tell |
| No rule is chosen | stated | `report.md` (not re-read for a recommendation) | cannot tell |
| Touches `results/400c-council-search/` and a caller workflow; no model file | stated | `.github/workflows/council-search.yml` | matches |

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
| Four questions (Round 8 correction, ST5 vintage, return gradient, 95 sourceless rows) each get a note with figure, source, date, difference | delivered as OA-20261213-07 to 16 and OA-20261214-01 to 10 | notes live on branch `origin/inbox/openai`, not on main; `results/390c-wealth-reconcile/report.md` cites 402r | cannot tell (the notes were not read; the branch holds them) |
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
| Exact cell map for every exposed row | PR 201 merged | `results/405c-round8-correction/map.md` | matches |
| `compare.py`: zero on the January 2025 workbook against itself; finds a one-cell edit | stated | `results/405c-round8-correction/compare.py`, `tests/project/test_round8_compare.py` | matches |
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
| Five questions each answered or given a reason | PR 234 merged | `results/408c-headline-second-reading/report.md`: sections 1 to 5, "What it implies for run 10's axes", "Not answered, and why" | matches |
| No model run, no model code, no new levers | stated | folder holds scripts and `INPUTS.sha256`; no model file | matches |
| Read stored run data | stated | `results-out/headline-results-1000/arms.csv` (named in the brief) is not tracked in the repo | cannot tell (inputs are pinned by `INPUTS.sha256`; the data is not on main) |

### 409c What limits the nine and a two-phase council
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 names the binding constraint by decade | the pace x, not the runway | `results/409c-limits-of-the-nine/report.md`, `data/s1-tables.md` | matches |
| Two-phase council as a swept lever, year or fund-to-GDP switch, off by default | `phase2_f` with `phase2_year` or `phase2_cover` in `council_control` | `core/council.py` lines 11 to 37: `phase2_f=None` is off; `phase2_year` or `phase2_cover` without `phase2_f` raises | matches |
| S3 says whether it shortens the nine with breach at most 5% | breach at most 0.2% at x 34; not against a plain x 70 council | `data/s3-tables.md`; `tests/model/model_v3/test_council_phases.py`; smoke `409c-two-phase-council-cover-3-then-half-pace.json` | matches |
| One lever or key, not a new top-level lever | stated | levers.json has no `phase2_*` top-level key (inside the dict) | matches |

### 410c Required taxes that fall as a share of GDP
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Sweep R 0 to 10% by N 10, 20, 30, per channel and combined | S1 to S3 merged (PR 231); later extended to R 0 to 75% by 415c | `results/410c-required-tax-sweep/{run,tables,report}.py/md`, `.github/workflows/410c-required-tax-sweep.yml` | matches |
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
| Burden table for native shares 41.2 and 46.3% and 100% native as a limit case | stated | `results/411c-corporate-burden/report.md`, `tables.py`; text names 41.2, 46.3 and a 100 native share | matches |
| Effects layer on companies whose bill falls | productivity effect did not help the failure axes; the cause was not traced | `effect_productivity_pct` lever exists | matches (and 419c was written for the untraced cause) |
| `with_retirement` with `effect_debt_pct` | not in the brief | `levy.py` line 36 raises | in code, not instructed |

## S1 part 2: briefs 412-422 (417c and 418c listed, not audited)

### 412c A temporary levy top-up as a council instrument
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| New instrument: after a shortfall year above a trigger raise `tau_h` (and `tau_f`) by a step up to the `tau_m` ceiling, return it after a dwell | merged (PR 232, rebuilt from PR 230) | `levers.json` `levy_top_up` off, note lists trigger, step 0.1, ceiling 0.9, dwell; `core/levy.py`, `core/revenue.py`, `core/waterfall.py`; `tests/model/model_v3/test_levy_top_up.py` | matches |
| Off by default, every number as before; smoke file | stated | `lever_smoke/412c-levy-top-up.json` | matches |
| Report the receipt in shortfall years against the loan alternative | stated | `results/412c-levy-top-up/report.md` (4 files in the folder; mentions the loan alternative twice) | matches |
| Brief names the instrument as part of the 399c menu | n/a | a separate lever `levy_top_up`, not a key of `rate_control` (399c) | differs (shape: its own lever, not a menu entry) |
| Parked afterwards | `project/parked-levers.md` row: none in any setting helped | parked row exists | matches |

### 413c The fund return and the asset base
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Write first how large a fund is against the asset base, then a lever on top of 401c with the fund's share of an external base, off by default | S1 to S3 merged (PR 228) | `model-specs/returns-method.md` section 12; `levers.json` `return_size_effect` share form with `fund_base_gdp` (off), note says "2025 readings: listed equity 40, equity and bonds 81, household wealth 145"; `core/asset_base.py`; smoke `413c-fund-share-of-an-asset-base-of-2-x-gdp.json` | matches |
| Parameters `fund_base_growth`, `fund_base_elasticity` | stated | both exist (off); no brief names them by key (chain: orphan candidates; 413c names the concepts) | differs (names only) |
| Sweep the fund-return axis 2.5 to 5.5% and the wealth-growth axis 0.5 to 3% | stated | `results/413c-fund-return-asset-base/{report,map,run}` | matches |
| Map of break points against the return and the base with the share at each | break below about 4% | `map.md`; `report.md` line 24 | matches |
| The base sizes (40 and 81 UK GDPs) | 413c's own figures | 422r and `decisions.md` (2026-12-15) say these look like global equity and equity plus bonds, not UK; the UK household total is about 3.7 GDPs | contradicts (413c's "asset base" and the later reading of the same numbers disagree; 422r closed on the OpenAI note, the lever note still prints the 40 and 81 readings) |

### 414w The findings digest refreshed
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Same form as 406w, add 399c, 400c and 408c results, mark what changed | PR 243 merged and retired | `results/findings-digest.md` header: "updated by 414w, 2026-12-16 and 437w, 2026-12-18"; "Changes since 2026-12-13" section | matches |
| Every figure traces to a stored file | not claimed | not checked | cannot tell |
| The digest after 433c | 437w note | the digest says block 2's "off by default" lien figures are stale | superseded (433c, 437w) |

### 415c Run 10, a provisional viability map
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Pace to 100 with a few cells to about 150; wealth-growth 0.5 to 3% and return 2.5 to 5.5%; proactive council lag 1; rate only rises | PR 251 merged | `results/415c-run10/{design,predictions,report,tables}.md`, `run.py`, `.github/workflows/415c-run10.yml` | matches (the design file was not compared cell by cell) |
| Every arm has its prediction scored | "Predictions scored (24)" | `results/415c-run10/report.md` line 33 | matches |
| Pension lien in every arm, on by default since 2026-12-17; `lien_netting` net default, gross as an arm | stated | `levers.json` `pension_gain_lien` on, `lien_netting` net; `lever_smoke/433c-lien-netting-gross.json` | matches |
| 412c top-up, cover switch, productivity effect parked | stated | `project/parked-levers.md` rows for 412c, 409c `phase2_cover`, productivity | matches |
| Folder `results/415c-run10/` | stated | exists, 11 files | matches |

### 416r Source confirmation: every cited fact checked against its source
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Claim ledger `research/source-check/ledger.csv`, no blank check column | PR 263 merged | 990 rows, none blank in `status`; two rows have an empty `checked_by` | matches |
| Statuses: verified-quote, verified-number, verified-by-reader, mismatch, source-unreachable, source-paywalled, source-not-found, not-checked | stated | ledger uses also `derived-verified` (98) and `judgement` (85); `source-paywalled` has 0 rows | superseded (453r and 454r add derived and judgement; the brief body was not amended) |
| Canary catch rate stated | stated | `results/416r-source-check/report.md` line 21: 13 of 20 caught, none marked verified | matches |
| `verified-by-reader` never added into one "verified" total | stated | `report.md` and STATUS show hashed 323, reader 208 apart (323 = 251 quote + 72 number) | matches |
| Ledger counts: 990 rows, hashed 323, reader 208, derived 98, judgement 85, mismatch 180, unreachable 2, not found 20, not checked 74 | decisions entry for 462r | counts from `ledger.csv` equal those figures exactly | matches |
| The register rows with a source id (375) and the provenance table (446) in scope | stated | total 990 rows over more sources (papers, notes, OA notes); the 375 and 446 were not separately counted | cannot tell |

### 417c and 418c
Listed, not audited (they audit the audit).

### 419c Why an assumed productivity gain lowers the fund
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Trace one 411c cell (a, levy coupled, productivity none against 10%), one seed, 1,000 paths | PR 236 merged | `results/419c-productivity-trace/{run.py,report.md}`, `.github/workflows/419c-productivity-trace.yml` | matches |
| Components sum to totals within 1e-8 | the first run stopped on a too-strict gate (4.6e-8 % of GDP float rounding); gate changed to year 100 and relative | `run.py` line 122 to 123: the gate is 1e-8 on `resid_rel_max` and on year-100 residual in % of GDP | differs (the gate was redefined during the run; the report says so) |
| Name one mechanism; say if the sign is a fault | stated | `report.md` section "The mechanism" | matches |
| No model change unless a fault | stated | `tests/model/model_v3/test_productivity_trace.py` exists; no lever added | matches |

### 420c Split the waterfall loop into per-module hooks
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Per-lever hooks `(t, state)`, registered in an ordered list, order written in one place | PR 235 merged | `tests/model/model_v3/test_hook_order.py`: "hooks run in the stated order (waterfall.ORDER)"; `waterfall.year_hooks` | matches |
| Every lever-smoke `outputs.json` byte-identical; tripwire without a re-pin | stated | not re-run here | cannot tell |
| `core/waterfall.py` at least 40 lines under its old row (old row 375, so 335 or less); lower the row in `architecture.md` | stated | `core/waterfall.py` is 349 lines; `architecture.md` line 212 row reads 350 | differs (349 is 14 lines above 335; later lever briefs 426c to 456c added lines; none names raising it; the row 350 is not exceeded) |
| Lever defaults unchanged | stated | defaults match each brief's note | matches |

### 421c Why the receipts barely follow the asset index
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Decompose the p10 over none receipts ratio into base growth, payer share and rate per payer | PR 239 merged | `results/421c-receipts-trace/{run,report}`, `421c-receipts-trace.yml`, `tests/model/model_v3/test_receipts_trace.py` | matches |
| Name one mechanism with the carrying factor; fault or property | stated | `report.md` has the section "Fault or property" and states "A fault candidate, reported and not fixed" about the pension lien | matches |
| The lien is the carrying factor | the report | 425c then built the lien; 433c made it default | superseded (425c, 433c) |

### 422r Evidence for how a very large fund's return falls with its size
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Two tables (the asset base; the return against size z), each number with source and grade, in `results/fund-return-evidence/` | closed 2026-12-15 by the author: OA-20261215-01 taken as the answer; source verification folded into 416r | `results/fund-return-evidence/` does not exist | not in code (the closure ruling replaced the folder; the answer is the OpenAI note, which sits on `inbox/openai`) |
| Replace 413c's web reads with sourced ones | stated | `levers.json` `fund_base_gdp_note` still prints 40, 81 and 145 as "2025 readings" | differs (lever note not updated) |

## S1 part 3: briefs 423-433

### 423c Where the fixed-return cell moved between 401c and 413c
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Bisect the first-parent commits of main from 8a6abaab; name the first moving commit with its before and after values; verdict intended or not | PR 240 merged; 389c (`5100f443`, PR 178) moved it, intended; 15.8% at every commit before it, 15.1% from it; 7 paths leave the breach set | `results/423c-return-size-drift/report.md` "Verdict" names `5100f443` and "intended"; `.github/workflows/423c-drift-bisect.yml`; `tests/project/test_return_size_drift.py` | matches |
| Suspects listed in order (404c, 392c, 399c, 396c, 407c) | stated | the cause was none of them: it is 389c, which the brief's list did not name | differs (the brief's suspect list missed the real cause; the brief says "the neutral counts have not moved since 389c", but 401c was rebased onto a main that already had 389c) |
| No model change | stated | none | matches |

### 424c The payment threshold indexed to asset values
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| New value `asset` of the threshold `index`; `gdp_pc` stays default; default runs byte-identical | PR 238 merged | `core/threshold.py` line 28 `INDEXES = ('gdp_pc','asset','none')`; `levers.json` `threshold_path.index` is `gdp_pc` | matches |
| W_min(t) = end threshold x A(t)/A(0), A the lines' aggregate wealth per adult | stated | `threshold.py` line 41 docstring: 'asset' with the lines' mean wealth per adult | matches |
| Smoke entry, test, report with three indexes side by side labelled scenarios | stated | `lever_smoke/424c-threshold-index-asset.json` and `-asset-descending.json`; `tests/model/model_v3/test_threshold_index.py`; `results/424c-threshold-index/report.md` | matches |
| Provenance row unranked, not evidenced | stated | `model-specs/parameter-provenance-ranking.csv` names 424c | matches |
| Which index is right is the council's decision | ruling | `project/parked-levers.md`: the productivity effect row names 424c | matches |

### 425c The pension-gain tax of a unit-free line, collected as a lien
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Switch `pension_gain_lien`, off by default, off equals today byte for byte | PR 241 merged, switch off | `levers.json` `pension_gain_lien` is `on` | superseded (433c, author ruling 2026-12-16: default on) |
| On, the uncharged share is 0 within 1e-8 of assessed; I1 and ledger tie hold | stated | `tests/model/model_v3/test_pension_gain_lien.py`; `core/kernel.py`, `runner/switches.py`, `runner/arm.py` | matches (the 1e-8 figure was not found in the test file; the test asserts the switch and the tie) |
| Reproduce the 421c line (D10, pension 8.51, delta +0.0874) in a unit test | stated | not found by those numbers in `test_pension_gain_lien.py` | cannot tell |
| Defined benefit and spouse transfers out of scope | ruling | not modelled | matches |

### 426c The fund's size from standard actuarial and solvency rules
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1: find where 18 to 31 times GDP comes from; four terms (a) to (d) as % of GDP by decade | PRs 242 and 247 merged | `results/426c-fund-size-rule/report.md` line 37: by decade the binding term is c (the stress capital) first, then d; (a) and (b) under 3% of GDP | matches |
| The rule as a hook in its own module with one line in `year_hooks` and `ORDER` | stated | `core/fund_size.py`; `core/waterfall.py` line 33 `ORDER = ('couple','return_size','paydown','fund_size','fund_gap','fund_cap')` | matches |
| Lever off by default; smoke file; test; provenance row | stated | `fund_size_rule` off, `commit_basis` off, `commit_share` off; `lever_smoke/426c-fund-size-rule-1-in-20-1-year.json`; `tests/model/model_v3/test_fund_size.py` | matches |
| `fund_size_confidence`, `fund_size_horizon` (confidence and horizon of the stress) | stated | exist (off); no brief names the keys (chain: orphan candidates) | differs (names only) |
| Included in run 10 as an arm beside the unconstrained fund | stated | the digest block 10 and `results/415c-run10/design.md` | cannot tell (design file not read) |
| Architecture question deferred | "the architecture question is 431c" | 431c exists | matches |

### 427c The base and the pins before run 10
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| 1. The base reproduces itself (212 and 2, 184 and 0 with the lien off; lien-on cells as reference; 423c cells reproduce) | "reproduces to 1e-9, pins fresh" | `results/427c-pre-run-10/report.md` line 72; `repro_run9.py`, `stored_run9_rows.json` | matches |
| 2. Pins and tests fresh: smoke, tripwire, equality, budgets, 20-path numbers | stated | report line 72 | matches |
| 3. Remove `schedule_family` and `threshold_basis` from `levers.json` with their register rows | stated | neither is in `levers.json`; `lever-register.md` keeps one sentence saying they "had no reader and were deleted" | matches |
| 3. Range check on `n_one` in `replacement.check()` | stated | `core/replacement.py` lines 63 to 65 raise unless `n_one` is a whole number from 1 to the number of taxes | matches |
| 4. One-page table of every switch run 10 reads | stated | `results/427c-pre-run-10/switches.md` | matches |
| 5. Run 10 plan sized: fits the limits with a stated margin | "2.3 times under, 1.7 GB a worker; 2,730 cell-seeds" | `results/427c-pre-run-10/plan.md`, `cost.json` | matches |
| 6. CGT basis identity test for phi in {0, 0.25, 0.5, 1} | passes | `tests/project/test_basis_identity.py`; `results/427c-pre-run-10/basis_identity.py` | matches |
| "ready for run 10: yes or no, and why" | "yes, with three conditions" | `report.md` line 72 | matches |
| Item 4 lists 428c's switch if merged; rerun `switches.md` if 428c or 434c merges first | condition 3 | 428c and 434c merged after; no rerun of `switches.md` is recorded | cannot tell |

### 428c The tolerant zone and the government's revenue
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1: what the code can carry; the smallest change, a switch off by default with a neutral test | PR 250 merged | `levers.json` `declaration` off, note: "off (default: everyone declares true values, every number as before, byte for byte)"; `core/declare.py`, `core/revenue.py`; smoke `428c-declaration.json` | matches |
| Household arm only | stated | lever note says "Household arm only" | matches |
| S2 measures on a fine grid of alpha 0.1 to 3 and beyond, nominal, discounted and utility | stated | `results/428c-declaration-thorough/` (24 files), workflow `428c-declaration-thorough.yml` | matches (grid not re-read) |
| Every claim (i) to (v) has a verdict | stated | report (not re-read claim by claim) | cannot tell |
| The old zone 0.10 to 1.85 ignored | author | nothing to check | matches |

### 429c The taxpayer welfare comparison (WFR)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Re-derive one cell of each table; stored against recomputed within 1e-6 | stored WFR re-derived: 15 cells within 0.01 bp | `results/429c-welfare-fair/check.py` line 133 exits above 1e-6 (0.01 bp); `checks.md` | matches |
| Equal-robustness chart across theta and h; one-page headline | "headline at equal robustness across theta and h" | `results/429c-welfare-fair/report.md`, `findings-s1.md` | matches |
| No change to `model/` or the earlier drivers | stated | `results/427c-pre-run-10/basis_identity.py` shows the welfare scripts' basis fault is real and "kept out of the model"; `ext.uplift` and `burden.m12` flagged | matches |
| Fault in the welfare scripts (CGT basis) found by 429c S1 | OA-20261216-03 | not fixed ("flagged, not fixed" in `report.md` of 427c) | cannot tell (open fault, outside this brief) |

### 430c LDW: the majority block
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1: a one-page definition (net tax after below net tax before, all nine retired, fund in balance, threshold zero) | PR 245 merged | `results/430c-ldw-majority/` (7 files); `results/443c-beneficiary-envelope/definition.md` repeats it | matches |
| Block share and saving with the sources of every input named | 85 to 100% of households pay less | `results/430c-ldw-majority/report.md`; `tests/project/test_ldw_majority.py` | matches |
| Use the nine's rescale | "0.9381 and 98.3%" | `report.md` line 59 "the one rescale (0.9381, was 0.927)"; 354c's 0.927 stale | matches |
| Hook for a fund file left for 426c | stated | `results/430c-ldw-majority/run.py` reads a fund file (a `--fund-file` option exists in the folder) | matches |
| No default change | stated | none | matches |

### 431c The refund and replacement architecture
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 inventory then S2 arms A, B, C and two references on the same paths | PR 246 merged | `results/431c-architecture/` (8 files), workflow `431c-architecture.yml` | matches |
| Switches off by default and byte neutral; a new small module, not `waterfall.py` (328 lines) | stated | `core/architecture.py` (108 lines); levers `ringfence`, `sustain_gate`, `repay_share` etc. all off; smoke `431c-ringfence-gate.json` | matches |
| The government's peak and unrepaid claim stated for every arm with a backstop; no default chosen | stated | `report.md` (not re-read per arm) | cannot tell |
| Result: "a 4 to 16 times GDP year-100 median, the gate not the architecture decides" | 432c text | consistent with `decisions.md`; not recomputed | cannot tell |
| `waterfall.py` stays within its row | 328 lines then | 349 lines now (see 420c) | differs (growth after 431c) |

### 432c The majority block on the calibrated fund and the final shape
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Rerun the block once on the calibrated fund and the final shape; sensitivities to return and fund size | retired 2026-12-18 without a run, absorbed into 434c S5a | no 432c folder; `results/443c-beneficiary-envelope/grid.md`, `report.md` cite it | superseded (434c S5a) |

### 433c The pension-gain lien on by default
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 trace the assessed-tax drop with one table | PR 248 merged | `results/433c-pension-lien-default/report.md`, `tables.md` section 6 reconciliation (run 49889501130) | matches |
| Default on in code, register and docs | stated | `levers.json` `pension_gain_lien` on; `lever-register.md` line 48 "on (since 433c)"; `lien_netting` net | matches |
| Off arm still reproduces 421c; smoke file | stated | `lever_smoke/433c-pension-gain-lien-off.json`, `433c-lien-netting-gross.json` | matches |
| Only the moved pins recaptured, none other | stated | not re-checked | cannot tell |
| `lien_netting` net default, gross as a labelled arm | council decision | `levers.json` `lien_netting` net | matches |
| 425c's `lever-register` row still says off | n/a | line 48 says on | matches |

## S2 part 1: briefs 434-441

### 434c The majority block rebuilt on the household arm
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 definition on the household arm; run above 100% of the year's gain, labelled; sweep tau_0 and k | PR 253 merged | `results/434c-ldw-household/{definition,report,tables}.md`, `run.py`; `report.md` line 32 labels D10b and the Rich List at 195 to 287% of the year's gain | matches |
| Cap lift is a driver setting only; no model change | stated | `data/uk-wealth-tables/434c/README.md` and `core/support.py` name 434c (support.py header: 443c G2); no lever added by 434c | matches |
| Target grid to 31.13% of GDP; the 50% block found or its floor explained | stated | `report.md` (not re-read cell by cell) | cannot tell |
| S5 and S5a (rerun on run 10's final shape and the calibrated fund) | S5 superseded: 443c merged, 444c holds the block's report of record | 432c also absorbed into 434c S5a, then 434c S5 is itself superseded by 443c and 444c | superseded (443c, 444c); the chain 432c to 434c to 444c is correct but the brief text of 432c still points at 434c S5a |
| Tests | n/a | `tests/project/test_ldw_household.py`, `tests/project/test_chambers.py` | in code, not instructed (test_chambers belongs to 445c) |

### 435c What carries the nine: the two reverse hypotheses
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Wealth-growth axis extended to about 6%; a fund-free cell with r equal to GDP growth; R to 0, 5, 10, 25, 50, 75% | PR 252 merged; "fund-free, the WDT alone covers the nine only by year 300" | `results/435c-carries-the-nine/report.md` lines 13 to 25: W 0.5 to 6, fund-free L 223 to 3,669% of GDP | matches |
| No model change unless S1 finds R needs one (then stop and ask) | author 2026-12-17 ruled the `raise` case | `levers.json` `line_anchor` has the value `raise`; `runner/line_anchor.py`; smoke `435c-line-anchor-raise.json`; `model-specs/line-anchor.md` section "`raise` (435c)" | differs (a model change was made under a Touches line that said none; the spec cites the author's word, the brief text does not) |
| Required growth from the identity reported beside every cell | stated | `cells.csv`, `coarse-cells.csv`; `tests/project/test_carries_the_nine.py` | matches |
| Replace the guru's rough figures (2.3, 4.2, 9.3, 17% growth) by the model's own | stated | report quotes the model's own | cannot tell (not compared figure by figure) |
| S5: trace the two unexplained cells | decisions line 65 | `435c-trace.yml`; `results/435c-carries-the-nine/s5-report.md` | matches |

### 436c The fund's size and the rule that limits it
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Every rule on the same paths, fund as a multiple of GDP, the asset base and the identity | PR 254 merged; "1,248 runs finished" | `results/436c-fund-rules/{inventory,report,tables}.md`, `runs.csv`; `tests/project/test_fund_rules.py`; workflow `436c-fund-rules.yml` | matches |
| Premise: the year-100 median is 4 to 16 times GDP at x 10 to 70 | stated in the brief | `report.md` line 9: at x 34 and 70 uncapped the fund is already at the identity, 2.2 to 4.1 x GDP; the report says the brief's "4 to 16 x" does not hold there | contradicts (the brief's premise and the report disagree; the report gives its reason; neither is superseded) |
| Levers `fund_cap_gdp`, `commit_basis`, `fund_size_rule`, release modes `replace`, `replace_safe`, `rebate` | stated | `levers.json` has `fund_cap_gdp`, `cap_release` (replace default), `commit_basis` off | matches |
| No model change, no default chosen | stated | none; `core/fund_gap.py` and `fund_cap_gap*` belong to 450c | matches |

### 437w The feasibility statement
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `results/437w-feasibility/{statement,claims-ledger,consistency}.md/csv` | PR 258 merged | the four files exist; the ledger has 54 rows; `check_ledger.py` | matches |
| Answers the forgiving-region question with conditions | "supported, with three conditions and one place where it does not hold" | `statement.md` line 7 | matches |
| Every claim in the ledger with a source and a base | stated | ledger columns include study, run id, pack, lien, seeds, confidence, file | matches (the ledger holds 54 claims; whether the statement has more claims was not counted) |
| No number is new | stated | not compared | cannot tell |
| Digest refreshed (the second refresh deferred at 414w) | stated | `results/findings-digest.md` "updated by 437w, 2026-12-18" | matches |

### 438c The model of record (open, hold)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `model-specs/model-book.md`; a reference check in one command; a tag | none (hold, waits for 417c, 418c audits and run 11) | `model-specs/model-book.md` does not exist; no reference-check tool | not in code (expected: the brief has not started) |
| Status says it waits for run 11 | run 11 merged 2026-12-20 | the 418c brief says "ready (run 11 merged)" | cannot tell (whether 438c's Needs line has cleared is the guru's) |

### 439r The coverage gaps
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `project/coverage-gaps.md`, one row per unmeasured item, with recommendation and effect size | reviewed twice by OpenAI (OA-20261218-01, -03); the author's rulings on the ten questions recorded | the file exists with the sections "The author's rulings on the ten questions (2026-12-18)", "Where each gap is now handled", "The gaps by headline", "Recommended sequence" | matches |
| Every item in `limitations.md` and every A or J ledger row appears once | stated | not counted | cannot tell |
| No code | stated | none | matches |

### 440c The route split as a range
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| A range on each of the four headlines across the register mix and four UK mixes | PR 255 merged; five statements approved, the register split stays | `results/440c-route-split/report.md` "The headlines as ranges"; `tests/project/test_route_split.py`; workflow `440c-route-split.yml` | matches |
| The register mix cell reproduces the base | stated | `report.md` line 3: run 50272352774, rerun of 50267378004 whose merge step refused a row count, "the parts' numbers are the same" | matches |
| No model change; the register not edited | stated | none | matches |
| Self-declaration shares swept | stated | `honest.csv` and the zone files | matches |

### 441c The death-phase timing sensitivity
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Six phases against 10, 15 and 30, on situations a and b, x 10 and 34, lien on | PR 259 merged | `results/140c-death-phases/` (block.csv, death-phases.md, checks, f1_phases_15) | matches |
| The six-phase cell reproduces run 10's base to the digit | stated | `death-phases-checks.md` (not read for the digit) | cannot tell |
| A verdict by a stated rule (range across counts within 1.5 times the seed range at the 10-phase cell) | "stands except the M1a swing" | `report.md` "Verdict by the rule" and item 9 "wrong in detail" | matches |
| Phase count already a setting, else a labelled switch | stated | `core/support.py` and `core/burden.py` read a phase count (`n_phase`); no new lever | matches |
| Later used: 443c's "DEATH-PHASE SPACING" smoothing window | n/a | `support.py` line 314 (443c, guru ruling G2) | in code, not instructed (a 443c ruling, not 441c) |

## S2 part 2: briefs 442-456

### 442c Run 11, the confirmation run
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| S1 change list with source and size for every input change | PR 271 merged | `results/442c-run11/change-list.md`, `design.md` | matches |
| Run 11 reproduces run 10 with the changes off | "base and p2 identical to run 10 in all 2,164 pairs" | `report.md` line 11: 2,164 pairs, 0 unpaired; line 20 "60 digit cells, then 2,044 base and 120 p2 cell-seeds: zero difference in every column"; `tests/project/test_run11.py` | matches |
| Each headline has run 10 against run 11 with an attribution | stated | `report.md`, `tables.md`, `measures.py` | matches |
| The chart series (R5): a tidy `series.csv.gz` of P10, P50 and P90 per year, schema-versioned manifest | added 2026-12-17 to 442c; "could not be built here (artifact host blocked)" | `results/442c-run11/export/manifest.json` exists; no `series.csv.gz` in the folder; moved to 466c (open) | superseded (466c) |
| No significant model change; bug fixes with a test each | stated | the folder holds a driver and exporters; no model file in the brief's PR | matches |
| Pace above 100 not defined | author ruling | design says paces 10, 30, 100 for R1 | matches |

### 443c The beneficiary envelope, part 1
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| rho (the retired share of the last three taxes) as a council parameter; the six stay retired | PR 256 merged | `levers.json` `retired_share` off (a number rho in [0,1] or a dict per tax); `core/replacement.py` (`retired`, `retired_cap`), `runner/fund_switches.py` | matches |
| Every model change a labelled switch with the default unchanged (the equalities exact) | stated | `lever_smoke/443c-retired-share-0-5.json`; `tests/model/model_v3/test_retired_share.py`, `test_retired_tax_switch.py`, `test_beneficiary_block.py` | matches |
| The four time measures of the block, labelled, not a pass mark | stated | `results/443c-beneficiary-envelope/definition.md`; `tests/project/test_beneficiary_envelope.py` | matches |
| rho = 1 reproduces 434c | stated | `test_retired_share.py` (not read for the 434c equality) | cannot tell |
| Cost plan for 444c | stated | `results/443c-beneficiary-envelope/` cost note and grid | matches |

### 444c The beneficiary envelope, part 2
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Viable region and the block's time measures with seeds and ranges | PR 260 merged | `results/443c-beneficiary-envelope/{grid,report,checks,sweep.py,run.py}` | matches |
| G12: headline block counts refunds; the refunds-floored block as a labelled variant; state the 3.82% with no relief | stated | `report.md` and `definition.md` (not read for the 3.82% sentence) | cannot tell |
| rho = 1 at base reproduces 443c's check; predictions scored | stated | `checks.md` | matches |
| 54 cell-seeds fail I1 and are labelled "two seeds" | stated | repaired by 449c; `.github/workflows/449c-i1-rerun.yml` reruns them | superseded (449c) |
| No model change | stated | none | matches |

### 445c Governing Council chambers
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| DR pool and TP bond measures with seeds and ranges; bond size, floor and b swept, no default | PR 257 merged | `results/445c-chambers/{design,predictions,report}.md`; `tests/project/test_chambers.py`; workflow `445c-chambers.yml` | matches |
| No model change | stated | none | matches |
| Predictions scored; unknowns named | stated | `report.md` (not re-read) | cannot tell |

### 446c Assessment windows
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| A lever for taxpayer-elected windows (1, 2, 3, 5, 7 years); off reproduces main byte for byte | PR 270 merged | `levers.json` `assessment_window` off; `core/window.py` (85 lines); smoke `446c-assessment-window-even-stagger-delta.json` and `-n5-sync-overlay-volatile.json`; `tests/model/model_v3/test_assessment_window.py` | matches |
| Premium (deferral charge, flexibility levy) and election mix are labelled switches with no default | stated | `window_deferral` off, `window_levy` off, `window_base` off, `window_stagger` off; `window_select` default `even` | differs (`window_select` has a non-off default `even`; it acts only when `assessment_window` is on, but the brief says the mix has no default) |
| Study folder `results/assessment-windows/` | stated | the folder is `results/446c-assessment-windows/` (renamed to start with the brief number) | superseded (the number-first naming rule of 2026-12-19) |
| Budget rows raised where a file passes its max, reported | stated | `window.py` row not found by name in `architecture.md` search | cannot tell |
| Liquidity and solvency kept apart; diagnostic in every table | stated | `report.md`, `definitions.md` | cannot tell |

### 447r Source confirmation, the reading batches
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| 16 batches of 166 register rows and 177 bibliography entries | retired 2026-12-19, no PR; the reader's notes on `inbox/openai` | `project/inbox/to-openai/source-read-batches/` holds B01 to B09, C01, R01 to R13, `index.csv`, `README.md` (R11 to R13 were added by later briefs) | differs (the folder holds more than 16 batch files because later rounds added R11 to R13; the batch count of the brief is the original) |
| New status `verified-by-reader`, never added into the hashed counts | stated | `research/source-check/ledger.csv` has 208 rows with it; `416r` report shows the groups apart | matches |
| Notes on `inbox/openai`, ingested through `project/inbox/index.md` | stated | `project/inbox/` has 55 files naming source-read | matches |

### 448c The nine taxes one by one
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Per-tax table; leave-one-tax-out and order-averaged (Shapley) decomposition; case A reproduces 444c | PR 261 merged | `results/260c-nine-taxes/{report,tables,design,predictions,assumptions}.md`, `run.py`, `tables.py`, `report_448c.md`; `tests/project/test_nine_taxes.py`; workflow `448c-nine-taxes.yml` | matches |
| No central incidence chosen; fallback labelled "fallback" | stated | `assumptions.md` | matches |
| Do not say a tax is the largest household burden | stated | `report.md` (not searched for the phrase) | cannot tell |
| No model change | stated | none | matches |
| Folder holds 448c files beside 217c files (`burden_217c.csv`, `t_217c.csv`) | n/a | the 217c files are an older study's | in code, not instructed (an earlier study's data shares the folder; friction 448c in `agent-code.md` says never overwrite) |

### 449c The lien-netting invariant failure at flat rates
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Find and fix why I1 fails at a flat rate of about 0.3 or more with the lien on | PR 262 merged | `core/` unchanged in the file list; `runner/arm.py` and `tests/model/model_v3/test_i1_units_rounding.py` state "I1 allows the rounding of a wiped line's huge units and nothing more" (units of 1e8 to 1e13 left by a rescale near zero) | differs (the fix is a rounding allowance on I1 for a wiped line, not a change to the lien; the brief asked for a root cause and a fix of the failure) |
| The 54 failing cell-seeds rerun | stated | `.github/workflows/449c-i1-rerun.yml` | matches (the run's outcome was not read) |

### 450c The fund cap that follows the residual replacement gap
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Lever `fund_cap_gap` with `fund_cap_margin` 0 to 1.0, `fund_cap_p` (`r_minus_g` or `r`), `fund_cap_k` 1, 3, 5 | PR 267 merged | `levers.json` `fund_cap_gap` off; `fund_cap_margin`, `fund_cap_p`, `fund_cap_k` off; `core/fund_gap.py`; smoke `450c-fund-cap-gap-margin-0.5-k-3.json` | matches |
| Off reproduces main to the digit (162 fields, 0 differ); margin 0 holds the fund at F* on the toy path | stated | `tests/model/model_v3/test_fund_gap.py` (header: refuses bad values, off changes nothing, margin 0 holds); the 162-field check lives in the study | matches |
| `fund_cap_gap_from`, `fund_cap_gap_ahead` | not in the brief | both exist (off); 456c added them | in code, not instructed (456c) |
| Verdict: the gap cap fails the promise on 99.8 to 100% of paths; not in the base and not a run 11 arm | stated | `results/450c-fund-gap-cap/report.md` line 7: all four margins 100.0% (99.9 to 100.0) breach by 300 | matches |

### 451c Rename the results folders (open, hold)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Every `results/` folder starts with its brief number; `git grep` for an old name finds nothing | none (hold, waits for 472c) | `results/` still holds about 100 topic-named folders (`architecture`, `chambers`, `feasibility`, ...) beside `442c-run11`, `446c-assessment-windows`, `450c-fund-gap-cap`, `456c-gate-break-even`, `416r-source-check` | not in code (expected: the brief has not started) |

### 452r, 453r, 454r, 455r Source confirmation, the remainder (1 to 3) and the second round
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| 452r: the reader's re-reads (R10, B08, file checks) scored by agent 5 before they count | applied by 453r (PR 265) | `project/tools/source_check_notes.py`; `tests/project/test_source_check_note_header.py` | matches |
| 453r: finish the ledger work needing no author judgement; never promote a reader's quote | PR 265 merged | `project/tools/source_check_453.py`, `source_check_unify.py`; `tests/project/test_source_check.py`; ledger `derived-verified` 98 | matches |
| 454r: the author's rulings and files | "23 rulings and two answers (W1a, W1b)" | `results/416r-source-check/rulings-454r.md` | matches |
| 455r: reader's re-reads and proposed corrected bibliography entries | PR 266 merged | `results/416r-source-check/bib-corrections-455r.md`; `source_check_458.py`; `tests/project/test_source_check_unify_455.py` | matches |
| Header rule widened (a reading-brief number, a to-openai file or a `supersedes` id) | stated | `test_source_check_note_header.py` | matches |
| Counts of rulings applied | 454r 23 rulings | not counted against the ledger | cannot tell |

### 456c The gate steered by the break-even fund, and a late cap
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| `gate_basis` break_even with `gate_cover` c and window `gate_k`; off by default | PR 268 merged | `levers.json` `gate_basis`, `gate_cover`, `gate_k` all off; `core/architecture.py`, `core/fund_gap.py`; smoke `456c-gate-break-even-cover-1.33.json`; `tests/model/model_v3/test_gate_break_even.py` | matches |
| The late cap (G2): `fund_cap_gap_from` and `fund_cap_gap_ahead` | stated | both exist in `levers.json` (off) and in `fund_gap.py` | matches |
| Verdict for run 11: no arm beats the plain gate; G1 dropped; G2 fails by year 300 and in situation b by year 100 | stated | `results/456c-gate-break-even/verdict.md`; reference cell breach 0.6 to 0.8% by year 100, 35.4 to 37.4% by year 300 | matches |
| Guru additions (a) floor plus margin after the nine and (b) later reinstatement | stated | `verdict.md` bullets: F* positive on 40.3% of finished paths in a at x 34; 98.0% of releasing paths have a council reversal after the cap starts | matches |
| G1 and G2 levers remain in the code though G1 was dropped | n/a | `gate_basis` and `fund_cap_gap_from` stay in `levers.json` | in code, not instructed (the dropped arm's lever is kept; `parked-levers.md` was not checked for a row) |

## S2 part 3: briefs 457-466

### 457r Source confirmation, the remainder: the files only the author can supply (open, ready)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| The list is the 74 rows of the report's section 11 | "ready; the author, when convenient" | `ledger.csv` has 74 rows `not-checked`; `results/416r-source-check/report.md` section 11 "462r: R12 ingested; routes refreshed" | matches |
| The author supplies files; nothing built yet | none | `classification-458r.csv` routes 46 rows to 457r (before 462r moved some) | cannot tell (the 46 rows of 458r and the 74 of 462r are different counts of the same route; the brief states 74) |

### 458r The agent's classification of each open row
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Classify all 364 open rows; label retrieval failures; split bibliography identity from claim fit | PR 269 merged | `results/416r-source-check/classification-458r.csv` has 364 rows, columns include `retrieval_label`; `bib-identity-fit-458r.csv`; report section 10; `tests/project/test_source_check_458.py` | matches |
| Routes: 459r 67, 460r 51, 457r 46, 454r 23, agent-held 71, none 106 | stated | counted from the csv: the same six routes with those counts | matches |

### 459r The third reader pass
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Reader notes R12-A, -B, -C and the R12-A correction | OA-20261220-08 to -11, ingested by 462r | `project/inbox/from-openai/OA-20261220-08-...-r12-a.md`, `-09-`, `-10-`, `-11-` exist on main | matches |

### 460r Applying the rulings (open, ready)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Make every change the rulings call for through the project workflow; report the exact result | none yet (ready, agent 5) | the apply table `apply-without-author-458r.csv` has 30 rows (22 from 458r plus 8 identifier corrections from 462r); `bib-corrections-462r.csv` and `.md`; `source_check_462.py` | not in code (the apply has not been made; the inputs are prepared) |
| The second pass reads R13 | stated in the brief | `OA-20261220-16-source-read-r13.md` is on main; the ledger still shows reader 208 (R13 not ingested) | not in code (expected: R13 ingest waits for 460r) |

### 461c Run 12, the conformed-sources run (open, hold)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Repeat run 11 with every ruling's input applied; run 11 against run 12 with attribution per input | none (hold, agent 5 after 460r and 451c) | no `results/461c-*`, no workflow | not in code (expected: not started) |

### 462r Ingest the third reader round (R12)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Write R12 into the ledger as R11 was; refresh routes | PR 272 merged; ledger counts hashed 323, reader 208, derived 98, judgement 85, mismatch 180, unreachable 2, not found 20, not checked 74 | `ledger.csv` counts equal those figures exactly; `classification-462r.csv` has 361 rows | matches |
| The ledger and the apply table keep CRLF endings | the guru restored CRLF on the branch | `ledger.csv` has 991 carriage returns on 991 lines; the apply table 31 on 31 | matches |
| Of the 67 rows of route 459r: 8 identifier corrections, 21 confirmed, 3 settled, 7 public pages (465r), 28 need an author file (457r) | stated | not recounted | cannot tell |

### 463c The chart generator (open, hold)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| A chart spec per figure, vector SVG and PDF plus interactive HTML from one spec, house style | none (hold, Needs 451c and 466c) | no generator, no spec folder, no workflow | not in code (expected) |

### 464c The 3D explorer (open, hold)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| Interactive 3D chart with interchangeable axes; S1 is a design with the author | none (hold, agent 4) | no code | not in code (expected) |

### 465r The fourth reader pass (seven public pages)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| One reader note settles the seven public-page rows or reports the error | note OA-20261220-16 delivered: 2 found, 2 not found, 1 ambiguous, 1 found without the wanted value, 1 record | `project/inbox/from-openai/OA-20261220-16-source-read-r13.md` is on main | matches |
| The result goes into the ledger the way R12 did | stated in the brief | the ledger has not changed since 462r; `460r` says R13 is read in its second pass | not in code (deferred to 460r by the brief's own words) |

### 466c Run 11, the chart series and the cumulative burden statistic (open, ready)
| Instruction | Reported | Code side | Status |
|---|---|---|---|
| R5: an Actions job downloads the six artifacts and runs `export.py --series`; commit `series.csv.gz` if under 25 MB | none (ready, agent 2, Manual) | `results/442c-run11/export.py` line 159 has the `--series` option; the export folder holds `cells.csv.gz`, `manifest.json`, `r1.csv.gz` and no `series.csv.gz`; no `466c` workflow | not in code (expected: not started; the option it needs already exists) |
| Block headline and the optional cumulative burden statistic | none | none | not in code (expected) |

### 417c, 418c
Listed, not audited. 471c is this brief.

## Summary (S2)

241 rows over the 67 briefs of the range 400 to 466 (65 audited; 417c and 418c listed, not audited; 471c is not in the range). Counts by status:

| Status | Rows |
|---|---|
| matches | 158 |
| not in code | 11 |
| in code, not instructed | 7 |
| differs | 18 |
| superseded | 11 |
| contradicts | 2 |
| cannot tell | 34 |
| total | 241 |

### Every `contradicts` row

- **413c**: The base sizes (40 and 81 UK GDPs). 413c's "asset base" and the later reading of the same numbers disagree; 422r closed on the OpenAI note, the lever note still prints the 40 and 81 readings
- **436c**: Premise: the year-100 median is 4 to 16 times GDP at x 10 to 70. the brief's premise and the report disagree; the report gives its reason; neither is superseded

### Every `differs` row

- **401c**: r_eff = r_floor + (r - r_floor)/(1 + (L/M)^q); M, r_floor and q are the parameters (brief names M, r_floor, q). names only; the formula's parameters exist under other names
- **401c**: Report reads each cell against the fixed return; no M chosen. reported number is not reproducible at main; explained by 423c, so covered by the chain only as a note, listed for the author
- **403c**: Re-label P10 and P11 as a diagnostic, not a verdict; add the three axes as the failure measures. P10 not re-labelled in `metrics.md`; the brief asked for both
- **403c**: Touches `model-specs/metrics.json`. path only
- **404c**: Neutral check: failure axes against 389c S2. stored older counts disagree with main's base; known, decisions line 136
- **406w**: Read line names `project/agents/agent-write.md`. brief path wrong; no effect
- **412c**: Brief names the instrument as part of the 399c menu. shape: its own lever, not a menu entry
- **413c**: Parameters `fund_base_growth`, `fund_base_elasticity`. names only
- **419c**: Components sum to totals within 1e-8. the gate was redefined during the run; the report says so
- **420c**: `core/waterfall.py` at least 40 lines under its old row (old row 375, so 335 or less); lower the row in `architecture.md`. 349 is 14 lines above 335; later lever briefs 426c to 456c added lines; none names raising it; the row 350 is not exceeded
- **422r**: Replace 413c's web reads with sourced ones. lever note not updated
- **423c**: Suspects listed in order (404c, 392c, 399c, 396c, 407c). the brief's suspect list missed the real cause; the brief says "the neutral counts have not moved since 389c", but 401c was rebased onto a main that already had 389c
- **426c**: `fund_size_confidence`, `fund_size_horizon` (confidence and horizon of the stress). names only
- **431c**: `waterfall.py` stays within its row. growth after 431c
- **435c**: No model change unless S1 finds R needs one (then stop and ask). a model change was made under a Touches line that said none; the spec cites the author's word, the brief text does not
- **446c**: Premium (deferral charge, flexibility levy) and election mix are labelled switches with no default. `window_select` has a non-off default `even`; it acts only when `assessment_window` is on, but the brief says the mix has no default
- **447r**: 16 batches of 166 register rows and 177 bibliography entries. the folder holds more than 16 batch files because later rounds added R11 to R13; the batch count of the brief is the original
- **449c**: Find and fix why I1 fails at a flat rate of about 0.3 or more with the lien on. the fix is a rounding allowance on I1 for a wiped line, not a change to the lien; the brief asked for a root cause and a fix of the failure

### Every `in code, not instructed` row

- **410c**: No free scalar beyond the paydown share. two sourced inputs of the one mechanism; the note cites JST R6
- **411c**: `with_retirement` with `effect_debt_pct`.
- **434c**: Tests. test_chambers belongs to 445c
- **441c**: Later used: 443c's "DEATH-PHASE SPACING" smoothing window. a 443c ruling, not 441c
- **448c**: Folder holds 448c files beside 217c files (`burden_217c.csv`, `t_217c.csv`). an earlier study's data shares the folder; friction 448c in `agent-code.md` says never overwrite
- **450c**: `fund_cap_gap_from`, `fund_cap_gap_ahead`. 456c
- **456c**: G1 and G2 levers remain in the code though G1 was dropped. the dropped arm's lever is kept; `parked-levers.md` was not checked for a row

### Every `not in code` row (all are open or held briefs that have not started, except 422r)

- **422r**: Two tables (the asset base; the return against size z), each number with source and grade, in `results/fund-return-evidence/`. the closure ruling replaced the folder; the answer is the OpenAI note, which sits on `inbox/openai`
- **438c**: `model-specs/model-book.md`; a reference check in one command; a tag. expected: the brief has not started
- **451c**: Every `results/` folder starts with its brief number; `git grep` for an old name finds nothing. expected: the brief has not started
- **460r**: Make every change the rulings call for through the project workflow; report the exact result. the apply has not been made; the inputs are prepared
- **460r**: The second pass reads R13. expected: R13 ingest waits for 460r
- **461c**: Repeat run 11 with every ruling's input applied; run 11 against run 12 with attribution per input. expected: not started
- **463c**: A chart spec per figure, vector SVG and PDF plus interactive HTML from one spec, house style. expected
- **464c**: Interactive 3D chart with interchangeable axes; S1 is a design with the author. expected
- **465r**: The result goes into the ledger the way R12 did. deferred to 460r by the brief's own words
- **466c**: R5: an Actions job downloads the six artifacts and runs `export.py --series`; commit `series.csv.gz` if under 25 MB. expected: not started; the option it needs already exists
- **466c**: Block headline and the optional cumulative burden statistic. expected

### Dead and orphan items in the range

- Ten levers that no brief names by their own key (from the chain): `debt_real_rate_pct`, `debt_stock_gdp_pct` (410c), `fund_base_elasticity`, `fund_base_growth` (413c), `fund_size_confidence`, `fund_size_horizon` (426c), `return_size_base`, `return_size_floor`, `return_size_q` (401c, 413c) and `pack_mappings.parts_tol`. All are read by code and tests; the first nine belong to a lever family whose brief describes the concept under another name (`M`, `r_floor`, `q`, the paydown rate and stock). `parts_tol` has no family brief in this range.
- Dead keys: none found in the range. `schedule_family` and `threshold_basis` were removed by 427c (confirmed absent from `levers.json`).
- Levers kept after the arm they served was dropped: `gate_basis` with `gate_cover` and `gate_k` (456c G1, dropped), `fund_cap_gap_from` and `fund_cap_gap_ahead` (456c G2). Neither the brief nor `project/parked-levers.md` says whether they stay (not checked for a row).
- Briefs whose changes no code reads: 406w, 414w, 437w, 439r (documents), the study-only briefs 400c, 403c (printers), 405c, 408c, 419c, 421c, 423c, 429c, 430c, 434c, 435c (one lever value), 436c, 440c, 441c, 444c, 445c, 448c: by design, they hold results and drivers, not model code. No brief was found whose model change is unread by the code in the rows above; the check was by lever and named file, not by every changed line.

### What the numbers do not show

- 34 rows are `cannot tell`: mostly a reported number or a claim inside a stored report that was not recomputed (the depth note at the top). These are not findings; they are the rows the guru spot check should weigh first.
- The reported side for a retired brief is `decisions.md` and the stored report, because the progress files of retired briefs are gone. A claim made only in a deleted progress file was not seen.
- 417c and 418c audit the audit; 471c is this brief.
- The `differs` rows that are path or name only (401c, 403c path, 406w, 413c names, 426c names, 446c folder) are low weight; the ones to read first are the two `contradicts` rows (413c and 436c, both about the size of the fund against the asset base) and 420c, 449c, 435c, 446c.

### For the guru

Spot-check 10 rows against the code: suggested rows are the 420c waterfall length, the 403c P10 label, the 413c base sizes, the 435c `raise` value, the 446c `window_select` default, the 449c fix, the 436c premise, the 462r line endings, the 416r ledger counts and the 427c removal of `schedule_family`.
