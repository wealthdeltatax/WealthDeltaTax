# 211: Repo health: the code guides for model v3, the test runner and the stale legacy files

- **Status:** done; retired 2026-11-30 (guru review: criteria met)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** the speed-up programme (done), the friction triage of 2026-11-29 (`project/agents/friction-log-archive.md`, "Triage 2026-11-29")
- **Read:** `project/agents/agent-code.md`; `project/agents/reference/code/conventions.md` and `patch-and-test.md` (legacy: they describe `wdt_core.py`, `WDT_Params.toml`, `rates_core.py`, patches and `PATCHES.md` from the removed v1/v2 models); `model-specs/architecture.md` sections 5 and 6; `model/tools/run_suites.py`; `model/tools/` and `project/restructure/` listings
- **Touches:** `project/agents/reference/code/` (all), `project/agents/agent-code.md` (the lines that point at the files above), `model/tools/run_suites.py`, `tests/model/tools/`, the docstrings of `project/restructure/move_tripwire.py` and `project/tools/path_refs.py`, `project/agents/friction-log.md` (append only)

## Goal
The code agent's reference guides still teach the removed models, and the test runner and the tripwire cost agents time in five sessions (the friction triage). Make the guides true for model v3, fix the two tools, and list what is dead, so the author can approve its removal.

