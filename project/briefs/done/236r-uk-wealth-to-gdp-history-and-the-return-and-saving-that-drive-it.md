# 236: UK household wealth over GDP: history, and what drove it (evidence note)

- **Status:** done; retired 2026-12-02 (OpenAI note OA-20261202-03 ingested to `research/notes/`: central +1.1% a year, range 0 to 2.1% for wealth over GDP)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c is the model side; this is the evidence
- **Read:** `project/agents/agent-research.md`; `model-specs/inputs.md` (I-D1a to I-D1b2 returns, I-D4a wealth to GDP); `model-specs/returns-method.md`; `research/notes/` (earlier notes on returns and wealth)

## Goal
In the screened model payer wealth over GDP stays near 5 (median path) for 100 years, because wealth grows with GDP. UK household net wealth over GDP rose strongly in recent decades. The author wants to know whether the flat ratio is a conservative or a defensible assumption, and what return, saving and consumption (drain) behaviour would reproduce history.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence): (1) UK household and total net wealth over GDP since 1995 or earlier (ONS Wealth and Assets Survey, national balance sheet, Bank of England, with the break in basis stated), split where possible into housing, pensions and financial assets; (2) how much of the rise is revaluation (asset price over GDP) against saving; (3) the real return on household wealth and on the main asset classes over the same years and the long run (JST data already in the repo may be cited), and the savings rate out of income; (4) what evidence exists on the decumulation or consumption rate of the wealthy and of older households (the model's c); (5) projections or scenarios (OBR, BoE, IMF) for wealth over GDP. State plainly what the evidence says about a flat ratio over 100 years, and the range of plausible long-run growth of wealth over GDP (percent a year).

## Touches
A note on `inbox/openai` (the guru ingests it into `research/notes/`). No repo file otherwise.

## Acceptance criteria
- Each figure has a source, a date read and a basis; breaks in series are flagged.
- The note gives a central and a range for wealth growth over GDP growth, per year, with the reason.
- What could not be checked is listed.

## Checks to run
Read-only research.

## Out of scope
Any model change; recommendations on the tax design.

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
