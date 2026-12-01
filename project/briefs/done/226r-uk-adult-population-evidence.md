# 226: UK adult population: what the projections say, for the model's population question

- **Status:** done; retired 2026-12-02 (guru review: evidence note met; the adult counts and age shares from the held ONS workbook were not extracted and move to 227c)
- **Agent:** openai (the note was written on the `inbox/openai` branch and ingested by the guru)
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** none
- **Read:** `model-specs/country-pack.md` (what the pack holds on population and `gdp_pc`); `model-specs/kernel-wiring-design.md` (the cohort and death-age structure); `model-specs/household-arm-paths.md` section "Per-path GDP growth"; `project/agents/agent-research.md`

## Goal
The model holds the number of adults fixed at the base year: GDP grows only by real GDP per head, and every flow is in pounds per adult. The author (2026-12-02) asked whether population growth, or the lack of it, matters. This brief gathers the evidence; 227c tests the model.

## Design
A research note, not a model change: `research/notes/226r-uk-adult-population-evidence.md`. For the UK (and Great Britain where the wealth source is GB), each figure with source, year and a read or recalled mark (a figure not read is labelled unverified):
- The ONS national population projections (latest release): adults (16 or 18 and over) now and at 25, 50 and 100 years if projected, the principal projection and the low and high migration variants; the share of adults aged 65 and over and 80 and over at the same dates.
- Net migration assumptions in the principal and variant projections; fertility; what the projections say about the size of the adult population in the long run.
- Evidence on the wealth of recent migrants against the existing population (the Wealth and Assets Survey, or other published work): say what is found and what is not.
- How the pack's `gdp_pc` and the model's growth relate to aggregate GDP growth (read the pack spec, not the code).
- A short list of what in the model could depend on population, with one line each: (a) aggregate level against per adult, (b) age structure and death flows, (c) migrants entering with little wealth, (d) the fund's size in pounds per adult. Say which the evidence makes material.

## Touches
`research/notes/226r-uk-adult-population-evidence.md` (one note), `references.bib` only if the research skill's rule asks for it, generated lane-plan files if the header changes.

## Acceptance criteria
- Every figure has a source and a read or recalled mark; the note says what is not found.
- The list of dependencies is there, with the evidence for each.

## Checks to run
`python -I project/tools/check_agent_docs.py`; no model code.

## Out of scope
Any model, register or paper change; choosing a population setting (227c proposes, the author decides).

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
