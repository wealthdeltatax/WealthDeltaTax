# Brief audit, part B: briefs 100 to 199

Brief 468c, part of the 418c audit. Method: for each brief, what it instructs, what its change report says was done, and what the repository contains at main. Nothing here says which side is right; the author judges each row.

How the rows were made (read this before judging a status):
- One row for the Status line against the folder (`done/` or `open/`), one for the Goal, one per acceptance criterion, one for the files the brief names, and one for deviations the change report admits. The brief's Decisions and Design prose are not rowed one by one; only the paths, tests, line limits and levers they name are checked, through the Files row and the criteria.
- The code side was checked by script where a criterion names a file, a test or a line limit, and cites the path or test. A criterion that states a behaviour or a measured number with no named file or test is `cannot tell`: it was not re-run.
- Paths in these briefs predate the 2026-11-17 restructure (`docs/`, `registry/`, `source/`, `pipeline/`, `Tools/`, `model_v3/`). A path found at a new location is read as present (the same name, not compared by content). A path in a directory that no longer exists is `superseded` by the restructure (briefs 009c, 010s, 044c).
- `git diff --stat` criteria are `cannot tell`: the history is squashed and renamed, so the merged diff cannot be rebuilt at main.
- Where a brief has no change report line for its criteria (old format or none), the Reported column says so.

## Tables

### 100r-jst-cash-yield-and-gain-split-brief

