# 322: UK reinvestment and saving by wealth group: which of situations (a) and (b) is closer to the UK

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** `model-specs/lever-register.md` (the lever whose evidence this note supplies)
- **Read:** `project/agents/agent-research.md`; `model-specs/lever-register.md`; I-D4a to I-D4k; I-D1a to I-D1g; `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`; `results/council-scenario/run.py` (the situations)

## Goal
The whole band of results rests on two situations: (a) payers' wealth grows 1.1% a year with net financial and pension wealth reinvested (s 68.64%); (b) 2.1% with all four classes reinvested (+3.509 points on every class). The author reads (b) as closer to current UK reinvestment behaviour; the register records that as the author's reading, not a sourced fact. The nine taxes finish in every path of (b) and fail in 19.5% of (a), so this is the choice that matters most.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence). The number the model needs: the (a) and (b) definition in `results/council-scenario/run.py`, in units the model takes (a payers' wealth growth rate over GDP and a reinvestment share).
1. Per wealth group (bottom half, the middle, the top decile, top 1%, top 0.1% where data exist): the saving rate out of income and the share of capital income reinvested rather than consumed, UK, latest year and a long run (distributional national accounts: ONS, Advani and Summers, Blanchet, Saez and Zucman; WAS Round 8 saving and wealth change between waves).
2. The realised growth of wealth of the top groups against GDP and against the wealth of the middle, 1995 to the latest year, split into revaluation and saving; note 236r (OA-20261202-03) already gives the aggregate (0, 1.1 and 2.1% a year over GDP) and is to be reconciled, not repeated.
3. Which of the two situations the evidence is closer to, with the reason, and what the range of a defensible central value is for the payers' wealth growth against GDP growth.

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
