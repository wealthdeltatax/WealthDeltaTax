# 532: Register and limitations tidy

- **Status:** done; PR 345 merged and retired 2026-12-28
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name

## Goal
The specs match the register and the runs they quote.

## Design
1. A pending line in `model-specs/judgement-decisions.md` for I-D1h to I-D1p.
2. Name in `model-specs/lever-register.md` any `levers.json` key not named there (`horizon_years`, the effect keys, `fund_cost`, `corporate_levy`).
3. `model-specs/limitations.md` 8.2: the run 8 grid cases have 10,000 paths (the run log), cells 1,000 paths by 3 seeds; correct the sampling-error sentence.

## Touches
`model-specs/`.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Each of the three is done, with the source line quoted in the change report.

## Checks to run
`check_agent_docs.py`.

## Out of scope
Anything not listed.

## Open questions
None.
