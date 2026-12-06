# 291: Read a finished run without writing a workflow

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** may an agent decode a log file locally with `decode_read.py`? Default yes: it reads text and runs no model, study or test (`AGENTS.md` Tests lets two checks run locally)
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 275c (done)
- **Read:** `.github/workflows/study-reusable.yml`, `.github/workflows/read-reusable.yml`, `project/github/study-caller.yml.template`, `project/github/read-caller.yml.template`, `project/github/README.md`, the "Study runs" section of `project/agents/agent-code.md`, `project/agents/friction-log.md` entry 277c

## Goal
An agent never writes a read workflow. A study run prints its own small results in its log, and any finished run is read by one dispatch.

## Decisions (author, 2026-12-06)
"Perhaps a tool for agents, or automate it in the actions." The agent's network cannot reach the artifact store (275c), so only Actions can read an artifact; the tool is the decoder on the agent's side.

## Design
Today every study needs a hand-copied `<slug>-read.yml` (13 exist) with the run id typed into the file: one more commit, one more run, and a copy error ends in `startup_failure` (277c). Replace it with three parts, plus one fix to the same file.
1. **Print in the study run.** `study-reusable.yml` gets inputs `print` (space-separated file names in `out_dir`, default none) and `print_max_kb` (default 200). A last step, `if: always()`, prints `tables.md` in full and each listed file as gzip plus base64 between the markers `read-reusable.yml` already uses (`=====TABLES-BEGIN=====`, `=====FILE-BEGIN <name> =====`), then the sha256 of each file. A file over the limit is skipped with one line naming its size, never cut. The step runs after the artifact upload is prepared and changes no output of the study. The study caller template gains an optional `print:` line.
2. **Read any finished run.** New `.github/workflows/read.yml`: `workflow_dispatch` only, inputs `run_id`, `artifact`, `files`, `brief`, `by` (default `code`), calling `read-reusable.yml`, with its own `permissions:` block (`contents: read`, `actions: read`) and a `run-name`. Dispatch: `gh workflow run read.yml --ref main -f run_id=... -f artifact=... -f files="a.csv b.csv" -f brief=NNNc`. Nothing is committed, so no path trigger and no id in a file.
3. **The decoder.** `project/tools/decode_read.py LOG OUTDIR`: reads a text log (`gh run view <id> --log` of the study or the read run), writes every marked file to `OUTDIR` (gunzip, base64 decoded), `tables.md` included, and fails if a printed sha256 does not match the decoded bytes. Standard library only, run with `python -I`. A test under `tests/project/tools/` feeds it a fixture log.
4. **A failed driver fails the run.** In `study-reusable.yml` the step "The study" pipes the driver through `tee` with no `pipefail`, so a crashed driver ends `success` (friction 281c and 280c: runs 47547611607 and 47567807128). Give that step `shell: bash` (which sets `pipefail`) and keep the artifact upload `if: always()`. The self-test gains a second dispatch input that makes its driver exit 1; the run must end `failure` and still upload `run.log`.
5. **Retire the copy step.** Delete `project/github/read-caller.yml.template`. Leave the 13 existing `*-read.yml` files (history; each fires only on its own branch path). Doc edits (`agent-code.md` "Study runs", `project/github/README.md`) are the guru's at review, not this brief's.
6. Alternative considered and rejected: a script that writes the per-study read caller. It keeps the extra commit and the typed run id.
Not splittable: the three parts are one small change to one reader.

## Touches
`.github/workflows/study-reusable.yml` (print step, `shell: bash`), `.github/workflows/read.yml` (new), `.github/workflows/print-selftest.yml` (new, below), `project/tools/decode_read.py` (new), `project/tools/print_selftest.py` (new), `project/github/study-caller.yml.template`, `project/github/read-caller.yml.template` (deleted), `tests/project/tools/` (one new test and fixture), `project/agents/friction-log.md`.

