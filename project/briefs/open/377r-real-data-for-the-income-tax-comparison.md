# 377: Real data for the income-tax comparison (research note)

- **Status:** hold; the author discusses the 288c results first (2026-12-12)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (the discussion of a full equilibrium model, self-limiting taxes and real data; held to refine over time)
- **Depends on:** `results/current-system-comparator/report.md`; 376r
- **Read:** `project/agents/agent-research.md`; `results/current-system-comparator/report.md` and `tables.md`; `model-specs/assumptions-ledger.md`; `project/inbox/from-openai/OA-20261211-02-*`

## Goal
The author wants the comparison with the current system to use real data wherever it exists, so a critic's objection is "here is the right number". Find out how far the comparator's inputs are actual data and how far assumptions, and source the real series for the rest.

## Design
A note in the `OA` form: for each input of the comparator (receipts by tax, the structure of the current system, the income and wealth distribution, the share of gains realised, the base the income tax can reach as wealth grows faster than income): whether it is data or an assumption now, the official series that would replace it (name, publisher, table, years, access) and what it would change. Where the sources disagree, give the spread. "Not available" is a valid entry.

## Stages
- S1: the note

## Touches
A note on `inbox/openai`; no repo file otherwise.

## Acceptance criteria
- Every comparator input classified data or assumption; each assumption has a named real series or "not available"; sources dated.

## Checks to run
None (read-only note).

## Out of scope
Changing the comparator; running the model.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** none until released.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
