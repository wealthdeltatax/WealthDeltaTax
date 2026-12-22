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

(Triaged 2026-12-21: every earlier entry is fixed and in the archive; new entries go below.)

### 2026-12-21 · 482c · code
- Instruction: `AGENTS.md`, Tests rule 1 (the rough run)
- Happened: run.py from the repo root stops with "ModuleNotFoundError: No module named 'model_v3'"; it needs PYTHONPATH=model, which the guide does not say.
- Cost: two failed calls. Suggest: write the full command in the rule.
### 2026-12-21 · 483c · code
- Instruction: project/agents/reference/code/conventions.md section 3 (line budgets) and project/agents/agent-code.md (rough run)
- Happened: the brief adds a lever and says nothing on budgets, so "raise only if the brief allows it" gives no answer (`core/window.py: 106 lines, budget 90`; raised to 106). `python model/model_v3/run.py --size rough` as written fails with `ModuleNotFoundError: No module named 'model_v3'` without `PYTHONPATH=model`.
- Cost: minutes; a budget row raised on the agent's reading.
- Suggest: say whether a lever brief may raise its own budget row; give the rough-run command with `PYTHONPATH=model`.
