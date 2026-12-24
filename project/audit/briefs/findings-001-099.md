# Brief audit, part A: briefs 001 to 099

Brief 467c, part of the 418c audit. Method: for each brief, what it instructs, what its change report says was done, and what the repository contains at main. Nothing here says which side is right; the author judges each row.

How the rows were made (read this before judging a status):
- One row for the Status line against the folder (`done/` or `open/`), one for the Goal, one per acceptance criterion, one for the files the brief names, and one for deviations the change report admits. The brief's Decisions and Design prose are not rowed one by one; only the paths, tests, line limits and levers they name are checked, through the Files row and the criteria.
- The code side was checked by script where a criterion names a file, a test or a line limit, and cites the path or test. A criterion that states a behaviour or a measured number with no named file or test is `cannot tell`: it was not re-run.
- Paths in these briefs predate the 2026-11-17 restructure (`docs/`, `registry/`, `source/`, `pipeline/`, `Tools/`, `model_v3/`). A path found at a new location is read as present (the same name, not compared by content). A path in a directory that no longer exists is `superseded` by the restructure (briefs 009c, 010s, 044c).
- `git diff --stat` criteria are `cannot tell`: the history is squashed and renamed, so the merged diff cannot be rebuilt at main.
- Where a brief has no change report line for its criteria (old format or none), the Reported column says so.

## Tables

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
| AC1 | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | every request has rows or a stated reason: met (partly for 014g 5 to 8); all fields present: met; judgement rows listed: met; sources dated with lice… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | every request has rows or a stated reason: met (partly for 014g 5 to 8); all fields present: met; judgement rows listed: met; sources dated with lice… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | An empty-cell check passes on the tables. | every request has rows or a stated reason: met (partly for 014g 5 to 8); all fields present: met; judgement rows listed: met; sources dated with lice… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | every request has rows or a stated reason: met (partly for 014g 5 to 8); all fields present: met; judgement rows listed: met; sources dated with lice… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 3 missing, 2 moved. Absent e.g. docs/research/, registry/, source/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 024r-households-and-welfare-parameters

