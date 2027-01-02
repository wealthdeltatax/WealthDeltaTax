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
- 2027-01-01 code 562c: `decode_read.py` rejected a 1.2 MB printed file in six of eight jobs ("Only base64 data is allowed") though the block in the log was clean base64 and its sha256 matched when decoded by hand.

- Status: open (briefed 566c)
### 2027-01-01 · 556c · code
- Instruction: `.github/workflows/study-reusable.yml` (`fetch_pattern`)
- Happened: `download-artifact@v4` fetched only 100 of the run's 133 artifacts ("Found 100 artifact(s)"), so a pool job gets part of the slices with no error.
- Cost: one failed pool run and a workflow job of its own that pages through `gh api`.
- Suggest: page through the artifacts in the reusable workflow, or fail when a run has more than 100.
- Status: open (briefed 566c)
### 2027-01-01 · 561c · code
- Instruction: none: the 508c study engine (`results/508c-new-design/run.py`, `core`)
- Happened: a lever override back to its first value (`death_waiver=none`) did nothing: `settlement` omits first values and the engine merges onto the defaults' `ctx.settle`, now `any`. Cells ran identical, no error.
- Cost: one wasted diagnostic run. Any later rerun of 508c's one-lever cells would be silently unchanged.
- Status: open (briefed 566c)
