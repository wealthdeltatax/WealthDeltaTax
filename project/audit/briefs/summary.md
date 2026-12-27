# 418c S3: summary of the brief audit

Written by code (agent 6), 2026-12-21, from the five findings files at main (parts A to E: briefs 467c to 471c) and the supersession chain (`chain.md`, PR 273). Nothing here says which side is right; the author judges every row. No brief and no code was changed. Row links are `file:line` in `project/audit/briefs/`.

**How this file is organised.** Counts, then coverage, then the S3 corrections to the parts, then the patterns, then every row that is not `matches` and not `superseded`: the rows that need a judgement are listed here in full; the low-weight `differs` rows (stale status lines, renamed paths, grown line budgets, reported deviations) are in `summary-low-weight.md`; the 741 `cannot tell` rows are indexed in `cannot-tell.md`.

## Counts

| Status | 001-099 | 100-199 | 200-299 | 300-399 | 400-466 | Total |
|---|---|---|---|---|---|---|
| matches | 127 | 106 | 143 | 110 | 158 | 644 |
| not in code | 38 | 37 | 0 | 1 | 11 | 87 |
| in code, not instructed | 0 | 0 | 6 | 3 | 7 | 16 |
| differs | 92 | 103 | 31 | 10 | 18 | 254 |
| superseded | 56 | 35 | 24 | 8 | 11 | 134 |
| contradicts | 0 | 0 | 0 | 0 | 2 | 2 |
| cannot tell | 328 | 281 | 68 | 30 | 34 | 741 |
| **rows** | **641** | **562** | **272** | **162** | **241** | **1878** |

Each part's own count table equals the count of its table rows (checked by script).

## Coverage

460 briefs sit in `done/` and `open/` at main. 439 have rows under their own heading. The other 21 are:

- 322r to 332r: one shared table of 12 rows (part D, "eleven notes share one table"), attributed here to 322r; 452r to 455r: one shared table in part E, attributed to 452r. Covered.
- 417c and 418c (open): the audits of the audit; listed in part E, not audited. **Gap against the acceptance criterion** ("every brief in `done/` and `open/` has rows"): the author decides whether 417c and 418c need rows.
- 467c to 471c (the part briefs, now retired): the audit itself; not rowed. 472c (open) was written after the parts began.

## Corrections to the parts, found while summing (S3 checks)

1. **`test_legacy_digest` is not missing.** 27 rows in part B (`not in code`, "no def of test_legacy_digest", briefs 114c to 154c) are false negatives: the part searched for a function of that name. The file `tests/model/model_v3/test_legacy_digest.py` exists; its functions are `test_the_legacy_digest_equals_the_fixture` and `test_the_digest_is_byte_equal_in_the_same_process_and_in_a_fresh_one`; the fixture is `fixtures/legacy_digest.json`. Read these 27 rows as `matches` for the test criterion. They are left in the counts above as the part wrote them.
2. **Stale Status lines.** 86 `differs` rows in parts A and B say a `done/` brief kept a `ready` Status line. The guru corrected 117 such lines on 2026-12-21 (`92231974`). At main, 86 of the 86 rows belong to a brief whose Status now reads as finished; 0 do not. Part C lists 19 more stale lines in its summary text (279c to 299c) and part D none; not rowed, so not in the counts.
3. **The chain was re-walked only for levers, not for rules.** A lever name is the key; a rule changed under another name or in a spec is not found by the chain. Parts name the later brief where they found one (`superseded`); 11 + 8 + 24 + 35 + 56 = 134 rows carry it.

## Patterns

| Pattern | Rows | Meaning |
|---|---|---|
| Stale Status line on a `done/` brief | 86 | mostly fixed on main (above) |
| Path moved by the 2026-11-17 restructure | 18 | the named file exists at a new path; no code difference |
| Line budget grew after the brief merged | 6 | the report was true at merge; later briefs grew the file (`core/waterfall.py` 349 lines, `runner/runner.py` 600 against 360 are the large ones) |
| Change report admits a deviation | 83 | the brief was changed on purpose and the report says so; the row records it, not a defect |
| Other `differs` | 61 | listed in full below |
| `not in code` | 87 | 75 are paths and test names in parts A and B (paths removed by the restructure, 27 of them the false `test_legacy_digest` negatives); 11 are mostly open briefs not started, and 422r (part E); one is a trace a change report says was not run (361c) |
| `in code, not instructed` | 16 | levers or tests a later brief added, listed below |
| `contradicts` | 2 | both in part E, listed first below |

## Every row that needs a judgement

### `contradicts`

Two briefs, or a brief and the code, disagree and neither is superseded.

| Brief | Row | What differs | Source |
|---|---|---|---|
| 413c | The base sizes (40 and 81 UK GDPs) | 422r and `decisions.md` (2026-12-15) say these look like global equity and equity plus bonds, not UK; the UK household total is about 3.7 GDPs | `findings-400-466.md:130` |
| 436c | Premise: the year-100 median is 4 to 16 times GDP at x 10 to 70 | `report.md` line 9: at x 34 and 70 uncapped the fund is already at the identity, 2.2 to 4.1 x GDP; the report says the brief's "4 to 16 x" does not hold there | `findings-400-466.md:313` |

### `differs` (other)

Excludes the four patterns above. Part A, B and C rows are as those parts worded them.

