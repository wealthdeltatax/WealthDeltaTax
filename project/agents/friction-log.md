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

(Triaged 2026-12-16: the four open entries are fixed or moved; new entries go below.)

### 2026-12-16 · 429c · code
- Instruction: `project/github/study-caller.yml.template` (branches `code/NNN-*`) and `AGENTS.md` Names
- Happened: branch named `code/429c-welfare-fair`; the pattern `code/429-*` did not match it, so the `[run]` push started nothing, with no message.
- Cost: about 8 minutes and a second marked commit. Suggest: template says `code/NNN*`.

### 2026-12-17 · 434c · code
- Instruction: `AGENTS.md`, Runs (checks before push); the default `pins` of the reusable study workflow
- Happened: the driver imported scipy, present in the session's environment but not in the runner's pins; run 50135602933 failed on import.
- Cost: one failed run and a restart. Suggest: run the smallest case in a venv with the workflow's pins before a `[run]` commit.
(Triaged 2026-12-17: both entries fixed in the template and moved to the archive; new entries go below.)

### 2026-12-18 · 443c · code
- Instruction: the brief's `Read:` line (443c)
- Happened: it names the run 10 report and the 435c definitions file, which exist only on the unmerged branches `code/415c-run10-design` and `code/435-nine-reverse`, not on `main`.
- Cost: a search of `results/` and `git ls-files`, then reading both through `git show`. Suggest: a `Read:` line says "on branch X" for a file that is not on `main`.

- 2026-12-19 (444c): 443c's `checks()` and the 436c fund module change each other's model state when run in one process: the 436c base cell then differs in 106 of 162 fields (first run of `[run]` 50455202324 failed on it), and 443c's check after the fund cell fails. The 444c driver runs check 1 in its own process. A shared helper that restores the model state, or a note in 443c's `checks` docstring, would stop the next driver finding it the same way.
(Triaged 2026-12-19: the 445c entry is fixed and moved to the archive; new entries go below.)
