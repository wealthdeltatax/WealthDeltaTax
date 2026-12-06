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
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. Status: open
- Status: open

### 2026-12-05 · 277c · code
- Instruction: `project/github/read-caller.yml.template` (no `permissions:` block).
- Happened: a caller copied from it ended in `startup_failure` (run 47526410370): `read-reusable.yml` asks for `actions: read`, which a caller cannot grant without its own block (the 268c caller has one).
- Cost: one failed read run, a few minutes.
- Suggest: add `permissions: {contents: read, actions: read}` to the template.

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
- Status: open

### 2026-12-05 · 280c · code
- Instruction: `.github/workflows/study-reusable.yml`, step "The study" (`python ... | tee`, default shell has no `pipefail`).
- Happened: the driver crashed and run 47567807128 still ended `success`; the artifact held only `run.log`, and the crash showed only after a read run.
- Cost: two read runs and a rerun. Suggest: `shell: bash` (it sets `pipefail`) on that step.
- Status: open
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

### 2026-12-06 · 280c · guru
- Instruction: `AGENTS.md` Finishing step 1 (dispatch `timing-check` on the branch, read it after the merge).
- Happened: `timing-check` on `main` for 280c (47616838587) ended cancelled; standard-checks on `main` shares one concurrency group per ref, and each guru or agent push to `main` after the merge starts a new group run. Cause not verified.
- Cost: no timing result for a kernel change; a rerun is due.
- Suggest: dispatch it on a quiet `main`, or give `timing-check` its own concurrency group.
- Status: open (one entry)
