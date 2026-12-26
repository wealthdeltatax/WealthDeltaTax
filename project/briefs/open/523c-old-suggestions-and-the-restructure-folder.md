# 523: Check kept suggestions against the code; retire the restructure folder

- **Status:** ready; agent 2 (author, 2026-12-26); not urgent
- **Agent:** 2
- **Needs:** ~518c, ~519c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** none
- **Read:** `project/brief-suggestions.md`; `.github/workflows/model-checks.yml`, `reproduce.yml`; `project/tools/docs_only.py`, `path_refs.py`; the listing of `project/restructure/`

## Goal
The suggestions list holds only what is still true, and the leftover file-move folder goes.

## Decisions (author, 2026-12-26)
The housekeeping proposed after the 26 December archive pass.

## Design
1. S1: for every kept entry in `project/brief-suggestions.md`, say fixed, still true or moot, with the file and line. Report only; the guru marks statuses.
2. S2: move `move_tripwire.py` and its baseline to `project/tools/` (still run by the workflows), update the references, archive the rest of `project/restructure/`. No pin or digest changes; the baseline's values are untouched.

## Touches
`results/523c-suggestions-check/report.md`; `project/restructure/`, `project/tools/`, `tests/project/`, `archive/`, the two workflows (web reviews that edit), documents that name the old paths.

## Stages and session budget
S1 then S2, each pushed; S2 is the pull request.

## Acceptance criteria
Every entry has a verdict; the tripwire runs green from its new place; nothing else changes behaviour.

## Checks to run
The tripwire via `standard-checks`; `check_agent_docs.py`.

## Out of scope
Fixing what the suggestions describe.

## Open questions
None.
