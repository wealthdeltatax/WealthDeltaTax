# Archive

Retired files, kept and not deleted (author, 2026-11-29, brief 211c). Nothing in the repository imports, runs
or tests them. Each sits at its old path under this folder: `archive/<old path>`. Older documents name the old
path. To bring one back, `git mv` it to that path; scripts that find the repository from their own location
need that before they run.

## The file-move record (2026-12-27, brief 523c)
`archive/project/restructure/` holds the map, the proof and the one-off scripts of the 2026 file move; `project/tools/path_refs.py` still reads and writes its map files there. The tripwire and its baseline are live and moved to `project/tools/`.

## Documents shortened in brief 275c (2026-12-05)
`archive/project/docs/<file>-2026-12-05.md` holds the full text, before the refresh, of `AGENTS.md`, `project/START_HERE.md` and of these in `project/agents/`: `README`, `agent-code`, `agent-guru`, `agent-research`, `agent-web`, `agent-writing`, `agent-openai`, `openai-session-start`, `brief-template`, `handover`, `overview-maintenance`, `change-report`. Text that moved rather than went is under `project/agents/reference/` (`code/session-rules.md`, `code/run-and-check-names.md`, `guru/routines-and-checklists.md`, `guru/brief-splitting.md`, `research/long-data-and-binaries.md`). Two fixed friction-log entries went to `project/agents/friction-log-archive.md`.

## Loose project documents (2026-12-26)
`project/WDT.md` is now the baseline statement of the design. Moved to `archive/project/2026-12-26/`, as superseded by it or out of date: `mechanism-current`, `coverage-gaps`, `coverage-crosswalk`, `negative-impact-register`, `next-phase`, `parked-levers`, `papers-bridge`, `gates-inventory`, `decisions-index`, `suggestions-triage`, `status-archive`, `branches-to-delete`, `todo` (all `.md`). Older entries in `project/decisions.md` name the old paths.

Also 2026-12-26: `project/2026-12-26/decisions-to-2026-12-23.md` (decisions before 24 December, cut from `project/decisions.md`), `project/2026-12-26/brief-suggestions-finished.md` (finished suggestions), and `model-specs/` (finished plans, audits and snapshots that no code reads).

## Handled notes and old research files (2026-12-27, brief 522r)
Notes from the OpenAI agent that the index shows as dealt with are in `archive/project/inbox/from-openai/`. Notes still under discussion or held, notes with no index row, and notes that the source-check code, tests or ledger read stay in `project/inbox/from-openai/`.
