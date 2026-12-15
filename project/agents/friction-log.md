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

### 2026-12-14 · 399c S3 follow-up · code
- Instruction: agent-code.md, stacking ("Stack on main" for a follow-up of a branch that is in review)
- Happened: the follow-up branch was stacked on PR 210's branch; the guru squash-merged 210, so merging main back gave add/add conflicts in six files. Separately, main's headline `run_cell` (392c) began setting `ctx.rate` from the cell, which silently switched the rate off in the study driver (the run failed with "raw.thr is empty" only at smoke size).
- Cost: about half an hour: re-applying the follow-up on a fresh branch from main; one failed smoke run.
- Suggest: say in the guide that a follow-up of a squash-merged PR is rebuilt from main with the diff applied, not merged; and that a driver that sets a context field is smoke-run after every merge of main.


### 2026-12-15 · 408c · code
- Instruction: brief 408c `Read:` line ("the run 9 cell outputs under `results/headline/`")
- Happened: `results/headline/` holds the report, predictions and scripts only; the stored run 9 files (`arms.csv`, `flows.csv`, `paths.csv`, `headline.json`, ...) are on branch `results/288c-49184342133-chunk-1000`, not on main. Found by searching `results/` and then the run's results branch.
- Cost: about 15 minutes of searching; a shallow fetch of the branch and `git archive` of one folder was the way in.
- Suggest: a brief that reads a run's outputs names the results branch and folder in `Read:`; the code guide could say once that run outputs live on `results/<brief>-<run id>-...` branches.
### 2026-12-14 · 413c S2 · code
- Instruction: agent-code.md (a new substitution adds a ledger row) with `tests/project/tools/test_dashboard_build.py`
- Happened: adding row N34 failed `standard-checks` on PR 228: the test pins the ledger at 33 rows and the committed dashboard page embeds the ledger. Pin moved to 34 and the page rebuilt.
- Cost: one red check; two parallel briefs that each add a row will conflict on the pin and the page.
- Suggest: drop the fixed count (the line already compares the ids with the ledger).
### 2026-12-15 · 423c · code
- Instruction: agent-code.md / the study workflows ("read the run"): an artifact is read with `gh run download`.
- Happened: `gh run download 49545450900` fails from a session with 403 (agent proxy: `productionresultssa7.blob.core.windows.net` not allowed). The job log carries `tables.md` and the printed files (`print:`), so the run was read from `gh run view <id> --log`.
- Cost: one failed call; nothing lost because the driver prints its tables.
- Suggest: say in the code guide that a session reads a run from its log (tables and `print:` files), not from `gh run download`; a driver prints every file it needs.
