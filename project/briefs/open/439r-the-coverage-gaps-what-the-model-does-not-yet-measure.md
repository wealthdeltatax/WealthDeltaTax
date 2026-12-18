# 439: The coverage gaps: what the model does not yet measure

- **Status:** review; OpenAI reviewed the coverage document (OA-20261218-01); the guru made its four corrections 2026-12-18 (joint-distribution row, death-phase sensitivity briefed as 441c, N1 to N34 crosswalk and N34 in `limitations.md`, 427c row marked done); the author retires it when satisfied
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

## The author's rulings on the ten questions (2026-12-18)
1. **Fund and asset-base coverage is the top gap**, shown as ranges, not a single return: yes.
2. **Combined funding** (time-varying household-arm net take plus the actually distributable fund contribution against the replacement flow, not the legacy take): yes (437w).
3. **Joint income-wealth distribution**: a labelled copula or quintile range is enough for the first model of record; not a pre-paper requirement.
4. **Behavioural and macro effects**: zero-centred scenario ranges for now, no positive central benefit; a later stage.
5. **Reactive council**: run 10's council rules are enough for the first model of record.
6. **Return tails**: a labelled historical bootstrap plus an explicit tail stress is enough; alternative return models later.
7. **Valuation scrutiny**: the no-scrutiny declaration model is a stress case; launch scrutiny is described as an assumption unless modelled.
8. **Implementation boundary**: law, administration, international coordination, migration and political implementation stay outside the fiscal model.
9. **Timing and pensions**: spouse transfers and defined-benefit schemes stay excluded; a death-phase timing sensitivity is wanted before the papers.
10. **Coverage standard**: an unknown effect size is acceptable only if the affected headline, the substitute assumption and the reason it is unknown are stated.
The author wants a range wherever the evidence gives no single value.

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
