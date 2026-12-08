# 326: Does a lower tax burden reduce welfare, health and pension demand?

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `model-specs/coarse-effects-plan.md` (predicted effect 3); brief 321c

## Goal
The author's causal chain: a lower tax burden on average households means a lower need for financial support, less financial stress and its health costs, less reliance on pensions. It sits behind `effect_spend_share` (0 to 0.5) and the spending scalar of 321c. The author states it is unproven and the data may not exist.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: the response of spending to a change in tax burden, in the units of 321c's scalar if it can be made.
1. Evidence on the link from disposable income, or tax and benefit changes, to benefit take-up and spending, to health outcomes and health service demand, and to retirement timing and pension reliance (UK and comparable: IFS, Resolution Foundation, Health Foundation, quasi-experiments such as tax credit changes and cash transfers).
2. Quantify where possible: the response of welfare or health spending to a pound or a per cent of household income. Report null and small results as well as large ones, and the time over which the response builds.
3. A plain statement of whether any evidence supports a size for the spending share or the growth scalar, or whether the lever is unevidenced.

For every figure give the source, the date read and the basis, and flag breaks in series. "No evidence found" and "the evidence is mixed" are valid results and are to be said plainly, not softened; do not stretch a weak literature to fit a lever's range.

## Touches
A note on `inbox/openai` (the guru ingests it into `research/notes/` and fills the lever register's evidence column). No repo file otherwise.

## Acceptance criteria
- Each figure has a source, a date read and a basis; breaks in series are flagged.
- The note gives a central value and a range in the units the model needs, with the reason, or says that none can be defended.
- What could not be checked is listed.

## Checks to run
Read-only research.

## Out of scope
Any model change; recommendations on the tax design; the author's predicted effects stay hypotheses unless the evidence supports a size.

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
