# Friction log archive

Closed entries (fixed or dropped) moved from `project/agents/friction-log.md` by the guru. Oldest first.

### 2026-11-20 · 084c · code
- Instruction: brief 084c Touches and architecture.md 5.1 (R4 layers): a new runner module needs a row in the LAYER table of `tests/model/model_v3/conftest.py`
- Happened: the brief adds `model/model_v3/runner/groups.py` and four `out_*.py` files that `runner.py` imports; R4 fails any edge with a module not in LAYER, and conftest.py was not in Touches
- Cost: stopped to ask; the author said to add the rows (out_* 3.5, groups 3.7), so conftest.py changed outside Touches
- Suggest: briefs that add a module name the LAYER row, and 5.1 lists the new modules
- Status: fixed (code.md: module and test_groups rule)

### 2026-11-20 · brief 083c · code
- Instruction: brief 083c "Read:" and Design (how to build the runner context); `runner.context` needs the tier 1 list and `payer_taxes`.
- Happened: neither is named in the brief; `payer_taxes` has no home in `levers.json` (055c gotcha 6), so I copied the fixture from `tests/model/model_v3/test_runner.py`.
- Cost: a few minutes reading the tests to find the call.
- Suggest: a brief for a one-off script should name the test fixture that builds the context (084c has since moved `payer_taxes` into `levers.json`).
- Status: fixed (guru.md: name the context fixture)

### 2026-11-20 · 085c · code
- Instruction: brief 085c Touches; `tests/model/model_v3/test_groups.py` (084c, 092c) asserts every group is empty: `all(m.cells({}) == m.per_path(None, None, None) == {} ...)`
- Happened: filling `out_revenue.py` made that assertion fail (`KeyError: 'M1e'`); test_groups.py is not in Touches
- Cost: edited it outside Touches (the clause now covers groups with no IDS), so the merge rule "diff inside Touches" is not met
- Suggest: briefs 086c to 088c name test_groups.py in Touches, or the test stops asserting emptiness of the filled groups
- Status: fixed (code.md rule)

### 2026-11-20 · brief 088c · code
- Instruction: brief 088c guru ruling 2: plain functions `o1e(ev, specs, draws)` and `ot1(ev, specs, rows, read)` in `out_sweeps`.
- Happened: they must call `sweeps.breakeven_return` and `sweeps.tornado`, but R4 (`test_rules` cross-layer import) fails `runner/out_sweeps` importing `runner/sweeps`; the first version failed the suite.
- Cost: one rewrite: the functions now format the sweeps' results and the run script calls the sweeps.
- Suggest: rulings that name a function signature check it against the layer table of architecture.md 5.1.
- Status: fixed (code.md layer check)

