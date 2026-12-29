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

### 2026-12-22 · 480c · code
- Instruction: AGENTS.md Tests rule 1 ("the smoke entry of any lever you touched"); it gives no command.
- Happened: an entry's `args` carry no `--size`; `run.py` then defaults to the full size and the command timed out.
- Cost: about 10 minutes and two killed commands.
- Suggest: say `run.py --size rough <args>` (the workflow adds its own size).
- Status: fixed 2026-12-22 (AGENTS.md Tests rule 1 gives the command)

### 2026-12-22 · 486c · code
- Instruction: brief 486c, "Added 2026-12-22": sweep the calendar's `r_low`, `r_high`, `slow`, `fast` as policy parameters.
- Happened: under `council_policy` the calendar's `r_low` and `r_high` are never read (`runner.py`, `_controlled`); 484c's combined cells set them to no effect too.
- Cost: a probe and a reading the author has not ruled on. Suggest: the brief names the council's runway band for them.

### 2026-12-23 · 492c · code
- Instruction: AGENTS.md Modes, "How to wait": it said the repo settings allow shell calls up to 60 minutes (corrected on main by 239c5976).
- Happened: a session opened outside the repo got "Command timed out after 10m 0s" on a 15-minute sleep.
- Cost: one wasted call. Suggest: the guide's fallback (nine-minute chains) applies to such sessions.

### 2026-12-23 · 487c · code
- Instruction: none: missing (reading a study run's logs).
- Happened: `gh run view <run> --log` on a 48-job run failed with "too many API requests" and left an empty file; the manifest step then crashed on it.
- Cost: one broken read. Suggest: fetch per job (`gh run view --job <id> --log`), listing ids with `gh api .../runs/<id>/jobs?per_page=100`.

### 2026-12-28 · 540c · code
- Instruction: agent-code.md, Study runs ("any file of a finished run, is read by one dispatch" of `read.yml`).
- Happened: `read-reusable.yml` runs `sha256sum art/*`, which fails when the artifact holds a folder (run 52291550969; artifacts of 540c-speedups hold an after folder).
- Cost: three failed reads and a one-off compare workflow. Suggest: hash files with `find art -type f`, and let `decode_read.py` take a relative path.

- 2026-12-29, code, 543c: the study template does not say that `study-reusable.yml` runs the driver with `python -I`, so a driver written to `PYTHONPATH=model` fails on its first run (run 52388834660). The driver must add `model/` to `sys.path` itself.
### 2026-12-29 · 545r · research
- Instruction: agent-research.md, "Present the scope template and wait for confirmation before a coverage scan".
- Happened: brief 545r in Automated mode fixes the scope and has one stage; no template was put to the author.
- Cost: none. Suggest: say in the guide that a brief's Design section counts as the confirmed scope.
