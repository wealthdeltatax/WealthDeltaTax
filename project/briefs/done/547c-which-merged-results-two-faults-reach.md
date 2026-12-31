# 547: Which merged results the two unit faults reach

- **Status:** done; PR 352 merged and retired 2026-12-29
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-29
- **Depends on:** none
- **Read:** `project/brief-suggestions.md` (the entries on unit redemption scaling and `_walk_batched`); `results/INDEX.md`; the drivers of studies that set `refund_form units` or `refund_cap_shares lower`

## Goal
Know which merged figures could be wrong before any paper quotes them.

## Design
1. List every merged study that ran unit refunds before 508c's fix (redemption can scale a line's prices without limit), and every one that ran `refund_cap_shares lower` through the batched walk (up to 150 paths, fund not stepping).
2. For each: exposed, not exposed, or cannot tell from the stored files, with the reason (path count, levers, any sign of runaway values in its rows).
3. Say which would need a rerun. Run nothing large.

## Touches
`results/547c-fault-exposure/`, `project/progress/547c.md`.

## Stages and session budget
S1: the list and the verdicts, push.

## Acceptance criteria
Every study with either lever is in the list; no verdict without its reason.

## Checks to run
`check_agent_docs.py`.

## Out of scope
Fixing anything; rerunning studies; 508c's running work, which comes first.

## Open questions
None.
