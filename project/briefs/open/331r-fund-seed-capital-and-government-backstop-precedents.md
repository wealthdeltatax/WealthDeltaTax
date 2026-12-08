# 331: Fund seed capital and government backstop precedents

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `research/notes/OA-20261127-01-fund-caps-and-excess-release.md`; `research/notes/OA-20261127-02-reserve-sizing-and-outflow-cover.md`; briefs 310c, 313c

## Goal
The promise constraint needs an opening reserve (0.25 to 2% of year-1 GDP, brief 310c) and, over the whole life of the system, a standing coverage floor (313c) that may need a government backstop. The register records no precedent for the size of seed capital or for the backstop. Notes OA-20261127-01 to -03 cover caps and reserve sizing; extend, do not repeat.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: the opening reserve as a share of year-1 GDP and the backstop as a multiple of liability.
1. Initial capitalisation of sovereign and stabilisation funds as a share of GDP and of the first year's flows (Norway, Alaska, New Zealand Super Fund, Chile, Singapore, Australia's Future Fund) and how it was financed.
2. Backstop precedents: the FDIC's Treasury credit line and the 2008 to 2011 special assessment, the UK FSCS and the Pension Protection Fund, the Bank of England's indemnity: the size of the backstop, who pays, how often it was drawn, and the conditions.
3. A range for the seed and for a backstop, in the units of the lever (a share of year-1 GDP; a multiple of outstanding liability), and what the precedents say about who bears the risk.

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
