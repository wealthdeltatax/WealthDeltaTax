# 559: What the unpaid Route D balance is

- **Status:** underway; S1 reported (PR 370); the fix, PR 371, merges after 554c's default switch
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-31
- **Depends on:** 550c
- **Read:** `results/550c-spread/report.md` and `tables.md`; `project/WDT.md` 3.6, 4.6 to 4.10, 5; `core/kernel.py` (`settle_D`, `settle_forced`)

## Goal
550c's representative household ends years 31 to 100 with about GBP 2,000bn of Route D tax unpaid on market paths. Say what it is: a fault, a reporting label, or what the rules really give.

## Design
1. Reproduce it on current `main` and on 554c's branch or merge, small case first.
2. Follow one line to the balance: what was billed, at which event, what could not be collected and why, where it goes next (held, written off, lien, lost).
3. Split the total: by cause, by period, fixed against market paths, by assessment rule; say which published figures include it (receipts, fund, tier 1, retirement year, 508c's rows).
4. A fault: give the smallest failing case and fix it in its own pull request, with a test. A rule question: stop and put it to the author.

## Touches
`results/559c-unpaid-route-d/`; `core/kernel.py` only for a proven fault; tests.

## Stages and session budget
S1: the trace and the split, push. S2: fix, if it is a fault.

## Acceptance criteria
Every part of the balance is named with its cause, and the effect on headline figures is stated.

## Checks to run
The traced case; `standard-checks` on the pull request.

## Out of scope
Changing a ruling; large runs.

## Conflicts
`core/kernel.py` is shared with 554c, 557c and 530c: merge `main` before a fix.

## Added (guru, 2026-12-31): from the results in since
Trace on the new defaults too (`code/554-defaults`): the top of the `S_high` headline ranges moved a long way there, and unpaid or written-off balances may be part of it. Say whether they are.
