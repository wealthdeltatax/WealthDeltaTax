# 533: Split the I-T5d row and ingest its source check

- **Status:** done; PR 346 merged and retired 2026-12-28
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `data/input-register/inputs.json#I-T5d`; `project/inbox/from-openai/` OA-20261222-02; `research/source-check/ledger.csv` rows REG-I-T5d-ST6, -ST7

## Goal
I-T5d stops presenting two different measures as one range.

## Design
Split the row, or drop one bound, and ingest 477r's reading into the two ledger rows.

## Touches
`data/input-register/`, `research/source-check/`, the generated provenance files.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
No row holds two measures; the ledger rows carry the reading.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Anything not listed.

## Open questions
None.