Location `done/`. Status: done, merged, retired 2026-11-17 (014g 11 met by the follow-up that read the ONS workbook; 014g 12 not met, see `docs/d…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Source the household, migration and welfare-parameter inputs that the non-payer, migration and welfare outputs lack. | done, merged, retired 2026-11-17 (014g 11 met by the follow-up that read the ONS workbook; 014g 12 not met, see `docs/decisions.md`) | 4 acceptance criteria rowed below. | matches |
| AC1 | Every request below has rows, or a stated reason it cannot be sourced (with the nearest evidence). | every request has rows or a stated reason: met (014g 11, 12 by stated reason and nearest evidence); all fields present: met; judgement rows listed: m… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every row has all ten fields; judgement rows are listed together; every source has a date accessed and a licence note. | every request has rows or a stated reason: met (014g 11, 12 by stated reason and nearest evidence); all fields present: met; judgement rows listed: m… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | An empty-cell check passes on the tables. | every request has rows or a stated reason: met (014g 11, 12 by stated reason and nearest evidence); all fields present: met; judgement rows listed: m… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` shows only the Touches list. | every request has rows or a stated reason: met (014g 11, 12 by stated reason and nearest evidence); all fields present: met; judgement rows listed: m… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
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
| AC1 | Every tier 1 and tier 2 input with a range appears with low, central, high and swing on at least M1. | every tier 1 and tier 2 input listed with low, central, high and swing or a reason it is not reachable: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Tornado ordering for M1, M2, M4a and M3 is shown, or the output is marked not reachable with the reason. | ordering for M1, M2, M4a shown, M3 marked not reachable: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The 0.5-point cut-off is applied and listed. | 0.5 cut-off applied and listed: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The ε · g · ω back-out against 7.34% is shown with its arithmetic. | back-out with arithmetic: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Every number traces to a register row id; a number that does not is labelled assumption. | traceability (row ids or labelled assumptions A1 to A7): met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` shows only the Touches list. | diff within Touches: met. | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 5 moved, 5 missing. Absent e.g. docs/model-v3/tornado/, model_v1/, model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: M2 reported as a mean-burden proxy, M4a with a bottom-five-decile proxy for non-payers; the seven M1d receipt lines and I-D10 capitalisatio… | Reported by the agent; not independently re-derived. | differs |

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
| Deviations | as instructed | reported: | Reported by the agent; not independently re-derived. | differs |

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
| AC1 | `returns-method.md` answers questions 1 to 6, each with a table or number, a stated recommendation and a stated limit. | questions 1 to 6 answered with tables and stated limits: met | moved: returns-method.md -> model-specs/returns-method.md | matches |
| AC2 | The note names one recommended generator, the parameter it takes (arithmetic or geometric), and the level 2 low, central and high for the mean and st… | one generator, parameter and level 2 ranges named: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The effective independent sample for 100-year paths is stated with its method. | effective independent sample with method: met (63 observations, 0.63 of a 100-year path) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Scripts rerun from a clean checkout and reproduce every table in the note; a second method agrees with the main one within 0.05 points on the mean an… | scripts reproduce the tables and the second method agrees within 0.05 point: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The arithmetic mean figure is settled to one value, with the source of the 4.74 against 4.76 difference. | arithmetic mean settled: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | `git diff --stat` shows only the Touches list. | diff within Touches: met. | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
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

### 050c-v3-5-return-generator

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The level 1 return generator and the level 2 parameter draw, reproducible from a seed. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | R1 to R7 pass; sample statistics pinned to 0.001 as in the acceptance V3-5 row (the pin is re-derived if the 2019 end changes n, and the change is wr… | R1 to R7 pass (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | 100,000-path mean, SD and lag-1 within 0.05, 0.05 and 0.02 of the inputs; the level 2 band reproduces its register range within 0.02. | 100,000-path statistics and level 2 band within tolerance (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `returns.py` at most 260 lines; it imports numpy and `core/pack.py` types only. | returns.py 121 of 260 lines, numpy only (met) | model/model_v3/core/returns.py has 121 lines (limit 260) | matches |
| AC4 | The pinned sample statistics are re-derived on the 2019 sample and reported; a difference from the register's 4.742 and 8.219 stops the build for the… | pinned statistics re-derived on the 2019 sample and equal to the register (met, n unchanged at 117) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` is limited to the Touches list. | git diff --stat limited to Touches (met) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 051c-v3-6-wealth-and-payer-base

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The payer lines the kernel runs, calibrated to the pack, with income and liquid assets by band. | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | B1 to B5 pass: band shares partition and equal the pack totals; W_min equals the lever ratio times the pack median; income and liquid assets are non-… | B1 to B5 pass (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `base.py` at most 380 lines; it imports numpy and `core/pack.py` only. | base.py 122 of 380 lines, imports numpy and core/pack.py only (met) | model/model_v3/core/pack.py has 360 lines (limit 380) | matches |
| AC3 | `git diff --stat` is limited to the Touches list. | git diff --stat limited to Touches (met) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 052c-v3-7-revenue-fund-identity

Location `done/`. Status: done

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Per-path revenue lines, the fund and the horizon windows, with the identity check against v2's recorded number. | done | 4 acceptance criteria rowed below. | matches |
| AC1 | M1 to M7 pass; M1 equals its parts to 1e-12; a negative-M1 path passes unclipped. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | I1: post-fill 10-year WDT take 7.34 within 0.02 points of GDP. I2: between 6.34 and 7.36 with the model's refund; the measured difference is in the c… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `revenue.py` at most 520 lines. | no change report line | model/model_v3/core/revenue.py has 590 lines (limit 520) | differs |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: v2's 0.51 top-10% share is imposed in the test by rescaling the pack deciles (the model's base takes it from the pack, 0.407); the old bran… | Reported by the agent; not independently re-derived. | differs |

### 053c-v3-8-burden-and-savings

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Burden, non-payer savings and the comparators as per-path arrays. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | D1 to D6 pass; hand cases exact to 1e-12. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | DH1c equals the pack decile table. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `burden.py` at most 430 lines. | no change report line | model/model_v3/core/burden.py has 427 lines (limit 430) | matches |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 054c-v3-9-supporting-metrics

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Declaration, welfare, lock-in, envelope, migration and capitalisation metrics. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | U1 to U6 pass; hand cases exact. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | S1 off equals S1 absent. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `support.py` at most 520 lines; no import of `burden`. | no change report line | model/model_v3/core/support.py has 436 lines (limit 520) | matches |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 9 paths | — | 9 named paths: 8 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 055c-v3-10-range-runner

Location `done/`. Status: retired 2026-11-20 (merged `e4993a4`; the empty feasible region is carried by 083c and 089c)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The two-level run, the schedule sweep, the tornado and the stress test, producing Samples. | retired 2026-11-20 (merged `e4993a4`; the empty feasible region is carried by 083c and 089c) | 5 acceptance criteria rowed below. | matches |
| AC1 | N1 to N7 pass; the same seed gives byte-identical `Samples`. | N1 to N7 (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The R3 set-equality and R10 grid tests pass. | R3 drawn ids equal the tier 1 list (met) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | N7: the time of one 10,000-path schedule is measured and written to the change report; `pool.py` exists only if its trigger fired. | R10 all 27 grid cells progressive (met) | moved: pool.py -> model/model_v3/runner/pool.py | matches |
| AC4 | `runner.py` at most 360 lines and `sweeps.py` at most 300. | budgets met | model/model_v3/runner/runner.py has 600 lines (limit 360) | differs |
| AC5 | `git diff --stat` is limited to the Touches list. | Touches kept (met). Result: the feasible region is empty (F1 4 to 11 percent against 75). | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 13 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: outputs beyond O1 to O4a, O1f, OF1, OT1, O1e, CK1 not assembled (see gotcha 4); pool.py not built (estimate under 60 min) | Reported by the agent; not independently re-derived. | differs |

### 056c-v3-11-output-layer

Location `done/`. Status: done (retired 2026-11-18)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The only writer of `outputs.json`, built and tested against synthetic Samples before any model module exists. | done (retired 2026-11-18) | 4 acceptance criteria rowed below. | matches |
| AC1 | W1 to W7 pass; each of V1 to V12 has a failing input the validator rejects. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | W7: the module-to-id table covers `outputs.yml` exactly (39 outputs and one check). | no change report line | moved: outputs.yml -> model-specs/outputs.yml | matches |
| AC3 | `assemble.py` at most 480 lines and `writer.py` at most 220; `out/` is smaller than core plus runner (checked when all exist). | no change report line | model/model_v3/out/assemble.py has 197 lines (limit 480) | matches |
| AC4 | `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 10 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 057c-v3-12-run-script-and-acceptance

Location `done/`. Status: done, merged 2026-11-26 (author: merge now; long runs `test_converge.py`, `accept.sh`, `check_gate.py --all` and `--fin…

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | One command, `bash tests/model/model_v3/accept.sh`, that exits 0 only when the model is accepted. | done, merged 2026-11-26 (author: merge now; long runs `test_converge.py`, `accept.sh`, `check_gate.py --all` and `--final` move to GitHub Actions) | 5 acceptance criteria rowed below. | matches |
| AC1 | `bash tests/model/model_v3/accept.sh` exits 0 on the whole tree. | smoke and `quick` runs validate: MET; fast suites: tests/data 102, tests/hooks 88, tests/model_v3 369 passed; smoke tests 6 passed (17 min 45 s). NOT… | present: tests/model/model_v3/accept.sh | matches |
| AC2 | It exits non-zero under each of five seeded breakages (a failing unit test, a changed seed, a missing manifest id, a `null` cell, a non-identical rer… | smoke and `quick` runs validate: MET; fast suites: tests/data 102, tests/hooks 88, tests/model_v3 369 passed; smoke tests 6 passed (17 min 45 s). NOT… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The convergence test passes, or the size in `run.py` is raised and the change entered in `docs/decisions.md`; a failure that doubling does not fix go… | smoke and `quick` runs validate: MET; fast suites: tests/data 102, tests/hooks 88, tests/model_v3 369 passed; smoke tests 6 passed (17 min 45 s). NOT… | moved: run.py -> model/model_v3/run.py, docs/decisions.md -> project/decisions.md | matches |
| AC4 | `run.py` at most 120 lines; the new test files within the budget lines of `architecture.md` 6.1. | smoke and `quick` runs validate: MET; fast suites: tests/data 102, tests/hooks 88, tests/model_v3 369 passed; smoke tests 6 passed (17 min 45 s). NOT… | model/model_v3/run.py has 240 lines (limit 120) | differs |
| AC5 | `git diff --stat` is limited to the Touches list. | smoke and `quick` runs validate: MET; fast suites: tests/data 102, tests/hooks 88, tests/model_v3 369 passed; smoke tests 6 passed (17 min 45 s). NOT… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 16 paths | — | 16 named paths: 8 exists, 7 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 058c-validator-line-horizons

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A complete `--final` model file passes the validator: coverage (V7) counts a line only at its own horizons, and the run fields `pack_sha256`, `pack_c… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `python pipeline/validate_outputs.py tests/data/fixtures/outputs.fixture.json --fixture` exits 0. | no change report line | moved: pipeline/validate_outputs.py -> model/tools/validate_outputs.py, tests/data/fixtures/outputs.fixture.json -> tests/model/data/fixtures/outputs.fixture.json | matches |
| AC2 | A test builds a file from the fixture with a transition-only M15b line complete and `run.status` final: V7 passes; the same file with one M15b cell f… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A final file lacking any of the three run fields fails V8; a provisional one warns. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `pytest tests/data -q`, `pytest tests/gate -q` and `pytest tests/model_v3 -q` pass (separate commands); the 75 existing data tests keep passing excep… | no change report line | moved: tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate | differs |
| AC5 | `git diff --stat` limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 6 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: cell counts in the brief (60 lost, 30 kept) differ from the fixture (30 lost, 15 kept) | Reported by the agent; not independently re-derived. | differs |

### 059r-register-corrections

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The register agrees with the held sources: the wrong figures are corrected, the page notes are exact, and every correction is visible in one list, wi… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | The register still has 274 rows and the same (J) count except where a change is reported; `python pipeline/build_inputs.py` exits 0 and `registry/inp… | no change report line | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, registry/inputs.json -> data/input-register/inputs.json | matches |
| AC2 | I-D6c, I-D6j: the arithmetic of the 51% split is shown in the note and re-derives the stated low, central and high. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | I-M6l's figures each match the held article's text by page (script pattern check as in 043r). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `pytest tests/data -q` and `pytest tests/gate -q` pass (separate commands); `python -I` load of `lit-figures.yml` returns all entries. | no change report line | moved: lit-figures.yml -> website/registry/lit-figures.yml; absent: tests/data, tests/gate | differs |
| AC5 | Every edit appears in section 6 of `source-map.md`; `git diff --stat` is limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 7 moved, 3 missing. Absent e.g. docs/model-v3/, docs/restructure/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 060c-hook-resolver

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A resolver that expands `{{o:}}`, `{{i:}}`, `{{ref:}}` and `{{lit:}}` hooks in a spoke's text into formatted numbers, or into placeholders in a draft… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every code of `hooks.md` 4.7 is implemented and has a named test; the test count is stated in the change report. | no change report line | moved: hooks.md -> website/notes/site/hooks.md | matches |
| AC2 | `python pipeline/hooks.py resolve` on the two fixture spokes under `WDT_MODE=draft` gives placeholders for hooks to a missing cell and the formatted… | no change report line | moved: pipeline/hooks.py -> website/build/hooks.py | matches |
| AC3 | `python pipeline/hooks.py report` writes `hooks-report.json` byte-identical on two runs. | no change report line | moved: pipeline/hooks.py -> website/build/hooks.py; absent: hooks-report.json | differs |
| AC4 | `pytest tests/hooks -q`, `pytest tests/data -q`, `pytest tests/gate -q` and `pytest tests/model_v3 -q` pass (run as separate commands: the `conftest.… | no change report line | moved: tests/model_v3 -> tests/model/model_v3, conftest.py -> tests/model/model_v3/conftest.py; absent: tests/hooks, tests/data, tests/gate | differs |
| AC5 | `git diff --stat` shows only the Touches list. Line budgets: `hooks.py` at most 330, `hook_format.py` at most 150, tests at most 520; over by more th… | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 23 paths | — | 23 named paths: 11 moved, 9 missing, 2 moved?, 1 exists. Absent e.g. <spoke.md, _build/hooks-report.json, docs/model-v3/ | not in code |
| Deviations | as instructed | reported: display spec read from inputs-display.yml because inputs.json has none; id check by membership (see Decisions) | Reported by the agent; not independently re-derived. | differs |

### 061s-navigation-and-routing

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Build, as data and code with tests, everything the new navigation needs: the reader routing file and its checks, the navbar, breadcrumbs, Read next a… | ready | 6 acceptance criteria rowed below. | cannot tell |
| AC1 | `registry/routing.yml` has six routes, every `start` id exists in `pages.yml`, every one of the 15 menu spokes is in at least one route, no prompt ex… | no change report line | moved: registry/routing.yml -> website/registry/routing.yml | cannot tell |
| AC2 | Each check of nav.md 4.2 has a test that fails on a deliberately broken routing file and passes on the real one. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The generated navbar has exactly five items; `Questions` lists the 15 menu spokes in `order` with the registry `label`; no appendix, pending or data… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The reachability check passes on the real registry with every page at most 2 clicks from the hub, and fails on a fixture with a page 3 clicks away. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | The local site build passes and the list of output pages and URLs is identical to the build before the change (diff the lists); `/model/` and every e… | no change report line | absent: /model/ | not in code |
| AC6 | `pytest tests/nav -q`, `pytest tests/pages -q` pass; `git diff --stat` shows only the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 22 paths | — | 22 named paths: 14 moved, 6 missing, 2 moved?. Absent e.g. _build/navbar.generated.yml, pipeline/pages/, site/includes/ | not in code |

### 062s-page-types-and-styles

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Every page type of the restructured site has its layout, styles and banners as plain includes and CSS, proved on fixture pages, so the integration br… | ready | 9 acceptance criteria rowed below. | cannot tell |
| AC1 | Each page type fixture renders with Quarto and, in the rendered HTML, carries the elements of `nav.md` 2 for its type: spoke and parent-reached and s… | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | moved: nav.md -> website/notes/site/nav.md | matches |
| AC2 | The draft spoke fixture contains the draft banner text and `<meta name="robots" content="noindex">`; the release spoke fixture contains neither (test… | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | A Playwright test at 375 px width loads every fixture page and asserts `document.documentElement.scrollWidth <= 375` (no horizontal page scroll); a s… | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | A Playwright test with print media emulated asserts: navbar, jump bar, Read next slot and footer menu are not displayed; every `details` content is v… | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Tap targets: jump bar links and routing slot links have a computed height of at least 44 px at 375 px (test). | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC6 | The hub fixture build writes `wp.html` as a redirect to `index.html`. | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | moved: index.html -> results/230c-dashboard/index.html; absent: wp.html | differs |
| AC7 | The `404.qmd` build output has a link to the hub and the routing-block slot. | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | moved: 404.qmd -> website/site/pages/404.qmd | matches |
| AC8 | The existing site build (command in `docs/agents/web.md`) passes unchanged and its list of output pages and URLs is identical to the build before the… | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | absent: docs/agents/web.md; path left by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| AC9 | `git diff --stat` shows only the Touches list. | (a) met, per-type tests; (b) met; (c) met, 375px on all fixtures, empty and filled; 360x640 fold met with a 76-word Short answer; (d) met; (e) met; (… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 33 paths | — | 33 named paths: 22 moved, 9 missing, 1 moved?, 1 glob. Absent e.g. format.html.css, pipeline/, registry/ | not in code |
| Deviations | as instructed | reported: authored blocks are fenced-div wrappers, not includes; SCOPE banner interpreted as an addition to the standard text. | Reported by the agent; not independently re-derived. | differs |

### 063s-retired-papers-page

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | `registry/retired.yml` records, once and frozen, where each section of the 30 retired numbered papers went, and `pipeline/pages/retired.py` writes th… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `registry/retired.yml` has 30 papers and every ledger row of those papers (disposition other than SA) once; its header states the mapping of targets… | no change report line | moved: registry/retired.yml -> website/registry/retired.yml | matches |
| AC2 | Every test above passes: `pytest tests/retired -q`. | no change report line | absent: tests/retired | not in code |
| AC3 | `python pipeline/pages/retired.py --out <file>` exits 0 and the page lists the 30 papers. | no change report line | moved: pipeline/pages/retired.py -> website/build/pages/retired.py | matches |
| AC4 | The local site build (command in `docs/agents/web.md`) passes unchanged (the generated page is not wired in), and `git diff --stat` shows only the To… | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| AC5 | The change report lists every ledger target the mapping could not resolve to a page id (expected: the data-layer targets) and the count of `page: nul… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 21 paths | — | 21 named paths: 13 moved, 6 missing, 2 moved?. Absent e.g. glossary.md, site/, site/pages/retired.md | not in code |

### 064s-glossary

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Replace the paper-only glossary build with a hand-kept `registry/glossary.yml` (one row per term: definition, owning page, aliases), a generator that… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | `registry/glossary.yml` validates in registry mode with exit code 0; every seeded row has a `source` that exists and an owner that exists in `pages.y… | registry validates, exit 0, sources and owners exist: met. Legacy output identical (cmp on source + registry/contents.yml): met. Lookup test (order,… | moved: registry/glossary.yml -> website/registry/glossary.yml | cannot tell |
| AC2 | Legacy mode output is identical to the output of the unchanged script on the same inputs (diff, using `source`, `registry/contents.yml`, to a tempora… | registry validates, exit 0, sources and owners exist: met. Legacy output identical (cmp on source + registry/contents.yml): met. Lookup test (order,… | moved: registry/contents.yml -> website/registry/contents.yml | matches |
| AC3 | `--lookup` writes the JSON of design 5; a test loads it and checks the sorted order, the slugs and that every alias is present. | registry validates, exit 0, sources and owners exist: met. Legacy output identical (cmp on source + registry/contents.yml): met. Lookup test (order,… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Tests under `tests/glossary/` cover: schema (missing and unknown fields, bad `status`), duplicate terms, an alias colliding with a term or another al… | registry validates, exit 0, sources and owners exist: met. Legacy output identical (cmp on source + registry/contents.yml): met. Lookup test (order,… | absent: tests/glossary/, tests/glossary/fixtures/ | not in code |
| AC5 | `git diff --stat` shows only the Touches list. | registry validates, exit 0, sources and owners exist: met. Legacy output identical (cmp on source + registry/contents.yml): met. Lookup test (order,… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 23 paths | — | 23 named paths: 14 moved, 7 missing, 2 moved?. Absent e.g. model_v1/, model_v2/, site/ | not in code |

### 065g-ck1-lines

Location `done/`. Status: done, merged 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Every manifest output can be reached by a hook. | done, merged 2026-11-19 | 4 acceptance criteria rowed below. | matches |
| AC1 | `python pipeline/validate_outputs.py tests/data/fixtures/outputs.fixture.json --fixture` exits 0. | no change report line | moved: pipeline/validate_outputs.py -> model/tools/validate_outputs.py, tests/data/fixtures/outputs.fixture.json -> tests/model/data/fixtures/outputs.fixture.json | matches |
| AC2 | The three CK1 hooks resolve to the fixture's values with the right units. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `pytest tests/data`, `tests/gate`, `tests/hooks`, `tests/cards`, `tests/model_v3` pass (separate commands). | no change report line | moved: tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/hooks | differs |
| AC4 | `git diff --stat` limited to the Touches list; the CK1 line differs only in the added `lines`. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 10 moved, 3 missing. Absent e.g. docs/restructure/pages/, tests/hooks/, tests/hooks/fixtures/ | not in code |

### 066c-pack-manifest-rulings

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The UK pack's manifest says what the 048c rulings said: the price base is 2025-26 and each file's `retrieved` date is the date the source file entere… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | `manifest.json` has `base_year: "2025-26"` and a real `retrieved` date for every file; no 2026-11-16 left unless that is the true date. | manifest has base_year and real retrieved dates, 2026-11-16 gone (met) |  | cannot tell |
| AC2 | `pytest tests/model_v3 -q` passes (116); a second builder run is byte-identical. | pytest tests/model_v3 116 passed, second builder run byte-identical incl. levers.json (met) | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC3 | `git diff --stat` is limited to the Touches list and the CSV files are unchanged. | diff limited to Touches, CSV files unchanged (met) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 4 moved?, 4 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | cannot tell |
| Deviations | as instructed | reported: --follow added; build_gbr.py is 159 lines, 6% over its 150 budget; two files carry the build date | Reported by the agent; not independently re-derived. | differs |

### 067c-pack-base-fields

Location `done/`. Status: done, merged and retired 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | `pack/GBR/wealth_distribution.csv` carries every number from outside the register that `core/base.py` needs, so the base can be built from the pack a… | done, merged and retired 2026-11-19 | 3 acceptance criteria rowed below. | matches |
| AC1 | The new variables are in the pack; every value traces to a held file and table; `pytest tests/model_v3 -q` passes; a second builder run is byte-ident… | new variables in the pack, each traced to a held file and cell (met, NOTICE); pytest tests/model_v3 118 passed; second builder run byte-identical (me… | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC2 | The ZZZ fixture pack still loads (the enum only grows). | new variables in the pack, each traced to a held file and cell (met, NOTICE); pytest tests/model_v3 118 passed; second builder run byte-identical (me… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `git diff --stat` is limited to Touches; other CSVs unchanged. | new variables in the pack, each traced to a held file and cell (met, NOTICE); pytest tests/model_v3 118 passed; second builder run byte-identical (me… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 7 moved, 4 moved?, 2 missing. Absent e.g. model_v3/pack/GBR/, registry/ | not in code |
| Deviations | as instructed | reported: adults not supplied (no held table, author's ruling); new test file; manifest licence for wealth_distribution is now cite-only | Reported by the agent; not independently re-derived. | differs |

### 068g-route-mix-rows

Location `done/`. Status: done, merged 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The register holds the route mix the kernel runs on, so `base.py` reads it from the register rather than inventing it (the architecture said "registe… | done, merged 2026-11-19 | 3 acceptance criteria rowed below. | matches |
| AC1 | Five new rows (four shares, one mode) with low, central, high satisfying the ordering rule except the mode; the four shares at central sum to 100 and… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `python pipeline/build_inputs.py` exit 0; `pytest tests/data`, `tests/gate`, `tests/cards`, `tests/model_v3` pass (separate commands). | no change report line | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards | differs |
| AC3 | `git diff --stat` limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 11 paths | — | 11 named paths: 9 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | not in code |

### 069r-adults-per-household-row

Location `done/`. Status: done, merged and retired 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | `core/base.py` needs adults per household to turn household wealth bands into adult counts. | done, merged and retired 2026-11-19 | 3 acceptance criteria rowed below. | matches |
| AC1 | One new row with low <= central <= high, a cited source and cell, and a Coverage cell. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `python pipeline/build_inputs.py` exit 0; `pytest tests/data`, `tests/gate`, `tests/cards`, `tests/model_v3` pass (separate commands). | no change report line | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards | differs |
| AC3 | `git diff --stat` limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 10 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | not in code |

### 070c-pack-macro-fields

Location `done/`. Status: done

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The pack holds the two macro inputs 052c needs that no file in it carries: real GDP per head (to grow wealth and index W_min in real terms) and the r… | done | 3 acceptance criteria rowed below. | matches |
| AC1 | `gdp_pc` over the JST UK span in `returns.csv`; `public_expenditure.csv` holds the `total` row; both trace to named cells. | no change report line |  | cannot tell |
| AC2 | `pytest tests/model_v3 -q` passes; second builder run byte-identical; `pack_sha256` updated. | no change report line | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC3 | `git diff --stat` limited to Touches; other CSVs unchanged. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 8 moved, 4 moved?, 1 missing. Absent e.g. model_v3/pack/GBR/ | not in code |

### 071g-run-settings-rows

Location `done/`. Status: done, merged 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The register holds every setting the revenue and fund stage (052c) reads that is not in the pack, so `core/revenue.py` reads them from `registry/inpu… | done, merged 2026-11-19 | 3 acceptance criteria rowed below. | matches |
| AC1 | Seven new rows: `lambda_C`, `lambda_D`, `c`, `a_window`, `horizon`, `safe_share`, `exp_ref_year`; the I-D7a Coverage note; register header counts cor… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `python pipeline/build_inputs.py` exit 0; `pytest tests/data`, `tests/gate`, `tests/cards`, `tests/model_v3` pass (separate commands). | no change report line | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards | differs |
| AC3 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 11 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | not in code |

### 072g-tail-rows

Location `done/`. Status: done, merged 2026-11-19

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The register holds every setting the base's top tail needs that it does not already hold, so `core/base.py` builds the tail from register rows and in… | done, merged 2026-11-19 | 3 acceptance criteria rowed below. | matches |
| AC1 | The new rows exist with their sources stated; counts in the register header correct. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `python pipeline/build_inputs.py` exit 0; `pytest tests/data`, `tests/gate`, `tests/cards`, `tests/model_v3` pass (separate commands). | no change report line | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards | differs |
| AC3 | `git diff --stat` limited to the Touches list. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 8 moved, 2 missing. Absent e.g. docs/restructure/pages/, tests/data/ | not in code |

### 073c-base-tail

Location `done/`. Status: done (072g merged 2026-11-19)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | `build_base` carries the top of the wealth distribution as lines fine enough for the schedule to reach billionaires: the top 1% is replaced by the pa… | done (072g merged 2026-11-19) | 3 acceptance criteria rowed below. | matches |
| AC1 | `pytest tests/model_v3 -q` passes (all existing tests with the new line count); B6 added. | no change report line | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC2 | No default constant from v2 in `base.py` (grep for 0.18, 0.51, 700, 1000 in the file). | no change report line |  | cannot tell |
| AC3 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 5 paths | — | 5 named paths: 5 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 074c-i1-gap-diagnosis

Location `done/`. Status: done, awaiting the author

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | A table that says, for each difference between the v3 test environment and v2's `logistic_ln_ref` run, how many points of GDP it moves the I1 number,… | done, awaiting the author | 3 acceptance criteria rowed below. | matches |
| AC1 | `i1-gap.md` has one row per candidate with a number or "not recoverable without running v2" and the reason. | no change report line | moved: i1-gap.md -> model-specs/i1-gap.md | matches |
| AC2 | The sum of the recovered effects is compared with the 2.3-point gap and the remainder stated. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `git diff --stat` limited to the Touches list; `pytest tests/model_v3 -q` unchanged (153 passed, 2 xfailed). | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 moved? (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | cannot tell |

### 075c-agent-docs-link-checker

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | A script that fails on a broken link or named path in the agent guides, so stale pointers (a missing brief, a moved folder) are caught before merge. | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Runs clean on current main, or each finding is fixed in the docs it names (docs edits allowed only to fix a genuine broken pointer; list them). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A test per rule: a temp tree with a broken link, a missing backticked path, and a skill pointing at a missing guide each fail; a root-relative rewrit… | no change report line | absent: reference/ | not in code |
| AC3 | Under 150 lines. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 14 paths | — | 14 named paths: 9 missing, 3 moved, 2 exists. Absent e.g. _build/, _site/, claude/skills/*/SKILL.md | not in code |

### 076c-skill-archive-build

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Generate `Tools/wdt-<role>.skill` from `.claude/skills/<role>/SKILL.md` by script and check they match, so the manual rebuild and diff in `docs/agent… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Build twice: byte-identical zips. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `--check` passes on the result and fails after a one-character change to a stub (test). | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Unzipped content equals each stub. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Under 80 lines. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 3 moved, 2 missing, 1 moved?, 1 glob. Absent e.g. Tools/wdt-*.skill, claude/skills/<role>/SKILL.md | not in code |

### 077c-test-orchestrator

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | One command that runs the repo's test suites each in its own process, so nobody runs them by hand or in one pytest session (the conftests clash). | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Default run reports all five existing suites with the same pass counts as running each by hand (data 84, gate 17, cards 8, model_v3 134, hooks 67 at… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | A deliberately failing temp suite is reported and does not stop the others. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Under 100 lines. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 5 missing, 4 moved, 1 glob. Absent e.g. docs/agents/code.md, tests/cards, tests/data | not in code |

### 078c-v2-reference-run

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | One run of v2 at the `logistic_ln_ref` scenario, with its per-window output and the distribution table it used written to a data file, so identity te… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | The recorded headline reproduces 7.34 (to the two places) or the report says it does not and stops. | headline reproduces 7.34 (met: mean 7.3416) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Fixture holds every field in Design 2; the new test passes; `pytest tests/model_v3 -q` otherwise unchanged. | fixture holds every Design 2 field and the new test passes, suite 145 passed (met) | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC3 | `git diff --stat` limited to Touches; `git status` shows nothing changed under `model_v2/`. | diff limited to Touches, model_v2 untouched (met) | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. model_v2/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: one line added to the scratch copy's toml to keep window rows (not the repo) | Reported by the agent; not independently re-derived. | differs |

### 079g-m2-with-death-output

Location `done/`. Status: done, merged 2026-11-20

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | M2, the taxpayer burden as a share of wealth, is reported twice (author, 2026-11-20): O2 as the headline **in life** (comparable with the annual comp… | done, merged 2026-11-20 | 3 acceptance criteria rowed below. | matches |
| AC1 | O2d exists in the manifest; the validator exits 0. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `pytest tests/data`, `tests/gate`, `tests/cards`, `tests/hooks`, `tests/model_v3` pass (separate commands or `python pipeline/run_suites.py`). | no change report line | moved: tests/model_v3 -> tests/model/model_v3, pipeline/run_suites.py -> model/tools/run_suites.py; absent: tests/data, tests/gate, tests/cards | differs |
| AC3 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 7 moved, 3 missing. Absent e.g. docs/restructure/pages/, tests/data/, tests/hooks/ | not in code |

### 080r-declared-alpha-evidence-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Evidence for the **distribution of declared value against true value among payers** (alpha = declared over true): its centre, spread and shape, and a… | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | The note lists at least the sources found with the quantity, number, sample and year, or says plainly that none was found. | sources listed with quantity, number, sample, year: met (14 sources, 4 not usable). Proposed-rows table with (J) marked: met (P1 to P5). git diff --s… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The proposed-rows table is present, with (J) marked for judgement. | sources listed with quantity, number, sample, year: met (14 sources, 4 not usable). Proposed-rows table with (J) marked: met (P1 to P5). git diff --s… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `git diff --stat` limited to Touches. | sources listed with quantity, number, sample, year: met (14 sources, 4 not usable). Proposed-rows table with (J) marked: met (P1 to P5). git diff --s… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 3 paths | — | 3 named paths: 2 missing, 1 moved. Absent e.g. docs/model-v3/inputs-added/, docs/research/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 081g-drop-m7e

Location `done/`. Status: done, merged 2026-11-20

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | M7e is not produced. | done, merged 2026-11-20 | 3 acceptance criteria rowed below. | matches |
| AC1 | `grep -rn M7e docs/model-v3/outputs.yml` returns nothing; `metrics.md` names M7e only as dropped. | grep of M7e in outputs.yml returns nothing (met); metrics.md names M7e only as dropped (met, line 98); `validate_outputs.py --fixture` PASS 0 errors,… | moved: docs/model-v3/outputs.yml -> model-specs/outputs.yml, metrics.md -> model-specs/metrics.md | matches |
| AC2 | `python pipeline/validate_outputs.py` exit 0; `python pipeline/run_suites.py` passes. | grep of M7e in outputs.yml returns nothing (met); metrics.md names M7e only as dropped (met, line 98); `validate_outputs.py --fixture` PASS 0 errors,… | moved: pipeline/validate_outputs.py -> model/tools/validate_outputs.py, pipeline/run_suites.py -> model/tools/run_suites.py | matches |
| AC3 | `git diff --stat` limited to Touches. | grep of M7e in outputs.yml returns nothing (met); metrics.md names M7e only as dropped (met, line 98); `validate_outputs.py --fixture` PASS 0 errors,… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 16 paths | — | 16 named paths: 11 moved, 5 missing. Absent e.g. docs/restructure/pages/, tests/data, tests/data/ | not in code |
| Deviations | as instructed | reported: `registry/metrics.json` is regenerated by `build_metrics.py` and was not in Touches; added. | Reported by the agent; not independently re-derived. | differs |

### 083c-f1-closure-diagnostic

Location `done/`. Status: retired 2026-11-20 (report `docs/model-v3/f1-diagnostic/report.md`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Say where the closure share F1 comes from and which single change would move it, with numbers, so the author can rule on the feasibility rule. | retired 2026-11-20 (report `docs/model-v3/f1-diagnostic/report.md`) | 4 acceptance criteria rowed below. | matches |
| AC1 | The report holds the six items above with numbers; every number reruns from the script with the seed in the report (a second run prints identical fig… | report holds the six items with numbers (met); a second run prints identical text (met, cmp on two runs); item 1 at (tol 0, m 0) gives F1 4.3 to 11.5… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Item 1 at (tol 0, m 0) reproduces 055c's F1 of 4.0 to 11.2% over the 27 points, or the report says by how much it differs and why. | report holds the six items with numbers (met); a second run prints identical text (met, cmp on two runs); item 1 at (tol 0, m 0) gives F1 4.3 to 11.5… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `python -I -m pytest tests/model_v3 -q` still passes (no file under `model_v3/` or `tests/` changed). | report holds the six items with numbers (met); a second run prints identical text (met, cmp on two runs); item 1 at (tol 0, m 0) gives F1 4.3 to 11.5… | present: tests/; moved: tests/model_v3 -> tests/model/model_v3, model_v3/ -> model/model_v3 | matches |
| AC4 | `git diff --stat` is limited to Touches. | report holds the six items with numbers (met); a second run prints identical text (met, cmp on two runs); item 1 at (tol 0, m 0) gives F1 4.3 to 11.5… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 7 paths | — | 7 named paths: 5 moved, 1 exists, 1 moved? (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | cannot tell |
| Deviations | as instructed | reported: margins 50% and 100% added in a separate, labelled table (the brief's grid does not reach 75%); CK1 also shown for mu 4.74 and for the 055c… | Reported by the agent; not independently re-derived. | differs |

### 084c-v3-runner-groups

Location `done/`. Status: retired 2026-11-20 (merged `b821489`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | `runner.evaluate` keeps its numbers but exposes the raw core results to four output groups, so briefs 085c to 088c can each fill one file without tou… | retired 2026-11-20 (merged `b821489`) | 3 acceptance criteria rowed below. | matches |
| AC1 | Every existing runner test passes unchanged except those that passed `payer_taxes`; `samples` for the 055c ids is byte-identical to before for the sa… | existing runner tests unchanged except the payer_taxes argument (met); samples for the 055c ids byte-identical for seed 7 (met, pinned digest); runne… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | `runner.py` at most 360 lines; `levers.json` still passes the `levers` rule tests; `pytest tests/model_v3 -q` and `python pipeline/run_suites.py` pas… | existing runner tests unchanged except the payer_taxes argument (met); samples for the 055c ids byte-identical for seed 7 (met, pinned digest); runne… | model/model_v3/runner/runner.py has 600 lines (limit 360) | differs |
| AC3 | `git diff --stat` limited to Touches. | existing runner tests unchanged except the payer_taxes argument (met); samples for the 055c ids byte-identical for seed 7 (met, pinned digest); runne… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 16 paths | — | 16 named paths: 16 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |
| Deviations | as instructed | reported: conftest.py LAYER rows; manifest_ids as a context argument; test budget for groups.py 60 not 0 | Reported by the agent; not independently re-derived. | differs |

### 085c-v3-revenue-outputs

Location `done/`. Status: retired 2026-11-20 (merged `4cc6a64`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The eight revenue-side outputs exist in Samples for each named schedule: O1d (M1e by retired tax), OP1, OP3, OP4, OP5, OP6 (by year 10, 25, 50, 100),… | retired 2026-11-20 (merged `4cc6a64`) | 4 acceptance criteria rowed below. | matches |
| AC1 | Each of the eight ids returns one cell per schedule, horizon and `by` value the manifest lists; none is NaN on the 1,000-path central run except wher… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | OP3 equals `headlines` P3 as above; O1d sums to M1e. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `out_revenue.py` at most 150 lines and its tests at most 80; `pytest tests/model_v3 -q` passes. | no change report line | model/model_v3/runner/out_revenue.py has 113 lines (limit 150) | matches |
| AC4 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 13 paths | — | 13 named paths: 12 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: tax names from `env.ctx.rec` rather than the manifest list (Decision 1); accepted by the guru (rulings 2). | Reported by the agent; not independently re-derived. | differs |

### 086c-v3-burden-outputs

Location `done/`. Status: retired 2026-11-20 (merged `0c025e4`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The twelve burden-side outputs exist in Samples: O2d (M2 including settlement at death), O2b and O2c (M2 below W_min cutoffs), O4b, O5, O6, O8, OL1 (… | retired 2026-11-20 (merged `0c025e4`) | 4 acceptance criteria rowed below. | matches |
| AC1 | Each built id returns one cell per schedule, horizon and `by` value in the manifest; every id not built is listed with the reason (a stated limit of… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The early check numbers are in the report. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `out_burden.py` at most 150 lines and its tests at most 80; `pytest tests/model_v3 -q` passes. | no change report line | model/model_v3/runner/out_burden.py has 108 lines (limit 150) | matches |
| AC4 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 15 paths | — | 15 named paths: 14 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 087c-v3-support-outputs

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | The seven supporting outputs exist in Samples: O7 (M7 tolerant zone), OD1 (M7c and M7d by alpha grid), OW1 (M13), OW2 (M14), OW3 (M15a with M15b on t… | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Each of the seven ids returns one cell per schedule, horizon and `by` value in the manifest (OW3: M15b on `transition` only, as `line_horizons` says). | one cell per vocabulary value for seven ids, met; O7 zone contains 1.0, met; line budgets (131 <= 150, 69 <= 80, runner 360 <= 360), met; `pytest tes… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The early check bounds are in the report. | one cell per vocabulary value for seven ids, met; O7 zone contains 1.0, met; line budgets (131 <= 150, 69 <= 80, runner 360 <= 360), met; `pytest tes… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `out_support.py` at most 150 lines and its tests at most 80; `pytest tests/model_v3 -q` passes. | one cell per vocabulary value for seven ids, met; O7 zone contains 1.0, met; line budgets (131 <= 150, 69 <= 80, runner 360 <= 360), met; `pytest tes… | model/model_v3/runner/out_support.py has 138 lines (limit 150) | matches |
| AC4 | `git diff --stat` limited to Touches. | one cell per vocabulary value for seven ids, met; O7 zone contains 1.0, met; line budgets (131 <= 150, 69 <= 80, runner 360 <= 360), met; `pytest tes… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 15 paths | — | 15 named paths: 13 moved, 1 moved?, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: tweak also scales V0 (see Gotchas 1) | Reported by the agent; not independently re-derived. | differs |

### 088c-v3-sweep-and-pack-outputs

Location `done/`. Status: retired 2026-11-20 (merged `13747b0`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | The four outputs that come from the sweeps and the pack exist in Samples or Level2: O1e (break-even return, point and range), OT1 (the tornado, level… | retired 2026-11-20 (merged `13747b0`) | 4 acceptance criteria rowed below. | matches |
| AC1 | O1e has the manifest's `single` horizon cell per schedule with its range from the draws; OT1 has a low and a high row for each tier 1 input in the ma… | O1e single cell per schedule with range from the draws: met (test, 27 schedules). OT1 low and high for the 40 inputs, unread ones kept as zero: met (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | DH1a and DH1b match the pack's values (a test reads the pack file). | O1e single cell per schedule with range from the draws: met (test, 27 schedules). OT1 low and high for the 40 inputs, unread ones kept as zero: met (… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `out_sweeps.py` at most 150 lines and its tests at most 80; `pytest tests/model_v3 -q` passes. | O1e single cell per schedule with range from the draws: met (test, 27 schedules). OT1 low and high for the 40 inputs, unread ones kept as zero: met (… | model/model_v3/runner/out_sweeps.py has 87 lines (limit 150) | matches |
| AC4 | `git diff --stat` limited to Touches. | O1e single cell per schedule with range from the draws: met (test, 27 schedules). OT1 low and high for the 40 inputs, unread ones kept as zero: met (… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 10 paths | — | 10 named paths: 9 moved, 1 missing. Absent e.g. wdt-outputs/1. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |
| Deviations | as instructed | reported: (1) the ruled signatures `o1e(ev, specs, draws)` and `ot1(ev, specs, rows, read)` became `o1e(roots)` and `ot1(rows)`: R4 forbids a group i… | Reported by the agent; not independently re-derived. | differs |

### 089c-v3-feasibility-outputs

Location `done/`. Status: ready (139c and 150c merged; design set 2026-11-23, below; block 1 done on the branch)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready (139c and 150c merged; design set 2026-11-23, below; block 1 done on the branch)" | Status field was not updated when the brief moved to done/ | differs |
| Goal | OF1 (F1, M2 and M4a over the 27 schedule-grid points, transition and short) and the CK1 stress check are shaped for the file, under whatever rule the… | ready (139c and 150c merged; design set 2026-11-23, below; block 1 done on the branch) | Evidence is in the rows below. | cannot tell |
| Files named in Touches and Design | 8 paths | — | 8 named paths: 7 moved, 1 missing. Absent e.g. f1_*_grid.csv. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 090c-wealth-ratio-diagnostic

Location `done/`. Status: retired 2026-11-20 (merged `4958609`)

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Say, with numbers, why post-fill relief falls relative to GDP in the 083c runs, by running tests A to F of the hypothesis. | retired 2026-11-20 (merged `4958609`) | 4 acceptance criteria rowed below. | matches |
| AC1 | The report holds items 1 to 6 with numbers and the three opening sentences; the script reruns to identical text with the seed in the report. | report holds items 1 to 6 and the three opening sentences, script reruns identical (met); 083c first year below M1d reproduced: year 13 at tau_m 0.5… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | On the central, consumption-3.5% schedule the script reproduces 083c's first year of relief below M1d (year 13 at tau_m 0.5 and 0.7, year 11 at 0.9)… | report holds items 1 to 6 and the three opening sentences, script reruns identical (met); 083c first year below M1d reproduced: year 13 at tau_m 0.5… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | `python -I -m pytest tests/model_v3 -q` passes with no file under `model_v3/` or `tests/` changed. | report holds items 1 to 6 and the three opening sentences, script reruns identical (met); 083c first year below M1d reproduced: year 13 at tau_m 0.5… | present: tests/; moved: tests/model_v3 -> tests/model/model_v3, model_v3/ -> model/model_v3 | matches |
| AC4 | `git diff --stat` limited to Touches. | report holds items 1 to 6 and the three opening sentences, script reruns identical (met); 083c first year below M1d reproduced: year 13 at tau_m 0.5… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 6 paths | — | 6 named paths: 4 moved, 2 moved? (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | cannot tell |
| Deviations | as instructed | reported: attribution measured from the block ending year 20 because relief does not fall from year 10 (3.02 to 3.14); shares are removal counterfact… | Reported by the agent; not independently re-derived. | differs |

### 091g-group-rulings

Location `done/`. Status: done, merged 2026-11-20

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | (no Goal section) | done, merged 2026-11-20 | Evidence is in the rows below. | cannot tell |

### 092c-v3-group-interface

Location `done/`. Status: done; reviewed and retired 2026-11-20

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Four group briefs stopped for the same reason: `per_path(raw, again)` gives a group none of `ctx`, `theta`, the pack, a seeded rng, or the payer reco… | done; reviewed and retired 2026-11-20 | 4 acceptance criteria rowed below. | matches |
| AC1 | `per_path(raw, env, again)` everywhere; `Env` has the five members above. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Every existing digest and pin is byte-identical; `pytest tests/model_v3` passes (208 at the time of writing, plus the new tests). | no change report line | moved: tests/model_v3 -> tests/model/model_v3 | matches |
| AC3 | Budgets met; `python pipeline/run_suites.py` passes all suites. | no change report line | moved: pipeline/run_suites.py -> model/tools/run_suites.py | matches |
| AC4 | The four new tests in Design 4 pass and each fails when its rule is removed. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 12 paths | — | 12 named paths: 9 moved, 2 missing, 1 glob. Absent e.g. docs/model-v3/, registry/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 093r-consumption-depletion-evidence-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Say what the 3.5% in I-D14c is and what the evidence supports, so the author can rule on the row. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | The audit (item 1) names the origin of I-D14c, or says none was found; each source in item 2 has quantity, number, sample, year and definitions. | audit names the origin (D16, 1 Oct), each source has quantity, number, sample, year and definitions: met. Item 4 table present with (J) marked and th… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The table in item 4 is present, with (J) marked and the gap to 3.5% stated; item 5's reading is stated with its confidence. | audit names the origin (D16, 1 Oct), each source has quantity, number, sample, year and definitions: met. Item 4 table present with (J) marked and th… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Saving, revaluation and transfers are kept apart in every figure used, or the note says which a figure mixes. | audit names the origin (D16, 1 Oct), each source has quantity, number, sample, year and definitions: met. Item 4 table present with (J) marked and th… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | `git diff --stat` limited to Touches. | audit names the origin (D16, 1 Oct), each source has quantity, number, sample, year and definitions: met. Item 4 table present with (J) marked and th… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 2 missing, 2 moved. Absent e.g. docs/, docs/model-v3/inputs-added/. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 094r-kernel-map-and-household-accounts-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Two pieces of design work before any model change. | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every claim in part A cites a file and line or a committed result; each item 1 to 6 is answered or marked "not represented". | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The dependence table lists every output and prior result that moves with c, with the mechanism. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The variable dictionary covers every term of the identity with the columns in B2, and the worked demonstration covers each case in B3 with the arithm… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | 3.5% is described as legacy comparator only; no scalar is proposed for any band or overall. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | `git diff --stat` limited to Touches. | no change report line | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 2 paths | — | 2 named paths: 2 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 095r-uk-household-flow-evidence-map-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Map what UK data can and cannot identify for each flow of a household net-worth account: net saving from current income, retained property income, ca… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Each flow in item 2 has an entry with quantity, number, population, years, definitions and identification status, or is marked as a gap with a stated… | per-flow entries met; bridge table met; per-flow table met; data-request list with routes met; sources with links met; diff limited to Touches met. P… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The bridge table (item 3) and the per-flow table (item 5) are present. | per-flow entries met; bridge table met; per-flow table met; data-request list with routes met; sources with links met; diff limited to Touches met. P… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No figure is used across definitions without the bridge; mixed quantities are labelled. | per-flow entries met; bridge table met; per-flow table met; data-request list with routes met; sources with links met; diff limited to Touches met. P… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | The data-request list (item 4) names the access route for each. | per-flow entries met; bridge table met; per-flow table met; data-request list with routes met; sources with links met; diff limited to Touches met. P… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Sources list with links; `git diff --stat` limited to Touches. | per-flow entries met; bridge table met; per-flow table met; data-request list with routes met; sources with links met; diff limited to Touches met. P… | Diff of the merged branch is not reproducible at main (history is squashed and renamed). | cannot tell |
| Files named in Touches and Design | 2 paths | — | 2 named paths: 2 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 096r-cohort-cell-design-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Specify, on paper, the smallest cell structure that applies the 094r household identity and can be calibrated from what 095r found identifiable. | ready | 4 acceptance criteria rowed below. | cannot tell |
| AC1 | Four test cells specified with the same identity and every parameter labelled by status. | four test cells with one identity and every parameter labelled: met (many labelled unset) | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Each segmentation choice justified against 095r's identification table; flows with no supportable range stay unset. | segmentation justified against 095r: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | The v3 interface gap list, the validation plan and the comparison plan are present. | interface gap list, validation plan, comparison plan present: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | No scalar depletion rate appears as a proposal; no result is described as favourable or unfavourable to WDT. | no scalar depletion rate proposed and no favourable/unfavourable description: met | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 2 paths | — | 2 named paths: 2 moved (paths moved by the 2026-11-17 restructure (044c, 009c, 010s); same-name file found, content not compared) | matches |

### 097r-open-series-collection-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Collect, or confirm unreachable, the open numeric series the household-flow model needs, so that phase 2 has data in hand. | ready | 3 acceptance criteria rowed below. | cannot tell |
| AC1 | Each of items 1 to 4 has a status per series or file; each extracted CSV has the columns above and values that match the source on at least three spo… | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Unreachable items list the exact link and file name. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | No figure is described as a saving, depletion or consumption rate for a wealth band. | no change report line | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 2 moved, 2 missing. Absent e.g. docs/research/data/097r/, docs/research/data/097r/*.csv. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 098r-was-tables-and-population-brief

Location `done/`. Status: done, merged 2026-11-21

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Goal | Get what the published WAS tables, ONS population statistics and the held workbooks can give for the **stage** dimension of the cells (working or ret… | done, merged 2026-11-21 | 3 acceptance criteria rowed below. | matches |
| AC1 | Every table extracted has its sheet, range, round, unit and weights stated, and matches the workbook on at least three spot-checked cells. | (1) met: sheet, block, round, unit and weights stated | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | The band-edge reconciliation to the pack is shown, or the mismatch is stated. | three or more spot-checked cells per source family match. (2) met with the mismatch stated: WAS £ bands group to 28, 24, 15, 20 and 14 % of household… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Items 3 and 4 say what is and is not identified; item 5 is a concrete access plan. | the access plan is narrowed to the household-based cross-tab and debt by band. | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 3 moved, 1 missing. Absent e.g. docs/research/data/098r/*.csv. Missing paths belong to dirs removed by the 2026-11-17 restructure (044c, 009c, 010s) | superseded |

### 099r-held-research-moments-brief

Location `done/`. Status: ready

| Item | Instructed | Reported done | Code or artifact at main | Status |
|---|---|---|---|---|
| Status vs location | file is in done/ | Status line: "ready" | Status field was not updated when the brief moved to done/ | differs |
| Goal | Read the PDFs in `Research/` that bear on household wealth flows, and extract each usable **moment** with its page, so phase 2 can set cell parameter… | ready | 5 acceptance criteria rowed below. | cannot tell |
| AC1 | Every number in the moments table carries a page checked against the PDF; none from a search summary. | every number carries a PDF page, met (PDF text checked; chart labels from page images); each moment classed, met (7 validation moments, 1 validation… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC2 | Each moment is classed (parameter range, validation moment, context); none is turned into a saving or depletion rate it does not measure. | every number carries a PDF page, met (PDF text checked; chart labels from page images); each moment classed, met (7 validation moments, 1 validation… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC3 | Skipped files are listed with the reason. | every number carries a PDF page, met (PDF text checked; chart labels from page images); each moment classed, met (7 validation moments, 1 validation… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC4 | Each moment says its band scheme, its stage definition and whether it includes pension accrual, or says the source does not state it. | every number carries a PDF page, met (PDF text checked; chart labels from page images); each moment classed, met (7 validation moments, 1 validation… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| AC5 | Where a moment duplicates a series held in 097r or 098r, the held CSV is cited and any difference is stated. | every number carries a PDF page, met (PDF text checked; chart labels from page images); each moment classed, met (7 validation moments, 1 validation… | A behaviour or measured result with no named file or test; not checked. | cannot tell |
| Files named in Touches and Design | 4 paths | — | 4 named paths: 2 missing, 2 moved. Absent e.g. Research/, docs/research/data/099r/*.csv | not in code |
| Deviations | as instructed | reported: skipped files were scanned, not read in full, because none bears on household wealth flows | Reported by the agent; not independently re-derived. | differs |

## Summary

98 briefs, 641 rows.

| Status | Rows |
|---|---|
| matches | 127 |
| not in code | 38 |
| in code, not instructed | 0 |
| differs | 92 |
| superseded | 56 |
| contradicts | 0 |
| cannot tell | 328 |

No row is `in code, not instructed` or `contradicts`: each brief is compared only with its own named files, tests and limits, so code nobody instructed is not found by this method.

### Status line against folder

40 briefs sit in `done/` with a Status line that is not a finished state (`ready`): 004s, 009c, 017s, 018s, 019s, 020w, 021s, 025w, 028r, 041r, 042r, 043r, 046c, 048c, 049c, 050c, 051c, 053c, 054c, 058c, 059r, 060c, 061s, 062s, 063s, 064s, 066c, 075c, 076c, 077c, 078c, 080r, 087c, 089c, 093r, 094r, 095r, 096r, 097r, 099r.

### Every `differs` and `contradicts` outside the Status-versus-folder rows

| Brief | Item | How it differs |
|---|---|---|
| 004s | Deviations | reported: not split by topic. The doc is 32 KB (target about 15 KB). Splitting would add files outside `Touches`, and `docs/agents/web.md` names this single file. Correct-only was chosen (the brief's open question, author said me… |
| 005g | Deviations | reported: top-level deletions were already done (author's move); only `Tools/SS/` remained. |
| 006c | AC1 | present: model/; absent: model_new_2/ |
| 006c | AC3 | present: model/; absent: model_new_2/ |
| 006c | Deviations | reported: import check run with sys.path.insert(0, '.') because the literal command cannot work under -I; the author approved the wording fix and the merge |
| 008g | AC2 | moved: OVERVIEW.md -> project/OVERVIEW.md; absent: docs/ |
| 008g | Deviations | reported: the first criterion asked for no spaces in any tracked name except two; many more exist in kept input data and `SS` folders, so I narrowed it as written above. |
| 010s | Deviations | reported: `OVERVIEW.md` and `STATUS.md` not edited (guru owns them); `docs/lane-plan.html`, audit docs, briefs and `decisions.md` left as written. |
| 012r | Deviations | reported: brief-suggestions.md edited (the AGENTS.md route for a problem outside the brief). RATES read from the repo copy, not the site. |
| 017s | Deviations | reported: the change report is pasted into Implementation notes (change-report rule), which is outside the progress block but inside this brief file |
| 018s | Deviations | reported: the template's single `#BAND` field is extended to `#key:value,key:value` (Q3), and its example `wealth_band:top` has no vocabulary in the register. Both are proposals in questions; template.md is not edited. |
| 019s | Deviations | reported: the change report is pasted into Implementation notes outside the progress block, inside this brief file |
| 027r | Deviations | reported: M2 reported as a mean-burden proxy, M4a with a bottom-five-decile proxy for non-payers; the seven M1d receipt lines and I-D10 capitalisation are added to the input list. |
| 029s | Deviations | reported: |
| 033c | Deviations | reported: needs table is inside check_gate.py, because Touches allows no separate data file. |
| 043r | AC1 | moved: source-map.md -> model-specs/source-map.md; absent: Research/ |
| 044c | Deviations | reported: the proof's folder rewriting only applies where every file of a folder moves by one rule; split folders (`docs/model-v3`, `pipeline`, `registry`) are rewritten per file, so a line naming such a folder is reported as `ch… |
| 045g | AC3 | moved: pipeline/build_metrics.py -> model/tools/build_metrics.py, pipeline/validate_outputs.py -> model/tools/validate_outputs.py; absent: tests/data |
| 047c | AC3 | model/model_v3/core/pack.py has 360 lines (limit 340) |
| 047c | Deviations | reported: tests load the fixture from a copy named ZZZ, because 038c requires folder name equals country. |
| 048c | Deviations | reported: core/pack.py edited, with the author's answer (JST 1940-46 gap) |
| 052c | AC3 | model/model_v3/core/revenue.py has 590 lines (limit 520) |
| 052c | Deviations | reported: v2's 0.51 top-10% share is imposed in the test by rescaling the pack deciles (the model's base takes it from the pack, 0.407); the old branch brief/052-revenue was not rewritten (new branch, two commits cherry-picked) |
| 055c | AC4 | model/model_v3/runner/runner.py has 600 lines (limit 360) |
| 055c | Deviations | reported: outputs beyond O1 to O4a, O1f, OF1, OT1, O1e, CK1 not assembled (see gotcha 4); pool.py not built (estimate under 60 min) |
| 057c | AC4 | model/model_v3/run.py has 240 lines (limit 120) |
| 058c | AC4 | moved: tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate |
| 058c | Deviations | reported: cell counts in the brief (60 lost, 30 kept) differ from the fixture (30 lost, 15 kept) |
| 059r | AC4 | moved: lit-figures.yml -> website/registry/lit-figures.yml; absent: tests/data, tests/gate |
| 060c | AC3 | moved: pipeline/hooks.py -> website/build/hooks.py; absent: hooks-report.json |
| 060c | AC4 | moved: tests/model_v3 -> tests/model/model_v3, conftest.py -> tests/model/model_v3/conftest.py; absent: tests/hooks, tests/data, tests/gate |
| 060c | Deviations | reported: display spec read from inputs-display.yml because inputs.json has none; id check by membership (see Decisions) |
| 062s | AC6 | moved: index.html -> results/230c-dashboard/index.html; absent: wp.html |
| 062s | Deviations | reported: authored blocks are fenced-div wrappers, not includes; SCOPE banner interpreted as an addition to the standard text. |
| 065g | AC3 | moved: tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/hooks |
| 066c | Deviations | reported: --follow added; build_gbr.py is 159 lines, 6% over its 150 budget; two files carry the build date |
| 067c | Deviations | reported: adults not supplied (no held table, author's ruling); new test file; manifest licence for wealth_distribution is now cite-only |
| 068g | AC2 | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards |
| 069r | AC2 | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards |
| 071g | AC2 | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards |
| 072g | AC2 | moved: pipeline/build_inputs.py -> model/tools/build_inputs.py, tests/model_v3 -> tests/model/model_v3; absent: tests/data, tests/gate, tests/cards |
| 078c | Deviations | reported: one line added to the scratch copy's toml to keep window rows (not the repo) |
| 079g | AC2 | moved: tests/model_v3 -> tests/model/model_v3, pipeline/run_suites.py -> model/tools/run_suites.py; absent: tests/data, tests/gate, tests/cards |
| 081g | Deviations | reported: `registry/metrics.json` is regenerated by `build_metrics.py` and was not in Touches; added. |
| 083c | Deviations | reported: margins 50% and 100% added in a separate, labelled table (the brief's grid does not reach 75%); CK1 also shown for mu 4.74 and for the 055c schedule. |
| 084c | AC2 | model/model_v3/runner/runner.py has 600 lines (limit 360) |
| 084c | Deviations | reported: conftest.py LAYER rows; manifest_ids as a context argument; test budget for groups.py 60 not 0 |
| 085c | Deviations | reported: tax names from `env.ctx.rec` rather than the manifest list (Decision 1); accepted by the guru (rulings 2). |
| 087c | Deviations | reported: tweak also scales V0 (see Gotchas 1) |
| 088c | Deviations | reported: (1) the ruled signatures `o1e(ev, specs, draws)` and `ot1(ev, specs, rows, read)` became `o1e(roots)` and `ot1(rows)`: R4 forbids a group importing `runner/sweeps`, and a lazy import would still be an edge; the run scri… |
| 090c | Deviations | reported: attribution measured from the block ending year 20 because relief does not fall from year 10 (3.02 to 3.14); shares are removal counterfactuals, consumption's is above 100% (it reverses the fall) so no remainder is repo… |
| 099r | Deviations | reported: skipped files were scanned, not read in full, because none bears on household wealth flows |

### Orphans and dead items in the range

The 10 orphan candidates at the top of `chain.md` that these briefs mention:

- none of the 10 is named in 001 to 099.

Dead items: paths that exist nowhere in the repository are counted in each brief's Files row (`superseded` for removed directories, `not in code` otherwise); test names that a criterion names and no file defines are `not in code` in the criterion row.

### Reported numbers checked

Line-budget numbers were checked against the files; where a report gives a count at merge time and the file has since grown, the row is `differs` (later growth, not a false report). Counts of tests passed and cell counts were not re-run and are `cannot tell`.

### Scope and limits

`cannot tell` is the largest class: 328 of 641 rows state a behaviour or a measured result with no named file or test, or a merged-diff criterion. They are not failures. The rows were built by script from the brief text and the change report, then read as a table, not re-derived by hand one by one; the guru's spot check of 10 rows is the control.

