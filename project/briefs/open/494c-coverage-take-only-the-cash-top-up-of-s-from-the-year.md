# 494: Coverage: the top-up of S from L is not taken from the year's receipts

- **Status:** ready; agent 5 (author, 2026-12-23); before 488c dispatches; mode as the session prompt names it
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-23
- **Depends on:** 493c (the coverage record)
- **Read:** `project/progress/done/493c.md`; `model/model_v3/core/waterfall.py` (`T_net`); `model/model_v3/core/record.py` (`coverage`)

## Goal
Coverage counts a transfer between the two reserves once. Records only: no result of the model changes.

## Design
`T_net` is receipts less refunds, less the cash from the year's receipts put into S, less any repayment of the government backstop. Drop `tS` (the top-up of S drawn from L): it moves stock, and it has already left L. Update the docstrings in `waterfall.py` and `record.py`.

## Touches
`model/model_v3/core/{waterfall,record}.py`, `tests/model/model_v3/test_record.py`.

## Stages and session budget
- S1: the change, a test, push, pull request.

## Acceptance criteria
- A test where L tops up S shows `T_net` not reduced by the transfer.
- Coverage stays equal with `council_stepping` on and off.
- Every other output is byte-identical on the rough run.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
The return S earns; a new study run.

## Open questions
None.
