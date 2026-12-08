# 324: UK public spending against GDP: history, ageing pressure and debt interest

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `results/effects-stage-one/report.md`; `model-specs/comparator.md`; brief 321c

## Goal
The author's hypothesis is that government spending need not grow with GDP (brief 321c, `effect_spend_elast`). The comparator sweeps an ageing spending drift of 0 to 3 points of GDP a decade. Neither has a UK source for the historical relation or the projected pressure.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: the elasticity of spending to GDP (a number around 1) and the ageing drift (points of GDP a decade).
1. UK total public spending and its main parts (health, pensions and welfare, education, debt interest) as shares of GDP, 1950 or the earliest reliable year to the latest, and the historical elasticity of each to GDP growth (spending growth over GDP growth), with the breaks stated.
2. The projected pressure: the OBR Fiscal risks and sustainability report and the Ageing Report, in points of GDP a decade, central and range, and the main drivers (ageing, health cost growth, debt interest).
3. Debt interest: the share of GDP now and its sensitivity to the level of debt and to the rate (the OBR's own sensitivity), and the share of public debt held at floating or short rates.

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