## Stages and session budget
- S1: build the three parts and the self-test; push with `[run]` in the head commit so `print-selftest.yml` starts. Checkpoint: the self-test run id as "started, not read"; check: `python -I project/tools/check_agent_docs.py`.
- S2: read the self-test log, decode it with `decode_read.py`, compare with the job summary sha256; change report; pull request. `read.yml` cannot be dispatched from a branch (the workflow must be on `main`), so its check is S3.
- S3 (the guru, after the merge): dispatch `read.yml` on the 277c study run 47521753641 (`-f artifact=phase-two-pace-results -f files="early.json grid.json solve.json success.csv"`) and decode: `tables.md` and the four files must equal the copies in `results/phase-two-pace/`. Then the guru edits the two docs and updates the code guide.
One session does one stage; each ends with a push; nobody waits for any run but `rough-run`.

## Inputs and early check
`print-selftest.yml` is a dispatch-or-`[run]` caller of `study-reusable.yml` with the driver `project/tools/print_selftest.py`, which writes `tables.md`, a small csv, and one file just over 200 KB (to exercise the skip line), in about a minute. Stop and report if the decoded csv is not byte equal to the job summary's sha256.

## Acceptance criteria
1. The self-test log decodes to `tables.md` and the csv with matching sha256; the oversize file is skipped with one line, not printed.
2. A study run without `print:` behaves as before (same artifact, same job summary); the self-test's artifact still uploads when the print step fails (`if: always()`); a self-test whose driver exits 1 ends `failure` with `run.log` uploaded.
3. The decoder test passes on `tests/project` in `standard-checks`, including a corrupted-fixture case that must fail.
4. `read.yml` has a `permissions:` block and a `run-name`; `check_agent_docs.py` passes with the template gone and no stale reference to it.
5. S3: the decoded 277c `tables.md`, `early.json`, `grid.json`, `solve.json` and `success.csv` equal the committed copies in `results/phase-two-pace/`.

## Checks to run
`python -I project/tools/check_agent_docs.py`; `tests/project` through `standard-checks` on the pull request; the self-test run. No model or study run.

## Out of scope
Deleting the 13 old read callers; reading anything but a run's artifact; changing what any study writes.

## Open questions
None. The size limit (200 KB) is a default; if the self-test log shows GitHub truncating, lower it and say so.

## Implementation notes
<!-- progress:start -->
- **Done (S1):** `study-reusable.yml` (inputs `print`, `print_max_kb`; last step prints tables.md and listed files after the upload, `if: always()`; `shell: bash` on "The study"), `read.yml`, `print-selftest.yml` + `project/tools/print_selftest.py`, `project/tools/decode_read.py`, `tests/project/tools/test_decode_read.py` + `fixtures/decode_read_study.log`, `print:` line in the study caller template, read-caller template deleted. `check_agent_docs.py` and `build_lane_plan.py --check` pass. Print-step shell and decoder checked locally on hand-made files (byte equal); pytest not run (Actions only).
- **Next (S2):** read the self-test run (`gh run view <id> --log > st.log`; `python -I project/tools/decode_read.py st.log out`); compare tables.md and small.csv sha256 with the job summary; confirm big.bin is skipped by one line. Then one more push whose head commit message has both the run marker and the word fail in square brackets: the run must end `failure` with `run.log` uploaded and printed. Change report, pull request.
- **Decisions:** the print step is the last step, after the upload (a print problem cannot lose the artifact); tables.md is printed whenever it exists, `print:` lists the other files; 1 KB = 1024 bytes; a listed file that is missing prints one line, no failure; `read-reusable.yml` is untouched (the decoder reads its output too: sha256 lines come from its `sha256sum art/*`, a glued end marker is handled); the failing case also starts by a push marker because a new workflow cannot be dispatched from a branch.
- **Gotchas:** the log echoes the step's script, so a block opens only on a line that is exactly a marker. Real `gh run view --log` format is assumed (`job<TAB>step<TAB>timestamp text`); if the self-test log differs, fix the prefix regex in `decode_read.py` and say so.
- **Not run:** pytest (Actions only), `read.yml` (S3, after the merge). Self-test run 47613638191 (print-selftest.yml, push 2601eda): started, not read.
- **State:** S1 pushed at 2601eda on `code/291-read-a-run`.
- **Resume:** branch `code/291-read-a-run`, first action `git fetch origin main`
<!-- progress:end -->
