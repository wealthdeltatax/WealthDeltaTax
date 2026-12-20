# Brief audit, part A: briefs 001 to 099

Brief 467c, part of the 418c audit. Method: for each brief, what it instructs, what its change report says was done, and what the repository contains at main. Nothing here says which side is right; the author judges each row.

How the rows were made (read this before judging a status):
- One row for the Status line against the folder (`done/` or `open/`), one for the Goal, one per acceptance criterion, one for the files the brief names, and one for deviations the change report admits. The brief's Decisions and Design prose are not rowed one by one; only the paths, tests, line limits and levers they name are checked, through the Files row and the criteria.
- The code side was checked by script where a criterion names a file, a test or a line limit, and cites the path or test. A criterion that states a behaviour or a measured number with no named file or test is `cannot tell`: it was not re-run.
- Paths in these briefs predate the 2026-11-17 restructure (`docs/`, `registry/`, `source/`, `pipeline/`, `Tools/`, `model_v3/`). A path found at a new location is read as present (the same name, not compared by content). A path in a directory that no longer exists is `superseded` by the restructure (briefs 009c, 010s, 044c).
- `git diff --stat` criteria are `cannot tell`: the history is squashed and renamed, so the merged diff cannot be rebuilt at main.
- Briefs 001 to 099 are mostly guru, site, research and write lanes; the code side there is the repository file, not a function.

## Tables, briefs 001 to 049

