# 323: The UK capital share of income and the labour share, and what automation has done to them

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `model-specs/effects.md`; `model-specs/comparator.md`; `model/model_v3/levers.json` (`effect_capital_share`)

## Goal
The effects levers use a capital share of 0.4 (`effect_capital_share`, judgement: no source) to turn a productivity or output effect into taxable wealth, and the comparator sweeps an automation drift (a falling labour share, 0 to 5% a decade). Neither has a UK source.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: the capital share (a fraction) and the decadal change in the labour share (percentage points of income).
1. The UK capital share and labour share of gross value added, long run (ONS national accounts; Bank of England Millennium dataset; Penn World Table), with the treatment of self-employed income and housing stated, and the level in the latest year.
2. The trend in the labour share, UK and comparable economies, and the evidence on how much is attributable to automation, offshoring or other causes (Karabarbounis and Neiman; Autor and others; Bank of England, OBR and IFS work).
3. A central and a range for the capital share and for the decadal change in the labour share, with the reason; if the evidence for an automation effect is weak or contested, say so.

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
