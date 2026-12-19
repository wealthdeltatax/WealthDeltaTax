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
(Triaged 2026-12-19: the 445c entry is fixed and moved to the archive; the two 444c entries are fixed by 449c (the bug is a tolerance; the shared-state note is a docstring); new entries go below.)

- 2026-12-19 (444c) **model bug, not fixed here (S4 ruling 3):** `HouseholdHook._check` (`model/model_v3/runner/arm.py` line 232) raises `I1 fails` under a flat rate of about 0.3 or more. Reproduce (24 s, one cell-seed): the 444c driver's `fund_cell((1.0, 'L8', 'proportional', 34, 'a', 4.74, 20261125))` (flat rate 0.381, `pension_gain_lien` on, 1,000 paths). The check fails on 1 of 14,000 line-paths: a line holding only a pension (0.0378 million pounds, every other class 0); its family value is -0.0018125 and the class total is -0.0017839, a gap of about 29 pounds against a tolerance of 1e-7. At the same seed a flat 0.30 fails the same way (pension-only line of 1.2 million pounds, gap about 843 pounds); 0.25 passes; the 5% level (0.21) never fails. The 54 failed cell-seeds (proportional, situation a, levels 8, 12 and 20%, seed 2 or 3 in each cell, the same at the three returns) are this. The council schedules never ask a 4% wealth to pay such a rate, so only the flat shape reaches it. Cause not found: the lien netting of a pension-only line whose tax exceeds the pension is the first place to look (`carry`, `book.pen - ex`). In every 444c table the 54 cells are labelled "two seeds".

## 2026-12-19 research, 453r: note checker rejects a correction note
`source_check_notes.py` requires `in-reply-to: 447` in a note header. OA-20261219-31 (the R06 correction for REG-I-M5q-S29) has `in-reply-to: project/inbox/to-openai/20261219-06-r06-correction.md`, so the row stays not-checked ("note header: in-reply-to is not 447") though the reader found the figure (260, equal to the register). The checker is also run per whole batch file and the unified R06.csv still holds the superseded OA-07 rows with `read` empty; I ran it in-process for the one row and wrote only that row. Suggested rule: accept an `in-reply-to` that names a to-openai correction file when `supersedes` names the earlier note. Not changed here: loosening a check to pass a row is the author's or the guru's call.
