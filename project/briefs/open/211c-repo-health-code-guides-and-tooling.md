# 211: Repo health: the code guides for model v3, the test runner and the stale legacy files

- **Status:** ready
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
