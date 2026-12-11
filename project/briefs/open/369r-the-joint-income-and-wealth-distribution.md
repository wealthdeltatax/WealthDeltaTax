# 369: The joint income and wealth distribution: what data exists and what the model needs

- **Status:** ready (research note; no repo file changes)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (OA-20261211-02, next step 6)
- **Depends on:** OA-20261208-11; `model-specs/assumptions-ledger.md` (income by wealth, I-D9)
- **Read:** `project/agents/agent-research.md`; `project/inbox/from-openai/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md`, `OA-20261211-02-what-the-results-establish-and-next-steps.md`; `model-specs/assumptions-ledger.md`; `model-specs/lever-register.md`

## Goal
The model approximates income by wealth. OpenAI named a held joint income and wealth table as the next serious empirical improvement, ahead of any larger macro model. Find out what exists and what it would take.

## Design
A web-research note in the `OA` form: (1) the UK sources of a joint household income and wealth distribution (the ONS Wealth and Assets Survey and its income variables, HMRC and other administrative data, the Family Resources Survey, any linked or synthetic table, academic estimates of the top tail), with years, coverage, how the top 1% and top 0.1% are handled (the known top-tail undercount and the Rich List and tax data corrections), access conditions (open, safeguarded, licence), and who has already built a joint table; (2) what the model needs: for each use of income by wealth (the payer's tax burden and the net effective rate by band, the income-based offsets, the bloc), the quantity, the resolution and the tail it needs, from `model-specs/` and the ledger; (3) the approximation now used, its stated limits, and a sourced view of how wrong it could be in the places the results read (decile 5, the top bands); (4) options in order of cost: keep the approximation with a stated error band, rescale to a published marginal pair, adopt a published joint table or copula, build from microdata, with what each changes in the results; (5) a recommendation. For every figure give the source, the date read and the basis; say plainly where nothing was found.

## Touches
A note on `inbox/openai`. No repo file otherwise.

## Acceptance criteria
- Sources with years, coverage, tail treatment and access; the model's needs by use; options ranked by cost; a recommendation.

## Checks to run
None (read-only note).

## Out of scope
Building the table; changing the model.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** the note.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
