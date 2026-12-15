# 423: Where the fixed-return cell moved between 401c and 413c

- **Status:** ready; assigned to agent 5 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 413c; 401c
- **Read:** `results/return-size/` (401c's fixed-return cell, breach 15.8%); `results/fund-return-asset-base/` (413c's, 15.1%); `project/decisions.md` (base drift entry, 2026-12-15); `project/progress/done/413c.md`

## Goal
413c's fixed-return cell gives an unreactive breach share of 15.1% in a, 401c's gave 15.8% (it reproduced 398c). The neutral counts (212 and 184) have not moved since 389c, so the cause is a later change. Find the merged change that moved it and say whether it was intended.

## Decisions (author, 2026-12-15)
A brief to test it.

## Guru ruling (2026-12-15, after the early check failed)
Go ahead with scan 2 (`--base 180d1f0 --head 8a6abaab`; 180d1f0 must give 15.8% and 0.6%, then name the first commit that gives 15.1%). The guru's expectation: 389c (`5100f443`, the pack rebased to the real income-tax series), the same intended change that moved the neutral counts from 236 and 193 to 212 and 184. Then the second run and the report. The stop rule of this brief is lifted for scan 2 only.

## Design
Run the 401c fixed-return cell (the same settings, seed and 1,000 paths) on `git`-checked-out merge commits of main from 8a6abaab (401c's merge) to main. Bisect on the first-parent commits that touch `model/` or `data/` (suspects, in order: 404c's pack lines cad6680f, 392c's closure tolerance 1e-8 da6a2aed, 399c fa9ff534 and 396c 259c1eb9, then the 407c commits). Each run is the one cell, a few minutes; use a workflow that checks out a given ref, not the shell, if the shell cannot run it. Name the first commit where the breach moves from 15.8% and the size of the move on each failure axis. Say whether the commit's own message and brief account for it. Also check 413c's cell on that commit's parent and itself.

## Touches
`results/return-size-drift/` (the bisect table and a short report); a caller workflow `423c drift bisect` that takes a ref input. No model change.

## Stages and session budget
- S1: the bisect and the report. Checkpoint: pushed; check: the first bad commit reproduces 15.1% on a second run.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The 401c cell's stored 15.8% at 8a6abaab. Early check: reproduce 15.8% at 8a6abaab and 15.1% on main; stop and report if either fails.

## Acceptance criteria
The first moving commit is named with its breach, severity, persistence and runway values before and after; verdict: intended or not.

## Checks to run
The bisect workflow's own runs; the report's test file.

## Out of scope
Fixing the drift (a finding the guru rules on).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/423c.md`.
