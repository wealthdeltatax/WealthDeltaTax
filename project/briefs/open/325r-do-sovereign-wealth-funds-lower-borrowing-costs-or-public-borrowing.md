# 325: Do sovereign and fiscal funds lower public borrowing and interest costs?

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `model-specs/effects.md` (S1 debt-service); `research/notes/OA-20261127-*` (fund precedents)

## Goal
The author expects the SWF to reduce government borrowing and so interest payments (effect `effect_debt_pct`, 0 to 1% of GDP an inflow; `effect_spend_share`). No source says whether a fund of this kind changes borrowing costs or the amount borrowed.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: a saving in debt service as a share of the fund's assets or of GDP, if one exists.
1. Evidence on sovereign spreads, borrowing and net debt for countries with large sovereign wealth or stabilisation funds (Norway, New Zealand, Alaska, Chile, Singapore, Australia's Future Fund): do the funds lower the cost of public borrowing, or is the effect on net debt only an accounting offset, and what do rating agencies and the IMF say.
2. Evidence on whether a fund with a fixed claim on the budget (a ring-fenced reserve and a claim on government receipts) is treated by markets as a liability or an asset; the Chile and Norway fiscal rules as comparators.
3. A size range, if any can be defended, for the saving in interest per percentage point of GDP held in the fund; if the evidence is mixed or none, say so.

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
