# 355: Register I-D4a recomputed from the pack

- **Status:** ready (secondary; small, no model change)
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 315c (done), 345c (done)
- **Read:** `model-specs/inputs.md` I-D4a; `data/country-packs/GBR/wealth_distribution.csv`; `project/judgement-decisions.md`; `model/studies/tornado/` (the only readers of I-D4a)

## Goal
I-D4a (household wealth to GDP, central 5.94) uses calendar-2021 GDP of 2,284 (OECD via FRED, not held); the pack the household arm reads gives 13,568 / 2,211.48 = 6.14. The author ruled (2026-12-10): recompute the row from the pack.

## Design
Set the central to 6.14 from the pack's own figures; recompute low and high on the same basis only if their sources allow (otherwise leave them and say so in the row); mark the row a judgement row `(J)` with a line in `judgement-decisions.md`; regenerate `inputs.json` with its script; update `stock-floor-hypothesis.md` line 208's use of 5.94 or note it as the older figure. The household arm reads the pack, so no headline number moves; the old tornado studies read I-D4a and are historic (say so). Run the register and project checks.

## Stages
- S1: the row, the judgement line, the regenerated register
- S2: the checks and the change report

## Touches
`model-specs/inputs.md`, `data/input-register/inputs.json` (regenerated), `project/judgement-decisions.md`, `model-specs/stock-floor-hypothesis.md`.

## Acceptance criteria
- The row reads 6.14 with its source and a `(J)` mark; the register count text is right; the project checks pass.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any model change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
