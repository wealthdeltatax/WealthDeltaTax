# 449: The lien-netting invariant failure at flat rates (model bug)

- **Status:** ready; assigned to agent 4 (the guru's choice 2026-12-19, the author may swap)
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 444c (found it); 443c
- **Read:** the 2026-12-19 (444c) bug entry in `project/agents/friction-log.md`; `model/model_v3/runner/arm.py` (`HouseholdHook._check`, near line 232); `results/beneficiary-envelope/report.md` (the 54 cell-seeds)

## Goal
Find and fix why invariant I1 fails under a flat rate of about 0.3 or more with `pension_gain_lien` on: a line holding only a pension whose tax exceeds the pension. 54 cell-seeds in the 444c sweep (proportional, situation a, levels 8, 12, 20%, one seed a cell) fail on it and are labelled "two seeds" in every 444c table.

## Steps
1. Reproduce with the one-cell command in the friction-log entry (24 s). Write a small unit test with one line (pension only 0.0378 million pounds, flat 0.381) that fails now.
2. Find the cause (the lien netting, `carry`, `book.pen - ex`, is the first place to look); decide whether the check or the netting is wrong. State which in the progress note.
3. Fix it; confirm the test passes, 0.25 and 0.30 still pass, and the model of record does not move at the base cell (the 436c base and 443c `--check`).
4. Re-run only the 54 failed cell-seeds if cheap (about 20 minutes); otherwise state the cost and leave them to the author. Do not re-run the sweep.
5. Add the shared-state note: 443c `checks()` and the 436c fund module change each other's model state in one process (friction-log entry): add a restore helper or a docstring warning, whichever is smaller.

## Done when
The test passes; no I1 failure at flat 0.381 at the reproduction seed; the base cell is unchanged; the 444c report gets one line saying the 54 are explained.