### 2026-11-20 · brief 086c · code
- Instruction: brief 086c Design: fill `out_burden.per_path(raw, again)` and read the inputs "from the register and pack as 055c does (`ctx`, `theta`)".
- Happened: `per_path` gets `Raw` and `again` only; `Raw` has no `pack`, `reg`, `ctx` or `theta`. O5, O6, O8, OH1b, OH1b2, OH1c, DH1c need them (m5, m6, m8, m3_today, m11, m12, dh1c). 084c's tests also pin every group's `IDS == ()` and the empty-group digest, so any filled group fails `test_groups.py`.
- Cost: built five of twelve ids, stopped on seven (the brief's own stop rule).
- Suggest: the guru widens the group interface (`per_path(raw, again, ctx, theta)` or `Raw` carrying `ctx` and `theta`, an edit to `runner.py`) and loosens the two 084c tests to "IDS in the manifest".
- Status: resolved (092c, 086c rulings)

### 2026-11-20 · brief 087c · code
- Instruction: brief 087c ruling 5 (S1 via `core_run` with a replaced ctx) and the 092c group interface
- Happened: `core_run` is in runner.py (L4), out_support is L3.5 (R4), and `again` overrides only the spec; the group also gets no ctx or rng except through `env`; `test_groups.py` asserted empty per_path for every group
- Cost: stopped on OS1; one test edit outside Touches
- Suggest: give the group interface a core-run hook (or move `core_run` below L3.5); briefs that fill a group name the test_groups assertion
- Status: resolved (092c, tweak hook)

### 2026-11-20 · brief 093r · research
- Instruction: brief 093r Read line (hypothesis path) and `project/agents/agent-research.md` First steps 2 (`reference/research/...`)
- Happened: the hypothesis path in the brief (a longer, wrong file name) does not exist (the file is `household-consumption-and-wealth-replenishment.md`); `reference/research/` does not exist (it is `project/agents/reference/research/`)
- Cost: a few extra lookups; no wrong action
- Suggest: correct both paths
- Status: fixed (paths corrected)

### 2026-11-20 · brief 095r · research
- Instruction: fetch cited sources with WebFetch
- Happened: WebFetch returned URL_NOT_ON_ALLOWLIST for URLs not first returned by a search; the HAL copy of IFS WP 13/30 returned an access-denied page; the ONS decile composition page links only an xlsx
- Cost: Bozio and others' numbers and the decile composition were not read; extra searches
- Suggest: say in research.md that the author should attach PDFs that are not fetchable; note xlsx-only ONS pages as a data-request item
- Status: fixed (research.md fetching rule)

### 2026-11-21 · 097r · research
- Instruction: brief 097r Design; retrieve and inspect the cited open numeric files.
- Happened: ONS CSV/XLSX, BoE XLSX/Stata, and HMRC ODS downloads returned `Unsupported content-type`; HTML time-series/commentary pages remained readable.
- Cost: source workbooks and the NMG variable inventory could not be inspected; exact upload links were recorded instead.
- Suggest: author uploads the named files, or provide a repository runtime that can parse ODS/XLSX/Stata downloads.
- Status: fixed fc3906e

### 2026-11-21 · 098r · research
- Instruction: brief 098r Design; inspect held WAS and ONS XLSX/ZIP files.
- Happened: the connector returned XLSX as base64, ONS file fetches returned `Unsupported content-type`, and the runtime had no XLSX/ZIP parser or checkout, so the first pass reported the held tables as unreadable and concluded the joint stage-by-band distribution was not published. It is (Tables 2.11, 2.13).
- Cost: a wrong finding had to be corrected at close-out; the brief's acceptance test 1 could not be run.
- Suggest: research briefs that name held workbooks should say the run needs a local checkout with openpyxl, or the agent should stop and ask instead of concluding from marginals.
- Status: fixed fc3906e

### 2026-11-21 · 100r · research
- **Instruction:** 100r Checks to run; `python -I project/tools/check_agent_docs.py`.
- **Happened:** The GitHub-connected session has no local checkout or shell; the repository API can read/write files but cannot execute the repository's Python checker.
- **Cost:** The required automated documentation check could not be run; relevant paths were inspected through the repository API instead.
- **Suggest:** Provide a local checkout/shell in the research runtime, or run the checker in CI for research branches.
- Status: fixed fc3906e

### 2026-11-21 · brief 099r · research
- Instruction: brief 099r "Read in full the PDFs ... with page checks" (18 PDFs, one session).
- Happened: the context ran out mid-brief; the half-built moment tuples were lost to the summary and had to be re-extracted from the PDFs.
- Cost: about a third of the extraction repeated.
- Suggest: split a multi-PDF brief by file group, or have the agent write each file's rows to the repo as it goes.
- Status: fixed (research.md long data briefs, 2026-11-21)

### 2026-11-21 · brief 101r · research
- Instruction: "continue on brief/101-parameter-map-flows ... four steps remain"; the brief's progress block was empty and `git checkout -b ... origin/brief/101-...` failed (clone tracks main only).
- Happened: I fetched the branch by name and inferred the four steps from the brief's design items against the committed tables.
- Cost: a few minutes and a guess at what "four steps" meant.
- Suggest: the checkpoint commit (or hand-over message) should fill the progress block's Done and Next lines.
- Status: fixed (template Resume line with branch fetch, 2026-11-21)

### 2026-11-21 · brief 102r · research
- Instruction: continue a brief from a pushed branch ("resume from the branch")
- Happened: the prior agent left the brief's progress block at "ready; not started" and the branch name was not in the brief; a plain `git checkout` failed because the remote ref had to be fetched by name; one audit verdict (I-D4b "supports, bounds inside") was not borne out by its own numbers
- Cost: a few lookups; one verdict corrected
- Suggest: require a progress-block update with each wip commit (the brief already says so) and have the audit script state the comparison it makes in the verdict
- Status: fixed (template Resume line; research.md audit rule)

### 2026-11-21 · brief 103r · research
- Instruction: "a row for every variable of the 094r dictionary" and "every row classified" (five classes: observed, derived, proxy, scenario, unset).
- Happened: `T_WDT`, `dNW` and `r_f` are model outputs, not parameters, so no existing class fits; I added an "endogenous" class for three dictionary rows.
- Cost: a vocabulary choice the guru did not make; the class count in the note has a sixth entry.
- Suggest: add "endogenous (model output, no parameter)" to the classification in `research/hypotheses/empirical-household-flow-parameter-map.md`, or say that dictionary terms that are not parameters need no row.
- Status: fixed (endogenous class added to the hypothesis, 180ccae)

## Triage 2026-11-29 (guru; every entry below was open and is now closed)
- **Status: fixed** by the guide edits of 2026-11-29 (`AGENTS.md` Git session-start refspec and silent hook check; `agent-code.md` "Running tests", "Limits of a session", "Defaults that run the model"; `agent-guru.md` "Briefs that run a model need these named"; `reference/code/speedup.md` state and clocks): the shallow-clone and branch-ref entries (104r, 057c x2, 044c, 163c, 149c), one pytest call per directory (057c, 176c), `run_suites.py` not listing conftest-less folders (176c; the tooling change itself is in brief 211c), the gate test that runs `accept.sh` (190c), the model_v3 suite time and the no-timing-while-testing rule (180c), tag pushes blocked (009c), `gh workflow run` 404 (168c), time criteria as ratios (176c), the empty `--parts` default (190c), exact branch names in Resume (145r, 104r), named grid points and per-cell I1 handling (140c, 148c, 149c), Touches completeness (057c, 180c). The `python -I -m model_v3.run` command (057c) no longer appears in `acceptance.md` or `architecture.md` (they read `python -m model_v3.run`).
- **Status: dropped** (finished brief, nothing general left): 131r (research flags), 057c (arms legacy: settled in the validator), 140c (the `check` comparison), 160c, 161c, 162c and 165c (restructure path tooling: the restructure is finished; the tripwire stays and runs in the `fast` job on a full-history checkout).
- **Status: briefed** (211c): the tripwire and `path_refs.py` full-history message, and `run_suites.py` listing every folder with tests.

## Closed entries (original text)
### 2026-11-21 · 104r · research
- Instruction: brief 104r `Resume` text and wdt-research skill (branch naming).
- Happened: the branch is `brief/104`, not `104r`; the clone tracks main only; main moved during the brief, so the rebase needed `git push --force-with-lease` after a non-fast-forward rejection.
- Cost: one failed push and a lookup. A parallel 102r run was superseded mid-brief.

### 2026-11-23 · 131r · research
- **Instruction:** 131r Decisions and Block 1: flag each published figure `table` or `read from chart`.
- **Happened:** the IFS report has no data table of uplifts; its figures are in running text and charts, so a third value `text` was needed (acceptance criterion 1 names only the two).
- **Cost:** a wording guess; none otherwise.
- **Suggest:** research briefs that extract from a report name the flags `table`, `text` and `read from chart`.

### 2026-11-23 · 145r · research
- Instruction: brief 145r `Resume` line (branch name).
- Happened: it names `brief/145-withdrawal-saving-evidence`, which does not exist; the pushed branch is `brief/145-withdrawal-and-saving-evidence`.
- Cost: a lookup; corrected in the brief.
### 2026-11-23 · 140c · code
- **Instruction:** 140c Block 1 (run F1 at five scenario points on 128c paths); `model-specs/household-arm-paths.md` (two of five points raise I1).
- **Happened:** the brief does not say what to do when the arm raises I1 on a path; the first run stopped at `min_mid`, schedule point 7 (`ValueError: I1 fails: the book's family value is not the class total...`).
- **Cost:** about 6 minutes and a rerun; the script now records each failed cell (12 of 135) and carries on, as the stop rule (no model change) implies.
- **Suggest:** briefs that run the household arm on per-path returns say "record an I1 alarm per cell, do not work around it".

- 149c: the brief did not say what to do when the arm raises its I1 alarm in a cell (1, 3 and 5 cells at 6, 15, 30 phases) or when a 140c cell stops running (`tm90_k2_r025`). I recorded the cells per cell, left them out of the tables and merged nothing. A rebase onto main also needed an explicit `--force-with-lease=<branch>:<sha>` because the shallow clone has no remote ref.
### 2026-11-23 · 057c · code
- **Instruction:** `acceptance.md` section 1 and `architecture.md` 6.4 give `python -I -m model_v3.run ...` as the run and smoke command.
- **Happened:** `-I` ignores the current directory, so `No module named 'model_v3'`; the command cannot work as written (the code guide's import-check rule says the same for imports).
- **Cost:** about 10 minutes (a smoke run started and failed unseen); fixed by `python -I -c "import sys; sys.path.insert(0, '.'); from model_v3 import run; run.main([...])"` in `accept.sh` and `test_smoke.py`.
- **Suggest:** the guru amends the two command lines in `acceptance.md` and `architecture.md` 6.4 to the `-I -c` form.

### 2026-11-23 · 057c · code
- **Instruction:** brief 057c Touches lists `run.py`, the two test files, `accept.sh`, `decisions.md` and the brief; block 1 also names "validator change", and the null marker needs `assemble` handling.
- **Happened:** `model/tools/validate_outputs.py` (markers, `pending` entry field) is outside Touches, so the merge rule fails; `model/model_v3/out/assemble.py` was left untouched by marking in `run.py` instead.
- **Cost:** merge blocked (`NEEDS THE AUTHOR`) until Touches names the validator.
- **Suggest:** add `model/tools/validate_outputs.py` to 057c's Touches (and `tests/data` if its pins move).

### 2026-11-23 · 057c · code
- **Instruction:** `AGENTS.md` Auto-merge: "`git fetch`, rebase the branch on `origin/main`".
- **Happened:** the session clone is shallow (depth 1) and `origin/main` was force-updated, so branch and main shared no history; `git rebase` and `git cherry-pick` replayed or conflicted on the whole tree (about 20 add/add conflicts in files I never touched).
- **Cost:** about 15 minutes; fixed by `git fetch --depth=50 origin main`, then rebasing (which then worked), or applying only my own diff with `git diff A B | git apply --3way`.
- **Suggest:** the guide says to `git fetch --depth=50 origin main` before a rebase in a shallow session clone.

- 057c round 3: the ruling "OW1 under the household arm is withheld" suggests a manifest `arms: [legacy]` entry, but 126c pins that no id is restricted to the legacy arm (8 tests fail). Done in the validator (`MAY_WITHHOLD`) instead; the brief should say which of the two is meant.

- 140c (market): the `check` command compares to stored 128c rows that 135c/138c regenerated, so it reports DIFFERENT at the short horizon on an unchanged model; the brief's acceptance names only the 124c reproduction, so I used that and noted the rest.

### 2026-11-24 · 057c · code
- Instruction: `project/agents/agent-code.md` (running tests): none says that `pytest tests/data tests/hooks tests/model_v3` in one call fails (`ImportError: cannot import name 'INPUTS_JSON' from 'conftest'`).
- Happened: one call over several test directories clashes on the three `conftest.py` files; also `git fetch -q origin main <branch>` in a shallow clone leaves no `origin/<branch>` ref (use `git ls-remote`).
- Cost: about 10 minutes; fixed by one pytest call per directory.
### 2026-11-24 · 148c block 3 · code
- Instruction: `project/briefs/open/148c-...md` Block 3 ("five grid points ... ledger tie") and `run_grid.py` checks.
- Happened: the brief names no grid points for the floor and withdrawal runs, and `run_grid.py`'s ledger check reads only the first chunk's main-spec run, which carries no lien at `min_mid`: the first floor 50 rerun printed write-off 0 and a tie identical to floor 0.
- Cost: about 40 minutes and two reruns; I chose `min_mid` and `median_high` (the 127c lien points) and added `flow_ties.py`, which checks the tie on every `core_run`.
- Suggest: briefs that rerun lien switches name the points and say the tie is checked on every core run, not only the main one.


### 2026-11-24 · 009c · code
- Instruction: 009c Design 1 ("push the tag"); `project/agents/agent-code.md` does not say tag pushes are blocked.
- Happened: `git push origin legacy-models-2026-11` fails with `RPC failed; HTTP 403` from the session proxy (branch pushes work).
- Cost: the tag acceptance criterion cannot be met from the session; the author pushes it.

### 2026-11-24 · 044c R1 round 2 · code
- Instruction: `project/tools/move_tripwire.py` docstring and 044c "How each stage proves it broke nothing"; the shallow-clone warning is only in `project/agents/agent-code.md` for "pack work".
- Happened: in a depth-50 clone the tripwire reports `FAIL: ['pack']` (`rebuild_is_byte_identical: false`, tree hash equal) because `build_gbr.py` reads `retrieved` dates from `git log --follow`.
- Cost: one failed run and a history fetch (`git fetch --depth=5000 origin main brief/044-inventory` gave the full 809 commits); the rerun passed.
- Suggest: say in the tripwire docstring and the stage briefs that it needs a full-history clone.

### 2026-11-24 · 160c · code
- Instruction: 044c "How each stage proves it broke nothing" and the map's pinned list; `python project/tools/path_refs.py --check` after a stage.
- Happened: (1) `--check` builds its map from the current tree, so once files have moved every old path is "not a tracked file" and nothing is reported; the stage had to use its own scan from the committed map. (2) The pinned list names four lines, but `data/country-packs/GBR/NOTICE.md` (hashed in the tripwire's pack tree) and the NOTICE text inside `build_gbr.py` also quote moved paths; only the path constants that open files could change. (3) `project/tools/to_markdown.py`, `project/tools/check_agent_docs.py` and their two tests assume sources and reading copies share one root (`docs/research`); after the split that is a logic change, so they were left. (4) A Python `read_text`/`write_text` path rewrite turns CRLF into LF; six CRLF tables showed as changed in the proof until redone on bytes. (5) The proof run on a subset map lists every other file as "added" (795 lines).
- Cost: extra analysis and one extra commit.
- Suggest: add NOTICE.md and the build_gbr.py text to the pinned list or re-baseline the tripwire; a brief to re-root the converter and the reading-copy warning; make `--check` read old paths from the committed map; give the proof a `--stage` filter and a bytes warning.
### 2026-11-24 · 161c · code
- Instruction: 161c Design ("web tests ... gate") against `file-layout-map.md` case 7 and 10 (`check_gate.py`, `tests/model/gate` belong to the model move (162c)); and `path_rewrite_proof.py`, which applies the map to generic words.
- Happened: the brief and the map disagree on the gate (followed the map, stage 162c owns it); the proof reports `source:`, `site` and the nav label `Tools` as "changed" (map applied to plain words), so 46 files show red although only intended edits remain.
- Cost: a manual review of the diff to tell intended depth and path edits from proof noise.
- Suggest: make the proof apply the map to path-like tokens only (a slash or an extension), and say in each stage brief where the gate lives.
### 2026-11-25 · 165c · code
- Instruction: 165c "Fix in the scratch copy what can be fixed" and "do not change a check to make it pass"; 044c says the proof and the apply step share one rule, but they were two implementations.
- Happened: the proof reported 198 changed files on a correct apply (its regular expression rewrote prose words and ignored folders holding a renamed file); and after `git mv` the used tree keeps empty old folders that make `exists()` checks pass.
- Cost: about two hours chasing differences that were the proof's, and one project test that passed in the used copy and failed in a clean one.
- Suggest: the stage briefs say "run the stage's final checks in a fresh checkout (`git clean -fdx`)"; the proof uses `path_refs.Rewriter`.

- 2026-11-25, 162c: `path_refs.py --check` prints only the first 50 findings (`left[:50]`), so pinned lines past 50 stay invisible; the proof's before and after counts need a stage map (rows of other stages held to identity), which the brief does not name.

### 2026-11-25 · 163c · code
- Instruction: 163c "tripwire clean"; `project/agents/agent-code.md` warns about shallow clones only for "pack work".
- Happened: the session's clone of the repository was shallow (16 commits), so the scratch copy's tripwire reported `FAIL pack` (`model_v2/jst_r6.json is not in git history`); same cause as the 044c entry. A second slip: switching the scratch copy to another commit while a suite ran in it made that run void (rerun, 10 minutes).
- Cost: one extra tripwire run and one extra `model_v3` run.
- Suggest: `code.md` says "run `git fetch --unshallow` first in every session that runs the tripwire"; run a stage in a scratch clone and bring it back with `git merge --squash`, never touch the clone while suites run.

- 2026-11-26, 168c: the brief says `gh workflow run --ref <branch>` starts a new workflow once pushed; GitHub returns 404 for a workflow file that is not on the default branch, so the agent cannot start the first run without a merge of the skeleton to main. Also `accept.sh` step 1 (`python -I -m pytest`) fails at collection, and the digest fixtures depend on the CPU (AVX512 path of numpy).

### 2026-11-27 · 176c · code
- Instruction: 176c "Checks to run: `python model/tools/run_suites.py tools` and `project` suites".
- Happened: `run_suites.py` knows only suites that hold a `conftest.py`; `tests/model/tools` and `tests/project` have none, so both names are refused (`unknown suite(s)`). Also the acceptance line "the small cases total under 3 minutes on this 2-core machine" was set from the 150c figures (about 176 s); this session's machine runs the same cases about 1.5 to 2 times slower (see the change report).
- Cost: a few minutes; ran `python -m pytest tests/model/tools` and `tests/project` directly (12 and 22 passed).
- Suggest: briefs name the pytest path for suites that `run_suites.py` does not list, or `run_suites.py` lists every `tests/` folder with tests; a time criterion names the machine's measured speed (bench header) or is stated as a ratio to a bench baseline.

## 180c (compiled kernel spike)
- Instruction: 180c acceptance "all suites pass with `WDT_KERNEL` unset".
- Happened: the `model_v3` suite has no stated run time; `test_converge.py` and `test_heads_only.py` run full evaluations (minutes per test), so one process was still under 20% after 15 minutes on 2 cores, and the CPU contention spoiled a timing run I had started alongside.
- Cost: about 40 minutes of waiting; one timing run repeated.
- Suggest: the check lists name a fast subset (and the expected total time) for a change that touches no file the numpy path imports, and say never to time while a suite runs.
- Instruction: 180c Touches (`kernel.py`, `kernel_jit.py`) with the goal "hot year-loop body only".
- Happened: the year loop's cost is mostly the household hook in `arm.py` in the runner folder (37% of `eval_hh_20`), which is not in Touches, so the switch could not be put in the loop as designed; I installed the compiled functions into `core.household` instead.

## 190c (rough size)
- Instruction: run the gate tests (`tests/model/gate`) for a change to the refusals.
- Happened: `test_real_repository_is_closed_today` runs `accept.sh` whole (every suite, hours); I ran the directory, waited 25 minutes, then killed it and deselected that test.
- Cost: about 30 minutes and a spoiled timing slot.
- Suggest: the code guide's check list says to deselect that test locally (it is an Actions-level check), or the test is marked.
- Instruction: `run.py` stays within 120 lines.
- Happened: the size row, the refusal and the legacy-arm guard all had to ride on existing lines (no net line), and `a.parts or default` silently turned `--parts ''` into a full run (caught by `test_parts_list_must_include_map_and_use_the_four_names`, which would have started a final-size run).
- Cost: one wrong turn of about 15 minutes.
- Suggest: a note in the code guide that a test of an argument error must not be the only guard against a default that runs the whole model.

### 2026-11-29 · 211c · code
- Instruction: `project/agents/friction-log.md`, entry format.
- Happened: `check_agent_docs.py` scans the log, so quoting a missing path in backticks fails it and `tests/project` ("named path does not exist").
- Cost: a few minutes; one entry reworded.
- Status: fixed 2026-12-04 (log header note)

### 2026-11-30 · 188g sweep · guru
- Instruction: the claude.ai plugin copy of the `wdt-guru` skill (same fault as the 211c entry on `wdt-code`).
- Happened: it names the guru guide and change report under an old docs folder that does not exist; found through `AGENTS.md`.
- Cost: a few minutes.
- Status: dropped (duplicate of the 211c plugin-copy entry; author to-do `skills`)

### 2026-11-30 · 212c · code
- Instruction: `results/181c-final-run/how-to-run.md`, steps 1, 3 and 6.
- Happened: step 6 gave the read dispatch without `run_accept=false`, so following it as written would also have started the 5 h accept job; the brief carried the flag. Step 6 also left out how to get the log and strip it, and steps 1 and 3 described the 181c state.
- Cost: none (caught from the brief).
- Status: fixed (how-to-run.md; run_acceptance defaults to false)

### 2026-11-30 · 207c · code
- Instruction: the `wdt-code` skill text names the guide `code.md` and the change report under an old `docs` folder; the real files are `project/agents/agent-code.md` and `project/agents/change-report.md`.
- Happened: reading the guide at the skill's path failed; found it through `AGENTS.md` and `project/START_HERE.md`. The session also had no checkout and had to attach and clone the repo first.
- Cost: a few minutes.
- Suggest: fix the account copy of the skill (see the 2026-11-29 entry); no repo guide can.
- Status: dropped (duplicate of the 211c plugin-copy entry; author to-do `skills`)

### 2026-11-30 · 212c and 207c · code (entered by the guru; the 212c agent's own entry is on its branch)
- Instruction: `project/agents/brief-template.md` (run `build_lane_plan.py` after editing a header).
- Happened: briefs changed their status and merged without the generated lane plan, which is outside a code brief's Touches; the local doc check and project tests passed and only `fast` on `main` failed (runs 46373721306, 46383648278, 46388384287), skipping the steps after it.
- Cost: `main` red for about 12 hours. Fix: the template now puts the two generated files inside every brief's Touches. A local check for it is still missing (brief-suggestions).
- Status: fixed (brief-template.md, 2026-11-30)

### 2026-11-30 · 207c · guru
- Instruction: register row checklist (`project/agents/agent-guru.md`).
- Happened: it did not name the tripwire's register hash; 207c added rows, did not run the tripwire, and `main`'s `fast` would have failed on it (hidden behind the stale lane plan).
- Cost: one more red run and push.
- Status: fixed (checklist, 2026-11-30)

### 2026-11-30 · 215c · code
- Instruction: none: missing (a checklist for adding manifest ids, like the register row checklist in `project/agents/agent-guru.md`).
- Happened: ids also have to reach `metrics.json`, the page cards, the tripwire `output_ids` value, the 2.10 table, id pins in the model tests and step 5 of `accept.sh`; the last is in no fast check ("no entry for OP8").
- Cost: a second author approval, a rework and a second model-suite run.
- Status: fixed 2026-12-04 (agent-code.md checklists)

### 2026-11-30 · 209c · code
- Instruction: the claude.ai plugin copy of the `wdt-code` skill, and the register row checklist (`project/agents/agent-guru.md`).
- Happened: the plugin copy still names the old docs/agents folder for the code guide (as in 211c). The checklist covers a register row, not a lever: a `levers.json` entry must be in `build_gbr.py`'s layout and needs `levers_sha256` re-pinned too (tripwire `DIFFERS pack`).
- Cost: one failed tripwire run. Suggest: name both in the checklist.
- Status: fixed 2026-12-04 (agent-code.md checklists)

### 2026-11-30 · 209c · code
- Instruction: "Checks to run: As 207c" (`tests/model/gate`).
- Happened: `test_real_repository_is_closed_today` runs `check_gate.py --all`, which did not finish here (killed at 300 s; its timeout is 3600 s). The other 16 pass in 4 s. The `converge or split` model_v3 tests also run for more than an hour on 2 cores.
- Cost: two terminated runs. Suggest: name the deselection, or where these run.
- Status: fixed 2026-12-04 (agent-code.md, Actions-level tests)

### 2026-12-01 · 209c · code
- Instruction: the finish steps of 209c, step 3.
- Happened: they expect "six new register rows"; 209c adds five (I-D15a to I-D15e) and one lever entry.
- Cost: none beyond a check of the counts. Suggest: none.
- Status: dropped (no cost)

### 2026-12-01 · 209c · code
- Instruction: finish step 5, `gh workflow run model-checks.yml --ref main -f run_converge=true`.
- Happened: `run_accept` defaults to true, so the command also starts the 5 h `accept` job, against `AGENTS.md` Tests rule 4.
- Cost: one run cancelled and dispatched again. Suggest: add `-f run_accept=false` to the command, or default the input to false.
- Status: fixed (run_accept defaults to false)

### 2026-12-01 · 219c · code
- Instruction: "Run the register checklist" (219c, Inputs).
- Happened: for a unit-and-value change to an existing row the checklist is not written down in one place; I found the steps from earlier entries (inputs.md, judgement-decisions.md, inputs-display.yml, build_inputs, page_cards, make_fixture, then the `inputs.json` hash in the tripwire baseline). The tripwire fails with DIFFERS inputs until the hash is re-pinned by hand.
- Cost: one failed tripwire run. Suggest: list these steps in `agent-code.md` under Generated files.
- Status: fixed 2026-12-04 (agent-code.md checklists)

### 2026-12-01 · 221c · code
- Instruction: 221c part A ends "set Status to `review` and stop"; `AGENTS.md` Auto-merge speaks only of a finished brief.
- Happened: not clear whether part A's report should reach `main` before the guru reads it; left on the branch.
- Cost: none yet; the guru reads the branch. Suggest: a brief with parts says whether each part merges.
- Status: fixed 2026-12-04 (brief-template.md, stages)

### 2026-12-02 · 232c · code
- Instruction: step 0 of 232c, run the household `quick` headline run (about 20 minutes) on main, `--workers 1`.
- Happened: I committed the brief's progress block while the unsplit run was going. The run stamps `git_sha` (HEAD) in each unit; the plan unit had the old sha and the later units the new one, so the merge refused (`header field git_sha`) after 19 minutes. An unsplit run holds its units in memory, so nothing was left to merge.
- Cost: one 19-minute run lost and rerun. Suggest: `agent-code.md` (Running tests or Limits of a session) says "no commit, checkout or rebase while a model run is going; editing files is fine, `git_sha` is HEAD only".
- Status: fixed 2026-12-04 (agent-code.md, no commit during a run)

### 2026-12-02 · 235c · code
- Instruction: the `wdt-code` role skill stub (points to `AGENTS.md` and the old path docs-slash-agents-slash-code.md).
- Happened: the old path docs-slash-agents-slash-code.md does not exist; the code guide is `project/agents/agent-code.md` (AGENTS.md and START_HERE.md name it). The stub's change-report path was stale the same way.
- Cost: one failed lookup; the router in AGENTS.md recovered it.
- Suggest: point the stub at `project/agents/agent-code.md` and `project/agents/change-report.md` (the stub changes only when the file it points to moves; this one moved).
- Status: dropped (duplicate of the 211c plugin-copy entry; author to-do `skills`)

### 2026-12-02 · 240c · code
- Instruction: the plugin copy of the `wdt-code` skill (the one the Skill tool loads first) points to an old location for the code guide and the change report.
- Happened: that location does not exist in the repo (the files are in `project/agents/`); the repo's own `.claude/skills/wdt-code/SKILL.md` has the right paths.
- Cost: one extra look to see which copy was right. Suggest: refresh the plugin copy of the five role stubs from `.claude/skills/`.
- Status: dropped (duplicate of the 211c plugin-copy entry; author to-do `skills`)

### 2026-12-02 · 240c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: setting the brief's Status to `review` makes `build_lane_plan.py --check` fail until `project/STATUS.md` (agent table) and `project/lane-plan.html` are regenerated; neither is in a brief's `Touches`.
- Cost: one failed check, and an auto-merge that the rule forbids. Suggest: allow the two generated lane-plan files in every brief's `Touches`.
- Status: fixed 2026-12-04 (AGENTS.md Auto-merge)

### 2026-12-04 · 259c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: same as the 240c entry: Status `review` needs `project/STATUS.md` and `project/lane-plan.html` regenerated, and neither is in `Touches`.
- Cost: the auto-merge rule forbids merging. Suggest: allow the two generated lane-plan files in every brief's `Touches` (second occurrence).
- Status: fixed 2026-12-04 (AGENTS.md Auto-merge)

### 2026-12-04 · 263c · code
- Instruction: `AGENTS.md` Auto-merge ("diff stays inside the brief's `Touches`").
- Happened: third time (240c, 259c, 263c): Status `review` needs `project/lane-plan.html` regenerated, outside `Touches`. Also: `results/256c-council-stall/stall.py` loads its own copy of `council_two.py` as module `ct`, so a study that loads both gets two copies and patches the wrong one (cost one debug round).
- Cost: the auto-merge rule forbids merging. Suggest: allow the generated lane-plan files in every brief's `Touches`; have `stall.py` reuse an already loaded `ct`.
- Status: fixed 2026-12-04 (AGENTS.md Auto-merge; stall.py note moved to 272c)

### 2026-12-05 · 276c · code
- Instruction: brief 276c `Touches` against its own criterion "tripwire hashes re-pinned"; the lever checklist in `reference/code/session-rules.md` ("the entry in `build_gbr.py`'s layout").
- Happened: the baseline file under `project/tools/` is not in `Touches`; a top-level lever needs no builder entry (only `pack_mappings` is written by it).
- Cost: no auto-merge. Suggest: add the baseline to `Touches` of any brief that changes a register row or a lever.
- Status: fixed (session-rules: add the baseline to `Touches`; top-level levers need no builder entry)

### 2026-12-05 · 268c · code
- Instruction: brief 268c, Design 1: situation (b) is "2.1% growth, all-class reading (s about 98.2%)".
- Happened: the two do not go together. s = 98.17% is the net financial and pension reading of 2.1% (255c `solve.json`); the all-class reading is a flat extra gain of 3.509 pp on every class (255c). Stopped to ask before any run.
- Cost: no run until answered. Suggest: name a scenario by its parameter and the study file that holds it.
- Status: dropped (answered by the author 2026-12-05: all classes; one-off brief wording)

### 2026-12-05 · 274c · code
- Instruction: AGENTS.md "Finishing a brief" step 1 (dispatch rough-run and timing-check) and the change-report step "paste the report into the brief's Implementation notes".
- Happened: two dispatches of the model-checks workflow on one branch share the per-ref standard-checks group, so the second cancelled the first run's standard-checks job (the first run then reads cancelled although its rough-run job passed). This brief has no Implementation notes section and Touches excludes the brief file.
- Cost: a few minutes working out why the run read cancelled; the report goes in the pull request instead of the brief.
- Suggest: say to dispatch rough-run alone, read it, then timing-check; or let the report go in the pull request.
- Status: fixed 4c40276

### 2026-12-05 · 266c · code
- Instruction: the Touches rule for generated lane-plan files (fixed by 275c); `stall.py` loads its own `ct`; `levers.json` `retirement_order` is read by no code.
- Happened: Status review needed the lane plan regenerated outside Touches (fourth time); `stall.py` loaded its own copy of the council driver (reused `st.ct`); the lever is dead.
- Cost: no auto-merge; one debug round.
- Status: fixed (lane-plan rule by 275c; the dead lever wired by 276c)

### 2026-12-05 · 277c · code
- Instruction: `project/github/read-caller.yml.template` (no `permissions:` block).
- Happened: a caller copied from it ended in `startup_failure` (run 47526410370): `read-reusable.yml` asks for `actions: read`, which a caller cannot grant without its own block (the 268c caller has one).
- Cost: one failed read run, a few minutes.
- Suggest: add `permissions: {contents: read, actions: read}` to the template.
- Status: fixed (permissions block added to the template 2026-12-06; the template is retired by 291c)

### 2026-12-05 · 287c · code
- Instruction: brief 287c, `Touches` and acceptance criteria.
- Happened: the criteria ask for a run id for every figure and a rerun was needed, but `Touches` lists no study workflow under `.github/workflows/`; two caller files were added outside it.
- Cost: the pull request cannot be READY TO MERGE. Suggest: briefs that may rerun list the study and read workflows in `Touches`.
- Status: fixed (guru routines, 2026-12-05; second entry on the same instruction is on the 281c branch)

### 2026-12-05 · 279c · code
- Instruction: brief 279c, acceptance criteria 1 and 4 of the design and test ("equals each of five chosen paths run alone, byte for byte ... L ... every collected field").
- Happened: two limits the wording did not allow for: L alone can only be made bit equal outside `arm.py` (design item 3 says then stop), and the 268c `collect` stores float32, so "byte for byte in every collected field" does not test full precision.
- Cost: a trace, an extra full-precision check, a criterion left partly met.
- Suggest: briefs asking for byte equality name the precision and the files that may change to reach it.
- Status: fixed (guru routines, magnitude check line: byte equality names the precision, 2026-12-06)

### 2026-12-05 · 280c · code
- Instruction: brief 280c, Design 2 (the pre-registered perturbation test: one route's price on one line at year 45, times 1 + 4.4e-16).
- Happened: the test moves nothing even with no tolerance (at most 7.1e-15), so it cannot separate the candidates; the line and route were also unnamed.
- Cost: the brief stops for the author with no kernel change.
- Suggest: before registering a bar, require that today's code fails it.
- Status: fixed (guru routines, magnitude check, 2026-12-05)

### 2026-12-05 · 280c · code
- Instruction: `project/github/read-caller.yml.template` (still no `permissions:` block; see the 277c entry).
- Happened: the same `startup_failure` again (run 47568243505).
- Cost: one failed read run. Suggest: fix the template.
- Status: fixed (permissions block added 2026-12-06; template retired by 291c)

### 2026-12-05 · 280c · code
- Instruction: `.github/workflows/study-reusable.yml`, step "The study" (`python ... | tee`, default shell has no `pipefail`).
- Happened: the driver crashed and run 47567807128 still ended `success`; the artifact held only `run.log`, and the crash showed only after a read run.
- Cost: two read runs and a rerun. Suggest: `shell: bash` (it sets `pipefail`) on that step.
- Status: open
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. 
- Status: fixed (291c: `shell: bash` in the study step, merged PR 73)

### 2026-12-05 · 281c · code
- Instruction: `.github/workflows/study-reusable.yml`, step "The study" (`python ... | tee run.log`, no `pipefail`).
- Happened: run 47547611607's driver exited 1 ("STAGE 0 FAILED") and the run ended `success`.
- Cost: one wasted run; a failed study can be read as passed. Suggest: `set -o pipefail` in that step.
- Status: fixed (291c, merged PR 73)

### 2026-12-05 · 281c · code
- Instruction: brief 281c (`Touches` names no workflow) against "start by dispatch" and `gh workflow run --ref` needing the file on `main`.
- Happened: a new study needs its caller workflow, outside `Touches`, and can only start by a `[run]` push.
- Cost: the verdict must be NEEDS THE AUTHOR for one added file. Suggest: briefs with a study name the caller in `Touches`.
- Status: fixed (brief template Touches rule, 2026-12-06; second entry after 287c)

### 2026-12-06 · 282c · code
- Instruction: `AGENTS.md` Tests ("run no test locally").
- Happened: the dashboard page is a tracked file that only a local `results/230c-dashboard/build.py` run writes, and the workflow then checks that the committed page equals it. Unclear whether the build counts as a test; built locally (precedent 268c).
- Cost: a doubt, nothing lost. Suggest: a line saying the build may run locally, or a workflow that commits the page.
- Status: fixed (AGENTS.md Tests: `build.py` may run locally, author 2026-12-06)

### 2026-12-06 · 286c · code
- Instruction: brief 286c Design 1, rate levels 1.0 to 5.0 (six listed) and the acceptance line "five rate levels".
- Happened: the brief lists six levels and accepts five, and levels from 2.0 up cannot be built (the multiplier passes the 249c top-rate cap, I1 fails); a first version scaling tau_0 alone could not set M2 either. The first stage-1 run and a rerun were spent finding this.
- Cost: one extra 200-path run (about 9 minutes of wall) and a result that stops at M2 1.5.
- Suggest: a brief that names rates above the current schedule says which part of the schedule moves and checks that the cap allows it.
- Status: fixed (routines-and-checklists: a brief checks a named base quantity and the cap before release)

### 2026-12-06 · 296c · code
- Instruction: brief 296c Inputs and early check, "payers about 1% under the 150,000 pound policy threshold".
- Happened: the base's payer share is 50% (every line from D6 up is over the threshold), the first run put payers in decile 10 and was invalid; the author chose independence.
- Cost: one invalid run and a rewrite of `bloc`.
- Suggest: a brief that states a base quantity says where to read it, and the guru checks it against the base before writing.
- Status: fixed (routines-and-checklists: a brief checks a named base quantity and the cap before release)

### 2026-12-06 · 292c · code
- Instruction: brief 292c Design 1, "chunk 5,000 (two chunks), `--workers {nproc}`", and its "unless `--chunk` cannot reach 5,000, then stop and report".
- Happened: `run.py` fixes `CHUNK = 1_000`, so `--chunk` cannot name 5,000; and a 5,000-path chunk needs about 9.5 GB per worker, so `--workers {nproc}` (4) was killed by the runner after 2 minutes.
- Cost: one stop for a ruling, one failed job, one extra run (a 70-minute chunk 5,000 at one worker).
- Suggest: a brief naming a larger batch than any stored run says its memory per worker or tells the agent to split by worker count.
- Status: fixed (295c measured memory: 4.16 MB a path at 300 years; checklist: a brief naming a larger batch says memory per worker)

### 2026-12-06 · 295c · code
- Instruction: brief 295c Open questions, "if a component cannot run past 100 years without a model change beyond horizon handling, stop at S1 and report what".
- Happened: the audit found no fixed 100 in the core, but two checks written with absolute tolerances (`arm.py` pension balance 1e-12; `household.py` account gap 1e-9) stopped 200- and 300-year runs once balances reached 1e4 (year 199; situation b at 200 paths), found one study run at a time. Each needed a ruling and a rerun; my own syntax error in the first fix cost a further run.
- Cost: four study runs and two stops for a ruling; a search of the code for absolute tolerances (`> 1e-`) at S1 would have listed both.
- Suggest: a brief that lengthens a run lists the absolute tolerances in the checks that run every year, as part of its audit, and asks the guru once.
- Status: fixed (checklist: a brief that lengthens a run lists the absolute tolerances of the yearly checks; tolerances made relative in 295c)

### 2026-12-07 · 298c · code
- Instruction: brief 298c Touches, a list of model files, `levers.json`, the budget row, tests and `results/298c-threshold-path/`; "Checks to run: the new tests through `standard-checks`".
- Happened: a new `core` module and a new lever broke four gates the Touches list does not name: the layer table in `tests/model/model_v3/conftest.py` (and its line in `architecture.md`), the country rule on a currency symbol in a docstring, the move tripwire's `levers_sha256` (`project/tools/move-tripwire-baseline.json`), and a loop variable that reused the new parameter's name in `_walk_batched`. The last one a local run of the changed test file would have found.
- Cost: four red `standard-checks` runs (3 to 10 minutes each) and four fix commits; the last two (tripwire hash, merge of main moving it again) were mechanical.
- Suggest: a brief that adds a module or a lever names the layer table, the budget table and the tripwire baseline in Touches, and says "run the changed test file locally before the first push" (the rule that no test runs locally cost three rounds here).
- Status: fixed (checklist: a module or lever brief names the layer table, the budget table and the tripwire baseline)

### 2026-12-07 · 302c · code
- Instruction: `architecture.md` budgets block (a new test file gets its own row) and the PR flow in `AGENTS.md`.
- Happened: I gave `test_overrides.py` its own row (`tests/model/model_v3/test_overrides.py 0 45`); `budget_errors` pairs every code row with `test_<stem>.py` and measured it against the code row's test lines (0), so test_budget and test_rules failed (run 47709595144). Later a PR that conflicted with main started no run at all after a push, with no message saying why (`mergeable` false).
- Cost: two pushes and one 11 minute run.
- Suggest: say in the budget block note that a test named `test_<stem>.py` is counted on its code row's test column, and that a conflicted PR runs nothing until main is merged in.
- Status: fixed (architecture.md 6: the test column rule; AGENTS.md Git: a conflicted pull request runs nothing)

### 2026-11-30 · 188g retirement · guru
- Instruction: none: missing (nothing guards `project/decisions.md` against being overwritten).
- Happened: commit 845f398 cut it from 551 lines to 14; the lane plan check, doc check and project tests all passed on that tree.
- Cost: history gone from main until restored from git.
- Suggest: a project test that fails when the decision log loses an existing heading.
- Status: fixed 292c (the decision-log guard test)

### 2026-11-30 · 212c · code
- Instruction: `results/181c-final-run/how-to-run.md`, step 7 (`validation.md` copied from the previous record).
- Happened: the run 2 record's `validation.md` is committed empty (0 bytes); no check notices. Not edited: older records are out of 212c's scope.
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. 
- Status: fixed 292c (the empty file guard)

### 2026-12-07 · 299c · code
- Instruction: `project/agents/agent-code.md`, Reading a run (decode the log with `decode_read.py`).
- Happened: a matrix run with several legs prints files of the same name (`tables.md`, `cells.csv`, `meta.json`) into one log; decoding the whole log mixes legs and reports FAIL on sha256. Also the artifact zip cannot be downloaded from a session (blob host blocked), and `cells.csv` over `print_max_kb` is skipped.
- Cost: about ten minutes to find that each leg must be decoded on its own (`grep -a '^study (leg) ' run.log | cut -f3-`).
- Suggest: say so in the guide, or make `decode_read.py` split by job name.
- Status: fixed (agent-code.md Reading a run: decode each job on its own)

### 2026-12-07 · 311c · code
- Instruction: `AGENTS.md`, Runs (a study starts on a push whose head commit message contains the run marker) and Finishing a brief (`standard-checks` starts by itself on the pull request).
- Happened: on `code/311-economic-effect-scenarios` (rebased on main, force-pushed with lease, draft pull request 95 opened) no run appeared for about eight minutes after each push and after the pull request opened; `gh run list` was empty, and `effects-stage-one.yml` was not among the registered workflows. A hand dispatch of `model-checks.yml --ref <branch>` started at once (47903387593). Then the study run for the first marked push (407df3b) appeared (47904116146) with the skipped run of the earlier push. So the events were delayed, not lost; I had pushed a second marked commit meanwhile in the belief they were lost, which may queue a duplicate study run.
- Cost: about 15 minutes, a hand dispatch of `standard-checks` and a possible duplicate study run.
- Suggest: say in `AGENTS.md` that a run can take up to ten minutes to appear after a push, and not to push a second marked commit.
- Status: fixed (agent-code.md: a run can take ten minutes to appear)

### 2026-12-08 · 335c · code
- Instruction: brief 335c, Read line (a results folder named pace-jump), and agent-code.md, First steps 3 (a conventions file under a reference folder at the repo root).
- Happened: the brief's folder does not exist (307c's study is in the pace-rule-anomalies folder); the conventions file is under project/agents/reference/code/, not the root reference folder.
- Cost: a few minutes of searching with git ls-files.
- Suggest: fix the two paths in the brief and in the code guide.
- Status: fixed (agent-code.md path)

### 2026-12-08 · 333c · code
- Instruction: brief 333c, Touches (effects, smoke list, spec, tests) against its first acceptance criterion.
- Happened: S1 below 0 was refused by `model/model_v3/core/replacement.py`, and `tests/model/model_v3/test_effects.py` stood at 149 of its 150-line budget; neither was named.
- Cost: an edit outside Touches (so no ready-to-merge) and a second test file.
- Suggest: when a brief widens a lever's range, grep for the same bound downstream and list the files.
- Status: fixed (brief-template.md Touches checklist)

- 2026-12-09 (code, 319c): `decode_read.py` run on a whole log of a multi-job study (six jobs print files of the same name) overwrites each file and prints FAIL for the sha256 of all but the last. Worked around by splitting the log by job name first. A note in `agent-code.md` (Reading a run) or a per-job output folder in the decoder would remove it.
- Status: fixed (agent-code.md Reading a run, with 299c)

- 2026-12-10 (code, 341c): the Touches list named `arm.py`, `levers.json`, `lever_smoke.json`, tests and `line-growth.md`, but a new lever with a new module also needs `runner.py` (the context field), `conftest.py` (layer table), `architecture.md` (budget rows and totals), `lever-register.md`, the tripwire baseline (`levers_sha256`) and a workflow caller. Cost: the pull request cannot be READY TO MERGE. Suggest: the brief template for a lever lists these six files.
- Status: fixed (brief-template.md Touches checklist; line-anchor.md)

- 2026-12-10 (code, 341c): 255c's reinvestment is a driver patch (`HouseholdHook._year` replaced by a wrapper), so a switch class above it cannot scale the yield it adds; the first anchor read 1.57 points over the index in a, not 1.10 (smoke 48481437442). Cost: one rebuild and a smoke. Suggest: a note in `model-specs/line-anchor.md` (done) and in any brief that scales a household-year quantity: apply it inside `arm.py`'s own `_year`.
- Status: fixed (brief-template.md Touches checklist; line-anchor.md)

- 2026-12-11 (code, 288c): full-size parts on hosted runners died ("shutdown signal" or "lost communication") in 12 of 13 attempts until each job ran in a fresh process with one core spare; chunks of 2,000 and 5,000 paths still lost runners (memory). A part that takes two hours needs a checkpoint, and a per-run memory figure in the plan, before it is dispatched.
- Status: fixed (agent-code.md: a full-size part)

## Archived 2026-12-13 (guru: all ten entries fixed)
### 2026-11-29 · 211c · code
- Instruction: the claude.ai plugin copy of the `wdt-code` skill (the repo stub and `project/skills/wdt-code.skill` are correct).
- Happened: the loaded skill says read docs/agents/code.md: "cat: docs/agents/code.md: No such file or directory".
- Cost: a few minutes finding the guide through `AGENTS.md`.
- Suggest: the author re-uploads the five `project/skills/*.skill` files to the claude.ai account.
- Status: open (author to-do `skills` in the lane plan: the account copies of the five role skills; seen 6 times)

### 2026-12-05 · 281c · code
- Instruction: brief 281c stage 0 ("to every printed digit") under the pinned numerics path.
- Happened: 259c's committed files came from the CPU's own AVX-512 path; on the pinned path they differ by up to 5.6e-16 in the csv files and in three residual checks.
- Cost: a rerun. Suggest: a study records its numerics path beside its committed tables.
- Status: fixed on the 387c branch (study-reusable.yml writes numerics.txt beside the tables and prints it; the PR number goes here at merge)

### 2026-12-06 · 280c · guru
- Instruction: `AGENTS.md` Finishing step 1 (dispatch `timing-check` on the branch, read it after the merge).
- Happened: `timing-check` on `main` for 280c (47616838587) ended cancelled; standard-checks on `main` shares one concurrency group per ref, and each guru or agent push to `main` after the merge starts a new group run. Cause not verified.
- Cost: no timing result on `main` for the kernel change; covered by `timing-check` 47641150274 on 284c's branch (a commit with 280c's line), so no rerun.
- Suggest: dispatch it on a quiet `main`, or give `timing-check` its own concurrency group.
- Status: fixed on the 387c branch (timing-check has its own concurrency group model-checks-timing, never cancelled)

### 2026-12-07 · 299c · code
- Instruction: `project/agents/agent-code.md`, Reading a run (decode the log with `decode_read.py`).
- Happened: a matrix run with several legs prints files of the same name (`tables.md`, `cells.csv`, `meta.json`) into one log; decoding the whole log mixes legs and reports FAIL on sha256. Also the artifact zip cannot be downloaded from a session (blob host blocked), and `cells.csv` over `print_max_kb` is skipped.
- Cost: about ten minutes to find that each leg must be decoded on its own (`grep -a '^study (leg) ' run.log | cut -f3-`).
- Suggest: say so in the guide, or make `decode_read.py` split by job name.
- Status: open (one entry)


### 2026-12-07 · 311c · code
- Instruction: `AGENTS.md`, Runs (a study starts on a push whose head commit message contains the run marker) and Finishing a brief (`standard-checks` starts by itself on the pull request).
- Happened: on `code/311-economic-effect-scenarios` (rebased on main, force-pushed with lease, draft pull request 95 opened) no run appeared for about eight minutes after each push and after the pull request opened; `gh run list` was empty, and `effects-stage-one.yml` was not among the registered workflows. A hand dispatch of `model-checks.yml --ref <branch>` started at once (47903387593). Then the study run for the first marked push (407df3b) appeared (47904116146) with the skipped run of the earlier push. So the events were delayed, not lost; I had pushed a second marked commit meanwhile in the belief they were lost, which may queue a duplicate study run.
- Cost: about 15 minutes, a hand dispatch of `standard-checks` and a possible duplicate study run.
- Suggest: say in `AGENTS.md` that a run can take up to ten minutes to appear after a push, and not to push a second marked commit.
- Status: open (one entry)

### 2026-12-08 · 335c · code
- Instruction: brief 335c, Read line (a results folder named pace-jump), and agent-code.md, First steps 3 (a conventions file under a reference folder at the repo root).
- Happened: the brief's folder does not exist (307c's study is in the pace-rule-anomalies folder); the conventions file is under project/agents/reference/code/, not the root reference folder.
- Cost: a few minutes of searching with git ls-files.
- Suggest: fix the two paths in the brief and in the code guide.
### 2026-12-08 · 333c · code
- Instruction: brief 333c, Touches (effects, smoke list, spec, tests) against its first acceptance criterion.
- Happened: S1 below 0 was refused by `model/model_v3/core/replacement.py`, and `tests/model/model_v3/test_effects.py` stood at 149 of its 150-line budget; neither was named.
- Cost: an edit outside Touches (so no ready-to-merge) and a second test file.
- Suggest: when a brief widens a lever's range, grep for the same bound downstream and list the files.

- 2026-12-09 (code, 319c): `decode_read.py` run on a whole log of a multi-job study (six jobs print files of the same name) overwrites each file and prints FAIL for the sha256 of all but the last. Worked around by splitting the log by job name first. A note in `agent-code.md` (Reading a run) or a per-job output folder in the decoder would remove it.

- 2026-12-10 (code, 341c): the Touches list named `arm.py`, `levers.json`, `lever_smoke.json`, tests and `line-growth.md`, but a new lever with a new module also needs `runner.py` (the context field), `conftest.py` (layer table), `architecture.md` (budget rows and totals), `lever-register.md`, the tripwire baseline (`levers_sha256`) and a workflow caller. Cost: the pull request cannot be READY TO MERGE. Suggest: the brief template for a lever lists these six files.
- 2026-12-10 (code, 341c): 255c's reinvestment is a driver patch (`HouseholdHook._year` replaced by a wrapper), so a switch class above it cannot scale the yield it adds; the first anchor read 1.57 points over the index in a, not 1.10 (smoke 48481437442). Cost: one rebuild and a smoke. Suggest: a note in `model-specs/line-anchor.md` (done) and in any brief that scales a household-year quantity: apply it inside `arm.py`'s own `_year`.

- 2026-12-11 (code, 288c): full-size parts on hosted runners died ("shutdown signal" or "lost communication") in 12 of 13 attempts until each job ran in a fresh process with one core spare; chunks of 2,000 and 5,000 paths still lost runners (memory). A part that takes two hours needs a checkpoint, and a per-run memory figure in the plan, before it is dispatched.
- 2026-12-12 (code, 364c): `decode_read.py` on a run log with two matrix stages (grid and variants) decodes both into one directory, the second overwriting the first's cells.csv (sha256 FAIL lines). Cost: one confusing read. Suggest: filter by job (`grep 'study (grid)'`, now in the code guide?) or key the output by job name.
- Status: fixed 2026-12-13 (guru): the guides carry it. Skills: the author re-uploaded the role skills; decode per job: `decode_read.py` writes each job to its own folder (387c) and the code guide says so; run-appearance delay and the conventions path: code guide; Touches checklist for levers and widened ranges: brief template; full-size part rule: code guide.

- 2026-12-14 (code, 399c S3 follow-up): a follow-up stacked on a branch in review conflicted after the guru squash-merged it (six add/add files), and a driver silently switched the rate off after main's `run_cell` change. Status: fixed 2026-12-16 (guru): the code guide says to rebuild from main with the diff applied and to smoke-run a driver that sets a context field after every merge; `AGENTS.md` forbids stacked pull requests.
- 2026-12-15 (code, 408c): the stored run 9 files are on a results branch, not under `results/292c-headline/`; about 15 minutes of searching. Status: fixed 2026-12-16 (guru): the code guide says where run outputs live; a brief names the branch in `Read:`.
- 2026-12-14 (code, 413c S2): a new ledger row failed `standard-checks` because a test pins the ledger at 33 rows and the dashboard page embeds it; parallel briefs adding a row will conflict. Status: moved to `project/brief-suggestions.md` 2026-12-16 (a code change: drop the fixed count in the dashboard build test).
- 2026-12-15 (code, 423c): `gh run download` fails from a session (403, agent proxy); the log carries the tables. Status: fixed 2026-12-16 (guru): the code guide says to read a run from its log and to print every needed file.

- 2026-12-16 (code, 429c): branch `code/429c-welfare-fair` did not match the template's `code/429-*`, so the `[run]` push started nothing, silently; about 8 minutes. Status: fixed 2026-12-17 (guru): the template says `code/NNN*`. Existing workflow files keep their old pattern; check yours.
- 2026-12-17 (code, 428c): a queued study run is replaced by any later push, because the concurrency group is one a ref and keeps one pending run; an untagged commit (the run-id commit) would replace it with a run that skips every job. Status: fixed 2026-12-17 (guru): the template's group name carries the tag, so untagged pushes fall in another group. Run 10's workflow (415c) must start from the new template.
- 2026-12-18 (code, 443c): the brief's `Read:` line named files that were only on unmerged branches (the run 10 report, the 435c definitions); a search and `git show` to find them. Status: fixed 2026-12-19 (guru): both branches are merged; `brief-template.md` now says a file not on `main` is named with its branch.
- 2026-12-19 (code, 445c): the run's artifact cannot be downloaded from the shell, so only what `print:` prints can be read; a second full run was needed (a repeat of 423c). Status: fixed 2026-12-19 (guru): `agent-code.md` now says to list the report's tables before the full run and check them in the `[dry]`.
- 2026-12-17 (code, 434c): the driver imported scipy, present in the session but not in the runner's pins; one failed run. Status: fixed 2026-12-17 (guru): the template and `agent-code.md` say to run the smallest case with the workflow's pins before a `[run]` commit.
- 2026-12-19 (code, 444c): 443c's `checks()` and the 436c fund module change each other's model state in one process. Status: fixed by 449c (a docstring note, PR 262).
- 2026-12-19 (code, 444c): `HouseholdHook._check` raised `I1 fails` under a flat rate of about 0.3 or more (54 cell-seeds). Status: fixed 2026-12-21 (guru): 449c (PR 262, commit 1c2dfd0e) gave I1 a rounding allowance for a wiped line's huge units.
- 2026-12-20 (research, 455r): the note checker's `in-reply-to` rule rejected the reader's notes that named `455r`, so 39 ledger rows could not be written. Status: fixed 2026-12-20 (guru): the rule accepts 447, 452, 455 or 459 (commit c72bd224).
- 2026-12-21 (code, 473c, reported in its progress file, not in this log): `decode_read.py` rejected 3 log-chunk lines with a byte-order mark ("Only base64 data is allowed"); the agent stripped them by hand and the sha256 matched. Status: fixed 2026-12-21 (guru): the decoder drops a mark anywhere in a line; test added. Not reproduced on the original log (not available here).
- 2026-12-21 (code, 483c): the budget rule did not say whether a lever brief may raise its own module's row; and `run.py --size rough` as written failed without `PYTHONPATH=model` (also hit in 482c). Status: fixed 2026-12-22 (guru): `conventions.md` section 3 lets a lever brief raise the row of the module it edits (say so in the report); `AGENTS.md` Tests rule 1 gives the full rough-run command.

### 2026-12-22 · 480c · code
- Instruction: AGENTS.md Tests rule 1 ("the smoke entry of any lever you touched"); it gives no command.
- Happened: an entry's `args` carry no `--size`; `run.py` then defaults to the full size and the command timed out.
- Cost: about 10 minutes and two killed commands.
- Suggest: say `run.py --size rough <args>` (the workflow adds its own size).
- Status: fixed 2026-12-22 (AGENTS.md Tests rule 1 gives the command)

### 2026-12-22 · 486c · code
- Instruction: brief 486c, "Added 2026-12-22": sweep the calendar's `r_low`, `r_high`, `slow`, `fast` as policy parameters.
- Happened: under `council_policy` the calendar's `r_low` and `r_high` are never read (`runner.py`, `_controlled`); 484c's combined cells set them to no effect too.
- Cost: a probe and a reading the author has not ruled on. Suggest: the brief names the council's runway band for them.
- Status: dropped (a finding about one study, brief done; not an instruction)

### 2026-12-23 · 492c · code
- Instruction: AGENTS.md Modes, "How to wait": it said the repo settings allow shell calls up to 60 minutes (corrected on main by 239c5976).
- Happened: a session opened outside the repo got "Command timed out after 10m 0s" on a 15-minute sleep.
- Cost: one wasted call. Suggest: the guide's fallback (nine-minute chains) applies to such sessions.
- Status: dropped (one-off; the guide already gives the fallback)

### 2026-12-23 · 487c · code
- Instruction: none: missing (reading a study run's logs).
- Happened: `gh run view <run> --log` on a 48-job run failed with "too many API requests" and left an empty file; the manifest step then crashed on it.
- Cost: one broken read. Suggest: fetch per job (`gh run view --job <id> --log`), listing ids with `gh api .../runs/<id>/jobs?per_page=100`.
- Status: fixed 2026-12-31 (agent-code.md, reading a run)

### 2026-12-28 · 540c · code
- Instruction: agent-code.md, Study runs ("any file of a finished run, is read by one dispatch" of `read.yml`).
- Happened: `read-reusable.yml` runs `sha256sum art/*`, which fails when the artifact holds a folder (run 52291550969; artifacts of 540c-speedups hold an after folder).
- Cost: three failed reads and a one-off compare workflow. Suggest: hash files with `find art -type f`, and let `decode_read.py` take a relative path.
- Status: briefed 2026-12-31 (530c item 8)

- 2026-12-29, code, 543c: the study template does not say that `study-reusable.yml` runs the driver with `python -I`, so a driver written to `PYTHONPATH=model` fails on its first run (run 52388834660). The driver must add `model/` to `sys.path` itself.
- Status: fixed 2026-12-31 (agent-code.md, study runs)

### 2026-12-29 · 545r · research
- Instruction: agent-research.md, "Present the scope template and wait for confirmation before a coverage scan".
- Happened: brief 545r in Automated mode fixes the scope and has one stage; no template was put to the author.
- Cost: none. Suggest: say in the guide that a brief's Design section counts as the confirmed scope.
- Status: fixed 2026-12-31 (agent-research.md)

### 2026-12-31 · 558r · research
- Instruction: `project/agents/reference/research/bib-conventions.md`, sync rules: nothing says a new entry needs a ledger row, or that open rows need a tag listed in `tests/project/test_source_check_458.py`.
- Happened: 16 entries marked unchecked broke two tests (`assert 37 == 53`); the fix is in a test file the brief does not touch.
- Cost: pull request left red for a ruling. Suggest: let the test accept rows dated after 458r without a hand-kept tag list.
- Status: fixed (530c item 9, pull request 372)

- 2027-01-01 code 562c: `decode_read.py` rejected a 1.2 MB printed file in six of eight jobs ("Only base64 data is allowed") though the block in the log was clean base64 and its sha256 matched when decoded by hand.

- Status: fixed 9f6a1539 (566c, pull request 388)
### 2027-01-01 · 556c · code
- Instruction: `.github/workflows/study-reusable.yml` (`fetch_pattern`)
- Happened: `download-artifact@v4` fetched only 100 of the run's 133 artifacts ("Found 100 artifact(s)"), so a pool job gets part of the slices with no error.
- Cost: one failed pool run and a workflow job of its own that pages through `gh api`.
- Suggest: page through the artifacts in the reusable workflow, or fail when a run has more than 100.
- Status: fixed 9f6a1539 (566c, pull request 388)
### 2027-01-01 · 561c · code
- Instruction: none: the 508c study engine (`results/508c-new-design/run.py`, `core`)
- Happened: a lever override back to its first value (`death_waiver=none`) did nothing: `settlement` omits first values and the engine merges onto the defaults' `ctx.settle`, now `any`. Cells ran identical, no error.
- Cost: one wasted diagnostic run. Any later rerun of 508c's one-lever cells would be silently unchanged.
- Status: fixed 9f6a1539 (566c, pull request 388)
