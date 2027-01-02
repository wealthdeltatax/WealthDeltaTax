# 568: Two checks that can stop or pass wrongly

- **Status:** done; PR 391 merged and retired 2027-01-02
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-02
- **Depends on:** 566c
- **Read:** the open 556c, 566c and 533r entries in `project/brief-suggestions.md`; `model/model_v3/core/household.py` (`household_step`); `.github/workflows/study-reusable.yml`

## Goal
A long run does not stop on rounding, and no workflow takes part of a run's artifacts unnoticed.

## Design
1. The household account check allows one rounding step of the balance as well as 1e-8 of the year's change (556c).
2. The other workflows that fetch by pattern with `download-artifact@v4` fetch all artifacts or fail, as 566c did.
3. Correct the recipe text in `source_check_453.py` (533r): text only.

## Touches
`model/model_v3/core/household.py`, its test, `.github/workflows/`, `project/tools/source_check_453.py`, `tests/project/tools/`.

## Stages and session budget
One stage: fix, tests, pull request.

## Acceptance criteria
556c's failing case passes and a real accounting gap still fails. Each changed workflow is listed. No study number changes.

## Checks to run
The tests written; `standard-checks` on the pull request.

## Out of scope
Rerunning studies.

## Open questions
None.

## Added (guru, 2027-01-02)
- Agent 4: this first, then 539c.
