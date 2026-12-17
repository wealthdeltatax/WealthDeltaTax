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

## 2026-12-17, code / 428c: a queued study run is replaced by any later push
- The workflow's concurrency group (the study-caller pattern: one group a ref) keeps one pending run, so a push with no `[run]` tag, such as the commit that records a run id, would replace a queued study run with a run that skips every job.
- Worked around by holding the run-id commit until the study run had started. Suggested: put the tag in the group name, or filter untagged pushes before the group.