Location `done/`. Status: retired 2026-11-21 (merged to main, guru review)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The kernel credits one total real return. | retired 2026-11-21 (merged to main, guru review) | 3 acceptance criteria rowed below. | matches |
| AC1 | The reconstruction table is committed and the identity check (item 2) is shown with its tolerance and exceptions. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The schema (item 5) is specified without editing the pack. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No claim about household saving or retained income. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/research/data/100r/*.csv. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 101r-parameter-map-flows-and-returns-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Crosswalk the sources and register the parameters for the **flows** of the household account: income, consumption, saving (non-pension and pension),… | ready | 6 acceptance criteria rowed below. | cannot tell |
| AC1 | Every variable group of item 3 has rows; every row has a definition, accounting location, classification, exact source reference and intended use. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every observed or derived value reproduces from a committed script, tolerance stated and met. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Every proxy states why and its sensitivity need; every unset row states the consequence for implementation. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Pension rows state their valuation basis; none mixes the two pension bases. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | No value is chosen with regard to WDT revenue; no new central rate for consumption, saving or depletion appears. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 4 moved, 1 missing. Absent e.g. docs/research/data/101r/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 102r-parameter-map-stocks-and-cells-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Crosswalk the sources and register the parameters for the **stocks and structure** of the household account: wealth bands, stage weights, asset and l… | ready | 7 acceptance criteria rowed below. | cannot tell |
| AC1 | Every variable group of item 3 has rows with definition, accounting location, classification, exact source reference and intended use. | every variable group has rows with definition, location, classification, exact reference, use: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every observed or derived value reproduces from a committed script, tolerance stated and met. | observed and derived values reproduce from committed scripts with tolerances: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Every proxy states why and its sensitivity need; every unset row states the consequence for implementation. | proxies and unset rows state why and the consequence: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Pension stock rows state their valuation basis; none mixes the two pension bases. | pension rows state their basis: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The band reconciliation to the pack shows its mismatch where bands do not align; no cell value is built by spreading an aggregate in proportion to we… | band reconciliation shows its mismatch, nothing spread by wealth: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | No value is chosen with regard to WDT revenue. | no value chosen for WDT revenue: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC7 | `git diff --stat` limited to Touches. | diff limited to Touches: met | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 moved, 1 missing, 1 moved?. Absent e.g. docs/research/data/102r/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 103r-parameter-map-assembly-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Merge the two evidence-side registers into one, check consistency across them, and produce the unresolved-data list and the proposed rulings that 104… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | The merged register has a row for every variable of the 094r dictionary and every existing register row named in 101r and 102r; every row classified;… | (1) merged register has a row for every one of the 18 094r dictionary terms and every one of the 26 existing register rows named in 101r and 102r, ev… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Items 2 to 5 are present, with the cross-side checks reported with numbers and tolerances. | supply list section 4 | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No row is adjusted or chosen with regard to WDT revenue. | rulings section 5 | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` limited to Touches. | differences section 6). (3) No row adjusted or chosen with regard to WDT revenue: met. (4) `git diff --stat` limited to Touches: met (see Verificatio… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 6 moved, 1 missing. Absent e.g. docs/research/data/103r/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: a sixth classification, "endogenous", for three dictionary rows that are model outputs (friction-log entry); a second script for the numeri… | Reported by the agent; not independently re-derived. | differs |

### 104r-parameter-map-design-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | From the 103r register, decide **which cells the evidence supports** and **how the household account is to be built**: the coverage matrix (deliverab… | ready | 6 acceptance criteria rowed below. | cannot tell |
| AC1 | A coverage matrix covering every pack band and both stages, with each cell's evidence class stated. | coverage matrix covers every band and both stages (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Each convention in item 2 has options, consequences for the identity and a recommendation; the no-double-counting rule is shown to hold with a worked… | each convention has options, consequences and a recommendation, with a worked no-double-counting case (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The public-side proposal shows that household payments, the state's stake and the fund reconcile with no created wealth (an identity, with numbers fo… | public-side identity with illustrative numbers, labelled (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Pension liquidity and valuation basis are stated for the base and for settlement. | pension liquidity and valuation basis stated for base and settlement (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The rulings table covers every register row of 103r; no row is given a value the evidence does not support. | rulings table covers all 73 rows with no unsupported values (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | No parameter or option is chosen for its effect on WDT revenue or closure. | nothing chosen for WDT revenue or closure (met). | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 2 paths | — | 2 named paths: 2 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 105c-register-fixes-from-102r

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Make the register say only what a cited, checkable source supports for I-D4a, I-D4b and I-D4h, with the smallest change to values. | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | I-D4h low 1.86 with the Table 2.13 citation; I-D4a and I-D4b values unchanged with corrected caveats. | I-D4h low 1.86 with Table 2.13, I-D4a and I-D4b values unchanged with corrected caveats: met; registry regenerated: met; gate hash consistent: **not… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `registry/inputs.json` regenerated; gate hash consistent; suites pass or the changed digests are listed for the author. | I-D4h low 1.86 with Table 2.13, I-D4a and I-D4b values unchanged with corrected caveats: met; registry regenerated: met; gate hash consistent: **not… | moved: registry/inputs.json -> data/input-register/inputs.json | matches |
| AC3 | `git diff --stat` limited to Touches. | I-D4h low 1.86 with Table 2.13, I-D4a and I-D4b values unchanged with corrected caveats: met; registry regenerated: met; gate hash consistent: **not… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 3 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 106c-refit-i-d4b-central

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Replace the I-D4b central (54.9%, built on 1.77 adults per household) with a central built on the I-D4h value 1.93 (16 and over, Table 2.11), so the… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Old central reproduced; new central stated with the scaling method; I-D4b and I-D4h agree on adults per household. | old central reproduced, met (54.9, 92.7); new central and scaling stated, met; I-D4b and I-D4h agree on 1.93, met; registry regenerated, met; v3 suit… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Registry regenerated; v3 suites run in the background (never piped); changed digests, if any, listed for the author. | old central reproduced, met (54.9, 92.7); new central and scaling stated, met; I-D4b and I-D4h agree on 1.93, met; registry regenerated, met; v3 suit… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Diff limited to Touches. | old central reproduced, met (54.9, 92.7); new central and scaling stated, met; I-D4b and I-D4h agree on 1.93, met; registry regenerated, met; v3 suit… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 3 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: one extra cell in `judgement-decisions.md` | Reported by the agent; not independently re-derived. | differs |

### 107c-refit-i-d4c-and-dependents

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Make I-D4c consistent with I-D4b's refit, and update every row that quotes its equivalent household threshold (1.61 times W_min, £241,721), reporting… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Old I-D4c reproduced; new value and the dependent-row table stated with working. | old I-D4c reproduced, met; dependent-row table with working, met; digest table written before any pin change (none changed), met; registry regenerate… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A table of every digest, pin or output that moves, with old and new values, written before any pin is changed. | old I-D4c reproduced, met; dependent-row table with working, met; digest table written before any pin change (none changed), met; registry regenerate… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Registry regenerated; suites run in the background (never piped); the pre-existing failures (five in `data`, one in `hooks`, same on main) reported a… | old I-D4c reproduced, met; dependent-row table with working, met; digest table written before any pin change (none changed), met; registry regenerate… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Diff limited to Touches. | old I-D4c reproduced, met; dependent-row table with working, met; digest table written before any pin change (none changed), met; registry regenerate… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 4 moved, 1 missing. Absent e.g. docs/model-v3/added/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 108c-household-step-function

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | One new pure function, `household_step`, that advances one cell's positions by one year under convention A, with a `legacy` mode that reproduces the… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `household_step` exists with the modes `A`, `B`, `legacy`; identity holds per call to 1e-9. | modes A, B, legacy exist and the identity holds per call (met, 50-case grid and every call raises if it fails); worked household gives 54 in A and in… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The 104r worked household reproduces (54 and 54); the double-count variant is caught. | modes A, B, legacy exist and the identity holds per call (met, 50-case grid and every call raises if it fails); worked household gives 54 in A and in… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `legacy` is bit-equal to `grow_and_consume` on a grid of inputs; all existing v3 digests and suites unchanged. | modes A, B, legacy exist and the identity holds per call (met, 50-case grid and every call raises if it fails); worked household gives 54 in A and in… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Registration done; budget respected. | modes A, B, legacy exist and the identity holds per call (met, 50-case grid and every call raises if it fails); worked household gives 54 in A and in… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Diff limited to Touches. | modes A, B, legacy exist and the identity holds per call (met, 50-case grid and every call raises if it fails); worked household gives 54 in A and in… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 11 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 109c-scenario-return-ranges-and-cell-pack

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Put the scenario ranges the household step needs into the register as labelled judgement rows, and put the cell inputs (cell weights, composition by… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Four new rows with exact regime values and years computed from the held files; no central presented as an estimate. | four rows with exact values: I-D1h pension and I-D1i net financial real return 3.44 / 5.20 / 6.96 (1947-1979 mean 3.4396 over 33 years; 1980-2019 mea… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The pack builds byte-identically on a second run; new files tested; every existing digest and pin unchanged (report any that move and stop). | four rows with exact values: I-D1h pension and I-D1i net financial real return 3.44 / 5.20 / 6.96 (1947-1979 mean 3.4396 over 33 years; 1980-2019 mea… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Registry regenerated; suites run in the background (never piped); the pre-existing failures (five in `data`, one in `hooks`, same on main) reported a… | four rows with exact values: I-D1h pension and I-D1i net financial real return 3.44 / 5.20 / 6.96 (1947-1979 mean 3.4396 over 33 years; 1980-2019 mea… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Diff limited to Touches. | four rows with exact values: I-D1h pension and I-D1i net financial real return 3.44 / 5.20 / 6.96 (1947-1979 mean 3.4396 over 33 years; 1980-2019 mea… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 10 moved, 1 moved?, 1 missing. Absent e.g. model_v3/pack/GBR/ | not in code |
| Deviations | as instructed | reported: band_composition has no debt row: the 102r file gives property and net financial net of debt, and no sheet gives debt by band, so it is lef… | Reported by the agent; not independently re-derived. | differs |

### 110c-cell-baseline-run

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Run the ten cells (five pack bands by retired or not) forward for 100 years with **no WDT**, using `household_step` under convention A, and report ho… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Ten cells run 100 years under the stated inputs; identity residual below 1e-9 in every year; the legacy arm matches the kernel's legacy path. | ten cells, 100 years, identity residual below 3e-11 in every year of every run (met, tested); legacy arm equals grow_and_consume (met, rtol 1e-12, te… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Units reconciliation with the gaps reported, not forced. | ten cells, 100 years, identity residual below 3e-11 in every year of every run (met, tested); legacy arm equals grow_and_consume (met, rtol 1e-12, te… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The findings note states results for all runs and what drives the paths; no input is tuned. | ten cells, 100 years, identity residual below 3e-11 in every year of every run (met, tested); legacy arm equals grow_and_consume (met, rtol 1e-12, te… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Existing digests and suites unchanged (237+ model tests pass; pre-existing data and hooks failures reported as on main). | ten cells, 100 years, identity residual below 3e-11 in every year of every run (met, tested); legacy arm equals grow_and_consume (met, rtol 1e-12, te… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Diff limited to Touches. | ten cells, 100 years, identity residual below 3e-11 in every year of every run (met, tested); legacy arm equals grow_and_consume (met, rtol 1e-12, te… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 6 moved, 2 missing. Absent e.g. docs/agents/code.md, docs/model-v3/cell-baseline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: retired fraction from the held ETB (0.4386), not the 0.6 fallback, with 0.6 and 0.8 as sensitivity; gain on pension and net financial is th… | Reported by the agent; not independently re-derived. | differs |

### 111c-pension-accrual-on-income

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Make the pension accrual follow income, not wealth, and rerun the untaxed baseline, so the path is no longer set by an accrual label that grows with… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | I-D1k on the income basis with exact figures; registry regenerated; suites pass (pre-existing data and hooks failures reported as on main); existing… | I-D1k on the income basis with exact figures, registry regenerated, count 297 and judgement 112 unchanged (met); identity residual below 1e-10 in eve… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Identity residual below 1e-9 in every year of every run; legacy arm still equals `grow_and_consume`. | I-D1k on the income basis with exact figures, registry regenerated, count 297 and judgement 112 unchanged (met); identity residual below 1e-10 in eve… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Year-1 aggregate accrual equals the stated share of B.6g (2024) within rounding. | I-D1k on the income basis with exact figures, registry regenerated, count 297 and judgement 112 unchanged (met); identity residual below 1e-10 in eve… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The note reports every run and what now drives the path; no input tuned; any odd result (negative wealth) reported with inputs. | I-D1k on the income basis with exact figures, registry regenerated, count 297 and judgement 112 unchanged (met); identity residual below 1e-10 in eve… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Diff limited to Touches. | I-D1k on the income basis with exact figures, registry regenerated, count 297 and judgement 112 unchanged (met); identity residual below 1e-10 in eve… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 7 moved, 1 missing. Absent e.g. docs/model-v3/cell-baseline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 112r-kernel-wiring-design

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A design note, no code, that says exactly how `household_step` replaces the kernel's `W(1+g)(1-c)` growth-and-consumption inside the payer-line book,… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Every section above answered with file and line references; options have consequences and one recommendation. | every section answered with file and line references: met (line numbers spot-checked against origin/main 16c4493) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The build order lists briefs with three or fewer deliverables each and a named review point. | build order with three or fewer deliverables per brief and a named review point: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A rulings table for the author, recommendation first. | rulings table recommendation first: met (Q1 to Q10) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Diff limited to Touches. | diff limited to Touches: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 2 paths | — | 2 named paths: 1 moved, 1 missing. Absent e.g. docs/model-v3/kernel-wiring/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 113c-w1-capture-legacy-digest

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Store a reference digest of what the legacy arm computes today, with a test that fails if any later change to the kernel, revenue, burden or support… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | The digest reproduces in a second run, a fresh process and a clean checkout; the test passes and takes under the suite's per-test time limit (report… | reproduces in a second run, a fresh process and a clean checkout of origin/main: met (same-process and fresh-process equal in the test | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Existing suites unchanged; no digest, pin or output moves (pre-existing data and hooks failures reported as on main). | a clean worktree at a0b70e8 gave a digest equal to the fixture). Test passes: met, 49 s for the fixture test and 127 s for both tests. Existing suite… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Diff limited to Touches. | data (5), cards (1) and hooks (1) fail identically on bare main (fixture currency), not touched. Diff limited to Touches: met. | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 2 moved, 1 missing. Absent e.g. origin/main | not in code |
| Deviations | as instructed | reported: five stand-in grid points instead of "the three named schedules plus two corners" (the named schedules are not computed until 089c). | Reported by the agent; not independently re-derived. | differs |

### 114c-w2-hook-plumbing

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Change **no result**. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block (bit equal); every existing suite passes unchanged (pre-existing data, cards and hooks failur… | `test_legacy_digest` passes after blocks 1 and 2 and in the final suite (bit equal): met. Existing suites unchanged: model_v3 258 passed; data (5), c… | no def of test_legacy_digest | not in code |
| AC2 | `hook=None` and `LegacyHook(c)` give equal books to 0.0 on the grid; the invariant holds for a negative `sold`. | `test_legacy_digest` passes after blocks 1 and 2 and in the final suite (bit equal): met. Existing suites unchanged: model_v3 258 passed; data (5), c… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `runner.py` still 360 lines; `kernel.py` within 660; the new module within its budget; no upward import (R4). | `test_legacy_digest` passes after blocks 1 and 2 and in the final suite (bit equal): met. Existing suites unchanged: model_v3 258 passed; data (5), c… | moved: runner.py -> model/model_v3/runner/runner.py, kernel.py -> model/model_v3/core/kernel.py | matches |
| AC4 | No output, digest or pin moves; if any does, stop and report the numbers. | `test_legacy_digest` passes after blocks 1 and 2 and in the final suite (bit equal): met. Existing suites unchanged: model_v3 258 passed; data (5), c… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Diff limited to Touches. | `test_legacy_digest` passes after blocks 1 and 2 and in the final suite (bit equal): met. Existing suites unchanged: model_v3 258 passed; data (5), c… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 12 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: (1) the hook method is `pre(book, t, g)`, not `(book, t)`; (2) the brief's `runner/revenue.py`, `burden.py`, `support.py` are `model_v3/cor… | Reported by the agent; not independently re-derived. | differs |

### 115c-w3-decile-composition-pack

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Put the ten decile class mixes into the pack as a new dataset, built by `build_gbr.py` from the held table, so the household hook (W5) can give each… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Ten decile rows by four classes in the pack, byte-identical on a second build, as held, with the tail assumption labelled. | ten decile rows by four classes, byte-identical on a second build, as held, tail labelled: met. Decile rows reproduce the band rows to 0.06 pp: met (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The decile rows reproduce the band rows to 0.06 pp; classes sum to 100 per decile within rounding. | ten decile rows by four classes, byte-identical on a second build, as held, tail labelled: met. Decile rows reproduce the band rows to 0.06 pp: met (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `test_legacy_digest` passes unchanged, or the brief stops and reports what moved; every existing suite passes (pre-existing data, cards and hooks fai… | ten decile rows by four classes, byte-identical on a second build, as held, tail labelled: met. Decile rows reproduce the band rows to 0.06 pp: met (… | no def of test_legacy_digest | not in code |
| AC4 | Diff limited to Touches. | ten decile rows by four classes, byte-identical on a second build, as held, tail labelled: met. Decile rows reproduce the band rows to 0.06 pp: met (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 6 moved, 1 missing. Absent e.g. model_v3/pack/GBR/ | not in code |
| Deviations | as instructed | reported: (1) the reproduction is weighted by decile net wealth, not persons or households (the only weights that reproduce it, see Gotchas); (2) the… | Reported by the agent; not independently re-derived. | differs |

### 116c-w4-pension-in-the-book

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Add the pension as a balance beside the book's units, assessed but never sold, and split the payment half out of `household_step` as a pure function,… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block (bit equal, `pen = 0`); all existing suites pass (pre-existing data, cards and hooks failures… | test_legacy_digest passes unchanged after each block (bit equal at pen = 0; run after blocks 1 and 3, and in the full v3 run); all suites pass but da… | no def of test_legacy_digest | not in code |
| AC2 | Assessment allocation with a pension delta: `sum_r L_r = L` exactly; no tax lost; losses refunded as before. | test_legacy_digest passes unchanged after each block (bit equal at pen = 0; run after blocks 1 and 3, and in the full v3 run); all suites pass but da… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `apply_payment` is pure and `household_step` results are unchanged to 0.0; pension never reduced by a payment. | test_legacy_digest passes unchanged after each block (bit equal at pen = 0; run after blocks 1 and 3, and in the full v3 run); all suites pass but da… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | A payment above non-pension wealth is capped and reported, never raised; the report states whether any current run triggers it. | test_legacy_digest passes unchanged after each block (bit equal at pen = 0; run after blocks 1 and 3, and in the full v3 run); all suites pass but da… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `kernel.py` within 660, `household.py` within 120, no upward import (R4); diff limited to Touches. | test_legacy_digest passes unchanged after each block (bit equal at pen = 0; run after blocks 1 and 3, and in the full v3 run); all suites pass but da… | moved: kernel.py -> model/model_v3/core/kernel.py, household.py -> model/model_v3/core/household.py | matches |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 9 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: (1) block 3 changed `_route_tax` (cap in the A, B, income-short and C branches), not only a report: the brief assumed the book already capp… | Reported by the agent; not independently re-derived. | differs |

### 117c-w5a-household-hook-untaxed

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A `HouseholdHook` that runs the household account inside the kernel's year loop with **no WDT** (`T = 0`), so the untaxed household arm can be compar… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block (the default arm is legacy and nothing selects the hook); all suites pass (pre-existing data,… | all met and measured (table above); budgets met (`arm.py` 112 <= 140, tests 60 + 125 <= 210); `git diff --stat` within Touches [whole line] | no def of test_legacy_digest | not in code |
| AC2 | Identity (I1) holds in every year of every test run; `T = 0` hook equals the stored 111c cell baseline within 1e-9; no double count (convention B che… | all met and measured (table above); budgets met (`arm.py` 112 <= 140, tests 60 + 125 <= 210); `git diff --stat` within Touches [whole line] | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No line pays nothing for want of route units; the debt rule is a test (D1's negative net financial earns 0). | all met and measured (table above); budgets met (`arm.py` 112 <= 140, tests 60 + 125 <= 210); `git diff --stat` within Touches [whole line] | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `arm.py` within 140, `household.py` within 120, no upward import (R4); diff limited to Touches. | all met and measured (table above); budgets met (`arm.py` 112 <= 140, tests 60 + 125 <= 210); `git diff --stat` within Touches [whole line] | moved: arm.py -> model/model_v3/runner/arm.py, household.py -> model/model_v3/core/household.py | matches |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 7 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: `line_state` normalises the printed shares; `household.py` not edited (already vectorised) | Reported by the agent; not independently re-derived. | differs |

### 118c-w5b-household-hook-taxed

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Let the household hook carry a WDT payment: the value the kernel moves to the state comes out of the line's non-pension classes pro rata, I1 holds af… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block; all suites pass (pre-existing data, cards and hooks failures reported as on main). | test_legacy_digest passes unchanged (met; inside the model_v3 suite); all suites pass except the failures already on main (met: data 5, cards 1, hook… | no def of test_legacy_digest | not in code |
| AC2 | With tax on: I1 and the account identity hold to 1e-9 in every line and year tested; the I3 identity holds over several years; deaths and the horizon… | test_legacy_digest passes unchanged (met; inside the model_v3 suite); all suites pass except the failures already on main (met: data 5, cards 1, hook… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The account table covers 14 lines by three saving values at years 1, 10, 30 and 100, with the columns above and the identity residuals; the note cont… | test_legacy_digest passes unchanged (met; inside the model_v3 suite); all suites pass except the failures already on main (met: data 5, cards 1, hook… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `arm.py` within 140; no upward import (R4); diff limited to Touches. | test_legacy_digest passes unchanged (met; inside the model_v3 suite); all suites pass except the failures already on main (met: data 5, cards 1, hook… | moved: arm.py -> model/model_v3/runner/arm.py | matches |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 7 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-account/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: the table runs each line alone and stops a line at its first shortfall (the hook cannot carry a line with no non-pension wealth), so RL3, R… | Reported by the agent; not independently re-derived. | differs |

### 119c-tail-pension-cap

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Stop the tail lines holding an impossible pension. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block; all suites pass (pre-existing data, cards and hooks failures reported as on main). | test_legacy_digest passes unchanged (run after block 1 and in the final suites); all suites pass, none failing (model_v3 291, data 84, gate 17, cards… | no def of test_legacy_digest | not in code |
| AC2 | Tail lines hold pension equal to min(proportional, cap); wealth per line unchanged; I1 and the account identity hold to 1e-9 with tax on. | test_legacy_digest passes unchanged (run after block 1 and in the final suites); all suites pass, none failing (model_v3 291, data 84, gate 17, cards… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | I-D1l is in `inputs.md` and the register with the label and challenge note; the gate hash is updated and reported. | test_legacy_digest passes unchanged (run after block 1 and in the final suites); all suites pass, none failing (model_v3 291, data 84, gate 17, cards… | moved: inputs.md -> model-specs/inputs.md | matches |
| AC4 | Rerun table: `shortfall_lines` empty, or the exact remaining case reported without changing the settlement rule; year-100 rows present for all 14 lin… | test_legacy_digest passes unchanged (run after block 1 and in the final suites); all suites pass, none failing (model_v3 291, data 84, gate 17, cards… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Diff within Touches; no upward import. | test_legacy_digest passes unchanged (run after block 1 and in the final suites); all suites pass, none failing (model_v3 291, data 84, gate 17, cards… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 12 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-account/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: (1) files outside Touches, all mechanical consequences of one register row (code.md rule 26 and the guru's register-row checklist): registr… | Reported by the agent; not independently re-derived. | differs |

### 120c-w6-public-ledger

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | One public ledger by class replaces the state's stake and the fund's bare cash recursion, so household payments and public receipts tie by class, pat… | ready | 6 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block; all suites pass (pre-existing failures reported as on main). | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | no def of test_legacy_digest | not in code |
| AC2 | Household payments equal ledger receipts per path and year, by class, to 1e-9; `dL = receipts + return - payout` to 1e-9; all six phases and a last-y… | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Death and terminal payments are made in the year they occur (the tests would fail under the old next-year catch-up). | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `unpaid_B` is zero in the production path in every test, or the non-zero case is reported as a model error with its inputs. | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Pension is in the assessed base and never in a payment or ledger class; refunds reconcile. | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | Layering R4 test passes; diff within Touches; budgets held. | `test_legacy_digest` passes unchanged and all suites pass: met (10 of 10 suites; data, cards and hooks now pass as well). Payments equal ledger recei… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 11 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: a death in the last simulation year does not exist (deaths need `t < T`; year T is the terminal settlement), so that case is the terminal s… | Reported by the agent; not independently re-derived. | differs |

### 121c-w7-arm-switch-and-withheld-outputs

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A run can choose the household arm. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` passes unchanged after every block; all suites pass. | test_legacy_digest unchanged after every block (met); arm in the run record and the writer's run block (met; the validator warns V12 on the unknown r… | no def of test_legacy_digest | not in code |
| AC2 | `arm` is in the run record and every household-arm output label; the default is `legacy`. | test_legacy_digest unchanged after every block (met); arm in the run record and the writer's run block (met; the validator warns V12 on the unknown r… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A household-arm run completes through `core_run`: I1, the account identity and the ledger identities hold; `unpaid_B` is zero or reported as a model… | test_legacy_digest unchanged after every block (met); arm in the run record and the writer's run block (met; the validator warns V12 on the unknown r… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | M3, M12 and M13 (and any other site 4 or 5 output) are withheld under the household arm and labelled `legacy_only`; no `legacy_only` value is a resul… | test_legacy_digest unchanged after every block (met); arm in the run record and the writer's run block (met; the validator warns V12 on the unknown r… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `runner.py` stays at 360; R4 layering passes; diff within Touches. | test_legacy_digest unchanged after every block (met); arm in the run record and the writer's run block (met; the validator warns V12 on the unknown r… | moved: runner.py -> model/model_v3/runner/runner.py | matches |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 12 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: model_v3/out/writer.py and architecture.md sums were touched (out/ for labels, budget rows: both in Touches); OW3 and OM1 were withheld bey… | Reported by the agent; not independently re-derived. | differs |

### 122c-manifest-arms-and-validator

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Make a household-arm output file valid. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` and every suite pass (including `check_gate`/data suites that pin the manifest). | test_legacy_digest and all four suites pass (met); each validator behaviour has a failing-input test (met); final household file passes, the legacy-l… | no def of test_legacy_digest | not in code |
| AC2 | The validator behaviours above each have a failing-input test. | test_legacy_digest and all four suites pass (met); each validator behaviour has a failing-input test (met); final household file passes, the legacy-l… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A household-arm file with the six ids withheld passes `--final`; the same file labelled legacy fails V7. | test_legacy_digest and all four suites pass (met); each validator behaviour has a failing-input test (met); final household file passes, the legacy-l… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | OT1 under the household arm does not raise and carries the withheld M3 head. | test_legacy_digest and all four suites pass (met); each validator behaviour has a failing-input test (met); final household file passes, the legacy-l… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 9 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: outputs.yml also got arms_by on OT1 (the brief said the six ids and nothing else); without it the validator cannot know which OT1 part is w… | Reported by the agent; not independently re-derived. | differs |

### 123c-fl-horizon-settlement

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Under the household arm the burden run's line flows (`fl`) miss the horizon settlement of year T (about £639bn at the account's centre point), while… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass. | test_legacy_digest unchanged and all suites pass (met) | no def of test_legacy_digest | not in code |
| AC2 | Burden and revenue receipts agree in every year including T under the household arm (test). | receipts agree in every year including T under the household arm (met, test: 100 years, six phases, saving min and median) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The output-list note no longer says "known gap" for the fixed ids. | the note no longer says known gap for the fixed ids (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 5 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 124c-first-household-arm-run

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Produce the first outputs of the household arm and show them to the author as **ranges over labelled scenario grid points**, with the checks that say… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` and all suites pass; no model file changed. | test_legacy_digest and all suites pass: met (10 of 10 suites; model_v3 312 passed); no model file changed: NOT met (out_support.py, the fix above); f… | no def of test_legacy_digest | not in code |
| AC2 | Five grid points run; every result carries its scenario label; no value is called central. | test_legacy_digest and all suites pass: met (10 of 10 suites; model_v3 312 passed); no model file changed: NOT met (out_support.py, the fix above); f… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The checks (I1, account identity, ledger ties, `unpaid_B`, shortfall lines) are reported per grid point and hold, or the failure is reported with its… | test_legacy_digest and all suites pass: met (10 of 10 suites; model_v3 312 passed); no model file changed: NOT met (out_support.py, the fix above); f… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The note shows ranges and the legacy arm only as labelled context. | test_legacy_digest and all suites pass: met (10 of 10 suites; model_v3 312 passed); no model file changed: NOT met (out_support.py, the fix above); f… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 4 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: out_support.py edited (needed to run at all); OT1 and OF1 not run (stop rule); 1,000 paths chosen, though the household arm is identical on… | Reported by the agent; not independently re-derived. | differs |

### 125c-validate-against-099r-moments

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Compare what the household arm implies, untaxed and taxed, with the observed moments the research phase held (099r), so the author can see where the… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` and all suites pass; no model file changed. | test_legacy_digest and all suites pass: met (10 of 10; model_v3 314 passed); no model file changed: met; every row of moments.csv in moments_map.csv… | no def of test_legacy_digest | not in code |
| AC2 | Every row of `moments.csv` is in `moments_map.csv` with a status; every comparison row names its observed value's source and the definitional differe… | test_legacy_digest and all suites pass: met (10 of 10; model_v3 314 passed); no model file changed: met; every row of moments.csv in moments_map.csv… | moved: moments.csv -> research/tables/099r-held-research-moments/moments.csv, moments_map.csv -> results/household-arm-validation/moments_map.csv | matches |
| AC3 | No parameter, register row or label is changed; any suggestion is written as a suggestion in the note. | test_legacy_digest and all suites pass: met (10 of 10; model_v3 314 passed); no model file changed: met; every row of moments.csv in moments_map.csv… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-validation/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 126c-comparators-on-the-account

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Bring back the outputs withheld as `legacy_only`: M3 and M12 (burden against the household arm's untaxed path), M13 (the comparators: stock tax, tax… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass. | test_legacy_digest unchanged (run after the final edit); all five suites pass (model_v3 324, data 96, gate 17, cards 8, hooks 87); each returned id h… | no def of test_legacy_digest | not in code |
| AC2 | Each returned id is computed on the account with the base stated; each id that stays withheld has its reason in the note and keeps `arms: [legacy]`. | test_legacy_digest unchanged (run after the final edit); all five suites pass (model_v3 324, data 96, gate 17, cards 8, hooks 87); each returned id h… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A household-arm output file with the returned ids present and the others withheld passes `validate_outputs.py --final`. | test_legacy_digest unchanged (run after the final edit); all five suites pass (model_v3 324, data 96, gate 17, cards 8, hooks 87); each returned id h… | moved: validate_outputs.py -> model/tools/validate_outputs.py | matches |
| AC4 | No legacy `c` is read under the household arm (a test scans the household path). | test_legacy_digest unchanged (run after the final edit); all five suites pass (model_v3 324, data 96, gate 17, cards 8, hooks 87); each returned id h… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 11 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: (1) the manifest now has no `arms` entry at all, so the data tests that exercised V7 on OW3 and OM1 use a copy of the manifest with `arms:… | Reported by the agent; not independently re-derived. | differs |

### 127c-i1-class-floor

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Two grid points of 124c raise I1 before any output exists: `min_mid` (threshold ratio 0.25, line D5, year 78: non-pension class total -0.0012, net fi… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; the three passing grid points and the account CSVs byte-identical. | no change report line | no def of test_legacy_digest | not in code |
| AC2 | No raise at `min_mid` and `median_high`; each failing line is reported through an alarm with point, line, year and balances. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note says, per case, bookkeeping or economics, with the evidence. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 128c-per-path-market-returns

Location `done/`. Status: ready (start after 132c is merged: both touch `arm.py` and the ledger)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (start after 132c is merged: both touch `arm.py` and the ledger)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Give the household arm real spread across paths, grounded in the process the legacy arm already uses (the JST-based market return paths `g`, T x P),… | ready (start after 132c is merged: both touch `arm.py` and the ledger) | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; the zero-deviation run byte-identical to the fixed-rate run. | `test_legacy_digest` unchanged, 10 of 10 suites pass, zero deviation byte-identical (met). I1, account and ledger ties hold at 3 of 5 points; `min_mi… | no def of test_legacy_digest | not in code |
| AC2 | I1, the account identity and the ledger ties hold in every path and year at the grid points, or the failing path, year and balances are reported (as… | `test_legacy_digest` unchanged, 10 of 10 suites pass, zero deviation byte-identical (met). I1, account and ledger ties hold at 3 of 5 points; `min_mi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Output cells that depend on the market path have P10 <= mean <= P90 with spread; cells that do not (GDP-only, fixed classes) are listed, not describe… | `test_legacy_digest` unchanged, 10 of 10 suites pass, zero deviation byte-identical (met). I1, account and ledger ties hold at 3 of 5 points; `min_mi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The label states market-return risk only. | `test_legacy_digest` unchanged, 10 of 10 suites pass, zero deviation byte-identical (met). I1, account and ledger ties hold at 3 of 5 points; `min_mi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 12 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: `revenue.py` line 146 and the `_pay` refund routing are outside Touches/"settlement rules unchanged"; OW1 values remain in the run output. | Reported by the agent; not independently re-derived. | differs |

### 129r-was-access-and-feasibility-audit

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The author approved the **audit only** of the longitudinal-identification phase, and will not get the UKDS licence: say, with sources, what longitudi… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Every row cites a retrievable source and says what was and was not fetched; a source not reachable is a listed data request. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every model parameter family in the feasibility map has an evidence class and a stated fallback (scenario or unset). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note separates what is direct observation, residual, proxy and scenario; no point estimate is offered for an unidentified cell. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Nothing in the repo outside `docs/research/` changes; `python -I pipeline/check_agent_docs.py` passes. | no change report line | moved: pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py; absent: docs/research/ | differs |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 2 moved, 2 missing. Absent e.g. docs/research/data/129r/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 130c-readable-research-files

Location `done/`. Status: ready (released 2026-11-23: all agents free; low priority, no code dependency; report the 129r file sizes in the note)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (released 2026-11-23: all agents free; low priority, no code dependency; report the 129r file sizes in the note)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Every binary research file under `docs/research/` (PDF, XLSX, XLS, ODS, RTF, DOCX, anything else not plain text) gets a **committed Markdown reading… | ready (released 2026-11-23: all agents free; low priority, no code dependency; report the 129r file sizes in the note) | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every binary under `docs/research/` has a reading copy or an index row saying why not. | every binary has a copy or an index row (met: 38 ok) | absent: docs/research/; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC2 | Copies carry the header and, where capped, a visible truncation note; none is hand-edited. | headers present, caps visible, none hand-edited (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Total added size is reported; if it exceeds 30 MB, stop and report before pushing the RTF block. | added size reported, under 30 MB (met: 26.7 MB) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `pipeline/to_markdown.py --readable` works on a new file; its tests pass; `python -I pipeline/check_agent_docs.py` passes (the new check warns, never… | --readable works on a new file, tests and check_agent_docs pass, the new check only warns (met) | moved: pipeline/to_markdown.py -> project/tools/to_markdown.py, pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py | matches |
| AC5 | No source file moved or changed. | no source file moved or changed (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 4 moved, 3 missing, 1 exists. Absent e.g. docs/agents/code.md, docs/research/readable/, readable/ | not in code |

### 131r-pension-basis-sensitivity-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Find out how much of the starting wealth distribution, and of the 125c gaps (wealth over GDP 6.14 against 7.5; top-decile share 0.41 against about 0.… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every figure in `ifs_published.csv` has a page or figure reference and a `table` or `read from chart` flag. | no change report line | moved: ifs_published.csv -> research/tables/131r-pension-basis-sensitivity/ifs_published.csv | matches |
| AC2 | The ONS-basis column of the side table reproduces the pack's stock exactly; the IFS-basis total reproduces the published mean within the stated error… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note says how much of each 125c gap the basis explains, in numbers, and which gaps remain definitional or unexplained. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Each band carries an evidence class; bands without a published uplift are `unset`. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | No file outside `docs/research/` changes; `python -I pipeline/check_agent_docs.py` passes. | no change report line | moved: pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py; absent: docs/research/ | differs |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 2 moved, 2 missing. Absent e.g. docs/research/data/131r/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 132c-pension-secured-lien

Location `done/`. Status: ready (coordinate with 128c: both touch `arm.py` and the ledger; whichever merges second rebases)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (coordinate with 128c: both touch `arm.py` and the ledger; whichever merges second rebases)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | 127c made exhausted lines report instead of raising, but the cause is economic: at `median_high` the tax on pension gains takes all the non-pension w… | ready (coordinate with 128c: both touch `arm.py` and the ledger; whichever merges second rebases) | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; the three passing grid points and the account CSVs byte-identical. | test_legacy_digest unchanged and all suites pass (met); I1, the account identity and the ledger ties hold with a lien present in six phases and the t… | no def of test_legacy_digest | not in code |
| AC2 | I1, the account identity (to 1e-9) and the ledger ties hold with a lien present, in all six phases and in the terminal year. | test_legacy_digest unchanged and all suites pass (met); I1, the account identity and the ledger ties hold with a lien present in six phases and the t… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `shortfall_lines` and `unpaid_B` at `min_mid` and `median_high` are reported after the change; the floor alarm of 127c no longer fires where the lien… | test_legacy_digest unchanged and all suites pass (met); I1, the account identity and the ledger ties hold with a lien present in six phases and the t… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The pension is reduced only at lien settlement (a test). | test_legacy_digest unchanged and all suites pass (met); I1, the account identity and the ledger ties hold with a lien present in six phases and the t… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: lien_rerun.py is a new script in household-arm-run/ (in Touches); the 132c-block-1 agent named conftest.py and the 127c test change; the ke… | Reported by the agent; not independently re-derived. | differs |

### 133c-kernel-cap-lien

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | With per-path returns (128c, merged) the same excess appears on ordinary paths, not only at `median_high` (`unpaid_B` on 2,776 path-phases at `median… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; the three passing points and the account CSVs byte-identical. | no change report line | no def of test_legacy_digest | not in code |
| AC2 | At `median_high`: I1, the account identity (1e-9) and the ledger ties hold; `shortfall_lines` and `unpaid_B` are reported before and after; the remai… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The floor alarm of 127c (lines with zero units) is reported separately: it is a different failure and this brief does not remove it. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 6 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 134r-lien-deferral-rate-brief

Location `done/`. Status: research complete; awaiting author ruling

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "research complete; awaiting author ruling" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The pension-secured lien (132c) and the Route B lien accrue at `r_def`, which is 0.0 in every run because no register row sets it. | research complete; awaiting author ruling | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Each candidate has quantity, number, years, real or nominal, and source link; numbers marked "read from a fetched page" unless checked against the pr… | candidate quantities, rates, dates/bases and source links recorded | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The proposed row is complete or says why no supportable range exists. | proposed row complete with (J) flags | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `git diff --stat` limited to Touches. | no code or model changes | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 3 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: no friction-log entry; the research workflow itself did not fail. The brief's request to append friction applies only when an instruction,… | Reported by the agent; not independently re-derived. | differs |

### 135c-per-path-alarms-and-ow1

Location `done/`. Status: ready (after 133c merges: both touch the hook and the kernel cap)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (after 133c merges: both touch the hook and the kernel cap)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | 128c left four things unexplained or unapplied. | ready (after 133c merges: both touch the hook and the kernel cap) | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; held points and the fixed-rate account CSVs byte-identical. | test_legacy_digest unchanged and all 10 suites pass (met); fixed-rate held points equal in every shared cell (1,308 cells, 0 differ) and their CSVs n… | no def of test_legacy_digest | not in code |
| AC2 | OW1 is a marker, not a value, under per-path returns (test on the written CSV). | test_legacy_digest unchanged and all 10 suites pass (met); fixed-rate held points equal in every shared cell (1,308 cells, 0 differ) and their CSVs n… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Each of the two I1 alarms has a diagnosis; a bookkeeping cause is fixed, an economic one is reported with balances. | test_legacy_digest unchanged and all 10 suites pass (met); fixed-rate held points equal in every shared cell (1,308 cells, 0 differ) and their CSVs n… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The tie gap is explained or marked not reproducible with the run that was tried. | test_legacy_digest unchanged and all 10 suites pass (met); fixed-rate held points equal in every shared cell (1,308 cells, 0 differ) and their CSVs n… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 9 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: held points compared by cell against a fresh run, since the committed fixed-rate CSV predates 150 later ids. The tolerance residuals are le… | Reported by the agent; not independently re-derived. | differs |

### 136c-household-vs-legacy-decomposition

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | 124c showed the arms agree on some outputs and differ sharply on others, and nobody has said why. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` and all suites pass; no model file changed. | no change report line | no def of test_legacy_digest | not in code |
| AC2 | Each of M1a, M2, M2d, M1 net long, M1c and P6 has a decomposition whose parts reproduce the household and legacy values within a stated error. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note says what each of the M2 and P6 gaps is made of in numbers, what stays unexplained, and lists defects with minimal cases (or says none were… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Scenario labels on every table; no central value, no headline. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 5 moved, 1 missing. Absent e.g. docs/model-v3/household-vs-legacy/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 137c-floor-zero-unit-lines

Location `done/`. Status: ready (after 133c merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (after 133c merged)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | After 133c the floor alarm is the only shortfall left (`min_mid` D4 year 61, D5 year 78; `median_high` D10a year 70 to D1 year 97; about 0.001 to 0.0… | ready (after 133c merged) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; held points and legacy account byte-identical. | (1) `test_legacy_digest` unchanged and passing; all ten suites pass (`model_v3` 350); the three held points and the legacy context at 1,000 paths byt… | no def of test_legacy_digest | not in code |
| AC2 | At `min_mid` and `median_high` the floor alarm is 0 or each remaining case is listed with its balances and cause. | (1) `test_legacy_digest` unchanged and passing; all ten suites pass (`model_v3` 350); the three held points and the legacy context at 1,000 paths byt… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | I1, the account identity and the ledger ties hold at all five points. | (1) `test_legacy_digest` unchanged and passing; all ten suites pass (`model_v3` 350); the three held points and the legacy context at 1,000 paths byt… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: (a) a second mechanism: at `median_mid` with market paths 740 floor line-years remained because the route price was 0 or negative after a s… | Reported by the agent; not independently re-derived. | differs |

### 138c-m2-denominator-and-fund-return

Location `done/`. Status: ready (after 137c and 135c: all three touch `arm.py`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (after 137c and 135c: all three touch `arm.py`)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Two things 136c found. | ready (after 137c and 135c: all three touch `arm.py`) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `test_legacy_digest` unchanged; all suites pass; the legacy arm and `fund_return = safe` outputs byte-identical apart from M2 and M2d. | test_legacy_digest unchanged, 10 of 10 suites pass (met, last full run before the final note edits); safe equal to the run without the key (test); ma… | no def of test_legacy_digest | not in code |
| AC2 | Household M2 and M2d use total wealth; the 136c like-for-like figures (M2 long 0.14 / 0.25 / 0.10) are reproduced by the model's own M2. | test_legacy_digest unchanged, 10 of 10 suites pass (met, last full run before the final note edits); safe equal to the run without the key (test); ma… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | P6, M1c and M1 net carry both fund settings, labelled scenario values with no central value. | test_legacy_digest unchanged, 10 of 10 suites pass (met, last full run before the final note edits); safe equal to the run without the key (test); ma… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 6 moved, 2 missing. Absent e.g. docs/model-v3/household-arm-run/, docs/model-v3/household-vs-legacy/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 01… | superseded |
| Deviations | as instructed | reported: burden.py and architecture.md edited (named above). The write-off at min_mid is 357.7 bn on one path-phase in the first 100 paths. fixed-ra… | Reported by the agent; not independently re-derived. | differs |

### 139c-register-scenario-rows

Location `done/`. Status: ready (after 137c, 135c, 138c: the fund-return switch must exist first; the rows are the last register edit before the…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (after 137c, 135c, 138c: the fund-return switch must exist first; the rows are the last register edit before the first official r… | Status field was not updated when the brief moved to done/ | differs |
| Goal | Enter, as register rows, the four scenario constants that are still named constants or kernel defaults, so each is labelled, ranged and open to chall… | ready (after 137c, 135c, 138c: the fund-return switch must exist first; the rows are the last register edit before the first official run; 2026-11-23… | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Four rows exist, each with low, central, high, class and label; the gate checker passes with the new hash. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `test_legacy_digest` unchanged; all suites pass; the legacy arm byte-identical. | no change report line | no def of test_legacy_digest | not in code |
| AC3 | The before and after table is in the lien note; the household default is the register central and says so. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 6 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 140c-f1-ck1-household-arm-diagnostic

Location `done/`. Status: ready (can start now on the current arm; rerun the fund `market` case after 138c)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (can start now on the current arm; rerun the fund `market` case after 138c)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | 083c measured F1 (share of paths whose short-window P3 is at most a tolerance) under the legacy 3.5% rule: best 50.6% against 75%, structural. | ready (can start now on the current arm; rerun the fund `market` case after 138c) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Reproducible from a command in the note; a second run is identical; the household points reproduce the 124c fund path at the common point (state the… | (1) reproducible from a command, second run identical (`cmp` on all `f1` and `ck1` outputs), 124c fund path reproduced at the common point to 12 digi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Tables as in 083c for the household arm at the `safe` setting, and the `market` setting if 138c is merged. | (1) reproducible from a command, second run identical (`cmp` on all `f1` and `ck1` outputs), 124c fund path reproduced at the common point to 12 digi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note states the feasibility result without a recommendation. | (1) reproducible from a command, second run identical (`cmp` on all `f1` and `ck1` outputs), 124c fund path reproduced at the common point to 12 digi… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/model-v3/f1-household/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: 12 of 135 cells (`min_mid` 2, `max_mid` 2, `median_high` 8) raised the arm's I1 alarm and are recorded, not worked around. 200 paths (as th… | Reported by the agent; not independently re-derived. | differs |

### 145r-withdrawal-and-saving-evidence

Location `done/`. Status: ready (research only; can start now; feeds 147c and 148c)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (research only; can start now; feeds 147c and 148c)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Two labelled scenario axes need evidence before any code: (1) **pension withdrawal** (the pension is never drawn in life today; a ruling made it a ma… | ready (research only; can start now; feeds 147c and 148c) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Every figure has a page and flag; each proposed rate or ratio has an evidence class and challenge note; `unset` parts are listed. | every figure has a page and flag, each rate or ratio an evidence class and a challenge note, unset parts listed (met; BN236 and RF figures asserted o… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Withdrawal rates exist by the model's age stages, or the gap is stated; saving shapes exist for the 14 lines (decile lines and the tail), scaled to t… | every figure has a page and flag, each rate or ratio an evidence class and a challenge note, unset parts listed (met; BN236 and RF figures asserted o… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Nothing outside `docs/research/` changes; `python -I pipeline/check_agent_docs.py` exits 0. | every figure has a page and flag, each rate or ratio an evidence class and a challenge note, unset parts listed (met; BN236 and RF figures asserted o… | moved: pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py; absent: docs/research/ | differs |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 2 missing, 1 moved. Absent e.g. docs/research/145r-*.md, docs/research/data/145r/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 146r-gdp-growth-and-top-tail-evidence

Location `done/`. Status: ready (research only; can start now; feeds 147c and 148c)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (research only; can start now; feeds 147c and 148c)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | (1) **Per-path GDP growth.** Every household-arm path has the same real GDP growth (0.0157 a year), so fund-to-GDP ratios, burden shares and M15a/b c… | ready (research only; can start now; feeds 147c and 148c) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Every figure has a page and flag; each parameter or scaling has an evidence class and challenge note; `unset` parts and open rulings listed. | figures have page and flag, parameters an evidence class and challenge, unset parts and open rulings listed (met; AST figures asserted on their pages… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The top-1% share of the pack's own lines is computed and stated, with the command. | figures have page and flag, parameters an evidence class and challenge, unset parts and open rulings listed (met; AST figures asserted on their pages… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Nothing outside `docs/research/` changes; `python -I pipeline/check_agent_docs.py` exits 0. | figures have page and flag, parameters an evidence class and challenge, unset parts and open rulings listed (met; AST figures asserted on their pages… | moved: pipeline/check_agent_docs.py -> project/tools/check_agent_docs.py; absent: docs/research/ | differs |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 2 missing, 1 moved. Absent e.g. docs/research/146r-*.md, docs/research/data/146r/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: the brief assumed the AST range was above the pack and the offset would be for added wealth; it is below, so the settings reduce the top st… | Reported by the agent; not independently re-derived. | differs |

### 147c-stock-and-saving-switches

Location `done/`. Status: ready (code; after 139c and the evidence in 145r and 146r; touches `arm.py`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (code; after 139c and the evidence in 145r and 146r; touches `arm.py`)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Two labelled switches, both off by default, so every existing output is byte-identical until they are used. | ready (code; after 139c and the evidence in 145r and 146r; touches `arm.py`) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Both switches off: all suites pass, all outputs byte-identical; `test_legacy_digest` unchanged. | no change report line | no def of test_legacy_digest | not in code |
| AC2 | With them on, I1, the account identity and the ledger ties hold at all five points. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The note reports concentration under each setting against 0.50 and says each is a labelled scenario with no fitted value. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 5 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 148c-withdrawal-heir-floor-and-gdp-paths

Location `done/`. Status: ready (code; after 147c and the evidence in 145r and 146r; touches `arm.py`, `pension_lien.py`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (code; after 147c and the evidence in 145r and 146r; touches `arm.py`, `pension_lien.py`)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Three labelled switches, off by default, so every existing output is byte-identical until used. | ready (code; after 147c and the evidence in 145r and 146r; touches `arm.py`, `pension_lien.py`) | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | All three switches off: all suites pass, all outputs byte-identical; `test_legacy_digest` unchanged. | no change report line | no def of test_legacy_digest | not in code |
| AC2 | With them on, I1, the account identity and the ledger ties hold at all five points; floor write-offs are reported. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The notes say which quantities scale with the GDP path and show the spread, with no headline number. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. docs/model-v3/household-arm-run/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: grid points chosen by me (min_mid and median_high, the 127c lien points; the brief names none); added flow_ties.py and a fix in flow_switch… | Reported by the agent; not independently re-derived. | differs |

### 149c-death-phase-count-diagnostic

Location `done/`. Status: ready (read-only diagnostic; can start now)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (read-only diagnostic; can start now)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | 140c found that no schedule is feasible even on a constant 4.74% path, and traced it to timing, not volatility: with six death phases and a 30-year g… | ready (read-only diagnostic; can start now) | 2 acceptance criteria rowed below. | cannot tell |
| AC1 | Reproducible from commands in the note; a second run is identical; the 6-phase rows reproduce the 140c numbers at the common point (state the check). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The note states whether the cycle depends on the phase count, with the table, and says what it does to F1 and the first shortfall year; it does not r… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/model-v3/death-phases/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
