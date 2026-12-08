# 332: A UK wage series and a joint distribution of household income and net wealth

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; `results/gdp-draws/report.md` (no wage series); `results/stylised-households/report.md`; I-D9a to I-D9h

## Goal
Two data gaps recorded in the register: the pack has no wage series (brief 314c could draw GDP but not wages), and no published joint distribution of household income and net wealth (305c uses an approximation from WAS Round 8 Table 2.6; M16 and M17 assume independence).

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: an annual real wage series, and a table of wealth by income decile that can replace independence.
1. A long-run UK real wage and earnings series (ONS, Bank of England Millennium dataset, OBR), annual, aligned to the JST real GDP and return series used by the model (1896 to 2019 or the nearest), with the basis and breaks; whether the correlation with GDP and with asset returns can be estimated.
2. Any published joint distribution of household income and net wealth: WAS Round 8 tables beyond Table 2.6, the Resolution Foundation and IFS wealth-by-income tables, ONS distributional wealth products, HMRC data, or microdata the author could apply for; give the table, the cells and the access route.
3. If none exists, the nearest substitute and the conditional distribution (wealth by income decile, income by wealth decile) it gives, with its limits.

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
