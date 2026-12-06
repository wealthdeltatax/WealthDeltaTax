# Friction log

Any agent appends here when the **instructions, workflow or tooling** failed it: a rule that was missing, stale or contradictory, a command that does not work as written, an ambiguity that forced a guess. Log only what cost time or caused a wrong action. Not here: a flaw in the brief (change report), work for a new brief (`project/brief-suggestions.md`), preferences.

Append at the bottom, at most four lines per entry, when it happens (commit it with your next checkpoint). Never edit or delete another entry; only the guru sets `Status`. The file merges with git's union driver (`.gitattributes`), so concurrent appends do not conflict.

Do not put a path that does not exist in backticks (`check_agent_docs.py` scans this file and fails on it); write it in words.

Entry format:
```
### <date> · <brief or task> · <role>
- Instruction: <file and section, or "none: missing">
- Happened: <what went wrong, with the first error line>
- Cost: <time lost, rework, wrong action, blocked>
- Suggest: <optional one line>
```
The guru adds `- Status: open | fixed <commit> | dropped (reason)` when triaging. One entry is noted; two on the same instruction mean the guide is edited. Fixed and dropped entries move to `project/agents/friction-log-archive.md`; keep this file under about 100 lines.

## Entries

### 2026-11-29 · 211c · code
- Instruction: the claude.ai plugin copy of the `wdt-code` skill (the repo stub and `project/skills/wdt-code.skill` are correct).
- Happened: the loaded skill says read docs/agents/code.md: "cat: docs/agents/code.md: No such file or directory".
- Cost: a few minutes finding the guide through `AGENTS.md`.
- Suggest: the author re-uploads the five `project/skills/*.skill` files to the claude.ai account.
- Status: open (author to-do `skills` in the lane plan: the account copies of the five role skills; seen 6 times)

### 2026-11-30 · 188g retirement · guru
- Instruction: none: missing (nothing guards `project/decisions.md` against being overwritten).
- Happened: commit 845f398 cut it from 551 lines to 14; the lane plan check, doc check and project tests all passed on that tree.
- Cost: history gone from main until restored from git.
- Suggest: a project test that fails when the decision log loses an existing heading.
- Status: open (one entry; brief it when an agent is free)

### 2026-11-30 · 212c · code
- Instruction: `results/final-run/how-to-run.md`, step 7 (`validation.md` copied from the previous record).
- Happened: the run 2 record's `validation.md` is committed empty (0 bytes); no check notices. Not edited: older records are out of 212c's scope.
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. 
- Status: briefed 292c (the empty `validation.md` and a guard test)

### 2026-12-05 · 281c · code
- Instruction: brief 281c stage 0 ("to every printed digit") under the pinned numerics path.
- Happened: 259c's committed files came from the CPU's own AVX-512 path; on the pinned path they differ by up to 5.6e-16 in the csv files and in three residual checks.
- Cost: a rerun. Suggest: a study records its numerics path beside its committed tables.
- Status: open (one entry; a study should record its numerics path beside its committed tables)

### 2026-12-06 · 280c · guru
- Instruction: `AGENTS.md` Finishing step 1 (dispatch `timing-check` on the branch, read it after the merge).
- Happened: `timing-check` on `main` for 280c (47616838587) ended cancelled; standard-checks on `main` shares one concurrency group per ref, and each guru or agent push to `main` after the merge starts a new group run. Cause not verified.
- Cost: no timing result on `main` for the kernel change; covered by `timing-check` 47641150274 on 284c's branch (a commit with 280c's line), so no rerun.
- Suggest: dispatch it on a quiet `main`, or give `timing-check` its own concurrency group.
- Status: open (one entry)

### 2026-12-06 · 292c · code
- Instruction: brief 292c Design 1, "chunk 5,000 (two chunks), `--workers {nproc}`", and its "unless `--chunk` cannot reach 5,000, then stop and report".
- Happened: `run.py` fixes `CHUNK = 1_000`, so `--chunk` cannot name 5,000; and a 5,000-path chunk needs about 9.5 GB per worker, so `--workers {nproc}` (4) was killed by the runner after 2 minutes.
- Cost: one stop for a ruling, one failed job, one extra run (a 70-minute chunk 5,000 at one worker).
- Suggest: a brief naming a larger batch than any stored run says its memory per worker or tells the agent to split by worker count.
- Status: open (one entry; 295c measures memory per worker at 300 years)

### 2026-12-06 · 295c · code
- Instruction: brief 295c Open questions, "if a component cannot run past 100 years without a model change beyond horizon handling, stop at S1 and report what".
- Happened: the audit found no fixed 100 in the core, but two checks written with absolute tolerances (`arm.py` pension balance 1e-12; `household.py` account gap 1e-9) stopped 200- and 300-year runs once balances reached 1e4 (year 199; situation b at 200 paths), found one study run at a time. Each needed a ruling and a rerun; my own syntax error in the first fix cost a further run.
- Cost: four study runs and two stops for a ruling; a search of the code for absolute tolerances (`> 1e-`) at S1 would have listed both.
- Suggest: a brief that lengthens a run lists the absolute tolerances in the checks that run every year, as part of its audit, and asks the guru once.
- Status: open (one entry)

### 2026-12-07 · 298c · code
- Instruction: brief 298c Touches, a list of model files, `levers.json`, the budget row, tests and `results/threshold-path/`; "Checks to run: the new tests through `standard-checks`".
- Happened: a new `core` module and a new lever broke four gates the Touches list does not name: the layer table in `tests/model/model_v3/conftest.py` (and its line in `architecture.md`), the country rule on a currency symbol in a docstring, the move tripwire's `levers_sha256` (`project/restructure/move-tripwire-baseline.json`), and a loop variable that reused the new parameter's name in `_walk_batched`. The last one a local run of the changed test file would have found.
- Cost: four red `standard-checks` runs (3 to 10 minutes each) and four fix commits; the last two (tripwire hash, merge of main moving it again) were mechanical.
- Suggest: a brief that adds a module or a lever names the layer table, the budget table and the tripwire baseline in Touches, and says "run the changed test file locally before the first push" (the rule that no test runs locally cost three rounds here).
- Status: open (one entry)
