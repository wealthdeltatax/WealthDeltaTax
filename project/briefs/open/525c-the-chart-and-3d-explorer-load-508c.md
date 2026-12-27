# 525: The chart and the 3D explorer load 508c's results

- **Status:** hold; agent 4 (author, 2026-12-27); after 524c and 508c
- **Agent:** 4
- **Needs:** 524c, 508c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 524c's plan; 508c's results
- **Read:** `results/524c-explorer-inputs/`; `results/508c-new-design/`; `results/230c-dashboard/`; `results/464c-3d-explorer/`

## Goal
Both views show 508c's computed cells, and still show the studies they show now.

## Design
Follow 524c's plan: one export from 508c's files; load it in both views. Keep their rules: only computed cells, nothing estimated between them, no tier privileged, the same input gives the same bytes. A column a view cannot fill is named on the page, not guessed.

## Touches
`results/508c-new-design/export/` (new), `results/230c-dashboard/`, `results/464c-3d-explorer/`, their tests under `tests/project/tools/`, their two workflows. No model change and no new study runs.

## Stages and session budget
S1: export and tests. S2: the two views, headless check, pull request.

## Acceptance criteria
Every drawn point equals a row of 508c's results; the older studies still load; both workflows pass, desktop and phone, light and dark.

## Checks to run
The two views' tests and headless checks; `standard-checks`.

## Out of scope
464c's walk-through and boundary surface; new chart types.

## Open questions
None.
