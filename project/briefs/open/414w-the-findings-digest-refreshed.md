# 414: The findings digest refreshed after 399c, 400c and the second reading

- **Status:** ready; assigned to agent 5 (author, 2026-12-14), Automated mode; waits only on its Needs line
- **Agent:** 5
- **Needs:** 408c, 409c, 410c, 411c, 412c, 413c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 406w; 399c; 400c; 408c
- **Read:** `results/findings-digest.md` (as of 2026-12-13); the 399c and 400c reports; `results/headline-second-reading/report.md`

## Goal
Bring the digest of what the model says up to date after the instruments and the search finish, so the author reads one page and not the runs. Old papers are not updated (393w cancelled).

## Design
Same form as 406w: findings with numbers, each traced to a stored file, labelled by what is measured and what is assumed. Add the 399c multi-instrument results, the 400c search front, and the 408c findings. Mark what changed since 2026-12-13.

## Touches
`results/findings-digest.md`.

## Stages and session budget
- S1: the update. Checkpoint: pushed.

## Acceptance criteria
Every figure traces to a stored file; the changes since the last digest are listed.

## Checks to run
`standard-checks`.

## Out of scope
The papers; political and practical implementation.

## Open questions
none

## Implementation notes
Progress and change reports: `project/progress/414w.md` (the agent's file, 407c).
