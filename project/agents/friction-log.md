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
- Status: open (restore the run 2 `validation.md`; one entry)

### 2026-12-05 · 281c · code
- Instruction: brief 281c (`Touches` names no workflow) against "start by dispatch" and `gh workflow run --ref` needing the file on `main`.
- Happened: a new study needs its caller workflow, outside `Touches`, and can only start by a `[run]` push.
- Cost: the verdict must be NEEDS THE AUTHOR for one added file. Suggest: briefs with a study name the caller in `Touches`.
- Status: fixed (brief template Touches rule, 2026-12-06; second entry after 287c)

### 2026-12-05 · 281c · code
- Instruction: `.github/workflows/study-reusable.yml`, step "The study" (`python ... | tee run.log`, no `pipefail`).
- Happened: run 47547611607's driver exited 1 ("STAGE 0 FAILED") and the run ended `success`.
- Cost: one wasted run; a failed study can be read as passed. Suggest: `set -o pipefail` in that step.
- Status: briefed 291c (pipefail in the study step; second entry with 280c)

### 2026-12-05 · 281c · code
- Instruction: brief 281c stage 0 ("to every printed digit") under the pinned numerics path.
- Happened: 259c's committed files came from the CPU's own AVX-512 path; on the pinned path they differ by up to 5.6e-16 in the csv files and in three residual checks.
- Cost: a rerun. Suggest: a study records its numerics path beside its committed tables.
- Status: open (one entry; a study should record its numerics path beside its committed tables)

- 2026-12-06 (code, 282c): AGENTS.md says run no test locally, but the dashboard page is a tracked file that only a local `build.py` run writes, and the workflow then checks that the committed page equals it. Unclear whether the build counts as a test; I built locally (precedent 268c). Suggest a line saying so, or a workflow that commits the page.
