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
- Suggest: a project test that fails when the decision log loses an existing heading. Status: open
- Status: open

### 2026-11-30 · 212c · code
- Instruction: `results/final-run/how-to-run.md`, step 7 (`validation.md` copied from the previous record).
- Happened: the run 2 record's `validation.md` is committed empty (0 bytes); no check notices. Not edited: older records are out of 212c's scope.
- Cost: a few minutes. Suggest: restore it from the run 2 validator output, or note the gap in that folder. Status: open
- Status: open

### 2026-12-05 · 266c · code
- Instruction: the Touches rule for generated lane-plan files (fixed by 275c); `stall.py` loads its own `ct`; `levers.json` `retirement_order` is read by no code.
- Happened: Status review needed the lane plan regenerated outside Touches (fourth time); `stall.py` loaded its own copy of the council driver (reused `st.ct`); the lever is dead.
- Cost: no auto-merge; one debug round.
- Status: open (lane-plan rule fixed by 275c; stall.py note in 272c; dead lever: brief-suggestions)

### 2026-12-05 · 276c · code
- Instruction: brief 276c `Touches` against its own criterion "tripwire hashes re-pinned"; the lever checklist in `reference/code/session-rules.md` ("the entry in `build_gbr.py`'s layout").
- Happened: the baseline file under `project/restructure/` is not in `Touches`; a top-level lever needs no builder entry (only `pack_mappings` is written by it).
- Cost: no auto-merge. Suggest: add the baseline to `Touches` of any brief that changes a register row or a lever.
- Status: open

### 2026-12-05 · 268c · code
- Instruction: brief 268c, Design 1: situation (b) is "2.1% growth, all-class reading (s about 98.2%)".
- Happened: the two do not go together. s = 98.17% is the net financial and pension reading of 2.1% (255c `solve.json`); the all-class reading is a flat extra gain of 3.509 pp on every class (255c). Stopped to ask before any run.
- Cost: no run until answered. Suggest: name a scenario by its parameter and the study file that holds it.
- Status: open (the author answered 2026-12-05: all classes)
### 2026-12-05 · 274c · code
- Instruction: AGENTS.md "Finishing a brief" step 1 (dispatch rough-run and timing-check) and the change-report step "paste the report into the brief's Implementation notes".
- Happened: two dispatches of the model-checks workflow on one branch share the per-ref standard-checks group, so the second cancelled the first run's standard-checks job (the first run then reads cancelled although its rough-run job passed). This brief has no Implementation notes section and Touches excludes the brief file.
- Cost: a few minutes working out why the run read cancelled; the report goes in the pull request instead of the brief.
- Suggest: say to dispatch rough-run alone, read it, then timing-check; or let the report go in the pull request.
- Status: open
- Status: open
