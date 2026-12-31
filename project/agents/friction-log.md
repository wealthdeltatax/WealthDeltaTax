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

(Triaged 2026-12-31: every earlier entry is in the archive; new entries go below.)

### 2026-12-31 · 558r · research
- Instruction: `project/agents/reference/research/bib-conventions.md`, sync rules: nothing says a new entry needs a ledger row, or that open rows need a tag listed in `tests/project/test_source_check_458.py`.
- Happened: 16 entries marked unchecked broke two tests (`assert 37 == 53`); the fix is in a test file the brief does not touch.
- Cost: pull request left red for a ruling. Suggest: let the test accept rows dated after 458r without a hand-kept tag list.
