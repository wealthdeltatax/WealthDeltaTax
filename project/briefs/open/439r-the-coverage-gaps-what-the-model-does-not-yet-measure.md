# 439: The coverage gaps: what the model does not yet measure

- **Status:** author; OpenAI delivered the inventory as OA-20261217-07 (2026-12-17); waiting on the author's ten rulings, then the guru writes project/coverage-gaps.md
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** the author's rulings on the list (one answer per item)
- **Author/date:** K. Ogata with the guru, 2026-12-17
- **Depends on:** 414w
- **Read:** `model-specs/limitations.md` (the "not measured" items, N1 to N33 and the others); `model-specs/assumptions-ledger.md`; `project/parked-levers.md`; `project/brief-suggestions.md`; `project/inbox/index.md`; the author's out-of-scope rulings (spouse transfers, defined-benefit schemes, political and practical implementation)

## Goal
The author wants a fully comprehensive model. This is the first step for the coverage half: a **list of what the model does not yet measure**, each with what it would take to cover, what a paper needs it for, and a recommendation, so the author rules on each. Writing only; no model change.

## Decisions (author, 2026-12-17)
Comprehensive means both reference and coverage. The author's standing rulings stay: spouse transfers and defined-benefit schemes are out of scope; implementation is out of scope.

## Design
1. **The list**: every "not measured" and "approximation" item in `limitations.md`, the ledger's assumed (A) and judged (J) rows, the parked levers, the open brief suggestions and the unfinished OpenAI follow-ups; one row each: the item, what is assumed instead, the size of its likely effect on a headline (measured, estimated, or unknown), what covering it would take (a lever, a study, new data, a brief) and its length, and which paper or claim needs it.
2. **A recommendation per row**: cover now (before the model of record), cover later, note only (a labelled limit), or out of scope (with the author's ruling where one exists). Group by the headline each affects (fund size, the nine, the tolerant zone, the majority block).
3. **A questions page**: one question per row that the author must rule on, as a short list.

## Touches
`project/coverage-gaps.md` (new); no code.

## Stages and session budget
One stage: the list, the recommendations and the questions. Checkpoint: pushed.

## Inputs and early check (build stages)
None.

## Acceptance criteria
Every unmeasured item in `limitations.md` and every A or J row in the ledger is on the list once; each has a recommendation and a stated effect size or "unknown"; the questions page is short enough to answer in one sitting.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`.

## Out of scope
Doing any of the coverage; changing a default; political and practical implementation.

## Open questions
The author's rulings on the list (the Asks line).

## Implementation notes
Progress and change reports: `project/progress/439r.md`.
