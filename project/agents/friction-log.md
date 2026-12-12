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
