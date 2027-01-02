# 566: Three faults in the study tooling

- **Status:** done; PR 388 merged and retired 2027-01-02
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-02
- **Depends on:** none
- **Read:** the three entries of 2027-01-01 in `project/agents/friction-log.md`; `project/tools/decode_read.py`; `.github/workflows/study-reusable.yml`; `results/508c-new-design/run.py` (`core`); `model/model_v3/runner/switches.py` (`settlement`); the driver in `results/560c-baseline/run.py`

## Goal
A study cannot fail silently or lose a result to its tooling.

## Design
1. `decode_read.py` rejected a large printed file as "not base64" though the block was clean (562c). Find the cause and fix it, with a test on a block of that size.
2. The reusable study workflow fetches at most 100 artifacts, with no error (556c). Fetch all of them, or fail and say how many are missing.
3. In 508c's driver a one-lever cell set back to a lever's first value runs as the default, with no error (561c). Make it run what it says or refuse, as the 560c driver does.
4. In the same driver the `unit_issued_gdpyears` columns hold percent of GDP summed. Correct the label where it is shown; stored rows stay.

## Touches
`project/tools/decode_read.py`, `tests/project/tools/`, `.github/workflows/study-reusable.yml` (web's file; code changes it here), `results/508c-new-design/run.py`, `results/508c-new-design/tables.md`.

## Stages and session budget
One stage: fix, tests, pull request.

## Acceptance criteria
Each fault has a test or a small run that failed before and passes after. No study number changes.

## Checks to run
The tests written; `standard-checks` on the pull request.

## Out of scope
The model; rerunning studies.

## Open questions
None.
