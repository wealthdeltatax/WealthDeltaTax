# 567: Every power and setting, and who holds it

- **Status:** done; PR 390 merged and retired 2027-01-02
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-02
- **Depends on:** none
- **Read:** `project/WDT.md`; `project/WDT-attribution.md`; `project/WDT-auctions.md`; `model-specs/lever-register.md`; `model/model_v3/levers.json`; in `papers/legacy/`, the council calibration sections (search for the words Governing Council calibration), GOV 5.2, 5.3 and 7.5, and SCOPE 5

## Goal
One list of every choice the design leaves to somebody, so the author can say who holds each.

## Decisions (author, 2 January)
The split in `WDT.md` 8.1 stands for now and may need adding to, the rating rule included. The governing council, not Parliament, chooses how the fund starts.

## Design
`project/council-powers.md`, one row per power or setting: what it is; holder (constitution, council, another body, taxpayer, model assumption only, undecided); the source; where the legacy papers differ from the current rulings; the model lever, if any. Search widely and say which files were searched. Model levers that are study switches, not choices anyone would make, are listed apart. End with the questions for the author, each with a proposal. Rulings hold over legacy papers.

## Touches
`project/council-powers.md`, `project/progress/567g.md`.

## Stages and session budget
One stage: the list and the questions, pushed.

## Acceptance criteria
Every lever in the lever register's policy section and every legacy calibration parameter appears once. Each row has a source.

## Checks to run
`python -I project/tools/check_agent_docs.py`.

## Out of scope
Changing `WDT.md`, the model or a paper.

## Open questions
None.