| Brief | Row | What differs | Source |
|---|---|---|---|
| 006c | No tracked `.bak`, `SS` or `_backups` path remains under `model/` or `model_new_2/`. | present: model/; absent: model_new_2/ | `findings-001-099.md:79` |
| 006c | `model/` and `model_new_2/` core imports still resolve. | present: model/; absent: model_new_2/ | `findings-001-099.md:81` |
| 212c | One place in the repo names the baseline for current `main`, README and `how-to-run.md` | `results/181c-final-run/README.md` line 3 still names run2 `2026-11-29-run2` (203c, `66b851b2`) as the baseline for current `main`, and notes that no record there is the first official run | `findings-200-299.md:100` |
| 218r | A note `project/inbox/from-openai/OA-<date>-<nn>-operating-cost.md` (on the inbox/openai branch, not main) | `archive/project/inbox/from-openai/OA-20261130-09-operating-cost.md` is on main | `findings-200-299.md:141` |
| 225c | `AGENTS.md` Tests rule 4 names it in the list of big runs | `AGENTS.md` rule 4 lists `convergence-test`, `smoke`, `acceptance-run`, `full-run`; the speed or timing job is not named in that list | `findings-200-299.md:196` |
| 242c | Glossary terms added | `results/230c-dashboard/glossary.json` has 23 entries now (brief 282c reported 159) | `findings-200-299.md:308` |
| 250c | Size today | `.git` is 343 MB today | `findings-200-299.md:363` |
| 275c | Run name rule applies to every workflow | `model-checks.yml:2` `run-name` begins with `${{ inputs.by \\|\\| 'code' }}`, not a brief number (it belongs to no brief) | `findings-200-299.md:527` |
| 279c | Status line | the status line was not updated at retirement; `decisions.md:1451` says retired | `findings-200-299.md:558` |
| 279c | Fits in `arm.py`'s 330 lines | `arm.py` is 350 lines | `findings-200-299.md:559` |
| 280c | Kernel at 619 of 620 lines | `kernel.py` is 635 lines | `findings-200-299.md:566` |
| 280c | Status line | decisions 2026-12-06 says merged | `findings-200-299.md:567` |
| 281c | Status line | decisions 2026-12-05 hand it to agent 2; no retirement entry found in the lines grepped | `findings-200-299.md:577` |
| 282c | Status line |  | `findings-200-299.md:583` |
| 283r | Status line |  | `findings-200-299.md:589` |
| 284c | Status line | decisions 2026-12-06 and 285c depend on it | `findings-200-299.md:597` |
| 285c | Status line |  | `findings-200-299.md:605` |
| 286c | Status line |  | `findings-200-299.md:611` |
| 287c | Status line |  | `findings-200-299.md:619` |
| 289r | Status line |  | `findings-200-299.md:633` |
| 290c | Status line |  | `findings-200-299.md:639` |
| 291c | Agents write no read workflow; 13 hand-copied ones exist | 19 `<slug>-read.yml` files exist (all last changed 2026-12-14); `dust-trace-read.yml`, `headline-cases-read.yml` and `welfare-risk-swap-read.yml` are among them | `findings-200-299.md:645` |
| 291c | Status line |  | `findings-200-299.md:646` |
| 292c | `run_accept` defaults to false | `tests/project/tools/test_docs_only.py:209` tests both `run_acceptance` and `run_accept`; `model-checks.yml:27` input is `run_acceptance` | `findings-200-299.md:652` |
| 292c | Brief names `project/briefs/open/288c-*.md` | the file is in `done/` | `findings-200-299.md:654` |
| 292c | Status line |  | `findings-200-299.md:655` |
| 293c | 284c's one-rate rule replaced by the tranche structure | the lever `corporate_levy` still lists `constant` as default and `credited` | `findings-200-299.md:663` |
| 293c | Status line |  | `findings-200-299.md:664` |
| 294c | Status line |  | `findings-200-299.md:671` |
| 295c | Status line |  | `findings-200-299.md:678` |
| 296c | Status line |  | `findings-200-299.md:685` |
| 298c | Status line |  | `findings-200-299.md:692` |
| 299c | Status line |  | `findings-200-299.md:699` |
| 307c | Explain the jump between x 16.6 and 16.94 at K 0, situation a, 3,000 paths | `results/307c-pace-rule-anomalies/report.md:9` (intended behaviour, a rounding step of one-at-a-time); `:17` "the step is at x = 100/6, not between 16.6 and 16.94" | `findings-300-399.md:61` |
| 311c | Default of every effect lever is 0 | `effect_asset_pass` 0.5, `effect_capital_share` 0.4, `effect_ramp_years` 20 | `findings-300-399.md:86` |
| 351c | The folder `results/351c-fund-checks/` has a report | the folder holds only `run.py` (the report is in `results/343c-code-review/`) | `findings-300-399.md:274` |
| 370c | `acceptance.md` | `tests/model/model_v3/acceptance.md` does not exist; `model-specs/acceptance.md` does (`accept.sh:2` refers to "acceptance.md section 1") | `findings-300-399.md:385` |
| 373c | Screenshots | `results/230c-dashboard/screenshots/` does not exist | `findings-300-399.md:404` |
| 380c | Make the flow means order-independent with `fsum` | `results/292c-headline/run.py:198` computes totals as exact Python integers (units of 2^-80); `:784` uses them; no `fsum` in `results/292c-headline/`, `out/` or `runner/` | `findings-300-399.md:446` |
| 381c | A failure-share column for each ribbon row | `results/292c-headline/run.py:452,460` (`SHARE_COLUMNS` appended after x and levy, 381c); `out/final_run.py:28` `ribbons.csv` columns list the quantiles and `label` only | `findings-300-399.md:453` |
| 392c | Run 9: the full suite; records under `results/181c-final-run/` (new) | `results/181c-final-run/` holds runs 2 to 8 and `2026-12-12-selected-bracket`; no run 9 folder; the study files are `results/292c-headline/run9-report.md`, `run9-grid-proposal.md`, `run9-predictions.md`, `run9-s2-plan.md`, `arms9.py`; work… | `findings-300-399.md:515` |
| 394c | Tests under `tests/project/` | `tests/model/data/test_parameter_provenance.py` (the test found is under `tests/model/data/`) | `findings-300-399.md:528` |
| 395r | "No repo file" | the notes are on main in `project/inbox/from-openai/` | `findings-300-399.md:536` |
| 401c | r_eff = r_floor + (r - r_floor)/(1 + (L/M)^q); M, r_floor and q are the parameters (brief names M, r_floor, q) | levers are `return_size_base`, `return_size_floor`, `return_size_q` (default off); no brief names these keys (chain: orphan candidates) | `findings-400-466.md:26` |
| 401c | Report reads each cell against the fixed return; no M chosen | 423c found 15.8% is an old-pack number (the branch was rebased onto main after 389c and not rerun); 413c's 15.1% is main's | `findings-400-466.md:29` |
| 403c | Re-label P10 and P11 as a diagnostic, not a verdict; add the three axes as the failure measures | `model-specs/metrics.md` P11 line says "A diagnostic, not a verdict"; the P10 line does not contain the word; P15 to P17 are the three axes | `findings-400-466.md:41` |
| 403c | Touches `model-specs/metrics.json` | that path does not exist; the file is `data/input-register/metrics.json` | `findings-400-466.md:43` |
| 404c | Neutral check: failure axes against 389c S2 | the stored 268c counts (236 and 2, 193 and 0) are the pre-389c base; studies that check 236/193 fail unless `--no-expect-reproduction` | `findings-400-466.md:51` |
| 406w | Read line names `project/agents/agent-write.md` | file is `agent-writing.md` | `findings-400-466.md:66` |
| 412c | Brief names the instrument as part of the 399c menu | a separate lever `levy_top_up`, not a key of `rate_control` (399c) | `findings-400-466.md:120` |
| 413c | Parameters `fund_base_growth`, `fund_base_elasticity` | both exist (off); no brief names them by key (chain: orphan candidates; 413c names the concepts) | `findings-400-466.md:127` |
| 419c | Components sum to totals within 1e-8 | `run.py` line 122 to 123: the gate is 1e-8 on `resid_rel_max` and on year-100 residual in % of GDP | `findings-400-466.md:165` |
| 420c | `core/waterfall.py` at least 40 lines under its old row (old row 375, so 335 or less); lower the row in `architecture.md` | `core/waterfall.py` is 349 lines; `architecture.md` line 212 row reads 350 | `findings-400-466.md:174` |
| 422r | Replace 413c's web reads with sourced ones | `levers.json` `fund_base_gdp_note` still prints 40, 81 and 145 as "2025 readings" | `findings-400-466.md:188` |
| 423c | Suspects listed in order (404c, 392c, 399c, 396c, 407c) | the cause was none of them: it is 389c, which the brief's list did not name | `findings-400-466.md:196` |
| 426c | `fund_size_confidence`, `fund_size_horizon` (confidence and horizon of the stress) | exist (off); no brief names the keys (chain: orphan candidates) | `findings-400-466.md:222` |
| 431c | `waterfall.py` stays within its row | 349 lines now (see 420c) | `findings-400-466.md:272` |
| 435c | No model change unless S1 finds R needs one (then stop and ask) | `levers.json` `line_anchor` has the value `raise`; `runner/line_anchor.py`; smoke `435c-line-anchor-raise.json`; `model-specs/line-anchor.md` section "`raise` (435c)" | `findings-400-466.md:304` |
| 446c | Premium (deferral charge, flexibility levy) and election mix are labelled switches with no default | `window_deferral` off, `window_levy` off, `window_base` off, `window_stagger` off; `window_select` default `even` | `findings-400-466.md:397` |
| 447r | 16 batches of 166 register rows and 177 bibliography entries | `project/inbox/to-openai/source-read-batches/` holds B01 to B09, C01, R01 to R13, `index.csv`, `README.md` (R11 to R13 were added by later briefs) | `findings-400-466.md:405` |
| 449c | Find and fix why I1 fails at a flat rate of about 0.3 or more with the lien on | `core/` unchanged in the file list; `runner/arm.py` and `tests/model/model_v3/test_i1_units_rounding.py` state "I1 allows the rounding of a wiped line's huge units and nothing more" (units of 1e8 to 1e13 left by a rescale near ze… | `findings-400-466.md:421` |

### `in code, not instructed`

| Brief | Row | What differs | Source |
|---|---|---|---|
| 200c | (not asked) the batched walk is used only up to 150 paths, the phase loop above | `core/revenue.py:60` | `findings-200-299.md:14` |
| 208c | (not asked) pace `pounds` and `share`, carry, the sequential phase rule with theta | `core/replacement.py:15-21` | `findings-200-299.md:72` |
| 237c | Extra cases (`g0.3`, `g0.7`, `g1.6`, `match10`, `match25`, `yield10`, `yield25`, `high_fundmoves`) | files in `results/237c-wealth-growth/` | `findings-200-299.md:270` |
| 238c | Extra cap multiple 0.5 | `results/238c-commitment-brake/report.md:11` ("Cap at 0.5 l A, an extra beyond the brief") | `findings-200-299.md:279` |
| 254c | `corrected.py` and variants | `corrected.py`, `corrected_high.json`, `corrected_low.json`, `corrected_uniform.json` | `findings-200-299.md:391` |
| 298c | Legacy arm | `core/burden.py:93-94` raises `NotImplementedError` for a descending path in the legacy arm | `findings-200-299.md:691` |
| 317c | `controlled` path | `core/threshold.py:26` | `findings-300-399.md:122` |
| 336c | `cap_release` | `levers.json:12` `cap_release: replace` | `findings-300-399.md:187` |
| 356c | Tranche pace map | `pace_map_tranche.csv`, `pace_map_tranche.py`, `pace-map-tranche.md` | `findings-300-399.md:304` |
| 410c | No free scalar beyond the paydown share | two further levers exist: `debt_real_rate_pct` 1.75 and `debt_stock_gdp_pct` 85.2 (chain: no brief names them by key) | `findings-400-466.md:98` |
| 411c | `with_retirement` with `effect_debt_pct` | `levy.py` line 36 raises | `findings-400-466.md:110` |
| 434c | Tests | `tests/project/test_ldw_household.py`, `tests/project/test_chambers.py` | `findings-400-466.md:298` |
| 441c | Later used: 443c's "DEATH-PHASE SPACING" smoothing window | `support.py` line 314 (443c, guru ruling G2) | `findings-400-466.md:354` |
| 448c | Folder holds 448c files beside 217c files (`burden_217c.csv`, `t_217c.csv`) | the 217c files are an older study's | `findings-400-466.md:416` |
| 450c | `fund_cap_gap_from`, `fund_cap_gap_ahead` | both exist (off); 456c added them | `findings-400-466.md:429` |
| 456c | G1 and G2 levers remain in the code though G1 was dropped | `gate_basis` and `fund_cap_gap_from` stay in `levers.json` | `findings-400-466.md:454` |

### `not in code`

Without the 27 `test_legacy_digest` rows. Rows of parts A and B that name paths ("N named paths: ... missing") are the restructure and later deletions; the part says which paths.

| Brief | Row | What differs | Source |
|---|---|---|---|
| 002g | 21 paths | 21 named paths: 15 missing, 3 moved?, 2 moved, 1 exists. Absent e.g. Tools/*.skill, claude/skills/, docs/ | `findings-001-099.md:37` |
| 004s | 5 paths | 5 named paths: 4 moved, 1 missing. Absent e.g. wdt-site/ | `findings-001-099.md:58` |
| 005g | 10 paths | 10 named paths: 7 missing, 2 moved, 1 moved?. Absent e.g. Tools/, Tools/*.skill, Tools/SS/ | `findings-001-099.md:69` |
| 006c | 30 paths | 30 named paths: 28 missing, 1 moved?, 1 exists. Absent e.g. --include=*.py, 5_3_VAL_tables.py, 5_4_VAL_charts.py | `findings-001-099.md:83` |
| 008g | No `(1)` suffix remains in a tracked filename, and no file directly under `docs/` has a space in its name. Spaces remain in `Rates Data/` (folder), `… | absent: docs/, Data/, Research/ | `findings-001-099.md:101` |
| 008g | 16 paths | 16 named paths: 9 moved, 7 missing. Absent e.g. Codes.md, Data/, Tools/ | `findings-001-099.md:104` |
| 010s | `/model/wdt_core.py` and `/model/WDT_Params.toml` are still published. | absent: /model/wdt_core.py, /model/WDT_Params.toml | `findings-001-099.md:130` |
| 010s | 29 paths | 29 named paths: 16 missing, 10 moved, 3 exists. Absent e.g. /model/, /model/WDT_Params.toml, /model/wdt_core.py | `findings-001-099.md:131` |
| 029s | 17 paths | 17 named paths: 8 moved, 7 missing, 2 moved?. Absent e.g. /draft/<id>.html, /fisc.html, model_v1/ | `findings-001-099.md:399` |
| 030c | 14 paths | 14 named paths: 10 moved, 4 missing. Absent e.g. docs/model-v3/, site/, source/ | `findings-001-099.md:413` |
| 031s | 5 paths | 5 named paths: 4 moved, 1 missing. Absent e.g. /retired.html | `findings-001-099.md:425` |
| 033c | 6 paths | 6 named paths: 4 moved, 1 moved?, 1 missing. Absent e.g. tests/gate/ | `findings-001-099.md:451` |
| 034c | 6 paths | 6 named paths: 3 missing, 3 moved. Absent e.g. docs/restructure/pages/, docs/restructure/pages/<ID>.md, tests/cards/ | `findings-001-099.md:465` |
| 043r | 9 paths | 9 named paths: 6 moved, 2 missing, 1 moved?. Absent e.g. Data/, Research/ | `findings-001-099.md:590` |
| 045g | 14 paths | 14 named paths: 12 moved, 2 missing. Absent e.g. tests/data/fixtures/, wdt-outputs/1 | `findings-001-099.md:613` |
| 048c | 17 paths | 17 named paths: 10 moved, 4 moved?, 3 missing. Absent e.g. model_v3/pack/GBR/, pack/GBR/source/, wdt-outputs/1 | `findings-001-099.md:656` |
| 060c | 23 paths | 23 named paths: 11 moved, 9 missing, 2 moved?, 1 exists. Absent e.g. <spoke.md, _build/hooks-report.json, docs/model-v3/ | `findings-001-099.md:829` |
| 061s | The local site build passes and the list of output pages and URLs is identical to the build before the change (diff the lists); `/model/` and every e… | absent: /model/ | `findings-001-099.md:844` |
| 061s | 22 paths | 22 named paths: 14 moved, 6 missing, 2 moved?. Absent e.g. _build/navbar.generated.yml, pipeline/pages/, site/includes/ | `findings-001-099.md:846` |
| 062s | 33 paths | 33 named paths: 22 moved, 9 missing, 1 moved?, 1 glob. Absent e.g. format.html.css, pipeline/, registry/ | `findings-001-099.md:865` |
| 063s | Every test above passes: `pytest tests/retired -q`. | absent: tests/retired | `findings-001-099.md:877` |
| 063s | 21 paths | 21 named paths: 13 moved, 6 missing, 2 moved?. Absent e.g. glossary.md, site/, site/pages/retired.md | `findings-001-099.md:881` |
| 064s | Tests under `tests/glossary/` cover: schema (missing and unknown fields, bad `status`), duplicate terms, an alias colliding with a term or another al… | absent: tests/glossary/, tests/glossary/fixtures/ | `findings-001-099.md:894` |
| 064s | 23 paths | 23 named paths: 14 moved, 7 missing, 2 moved?. Absent e.g. model_v1/, model_v2/, site/ | `findings-001-099.md:896` |
| 065g | 13 paths | 13 named paths: 10 moved, 3 missing. Absent e.g. docs/restructure/pages/, tests/hooks/, tests/hooks/fixtures/ | `findings-001-099.md:909` |
| 067c | 13 paths | 13 named paths: 7 moved, 4 moved?, 2 missing. Absent e.g. model_v3/pack/GBR/, registry/ | `findings-001-099.md:935` |
| 068g | 11 paths | 11 named paths: 9 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | `findings-001-099.md:948` |
| 069r | 12 paths | 12 named paths: 10 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | `findings-001-099.md:960` |
| 070c | 13 paths | 13 named paths: 8 moved, 4 moved?, 1 missing. Absent e.g. model_v3/pack/GBR/ | `findings-001-099.md:972` |
| 071g | 13 paths | 13 named paths: 11 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | `findings-001-099.md:984` |
| 072g | 10 paths | 10 named paths: 8 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | `findings-001-099.md:996` |
| 075c | A test per rule: a temp tree with a broken link, a missing backticked path, and a skill pointing at a missing guide each fail; a root-relative rewrit… | absent: reference/ | `findings-001-099.md:1031` |
| 075c | 14 paths | 14 named paths: 9 missing, 3 moved, 2 exists. Absent e.g. _build/, _site/, claude/skills/*/SKILL.md | `findings-001-099.md:1033` |
| 076c | 7 paths | 7 named paths: 3 moved, 2 missing, 1 moved?, 1 glob. Absent e.g. Tools/wdt-*.skill, claude/skills/<role>/SKILL.md | `findings-001-099.md:1047` |
| 077c | 10 paths | 10 named paths: 5 missing, 4 moved, 1 glob. Absent e.g. docs/agents/code.md, tests/cards, tests/data | `findings-001-099.md:1060` |
| 079g | 10 paths | 10 named paths: 7 moved, 3 missing. Absent e.g. docs/restructure/pages/, tests/data/, tests/hooks/ | `findings-001-099.md:1086` |
| 081g | 16 paths | 16 named paths: 11 moved, 5 missing. Absent e.g. docs/restructure/pages/, tests/data, tests/data/ | `findings-001-099.md:1111` |
| 099r | 4 paths | 4 named paths: 2 missing, 2 moved. Absent e.g. Research/, docs/research/data/099r/*.csv | `findings-001-099.md:1338` |
| 109c | 12 paths | 12 named paths: 10 moved, 1 moved?, 1 missing. Absent e.g. model_v3/pack/GBR/ | `findings-100-199.md:158` |
| 113c | 3 paths | 3 named paths: 2 moved, 1 missing. Absent e.g. origin/main | `findings-100-199.md:217` |
| 115c | 7 paths | 7 named paths: 6 moved, 1 missing. Absent e.g. model_v3/pack/GBR/ | `findings-100-199.md:248` |
| 130c | 8 paths | 8 named paths: 4 moved, 3 missing, 1 exists. Absent e.g. docs/agents/code.md, docs/research/readable/, readable/ | `findings-100-199.md:472` |
| 160c | 18 paths | 18 named paths: 11 missing, 7 exists. Absent e.g. Data/, Research/, data/country-pack-GBR | `findings-100-199.md:751` |
| 164c | 18 paths | 18 named paths: 11 exists, 4 missing, 2 moved, 1 glob. Absent e.g. Tools/, claude/, claude/skills | `findings-100-199.md:801` |
| 165c | 16 paths | 16 named paths: 9 moved, 5 exists, 2 missing. Absent e.g. docs/restructure/, origin/main | `findings-100-199.md:814` |
| 176c | 13 paths | 13 named paths: 7 exists, 4 moved, 2 missing. Absent e.g. model/studies/run-cost/README, yes/no | `findings-100-199.md:941` |
| 180c | 9 paths | 9 named paths: 5 exists, 3 moved, 1 missing. Absent e.g. core/kernel_jit.py | `findings-100-199.md:990` |
| 184c | Moving a brief to `done/` removes its row; adding a brief adds one. | absent: done/ | `findings-100-199.md:1034` |
| 361c | Trace of one `replace_safe` path | none | `findings-300-399.md:333` |
| 422r | Two tables (the asset base; the return against size z), each number with source and grade, in `results/fund-return-evidence/` | `results/fund-return-evidence/` does not exist | `findings-400-466.md:187` |
| 438c | `model-specs/model-book.md`; a reference check in one command; a tag | `model-specs/model-book.md` does not exist; no reference-check tool | `findings-400-466.md:329` |
| 451c | Every `results/` folder starts with its brief number; `git grep` for an old name finds nothing | `results/` still holds about 100 topic-named folders (`architecture`, `chambers`, `feasibility`, ...) beside `442c-run11`, `446c-assessment-windows`, `450c-fund-gap-cap`, `456c-gate-break-even`, `416r-source-check` | `findings-400-466.md:435` |
| 460r | Make every change the rulings call for through the project workflow; report the exact result | the apply table `apply-without-author-458r.csv` has 30 rows (22 from 458r plus 8 identifier corrections from 462r); `bib-corrections-462r.csv` and `.md`; `source_check_462.py` | `findings-400-466.md:478` |
| 460r | The second pass reads R13 | `OA-20261220-16-source-read-r13.md` is on main; the ledger still shows reader 208 (R13 not ingested) | `findings-400-466.md:479` |
| 461c | Repeat run 11 with every ruling's input applied; run 11 against run 12 with attribution per input | no `results/461c-*`, no workflow | `findings-400-466.md:484` |
| 463c | A chart spec per figure, vector SVG and PDF plus interactive HTML from one spec, house style | no generator, no spec folder, no workflow | `findings-400-466.md:496` |
| 464c | Interactive 3D chart with interchangeable axes; S1 is a design with the author | no code | `findings-400-466.md:501` |
| 465r | The result goes into the ledger the way R12 did | the ledger has not changed since 462r; `460r` says R13 is read in its second pass | `findings-400-466.md:507` |
| 466c | R5: an Actions job downloads the six artifacts and runs `export.py --series`; commit `series.csv.gz` if under 25 MB | `results/442c-run11/export.py` line 159 has the `--series` option; the export folder holds `cells.csv.gz`, `manifest.json`, `r1.csv.gz` and no `series.csv.gz`; no `466c` workflow | `findings-400-466.md:512` |
| 466c | Block headline and the optional cumulative burden statistic | none | `findings-400-466.md:513` |

## Dead and orphan items

**Mechanical checks at main (S3).** Every one of the 100 levers in `levers.json` has a reader in `model/**/*.py`: no dead lever. Nine levers are named by no brief, progress file or `decisions.md` entry by their exact key: `effect_asset_pass`, `effect_base_pts`, `effect_efficiency_pct`, `effect_growth_pts`, `effect_inflow_pct`, `effect_inflow_years`, `effect_level_pct` (the effect levers: briefs say "effect levers" and the register lists them) and `flow_cap_k`, `flow_cap_level` (the flow rule). Three modules are named by no brief text by file name (progress files not searched for them): `core/flow_rule.py`, `core/fund_gap.py`, `core/fund_size.py`; each has a header comment that names its brief. Ten levers that the chain found named by no brief key (`debt_real_rate_pct`, `debt_stock_gdp_pct`, `fund_base_elasticity`, `fund_base_growth`, `fund_size_confidence`, `fund_size_horizon`, `return_size_base`, `return_size_floor`, `return_size_q`, `pack_mappings.parts_tol`) are now found in `project/progress/done/*.md` (briefs were slimmed at retirement); only `parts_tol` has no family brief.

**From the parts.**

- `schedule_family`, `threshold_basis`: removed by 427c; confirmed absent from `levers.json` (part E).
- `levy_off` (270c): a driver setting with no lever and no code hit (part C).
- `results/230c-dashboard/screenshots/` and `results/230c-dashboard/studies.py` (242c, 282c): deleted on purpose by 373c (parts C, D).
- `results/237c-wealth-growth/` holds eight cases 237c did not ask for; `results/281c-welfare-extension/` still holds results that 429c withdrew; `results/254c-double-count/` has no `report.md` by that name (part C).
- `results/181c-final-run/` has no run 9 although 392c says so; run 9 is in `results/292c-headline/` (part D).
- The 350c results folder is not found by that name (`results/207c-fund-cap`, `fund-cap-council`, `fund-cap-fix`, `fund-cap-trace` exist; `INDEX.md` names 207c for `fund-cap`) (part D).
- Levers kept after their arm was dropped: `gate_basis`, `gate_cover`, `gate_k`, `fund_cap_gap_from`, `fund_cap_gap_ahead` (456c); no ruling says whether they stay (part E).
- `effect_asset_pass`, `effect_capital_share`, `effect_ramp_years` are not 0 by default although 311c says every effect lever is (part D, listed above).

**Briefs whose changes no code reads:** none found in any part. Each part checked a brief by the files, tests and levers it names.

## Spot check for the guru (10 rows per part)

Ten rows per part, chosen by script at even steps through the part, mixed across statuses (4 `matches`, 2 `differs`, 1 each `superseded`, `not in code`, `in code, not instructed` where the part has them, else `matches`). The guru checks the Code column against the code.

### Part 001-099

| Brief | Status | Row | Code side | Source |
|---|---|---|---|---|
| 022r | matches | Source the wealth-distribution and return inputs that the problem outputs and the envelope and feasibility outputs lack. | 4 acceptance criteria rowed below. | `findings-001-099.md:296` |
| 040g | matches | Write `docs/model-v3/acceptance.md` and the build briefs, one per architecture build stage, so each is small, staged, m… | 4 acceptance criteria rowed below. | `findings-001-099.md:542` |
| 057c | matches | The convergence test passes, or the size in `run.py` is raised and the change entered in `docs/decisions.md`; a failure… | moved: run.py -> model/model_v3/run.py, docs/decisions.md -> project/decisions.md | `findings-001-099.md:780` |
| 074c | matches | A table that says, for each difference between the v3 test environment and v2's `logistic_ln_ref` run, how many points … | 3 acceptance criteria rowed below. | `findings-001-099.md:1016` |
| 006c | differs | `model/` and `model_new_2/` core imports still resolve. | present: model/; absent: model_new_2/ | `findings-001-099.md:81` |
| 006c | differs | `model/` and `model_new_2/` core imports still resolve. | present: model/; absent: model_new_2/ | `findings-001-099.md:81` |
| 039g | superseded | 9 paths | 9 named paths: 5 moved, 2 moved?, 2 missing. Absent e.g. model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | `findings-001-099.md:534` |
| 062s | not in code | 33 paths | 33 named paths: 22 moved, 9 missing, 1 moved?, 1 glob. Absent e.g. format.html.css, pipeline/, registry/ | `findings-001-099.md:865` |
| 049c | cannot tell | K8 holds to 1e-12; K6 and K9 hold to 1e-12; K3 is exact to the pound. | A behaviour or measured result with no named file or test; not checked. | `findings-001-099.md:668` |
| 052c | matches | Per-path revenue lines, the fund and the horizon windows, with the identity check against v2's recorded number. | 4 acceptance criteria rowed below. | `findings-001-099.md:707` |

### Part 100-199

| Brief | Status | Row | Code side | Source |
|---|---|---|---|---|
| 126c | matches | 11 paths | 11 named paths: 11 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | `findings-100-199.md:414` |
| 163c | matches | Suites and `check_agent_docs.py` pass; manifest unchanged but for paths; tripwire and path-rewrite proof clean; the `qu… | moved: check_agent_docs.py -> project/tools/check_agent_docs.py | `findings-100-199.md:788` |
| 176c | matches | `bench.py run` twice on one machine: every hash identical, times within 15% (report the spread). | moved: bench.py -> model/studies/run-cost/bench.py | `findings-100-199.md:937` |
| 189c | matches | Level 1 is 75% of a `quick` run and runs at 1,000-path chunks, where the 179c profile shows it array-bound (9% fixed ti… | 3 acceptance criteria rowed below. | `findings-100-199.md:1095` |
| 122c | differs | file is in done/ | Status field was not updated when the brief moved to done/ | `findings-100-199.md:352` |
| 146r | differs | Nothing outside `docs/research/` changes; `python -I pipeline/check_agent_docs.py` exits 0. | moved: pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py; absent: docs/research/ | `findings-100-199.md:638` |
| 132c | superseded | 9 paths | 9 named paths: 8 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | `findings-100-199.md:501` |
| 164c | not in code | 18 paths | 18 named paths: 11 exists, 4 missing, 2 moved, 1 glob. Absent e.g. Tools/, claude/, claude/skills | `findings-100-199.md:801` |
| 131r | cannot tell | Each band carries an evidence class; bands without a published uplift are `unset`. | A behaviour or measured result with no named file or test; not checked. | `findings-100-199.md:485` |
| 178c | matches | The author will change variables many times. | 3 acceptance criteria rowed below. | `findings-100-199.md:963` |

### Part 200-299

| Brief | Status | Row | Code side | Source |
|---|---|---|---|---|
| 217c | matches | Driver `results/217c-screening/sweep.py`; stage 1 grid x in {1,2,5,10}, n in {0,1,3}, E0 to E3, p 0.75, 200 paths, seed 2026… | `results/217c-screening/sweep.py` exists, with `tables.py`, `report.md` and the `household_*` and `legacy_*` point files for stage 1 and 2; the grid values were not read | `findings-200-299.md:136` |
| 238c | matches | Rules: cap at 1, 2, 3 times the L target, reversal with k 3 and 5 | `brake_table.csv`, `report.md` | `findings-200-299.md:277` |
| 255c | matches | Headline boundary at corrected shares, 1,000 paths, three seeds | `results/255c-headline-corrected/report.md:33-34` (3.27, 5.34) | `findings-200-299.md:397` |
| 274c | matches | Wire `out_support` to pass the run's settings | `model/model_v3/runner/out_support.py:108` calls `U.declaration_runs(..., **run)` | `findings-200-299.md:519` |
| 281c | differs | Status line | decisions 2026-12-05 hand it to agent 2; no retirement entry found in the lines grepped | `findings-200-299.md:577` |
| 291c | differs | Status line |  | `findings-200-299.md:646` |
| 258c | superseded | Nine study tabs by growth; full-run slot; 21 glossary entries | `test_dashboard_build.py:17` `DELETED` list names the old study tabs ("Boundary", "Failure shares", "Tax mix" and others); `glossary.json` has 23 entries | `findings-200-299.md:418` |
| 238c | in code, not instructed | Extra cap multiple 0.5 | `results/238c-commitment-brake/report.md:11` ("Cap at 0.5 l A, an extra beyond the brief") | `findings-200-299.md:279` |
| 237c | cannot tell | Boundary figure in the status line | `boundary.csv` exists; values not re-read | `findings-200-299.md:271` |
| 245c | matches | Inventory in `results/245c-naming/inventory.md` | file exists | `findings-200-299.md:326` |

### Part 300-399

| Brief | Status | Row | Code side | Source |
|---|---|---|---|---|
| 319c | matches | Threshold map: `fixed` reference and a grid of descents against the visible-majority benchmark | `results/319c-threshold-map/`, `results/385c-threshold-grid/` | `findings-300-399.md:135` |
| 339c | matches | Study | `results/339c-promise-regimes/` | `findings-300-399.md:207` |
| 361c | matches | New `cap_release` value `replace_safe`; `replace` and `rebate` unchanged; default `replace` | `levers.json:12` `cap_release: replace`; `core/replacement.py:252` `replace_safe`: the largest release X with L - X >= n (D' + Delta + X); `core/waterfall.py` and `safe_… | `findings-300-399.md:331` |
| 377r | matches | Research note on real data for the income-tax comparison | `project/inbox/from-openai/OA-20261212-03-income-tax-comparator-real-data.md` | `findings-300-399.md:428` |
| 370c | differs | `acceptance.md` | `tests/model/model_v3/acceptance.md` does not exist; `model-specs/acceptance.md` does (`accept.sh:2` refers to "acceptance.md section 1") | `findings-300-399.md:385` |
| 381c | differs | A failure-share column for each ribbon row | `results/292c-headline/run.py:452,460` (`SHARE_COLUMNS` appended after x and levy, 381c); `out/final_run.py:28` `ribbons.csv` columns list the quantiles and `label` only | `findings-300-399.md:453` |
| 339c | superseded | A coverage floor `promise_cover` fixes the promise (313c) | `levers.json` note keeps `promise_cover` and `promise_k` under the `rule` regime | `findings-300-399.md:208` |
| 361c | not in code | Trace of one `replace_safe` path | none | `findings-300-399.md:333` |
| 336c | in code, not instructed | `cap_release` | `levers.json:12` `cap_release: replace` | `findings-300-399.md:187` |
| 341c | cannot tell | Wealth growth anchored to the evidence rate | `results/237c-wealth-growth/`, `results/335c-threshold-growth/`; the line levers `line_anchor` and `line_growth` (`levers.json:104,107`) | `findings-300-399.md:218` |

### Part 400-466

| Brief | Status | Row | Code side | Source |
|---|---|---|---|---|
| 411c | matches | Burden table for native shares 41.2 and 46.3% and 100% native as a limit case | `results/411c-corporate-burden/report.md`, `tables.py`; text names 41.2, 46.3 and a 100 native share | `findings-400-466.md:108` |
| 424c | matches | Provenance row unranked, not evidenced | `model-specs/parameter-provenance-ranking.csv` names 424c | `findings-400-466.md:205` |
| 433c | matches | Default on in code, register and docs | `levers.json` `pension_gain_lien` on; `lever-register.md` line 48 "on (since 433c)"; `lien_netting` net | `findings-400-466.md:283` |
| 443c | matches | Every model change a labelled switch with the default unchanged (the equalities exact) | `lever_smoke/443c-retired-share-0-5.json`; `tests/model/model_v3/test_retired_share.py`, `test_retired_tax_switch.py`, `test_beneficiary_block.py` | `findings-400-466.md:372` |
| 412c | differs | Brief names the instrument as part of the 399c menu | a separate lever `levy_top_up`, not a key of `rate_control` (399c) | `findings-400-466.md:120` |
| 426c | differs | `fund_size_confidence`, `fund_size_horizon` (confidence and horizon of the stress) | exist (off); no brief names the keys (chain: orphan candidates) | `findings-400-466.md:222` |
| 425c | superseded | Switch `pension_gain_lien`, off by default, off equals today byte for byte | `levers.json` `pension_gain_lien` is `on` | `findings-400-466.md:211` |
| 461c | not in code | Repeat run 11 with every ruling's input applied; run 11 against run 12 with attribution per input | no `results/461c-*`, no workflow | `findings-400-466.md:484` |
| 441c | in code, not instructed | Later used: 443c's "DEATH-PHASE SPACING" smoothing window | `support.py` line 314 (443c, guru ruling G2) | `findings-400-466.md:354` |
| 431c | cannot tell | Result: "a 4 to 16 times GDP year-100 median, the gate not the architecture decides" | consistent with `decisions.md`; not recomputed | `findings-400-466.md:271` |

## What this summary does not say

- It does not decide which side is right. 1,878 rows is the whole audit; 741 (39%) are `cannot tell`, mostly a behaviour or a measured number with no named file or test (parts A and B: 609 of 1,203), or a report cell not re-run.
- The parts were built by script and read as tables; parts A and B did not read each brief by hand. The spot check is the control.
- Parts differ in depth (see the opening of each file). The counts are not comparable across parts as error rates.
- No row was recomputed here except the mechanical checks above. The papers' statements of the model are out of scope (the brief's open question).