### 001c-model-audit

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Know exactly what model v1 and model v2 compute, where each is wrong or needlessly complicated, and which outputs the papers need, so model v3 can be… | built (merged) | 4 acceptance criteria rowed below. | matches |
| AC1 | Each stage's checkpoint file exists and meets its check. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `git diff --stat main` shows changes only under `docs/model-audit/`. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| AC3 | Each claim about the code cites a file and function name. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Every error carries a number or a reproducible check, not only a description. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 3 missing, 2 moved, 1 moved?. Absent e.g. WDT_Params.toml, docs/model-audit/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 002g-repo-triage

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Survey the repository as it stands and produce the final, ordered list of cleanup and consolidation briefs, so work is not started from the audit alo… | built (merged) | 3 acceptance criteria rowed below. | matches |
| AC1 | A written list of briefs with a one-line goal, dependencies and an order. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every duplicate named above has a disposition (keep, merge, delete, or ask) recorded in a brief. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Exactly one source of truth is named for each of: agent rules, model conventions, site architecture, paper style. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 21 paths | — | 21 named paths: 15 missing, 3 moved?, 2 moved, 1 exists. Absent e.g. Tools/*.skill, claude/skills/, docs/ | not in code |

### 003s-output-and-ci-hygiene

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Stop tracking generated reports and editor state, and remove the debug step from the deploy workflow. | built (merged) | 1 acceptance criteria rowed below. | matches |
| AC1 | The deploy workflow still builds and deploys; no tracked generated report remains at the repo root. | (1) workflow still builds: the same steps ran locally (scrape, glossary, anchors, preprocess exit 0; `quarto render _build` exit 0, 53 pages); the Ac… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 7 missing, 4 moved, 1 exists. Absent e.g. check*.txt, check.txt, check2.txt. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 004s-refresh-stale-reference-docs

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Make the site architecture doc true again. | ready | 1 acceptance criteria rowed below. | cannot tell |
| AC1 | Every path and script named in the architecture doc exists, or the doc says it is planned. | every path and script named in backticks exists or is documented as missing/generated. Measured with a script over the doc's backticked names: the on… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 4 moved, 1 missing. Absent e.g. wdt-site/ | not in code |
| Deviations | as instructed | reported: not split by topic. The doc is 32 KB (target about 15 KB). Splitting would add files outside `Touches`, and `docs/agents/web.md` names this… | Reported by the agent; not independently re-derived. | differs |

### 005g-tools-and-skills-cleanup

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Leave one copy of each skill and no copy of any rule outside `docs/agents/`. | built (merged) | 1 acceptance criteria rowed below. | matches |
| AC1 | `git ls-files Tools` lists exactly the five role `.skill` files and `repo-scaffold.skill`; `grep` finds no rule text in a stub. | `git ls-files Tools` lists exactly the five role `.skill` files and `repo-scaffold.skill`: met. No rule text in a stub: met (each SKILL.md is 10 line… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 7 missing, 2 moved, 1 moved?. Absent e.g. Tools/, Tools/*.skill, Tools/SS/ | not in code |
| Deviations | as instructed | reported: top-level deletions were already done (author's move); only `Tools/SS/` remained. | Reported by the agent; not independently re-derived. | differs |

### 006c-model-folders-and-duplicates

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Take the dead weight out of the two legacy model folders without touching anything model v3 might need as input. | built (merged) | 4 acceptance criteria rowed below. | matches |
| AC1 | No tracked `.bak`, `SS` or `_backups` path remains under `model/` or `model_new_2/`. | no change report line | present: model/; absent: model_new_2/ | differs |
| AC2 | Expected tracked-file drop of about 226 files and about 37 MB (`du -sh model_new_2/SS` is 37 MB); report the actual number from `git ls-files` and `d… | no change report line | absent: model_new_2/SS; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC3 | `model/` and `model_new_2/` core imports still resolve. | no change report line | present: model/; absent: model_new_2/ | differs |
| AC4 | Repo size reported before and after (`git count-objects -vH`; the pack will not shrink because history stays). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 30 paths | — | 30 named paths: 28 missing, 1 moved?, 1 exists. Absent e.g. --include=*.py, 5_3_VAL_tables.py, 5_4_VAL_charts.py | not in code |
| Deviations | as instructed | reported: import check run with sys.path.insert(0, '.') because the literal command cannot work under -I; the author approved the wording fix and the… | Reported by the agent; not independently re-derived. | differs |

### 007w-crosslink-repair

Location `done/`. Status: dropped (obsolete under the restructure, 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| All instructions | Clear the crosslink errors once the author's rewrite settles the section structure. | dropped (obsolete under the restructure, 2026-11-17; retired) | The v3 rebuild and the 2026-11-17 restructure removed the area this brief touched; no instruction is carried out. | superseded |

### 008g-docs-and-naming-housekeeping

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Give every file directly under `docs/` an owner in `OVERVIEW.md`, and fix the filenames that contain spaces or a `(1)` suffix, without deleting anyth… | built (merged) | 3 acceptance criteria rowed below. | matches |
| AC1 | No `(1)` suffix remains in a tracked filename, and no file directly under `docs/` has a space in its name. Spaces remain in `Rates Data/` (folder), `… | no `(1)` in tracked names: met. No space in names directly under `docs/`: met. Every docs/ file listed with an owner: met. No reference to an old nam… | absent: docs/, Data/, Research/ | not in code |
| AC2 | Every file directly under `docs/` is listed in `OVERVIEW.md` with an owner. | no `(1)` in tracked names: met. No space in names directly under `docs/`: met. Every docs/ file listed with an owner: met. No reference to an old nam… | moved: OVERVIEW.md -> project/OVERVIEW.md; absent: docs/ | differs |
| AC3 | `grep -rn` for each old name finds no reference. | no `(1)` in tracked names: met. No space in names directly under `docs/`: met. Every docs/ file listed with an owner: met. No reference to an old nam… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 16 paths | — | 16 named paths: 9 moved, 7 missing. Absent e.g. Codes.md, Data/, Tools/ | not in code |
| Deviations | as instructed | reported: the first criterion asked for no spaces in any tracked name except two; many more exist in kept input data and `SS` folders, so I narrowed… | Reported by the agent; not independently re-derived. | differs |

### 009c-retire-legacy-models

Location `done/`. Status: ready now (057c is paused and 148c has merged; 009c touches none of their files); Agent 3; runs before 044c L1 (rewritt…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready now (057c is paused and 148c has merged; 009c touches none of their files); Agent 3; runs before 044c L1 (rewritten 2026-11-24)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Take the legacy models out of the tree, keeping what model v3 still reads, so the move that follows is smaller and the duplicate names are gone. | ready now (057c is paused and 148c has merged; 009c touches none of their files); Agent 3; runs before 044c L1 (rewritten 2026-11-24) | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | The tag exists on the remote; `model_v1`, `model_v2` and `audit_d0` are not in the tree. | tree without the three folders: MET; the four kept files exist: MET; `build_gbr.py` reproduces the pack byte for byte (run in a full clone; `git stat… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `data/jst/jst_r6.json`, `data/wid/wid_long.csv`, `wid_download.py` and `WID_Data_Guide.md` exist; `build_gbr.py` reproduces the pack byte for byte. | tree without the three folders: MET; the four kept files exist: MET; `build_gbr.py` reproduces the pack byte for byte (run in a full clone; `git stat… | present: data/jst/jst_r6.json, data/wid/wid_long.csv; moved: wid_download.py -> data/wid/wid_download.py, WID_Data_Guide.md -> data/wid/WID_Data_Guide.md | matches |
| AC3 | The legacy digest, the `inputs.json` hash and all model suites pass; any web check that fails because it read `model_v1` is listed (R5); `check_agent… | tree without the three folders: MET; the four kept files exist: MET; `build_gbr.py` reproduces the pack byte for byte (run in a full clone; `git stat… | moved: inputs.json -> data/input-register/inputs.json, check_agent_docs.py -> project/tools/check_agent_docs.py | matches |
| AC4 | Change report lists size removed and the restore command. | tree without the three folders: MET; the four kept files exist: MET; `build_gbr.py` reproduces the pack byte for byte (run in a full clone; `git stat… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 25 paths | — | 25 named paths: 12 moved, 5 missing, 4 exists, 3 moved?, 1 glob. Absent e.g. WDT_Params.toml, docs/agents/*, docs/model-lessons/. Missing paths belong to dirs removed by the 2026-11-17 restructure (0… | superseded |

### 010s-rename-model-folders

Location `done/`. Status: built (merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Name the folders for what they are: `model/` becomes `model_v1/` and `model_new_2/` becomes `model_v2/`, without breaking the live site. | built (merged) | 3 acceptance criteria rowed below. | matches |
| AC1 | `git ls-files / grep -E '^(model/model_new_2)/'` is empty. | (1) `git ls-files / grep -E '^(model/model_new_2)/'` is empty: met (0). (2) `find _site -type f / sort` before and after the rename: identical, 157 f… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The site build output is the same set of files as before (compare `find _site -type f / sort` before and after), and the GitHub Action on `main` is g… | (1) `git ls-files / grep -E '^(model/model_new_2)/'` is empty: met (0). (2) `find _site -type f / sort` before and after the rename: identical, 157 f… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `/model/wdt_core.py` and `/model/WDT_Params.toml` are still published. | (1) `git ls-files / grep -E '^(model/model_new_2)/'` is empty: met (0). (2) `find _site -type f / sort` before and after the rename: identical, 157 f… | absent: /model/wdt_core.py, /model/WDT_Params.toml | not in code |
| Files named in Touches and Design | 29 paths | — | 29 named paths: 16 missing, 10 moved, 3 exists. Absent e.g. /model/, /model/WDT_Params.toml, /model/wdt_core.py | not in code |
| Deviations | as instructed | reported: `OVERVIEW.md` and `STATUS.md` not edited (guru owns them); `docs/lane-plan.html`, audit docs, briefs and `decisions.md` left as written. | Reported by the agent; not independently re-derived. | differs |

### 011g-model-v3-design

Location `done/`. Status: done (stages A to D complete; 040g D2 approved 2026-11-18); retired

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Design model v3 as a range model with three headline outputs, so that each build brief written afterwards is small, staged and measurable. | done (stages A to D complete; 040g D2 approved 2026-11-18); retired | 4 acceptance criteria rowed below. | matches |
| AC1 | Stages A, A2, B, C and D checkpoints exist and meet their checks. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `git diff --stat` shows no change to `model_v1/`, `model_v2/`, `source/` or `pipeline/`. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| AC3 | Every requirement R1 to R11 appears in `acceptance.md` with its criterion. | no change report line | moved: acceptance.md -> model-specs/acceptance.md | matches |
| AC4 | The author has approved stage A and stage A2 before stage B starts, and stage D before any build brief starts. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 moved, 2 missing. Absent e.g. docs/briefs/, docs/model-v3/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 012r-v3-input-register

Location `done/`. Status: built (merged 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Give model v3 a sourced range for every input that moves the headlines, so the guru can run the tornado and stage C can fix the architecture. | built (merged 2026-11-17; retired) | 6 acceptance criteria rowed below. | matches |
| AC1 | Every tier 1 and tier 2 driver D1 to D11 has rows, or a line stating why not (D2 and D3 are levers; D8 is fixed by the papers and recorded). | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; the row count and the count of rows marked judgement are reported, and judgement rows are listed together. | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Every source has a date accessed and a licence note; every redistribution restriction is listed. | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The tail dataset is named with its licence. | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The M2 check and the Green Book check each report a number or a stated difference. | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` shows only the Touches list. | D7, D8, D11 each have a documented range: met (D7 and D8 ranges come from v2 model output in the repo, not independent sources; the short reserve has… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 6 missing, 5 moved, 1 moved?. Absent e.g. docs/research/, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: brief-suggestions.md edited (the AGENTS.md route for a problem outside the brief). RATES read from the repo copy, not the site. | Reported by the agent; not independently re-derived. | differs |

### 013g-restructure-the-series

Location `done/`. Status: done, retired 2026-11-17 (stages A to E passed; the rewrite runs as writing briefs after the data gate, `docs/restructu…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Replace the 33 long, semilinear papers with a hub (general-reader whitepaper, problem first), about 12 short spokes and a few standalone papers, all… | done, retired 2026-11-17 (stages A to E passed; the rewrite runs as writing briefs after the data gate, `docs/restructure/order.md`) | 4 acceptance criteria rowed below. | matches |
| AC1 | Stages A to E checkpoints exist and meet their checks. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `git diff --stat` shows no change to `source/`, `pipeline/`, `site/`, `model_v1/` or `model_v2/`. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| AC3 | The author has approved each stage before the next starts. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The gate is written into `order.md` and no spoke exists before it opens. | no change report line | moved: order.md -> website/notes/order.md | matches |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 moved, 2 missing. Absent e.g. docs/briefs/, docs/restructure/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 014g-h1-problem-outputs

Location `done/`. Status: built (merged and integrated 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Give hub section H1 (the problem) evidence: define the three problem outputs and three data facts so the hub can state the problem without the tax. | built (merged and integrated 2026-11-17; retired) | 3 acceptance criteria rowed below. | matches |
| AC1 | Every listed output has all five items above. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every input is an `inputs.md` ID or flagged `MISSING`. | no change report line | moved: inputs.md -> model-specs/inputs.md | matches |
| AC3 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 5 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 015g-welfare-outputs

Location `done/`. Status: built (merged and integrated 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Define OW1 to OW3 (certainty-equivalent welfare, CGT lock-in cost, concentration and contribution envelope) so that they are produced by the same v3… | built (merged and integrated 2026-11-17; retired) | 3 acceptance criteria rowed below. | matches |
| AC1 | Every listed output has all five items above. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every input is an `inputs.md` ID or flagged `MISSING`. | no change report line | moved: inputs.md -> model-specs/inputs.md | matches |
| AC3 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 5 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 016g-supporting-outputs

Location `done/`. Status: built (merged and integrated 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Define the supporting outputs the ledger found missing, so the manifest is complete before stage C. | built (merged and integrated 2026-11-17; retired) | 3 acceptance criteria rowed below. | matches |
| AC1 | Every listed output has all five items above. | (1) every listed output has all five items: met, eight of eight sections checked by pattern (metric row, inputs, `outputs.yml` line, claim, and the p… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every input is an `inputs.md` ID or flagged `MISSING`. | (2) every input is an `inputs.md` ID or MISSING: met, every cited ID found in `inputs.md` (none absent), five MISSING flagged | moved: inputs.md -> model-specs/inputs.md | matches |
| AC3 | `git diff --stat` shows only the Touches list. | (3) `git diff --stat` shows only the Touches list: see Verification | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 5 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 017s-site-ids-and-registry

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Fix the ID scheme, the URL map and what happens to the old registry, anchors, crosslinks and old paper pages, so the site build can be redesigned. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | A table of every new page: id, title, URL, type (hub, spoke, appendix, standalone, data). | table of every new page, met (section 2) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A table of all 33 old papers with the action for each. | table of all 33 old papers, met (section 3, 33 rows checked against the source shortcodes) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Every registry and generated file has a stated fate (keep, change, retire). | every registry and generated file has a fate, met (section 5) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | A migration order with a deployable state after each step. | migration order with a deployable state after each step, met (section 7) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | `git diff --stat` shows only the Touches list, met (see Verification) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 15 paths | — | 15 named paths: 8 missing, 7 moved. Absent e.g. anchors.yml, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: the change report is pasted into Implementation notes (change-report rule), which is outside the progress block but inside this brief file | Reported by the agent; not independently re-derived. | differs |

### 018s-hooks-and-build

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Design how a hook becomes a value at build time: the file the model writes, the resolver, draft and release builds, and the generated Data block with… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | The data file schema is complete enough to write a validator, and is stated for the three summary forms in `outputs.yml`. | no change report line | moved: outputs.yml -> model-specs/outputs.yml | matches |
| AC2 | Every hook form of template section 4 has a resolution rule and an error case. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The worked example round-trips: hook, data entry, rendered text, Data block row. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Where the schema needs a field the manifest lacks, it is listed as a question. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 6 missing, 4 moved. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: the template's single `#BAND` field is extended to `#key:value,key:value` (Q3), and its example `wealth_band:top` has no vocabulary in the… | Reported by the agent; not independently re-derived. | differs |

### 019s-figures-renderer

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Design how a figure block becomes a chart and its reference table, with one visual system across the series. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every `kind` in `outputs.yml` has a drawing rule. | every `kind` in `outputs.yml` has a drawing rule, met (section 6; seven values checked by grep against the file); band and three-schedule rule stated… | moved: outputs.yml -> model-specs/outputs.yml | matches |
| AC2 | The rule for uncertainty bands and for the three schedules is stated and shown on a fixture description. | every `kind` in `outputs.yml` has a drawing rule, met (section 6; seven values checked by grep against the file); band and three-schedule rule stated… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The table and CSV come from the same data as the drawing, and the document says how that is guaranteed. | every `kind` in `outputs.yml` has a drawing rule, met (section 6; seven values checked by grep against the file); band and three-schedule rule stated… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Accessibility and print are covered. | every `kind` in `outputs.yml` has a drawing rule, met (section 6; seven values checked by grep against the file); band and three-schedule rule stated… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | every `kind` in `outputs.yml` has a drawing rule, met (section 6; seven values checked by grep against the file); band and three-schedule rule stated… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 6 missing, 3 moved. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: the change report is pasted into Implementation notes outside the progress block, inside this brief file | Reported by the agent; not independently re-derived. | differs |

### 020w-spoke-checker

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Specify the checker for spokes that replaces `check_wdt_format.py` for the new shape: every check, severity, input and an example pass and fail. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Each template rule that can be checked has a check with a severity. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Each check has one passing and one failing example. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Manual-only rules are listed, with the reason. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The old checker's checks are each marked carried over, changed or retired. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 6 missing, 3 moved. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 021s-navigation-and-routing

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Design the flat site: page types, navigation, the hub page and its reader-routing block, spoke and appendix page layout, and where standalone papers… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every page type has a layout stated in words or a sketch. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The routing block is specified as a data file with fields. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The navigation reaches every page in at most two clicks from the hub. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Standalone papers and the data layer have a stated place. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 6 missing, 3 moved, 1 moved?. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 022r-wealth-returns-mobility

Location `done/`. Status: built (merged 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Source the wealth-distribution and return inputs that the problem outputs and the envelope and feasibility outputs lack. | built (merged 2026-11-17; retired) | 4 acceptance criteria rowed below. | matches |
| AC1 | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | every request has rows or a stated reason: met (partly sourced, with the nearest evidence stated, for 014g 1, 2, 3, 015g persistence, M-2 and M-3; fu… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | every request has rows or a stated reason: met (partly sourced, with the nearest evidence stated, for 014g 1, 2, 3, 015g persistence, M-2 and M-3; fu… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | An empty-cell check passes on the tables. | every request has rows or a stated reason: met (partly sourced, with the nearest evidence stated, for 014g 1, 2, 3, 015g persistence, M-2 and M-3; fu… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | every request has rows or a stated reason: met (partly sourced, with the nearest evidence stated, for 014g 1, 2, 3, 015g persistence, M-2 and M-3; fu… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 missing, 2 moved. Absent e.g. docs/research/, model_v2/wid_out/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 023r-tax-and-gains-data

Location `done/`. Status: built (merged 2026-11-17; retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Source the tax and capital-gains data that the lifetime-rate, tax-mix and lock-in outputs lack. | built (merged 2026-11-17; retired) | 4 acceptance criteria rowed below. | matches |
| AC1 | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | An empty-cell check passes on the tables. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 3 missing, 2 moved. Absent e.g. docs/research/, registry/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 024r-households-and-welfare-parameters

Location `done/`. Status: done, merged, retired 2026-11-17 (014g 11 met by the follow-up that read the ONS workbook; 014g 12 not met, see `docs/d…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Source the household, migration and welfare-parameter inputs that the non-payer, migration and welfare outputs lack. | done, merged, retired 2026-11-17 (014g 11 met by the follow-up that read the ONS workbook; 014g 12 not met, see `docs/decisions.md`) | 4 acceptance criteria rowed below. | matches |
| AC1 | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | An empty-cell check passes on the tables. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 3 missing, 2 moved. Absent e.g. docs/research/, registry/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 025w-ledger-shortcode-reassignment

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The author split S11 into FIRST and WIDER and S12 into UNCER, LIMIT and FALS and gave every spoke a shortcode. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | No row has an S id as its destination; every row has a shortcode, a standalone code or a drop reason. | (1) no S id as destination: met (grep, 0 rows). (2) words kept per shortcode listed and every page over 6,000 has a proposed split: met (ledger.md 2… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Words kept per shortcode are listed, and every page over 6,000 words has a proposed split. | WIDER is over by 54 words and has no seam, so no split is proposed). (3) map.md sections 4 and 7 use shortcodes only: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `map.md` sections 4 and 7 use shortcodes only. | sections 3 also converted |  | cannot tell |
| AC4 | Proposed new outputs are listed, not added. | S numbers remain only in the ids note and decision history. (4) proposed new outputs listed, not added: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | the finding is that none are needed, but the former S12 outputs need FALS added to `element:` (ledger.md 9.3). (5) git diff --stat shows only the Tou… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 6 moved, 4 moved?, 4 missing. Absent e.g. pipeline/, registry/, site/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 026g-stage-d-merge-and-rewrite-order

Location `done/`. Status: done, merged, retired 2026-11-17

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Close stage D with one reviewed site and pipeline requirements document, then write the order in which the spokes are written and the condition that… | done, merged, retired 2026-11-17 | 5 acceptance criteria rowed below. | matches |
| AC1 | `site.md` exists, links all five siblings, and leaves no unresolved conflict that is not a numbered question. | no change report line | moved: site.md -> website/notes/site.md | matches |
| AC2 | `order.md` lists every page, the gate, the writing briefs plan and the questions. | no change report line | moved: order.md -> website/notes/order.md | matches |
| AC3 | The gate is written as checks, not as a feeling. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | No spoke or hub prose is written. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 23 paths | — | 23 named paths: 14 moved, 7 missing, 2 moved?. Absent e.g. docs/restructure/site/, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 027r-tier1-tornado

Location `done/`. Status: done, merged

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Show which inputs move the headline results most, before model stage C is designed, so stage C spends its effort where the uncertainty is. | done, merged | 6 acceptance criteria rowed below. | matches |
| AC1 | Every tier 1 and tier 2 input with a range appears with low, central, high and swing on at least M1. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Tornado ordering for M1, M2, M4a and M3 is shown, or the output is marked not reachable with the reason. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The 0.5-point cut-off is applied and listed. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The ε · g · ω back-out against 7.34% is shown with its arithmetic. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Every number traces to a register row id; a number that does not is labelled assumption. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 5 moved, 5 missing. Absent e.g. docs/model-v3/tornado/, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 028r-non-payer-share-by-decile

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Fill the one household input still missing: the share of adults who would pay nothing under WDT (below the threshold W_min), by income decile of all… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Each row has twelve cells and a unique id; sources have date accessed and licence. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The joint-distribution route is stated, or the gap is stated with the nearest proxy. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No row is filled with a figure that has no source. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 missing, 2 moved. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 029s-page-registry-and-ids

Location `done/`. Status: done, merged 2026-11-18 (author accepted ids old-<stem> and the 15 menu labels)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Replace the paper-only registry with `registry/pages.yml`, so every page (33 legacy, new spokes, pending, calculators) has one row, and make the buil… | done, merged 2026-11-18 (author accepted ids old-<stem> and the 15 menu labels) | 4 acceptance criteria rowed below. | matches |
| AC1 | `pages.yml` has one row per page named above and validates in the tests. | no change report line |  | cannot tell |
| AC2 | The local site build (the command in `docs/agents/web.md`) passes and the list of output pages and URLs is identical to the build before the change (… | no change report line | absent: docs/agents/web.md; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC3 | Colliding legacy and new URLs are reported by a test, not silently overwritten. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 17 paths | — | 17 named paths: 8 moved, 7 missing, 2 moved?. Absent e.g. /draft/<id>.html, /fisc.html, model_v1/ | not in code |

### 030c-data-interface

Location `done/`. Status: done, merged 2026-11-18 (guru fixed the manifest units; rulings in `docs/restructure/site/hooks.md`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Turn the register and the metric register into machine-readable files, and write the validator for the output data file, so the resolver, figures and… | done, merged 2026-11-18 (guru fixed the manifest units; rulings in `docs/restructure/site/hooks.md`) | 4 acceptance criteria rowed below. | matches |
| AC1 | `inputs.json` has 269 entries and `metrics.json` agrees with `outputs.yml`. | no change report line | moved: inputs.json -> data/input-register/inputs.json, metrics.json -> data/input-register/metrics.json | matches |
| AC2 | The validator passes the fixture in fixture mode, fails it in final mode, and reports every V rule it implements. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The two findings above are in the change report. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 10 moved, 4 missing. Absent e.g. docs/model-v3/, site/, source/ | not in code |

### 031s-calculators-relabel

Location `done/`. Status: done, merged 2026-11-18 (author: merge the label; the revenue calculator stays broken until the old series is retired;…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Label the three existing calculators as based on the retired model, so no reader takes them for the new model's results, with no change to what they… | done, merged 2026-11-18 (author: merge the label; the revenue calculator stays broken until the old series is retired; avoidance.html also shows the… | 3 acceptance criteria rowed below. | matches |
| AC1 | Each of the four pages shows the label. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The calculators' results for three fixed inputs are identical before and after (record the inputs and results). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 4 moved, 1 missing. Absent e.g. /retired.html | not in code |

### 032r-sidecars-lit-figures-and-inputs-display

Location `done/`. Status: done, merged by the agent 2026-11-18; guru accepted the new input unit tags (`hooks.md` rulings), retired

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Provide the two data files the hook resolver needs and the register does not hold: the published figures that spokes quote from the literature, and a… | done, merged by the agent 2026-11-18; guru accepted the new input unit tags (`hooks.md` rulings), retired | 4 acceptance criteria rowed below. | matches |
| AC1 | `inputs-display.yml` covers all 269 rows with a unit tag and decimals; ambiguous rows are noted. | no change report line | moved: inputs-display.yml -> data/input-register/inputs-display.yml | matches |
| AC2 | Every `lit-figures.yml` entry cites a held source with the figure as quoted; none is from memory. | no change report line | moved: lit-figures.yml -> website/registry/lit-figures.yml | matches |
| AC3 | The check script passes. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 8 moved, 2 missing, 1 moved?. Absent e.g. pipeline/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 033c-gate-checker

Location `done/`. Status: done, merged 2026-11-18 (the eight assumed formats accepted by the guru; `order.md` rulings)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Make "the data gate is open" a command, not an opinion: one script that tests the five gate checks for a page or for all 26 units. | done, merged 2026-11-18 (the eight assumed formats accepted by the guru; `order.md` rulings) | 4 acceptance criteria rowed below. | matches |
| AC1 | With today's repository, `--all` exits non-zero and names the failing checks with reasons. | --all on today's repo exits 1 and names failing checks with reasons (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A synthetic fixture with every input present exits 0. | synthetic complete fixture exits 0 (met, test_complete_fixture_all_open) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | G3 counts 87 flagged rows today and reports them as pending. | G3 counts 87 flagged rows and reports them pending (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | git diff --stat shows only the Touches list (met). | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 moved, 1 moved?, 1 missing. Absent e.g. tests/gate/ | not in code |
| Deviations | as instructed | reported: needs table is inside check_gate.py, because Touches allows no separate data file. | Reported by the agent; not independently re-derived. | differs |

### 034c-page-cards

Location `done/`. Status: done, merged, retired 2026-11-18

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Generate one page card per page from the ledger, the manifest and the register, so a writer starts from a card that cannot drift from them. | done, merged, retired 2026-11-18 | 4 acceptance criteria rowed below. | matches |
| AC1 | 26 cards exist; the kept-word totals agree with `ledger.md` section 2 (listed in the change report). | no change report line |  | cannot tell |
| AC2 | Every `element:` entry of `outputs.yml` appears on exactly the cards of its pages. | no change report line | moved: outputs.yml -> model-specs/outputs.yml | matches |
| AC3 | Rerunning the script changes nothing. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 3 missing, 3 moved. Absent e.g. docs/restructure/pages/, docs/restructure/pages/<ID>.md, tests/cards/ | not in code |

### 035g-model-v3-stage-c

Location `done/`. Status: done: C1 approved by the author 2026-11-18 (retired)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Close the design questions the tier 1 tornado opened (the mean return, the sign of revenue, the rate that the identity needs), so that the architectu… | done: C1 approved by the author 2026-11-18 (retired) | 4 acceptance criteria rowed below. | matches |
| AC1 | `stage-c-decisions.md` answers all eight items with the author's date; item 4 is answered after 036r lands or is marked open with the reason. | no change report line | moved: stage-c-decisions.md -> model-specs/stage-c-decisions.md | matches |
| AC2 | The 8.11 correction is in `metrics.md` and `decisions.md`. | no change report line | moved: metrics.md -> model-specs/metrics.md, decisions.md -> project/decisions.md | matches |
| AC3 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| AC4 | The author has approved C1 before 039g starts. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 8 moved, 5 missing. Absent e.g. model_v1/, model_v2/, pipeline/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 036r-return-range-method

Location `done/`. Status: done, merged, retired 2026-11-18

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Recommend, with evidence, how model v3 generates return paths for the level 1 range (P10, mean, P90 over return risk) and what range to give the retu… | done, merged, retired 2026-11-18 | 6 acceptance criteria rowed below. | matches |
| AC1 | `returns-method.md` answers questions 1 to 6, each with a table or number, a stated recommendation and a stated limit. | no change report line | moved: returns-method.md -> model-specs/returns-method.md | matches |
| AC2 | The note names one recommended generator, the parameter it takes (arithmetic or geometric), and the level 2 low, central and high for the mean and st… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The effective independent sample for 100-year paths is stated with its method. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Scripts rerun from a clean checkout and reproduce every table in the note; a second method agrees with the main one within 0.05 points on the mean an… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The arithmetic mean figure is settled to one value, with the source of the 4.74 against 4.76 difference. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 8 moved, 5 missing, 1 moved?. Absent e.g. docs/model-v3/returns/, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 037c-v2-port-inventory

Location `done/`. Status: done, merged 2026-11-18 (author answers: refund rule tau x loss; envelope resets at death; no run of logistic_ln_ref)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | List exactly what of model v2 v3 may port, what it must rewrite and what it drops, with the output element that needs each ported item and the tests… | done, merged 2026-11-18 (author answers: refund rule tau x loss; envelope resets at death; no run of logistic_ln_ref) | 5 acceptance criteria rowed below. | matches |
| AC1 | Every function or class of 30 lines or more in the four files has a row and a verdict; the row count is checked by script against the source. | every 30+ line function has a row and verdict, AST check passes, 27 of 27 (met); items 3 and 4 have file and line numbers, taken from the source (met… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Items 3 and 4 above are answered with file and line numbers that exist. | every 30+ line function has a row and verdict, AST check passes, 27 of 27 (met); items 3 and 4 have file and line numbers, taken from the source (met… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Line totals add up to the file lengths (`wc -l`) within the lines not in a function. | every 30+ line function has a row and verdict, AST check passes, 27 of 27 (met); items 3 and 4 have file and line numbers, taken from the source (met… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Test results recorded; no file changed in `model_v2/`. | every 30+ line function has a row and verdict, AST check passes, 27 of 27 (met); items 3 and 4 have file and line numbers, taken from the source (met… | absent: model_v2/; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC5 | `git diff --stat` shows only the Touches list. | every 30+ line function has a row and verdict, AST check passes, 27 of 27 (met); items 3 and 4 have file and line numbers, taken from the source (met… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 5 missing, 2 moved. Absent e.g. model_v2/, wdt_core.py, wdt_jst.py. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 038c-country-data-pack-spec

Location `done/`. Status: done, merged, retired 2026-11-18

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Specify the country data pack: one folder, one documented format, everything country-specific in it, so the v3 core and output layer contain no UK na… | done, merged, retired 2026-11-18 | 5 acceptance criteria rowed below. | matches |
| AC1 | The 269 register rows are each assigned to pack or register, and the counts sum to 269 (checked by script). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every dataset has columns, units, validation rule and source. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A reader can write the loader from the note alone; the loader is not written here. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The R11 grep rule is given and run once against `model_v2/`, with the count of hits as an example (not a fix). | no change report line | absent: model_v2/; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 3 moved, 3 missing, 1 moved?. Absent e.g. model_v2/, pipeline/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 039g-model-v3-architecture

Location `done/`. Status: done, approved 2026-11-18 (C1 approved 2026-11-18; 037c, 038c and 036r merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Write `docs/model-v3/architecture.md` so that stage D can write acceptance criteria and build briefs with no open design choice. | done, approved 2026-11-18 (C1 approved 2026-11-18; 037c, 038c and 036r merged) | 4 acceptance criteria rowed below. | matches |
| AC1 | The seven items above exist; R4, R5, R7, R8, R9 and R11 are each named with a place. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every module has a line budget and a test list; every ported item names an element. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The build stages in item 7 have no shared files, or say which are sequential. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list; the author has approved C1 before this starts. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 5 moved, 2 moved?, 2 missing. Absent e.g. model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 040g-model-v3-acceptance-and-build-briefs

Location `done/`. Status: done; retired

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Write `docs/model-v3/acceptance.md` and the build briefs, one per architecture build stage, so each is small, staged, measurable and runs on its own… | done; retired | 4 acceptance criteria rowed below. | matches |
| AC1 | Each of R1 to R11 appears in `acceptance.md` with its criterion (grep). | no change report line | moved: acceptance.md -> model-specs/acceptance.md | matches |
| AC2 | The acceptance run command is named once and nowhere ambiguous. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Build briefs: no Touches overlap between siblings that can run in parallel (script). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The author has approved D1 before D2 starts. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 5 moved, 2 missing. Absent e.g. docs/archive/briefs/, docs/briefs/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 041r-tornado-rerun-level2

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Correct the tornado: its return swing double counted level 1 return risk as parameter ignorance, and it used the geometric mean. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | The I-D1a swing is the level 2 band on the arithmetic mean and the old row is marked superseded. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The ranking of inputs is restated with the table of changes. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The break-even return and its level 2 probability are shown with the arithmetic. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Every number traces to a register row id; a number that does not is labelled assumption. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 8 moved, 3 missing. Absent e.g. docs/model-v3/tornado/, pipeline/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 042r-return-data-gap-2020-2025

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Find out whether a licensed, open series can extend the UK wealth return past 2019, so the generator's central parameters and the level 2 band can be… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Every series has a licence statement from a page read, with its URL and date accessed. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The 2020 to 2025 table cites each input series and marks estimates. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The effect on mean, SD, lag-1 and the band is shown, or the reason it cannot be computed is stated. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 4 missing, 3 moved, 1 moved?. Absent e.g. docs/model-v3/returns/, pipeline/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 043r-source-mapping

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Every source the register cites is tied to the file held for it (or marked not held), every cited page is checked against the held copy, and the figu… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `source-map.md` has all 43 S-ids and every file in `Research/` (script check). | no change report line | moved: source-map.md -> model-specs/source-map.md; absent: Research/ | differs |
| AC2 | Every `lit-figures.yml` entry has a page and a verified date; no figure without a held copy. | no change report line | moved: lit-figures.yml -> website/registry/lit-figures.yml | matches |
| AC3 | Every discrepancy between a register figure and the held source is listed in section 3, none silently fixed. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 6 moved, 2 missing, 1 moved?. Absent e.g. Data/, Research/ | not in code |

### 044c-file-layout-move

Location `done/`. Status: done, retired 2026-11-26 (umbrella; the reorganisation is complete: 160c to 164c merged)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Sort every tracked file by the **type of thing it is**, into folders a layperson can find from the names alone, with no repeated file names and no ty… | done, retired 2026-11-26 (umbrella; the reorganisation is complete: 160c to 164c merged) | Evidence is in the rows below. | cannot tell |
| Deviations | as instructed | reported: the proof's folder rewriting only applies where every file of a folder moves by one rule; split folders (`docs/model-v3`, `pipeline`, `regi… | Reported by the agent; not independently re-derived. | differs |

### 045g-v3-0-manifest-and-levers

Location `done/`. Status: done, merged 2026-11-18

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The manifest carries the vocabularies and fields the model and the writer need, and `levers.json` holds the schedule grid, so every later stage reads… | done, merged 2026-11-18 | 5 acceptance criteria rowed below. | matches |
| AC1 | `outputs.yml` carries A1 to A7 and a new `version`; a script finds no list-valued `by`. | no change report line | moved: outputs.yml -> model-specs/outputs.yml | matches |
| AC2 | `model_v3/levers.json` parses and holds every axis named above; the named schedules S_low, S_central and S_high are not typed in it. | no change report line | moved: model_v3/levers.json -> model/model_v3/levers.json | matches |
| AC3 | `python pipeline/build_metrics.py` exits 0; `python pipeline/validate_outputs.py <fixture> --fixture` exits 0; `pytest tests/data -q` passes. | no change report line | moved: pipeline/build_metrics.py -> model/tools/build_metrics.py, pipeline/validate_outputs.py -> model/tools/validate_outputs.py; absent: tests/data | differs |
| AC4 | Every manifest id matches the A7 pattern; every output has a non-empty `element:` (script). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 12 moved, 2 missing. Absent e.g. tests/data/fixtures/, wdt-outputs/1 | not in code |

### 046c-v3-1-scaffold-and-rules

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The empty v3 tree, the Samples contract and the tests that enforce layering, import hygiene, no country in code and file budgets, so every later stag… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | `pytest tests/model_v3 -q` passes on the scaffold. | pytest tests/model_v3 -q passes, 23 passed (met); five seeded violations each fail their rule test (met, nine seeded in all; outputs checked by hand)… | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC2 | Each of five seeded violations (a cross-layer import, a lazy import, a side effect on import, a country name in code, a file over budget) makes its r… | pytest tests/model_v3 -q passes, 23 passed (met); five seeded violations each fail their rule test (met, nine seeded in all; outputs checked by hand)… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `test_budget.py` totals equal 4,770 and 3,020 and read the block, not constants. | pytest tests/model_v3 -q passes, 23 passed (met); five seeded violations each fail their rule test (met, nine seeded in all; outputs checked by hand)… | moved: test_budget.py -> tests/model/model_v3/test_budget.py | matches |
| AC4 | `git diff --stat` is limited to the Touches list. | pytest tests/model_v3 -q passes, 23 passed (met); five seeded violations each fail their rule test (met, nine seeded in all; outputs checked by hand)… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 22 paths | — | 22 named paths: 21 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 047c-v3-2-pack-loader

Location `done/`. Status: done, merged and retired 2026-11-18

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | `core/pack.py` reads and validates any country pack and the register, so the UK data and a test pack load through the same code. | done, merged and retired 2026-11-18 | 4 acceptance criteria rowed below. | matches |
| AC1 | P1 to P7 and P10 pass; the ZZZ pack loads with no code change (R11). | P1 to P7 and P10 pass, ZZZ loads with no code change (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A changed byte in a fixture file fails on the sha256 and names file, row and column. | a changed byte fails on sha256 and names the file, with row and column when the file also fails its schema (partly met: see Risks, item 1) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `core/pack.py` is at most 340 lines (`test_budget.py`) and imports only numpy and the standard library. | pack.py 339 of 340 lines, numpy and stdlib imports only (met, test_budget and an import test) | model/model_v3/core/pack.py has 360 lines (limit 340) | differs |
| AC4 | `git diff --stat` is limited to the Touches list. | git diff --stat limited to Touches (met) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 9 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: tests load the fixture from a copy named ZZZ, because 038c requires folder name equals country. | Reported by the agent; not independently re-derived. | differs |

### 048c-v3-3-uk-pack

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | `model_v3/pack/GBR/` exists, validates, and carries every number the model takes from outside the register. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | P8 passes: X1 within 1e-9 and X2 within 0.01 (the M1d lines sum to 8.11% of GDP), with every mapping read from `levers.json` `pack_mappings`. | P8 X1 within 1e-9 and X2 within 0.01 (met) | moved: levers.json -> model/model_v3/levers.json | matches |
| AC2 | `levers.json` still parses and still holds no named schedule; only the `pack_mappings` section is new. | levers.json parses and holds no named schedule (met) | moved: levers.json -> model/model_v3/levers.json | matches |
| AC3 | P9 passes: the register row count (274 today) equals the count read from `inputs.md`, `low <= central <= high`, `(J)` flags equal `inputs.md`. | P9 row count and (J) flags equal inputs.md (met), low <= central <= high (met with the five T3 rows pinned as known, author ruling 2026-11-19) | moved: inputs.md -> model-specs/inputs.md | matches |
| AC4 | `pack_sha256` of the UK pack is pinned in a test; the 038c scan returns zero hits. | pack_sha256 pinned, 038c scan zero hits (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` is limited to the Touches list. | git diff --stat limited to Touches (met, plus the pack.py deviation) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 17 paths | — | 17 named paths: 10 moved, 4 moved?, 3 missing. Absent e.g. model_v3/pack/GBR/, pack/GBR/source/, wdt-outputs/1 | not in code |
| Deviations | as instructed | reported: core/pack.py edited, with the author's answer (JST 1940-46 gap) | Reported by the agent; not independently re-derived. | differs |

### 049c-v3-4-schedule-and-kernel

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The rate function and the refund mechanics, ported with five changes and tested, with no dependence on any other v3 module. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | S1 to S5 and K1 to K10 pass. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | K8 holds to 1e-12; K6 and K9 hold to 1e-12; K3 is exact to the pound. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `schedule.py` at most 170 lines and `kernel.py` at most 620; neither imports a project module. | no change report line | model/model_v3/core/schedule.py has 93 lines (limit 170) | matches |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 11 moved, 1 exists, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