## Method (blocks; push after each)
1. **conventions.md for v3.** Rewrite `reference/code/conventions.md` from `architecture.md` 5.1 (layers), the import rules the layer test enforces (R-rules in `tests/model/model_v3/conftest.py`), the output contract (`model-specs/outputs.yml`, the manifest), paths and naming, how a switch is added (default off, byte-identical with it off, the proof as in 193c and 195c), and how tests are organised. Keep it under 120 lines; every rule is something the code or a test enforces, with the file named. Remove what describes v1 or v2.
2. **patch-and-test.md and patch-kit.** Check that nothing in `tests/`, `.github/` or the guides outside the file itself uses `patch-kit`. If nothing does, delete both and the lines in `agent-code.md` and `README.md` that point at them (this is the brief's one named deletion); if something does, say what and keep that part.
3. **run_suites.py.** List every `tests/` folder that holds tests, including ones without a `conftest.py` (`tests/model/tools`, `tests/project`), so `run_suites.py project` works and `--list` shows them; a test for it. Print the expected run time of each suite in `--list` if a measured figure exists in the repo (do not invent one).
4. **Full-history message.** `move_tripwire.py` and `path_refs.py` report a clear one-line error ("needs a full-history clone: `git fetch --unshallow origin`") when `git rev-parse --is-shallow-repository` is true, instead of `FAIL pack`; same in their docstrings. Do not change what they check.
5. **Dead-file list (report only).** Write the list into the change report: tracked files that nothing imports, runs, tests or links (start with `project/restructure/` (what the tripwire and `path_refs.py` still need, and the rest), `model/studies/` scripts older than the speed-up programme, `results/` folders with no reader), each with the reason. Delete nothing in this block: the author approves removals.

## Acceptance criteria
- `conventions.md` rewritten, under 120 lines, with no mention of `WDT_Params.toml`, `wdt_core.py`, `rates_core.py` or patches; `python -I project/tools/check_agent_docs.py` passes.
- `patch-and-test.md` and `patch-kit` deleted or kept with the stated reason.
- `run_suites.py --list` shows `project` and `tools`, `run_suites.py project` passes, test added.
- Both tools print the shallow-clone message; their tests (if any) pass; the full-history behaviour is unchanged.
- The dead-file list in the change report, each with a reason.

## Checks
`python model/tools/run_suites.py project tools` after block 3; `python -I -m pytest tests/project -q`; `python -I project/tools/check_agent_docs.py`. Not the whole `model_v3` suite (it touches no model file).

## Out of scope
Any model change; editing a test to pass; removing any file not named in block 2 (the dead-file list is for the author).

## Implementation notes

**Change report (2026-11-29, code)**
- Task: 211c, repo health. Approved for merge by the author, 2026-11-29 (see "Author rulings").
- Files changed:
  - `project/agents/reference/code/conventions.md`: rewritten for model v3.
  - `reference/code/patch-and-test.md` and `reference/code/patch-kit/` (four scripts): deleted.
  - `project/agents/agent-code.md`: pointers to the deleted files removed (the rule "never read the JST file in full" stays); the "Running tests" line updated.
  - `project/agents/README.md`: one pointer to the deleted guide removed.
  - `model/tools/run_suites.py`, `tests/model/tools/test_run_suites.py`: every folder with tests is a suite; run times in `--list`.
  - `project/restructure/move_tripwire.py`: shallow-clone message and docstring. `project/tools/path_refs.py`: unchanged from main (ruling 2).
  - `archive/` (new, with a README): the ten unused files of list A moved there (ruling 3).
  - `project/agents/friction-log.md`: two entries. This brief: these notes.
- What is different now: the code guide describes the code that exists; `run_suites.py project tools` works; the two history messages replace `FAIL pack`.
- New or changed interfaces: `run_suites.py --list` prints `name  time` (time only where recorded; the name is the first token). New suite names `project` (all of `tests/project`), `tools` (`tests/model/tools`), `layout`/`nav`/etc. as before. The tripwire exits 1 with one line in a shallow clone. New folder `archive/<old path>`.
- Acceptance criteria:
  1. `conventions.md` under 120 lines, no `WDT_Params.toml`, `wdt_core.py`, `rates_core.py` or patches; doc check passes. **Met**: 103 lines, 0 hits (also none for `model_v1`/`model_v2`), check exit 0.
  2. Patch guide and kit deleted or kept. **Met, deleted**: no use in `tests/` or `.github/`; the only mentions in the guides were pointers (`agent-code.md` said tests cut a JST sample with `extract_jst_sample.py`; no test does).
  3. `--list` shows `project` and `tools`, `run_suites.py project` passes, test added. **Met**: project 40 passed, tools 18 passed. Recorded times shown: `project` 4 s, `model_v3` and `gate` hours (from `agent-code.md`); no other suite has a figure.
  4. Both tools print the message; tests pass; full history unchanged. **Met for the tripwire; `path_refs.py` withdrawn by ruling 2.** In the shallow clone both printed it (exit 1) as first built; `path_refs.py` is now byte-equal to main. Neither tool has tests. Full history: tripwire PASS on all four checks (about 60 s).
  5. Dead-file list with reasons. **Met**: below.
- Deviations from the brief:
  - `project/agents/README.md` is named in Method block 2 but is not in `Touches`. Edited (one line); this is why the branch is not merged.
  - Tripwire: the message appears only when the run includes `pack` (the one check that reads history); `--only inputs,evaluation` still runs in a shallow clone.
  - Two existing assertions in `test_run_suites.py` changed because the brief changed the behaviour: a folder without a `conftest.py` is now listed (was ignored; the pass count moves 3 of 4 to 4 of 5), and the real-repo list is read by first token. Its docstring now names its own folder.
- Author rulings (2026-11-29, after the first report):
  1. The `README.md` line may merge.
  2. `path_refs.py` reads no git history: its shallow-clone check is removed; the tripwire keeps its message.
  3. The unused files (list A) are kept and retired to an archive: moved to `archive/<old path>`, nothing deleted.
- Risks / follow-ups: `architecture.md` 5.1 does not list `core/household`, `core/pension_lien`, `core/cells` or `runner/flow_switches`; the conftest `LAYER` table does (guru). `path_refs.py --check` already exits 1 on main (about 1,000 lines, many in the layout CSVs).
- Instruction friction: two entries (the claude.ai copy of the `wdt-code` skill names a guide path that no longer exists; the doc check scans the friction log).
- Verification (after the rebase on `origin/main` 99d3e22): `run_suites.py project tools` 2 of 2; `pytest tests/project` 40 passed; `check_agent_docs.py` exit 0; `build_lane_plan.py --check` exit 0; extra: `test_rules`, `test_budget`, `test_out` 44 passed; tripwire PASS. The first rerun failed the doc check on my own friction entry; reworded. Not run: the whole `model_v3` suite (brief), website suites.
- Verification after the rulings, before the merge: `run_suites.py project tools data cards glossary hooks nav pages retired layout` 10 of 10 (layout: 40 skipped, needs Quarto); `tests/model/gate` 16 passed, 1 deselected; `test_rules`, `test_budget`, `test_out` 44 passed; `check_agent_docs.py` and the lane plan check exit 0; tripwire PASS.
- Overview sections likely needing an update: section 2 (directory map) and the root `README.md` layout list do not yet name `archive/` (guru).
- brief 211 merged, ready to retire.
- Commit / branch: 0e30360, 6c12728, 59b979e, 261540f, cb16f62 and the report commit; `brief/211-repo-health`.

**Dead-file list (nothing deleted; list A moved to `archive/` by ruling 3, lists B to D left in place).** Method: text search for each path, file name and import across tracked text files, ignoring archived briefs, `decisions.md`, the friction logs and the layout CSVs; base 7338ea5. Studies were not executed. `data/`, `literature/`, `papers/` and research tables were not assessed.

A. Nothing imports, runs or tests these, and no current document links them (now in `archive/`):

| Path | Size | Reason |
|---|---|---|
| `website/notes/rehearsal-fixes.patch` | 1,973 KB | one-off fixes of the 165c rehearsal; the move is applied. Correction: `rehearsal-report.md` does name it |
| `results/178c-evidence/` | 281 KB | one run file, named only by the finished 178c brief |
| `results/191c-evidence/` | 10 KB | named only by finished briefs (191c, 194c) |
| `results/171c-zero-tolerance/compare_outputs.py` | 1 KB | one-off comparison for 171c |
| `project/restructure/empty-file-sweep.md` | 3 KB | the 173c report |
| `project/restructure/file-layout-map-164c-base.csv` | 129 KB | base map of the 164c proof |
| `project/restructure/proof-allow-164c.txt` | 2 KB | allow-list of that one proof run |
| `model/studies/run-cost/o1e_layouts.py` | small | 201c simulation; no file names it (newer than the speed-up programme's start) |

B. `project/restructure/` and `path_refs.py`:
- Needed: `move_tripwire.py` (fast job) and `move-tripwire-baseline.json` (it reads it).
- Needed only while `path_refs.py` is kept: `file-layout-map.csv` (read by `--apply` and the proof; named in `START_HERE.md` and `OVERVIEW.md`), `file-layout-references.csv` (read by `--apply`).
- Written by `--map`, read by no code: `file-layout-depth.csv` (named in the rehearsal report), `file-layout-map.md` (named in the root `README.md`).
- `path_rewrite_proof.py` (nothing runs it) and `file-layout.md` (design record, named in `STATUS.md`) are named by documents only.
- If no further move is planned, `path_refs.py`, the proof and the `file-layout*` files can retire together; the documents above and the root `README.md` need editing with them.

C. Studies older than the speed-up programme (before 2026-11-26).
- In use, keep: `run_grid.py`, `flows.py`, `validate.py` (loaded by tests); `account_table.py`, `f1_household.py`, `returns/common.py`, `returns/generators.py` (imported by other studies); `timing.py` (imported by `bench.py`); `cell_baseline.py` (writes the `inputs_used.json` that `run.py` reads); `decile_composition.py` (source of a pack input).
- Nothing imports, runs or tests these; only a result note or spec names them. Recommended: keep as the record of how a number was made. `death_phases.py`, `f1_gap.py`, `ledger_table.py`, `floor_diag.py`, `flow_ties.py`, `gdp_spread.py`, `lien_rerun.py`, `ranges.py`, `scenario_before_after.py`, `scenario_grid.py`, `decomp.py`, `fund_axis.py`, `of1_ck1.py`, `reserve_diagnostic.py`, `wealth_ratio.py`, `run-cost/speedup.py`, `returns/gap.py`, `run_composition.py`, `run_convergence.py`, `run_generators.py`, `run_level2.py`, `returns/tables.py`, `tornado.py`, `tornado_v2.py`, `check_v2.py`.
- Named only under an old name, so the link is stale, not absent: `tornado/tornado-check.py` and `returns/returns-check.py` (their notes call them `check.py`).
- Nothing names them, but they generate a file that is cited: `household-arm-validation/make_map.py` (`moments_map.csv`), `research/scripts/basis_sensitivity.py` (the 131r table). Recommended: keep.

D. `results/`: the only folders with no reader are the three in A (178c, 191c, 171c). Optional pruning inside a linked folder: `results/057c-evidence/quick-q1-superseded/` and `quick-q2-superseded/` (368 KB each; its README marks them superseded; no code reads them).
