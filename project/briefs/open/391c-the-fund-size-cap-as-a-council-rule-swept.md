# 391: A fund-size cap as a council rule: caps of 0.5, 1, 2, 3 and 5 x GDP against uncapped

- **Status:** hold; waits for the author to rule what the excess does (Asks)
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** What the council does with fund above the cap: spend it on faster replacement (the existing replace mode), rebate it to households, or hold the cap as a hard limit and let L stop growing (the return then goes to the Treasury as receipts)
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c (done: why L grows); 361c (fund-cap-fix); 364c (the council control)
- **Read:** `results/fund-size/report.md` (S1 to S3); `results/fund-cap-fix/report.md`; `results/fund-cap-trace/report.md`; `results/proactive-council/design.md`; `model-specs/lever-register.md` (fund cap, council control); `project/inbox/from-openai/OA-20261212-01*.md` (no universal size threshold)

## Goal
383c answered why L reaches 1,000% of GDP: it grows from return compounding (median return 4.77% against GDP growth 1.57%), not from the pause rule or the cap, and the reactive council leaves L untouched where nothing failed. What 383c did not do is test a rule that limits the size. This brief sweeps a fund-size cap as part of the council's rule and reads it on the three failure axes beside the uncapped baseline.

## Design
Caps as multiples of GDP (the existing `fund_cap` is a multiple of L*, so a GDP-denominated form is added): 0.5, 1, 2, 3, 5 x GDP and uncapped, applied to the proactive council (364c) at its base control and lag 1, and to the unreactive council as a reference. Today `fund_cap` is refused while the council control is on (364c); S1 lifts that refusal for this form only and says what else it touches. Release of the excess is by the author's ruling (Asks), with the existing 361c modes as the starting set (`replace`, `rebate`, `replace_safe`). Read: the three axes, the retired share at years 100, 200 and 300, L's year-100 and year-200 medians, and how often the cap binds. The author's earlier finding stands: no universal threshold exists (OA-20261212-01; Alaska about 125% of GDP, Norway about 385% reported, unverified), so the sweep reads what each cap costs and buys and sets no figure. Flow-limited designs (a cap on spending out of L) stay out of scope.

## Touches
`model/model_v3/core/` (the cap in GDP terms, the council refusal), `levers.json` (a new lever form), `model-specs/lever-register.md`, `runner.py`, `conftest.py` layer table, `architecture.md` budget rows and totals, the tripwire baseline, a study driver and caller workflow, tests (see the Touches checklist in `brief-template.md`).

## Stages
- S1: the cap form, the refusal lifted, tests, the tripwire re-pin. Checkpoint: pushed; check: a cap above L changes nothing (identity)
- S2: the study on Actions (one part first, chunk 1000, three workers), `results/fund-cap-council/report.md`

## Acceptance criteria
- With the cap off or above L the council cells equal 364c's cells for the same paths (a test).
- Every cap and release mode is in the grid or listed with its reason; the report reads each cell against the uncapped cell and the unreactive baseline.

## Checks to run
The cap tests; the identity check; the tripwire; the Actions run.

## Out of scope
Choosing a cap; the threshold as a control (386c); flow-limited caps; an equity allocation of L.

## Open questions
The Asks: what the excess does. Default if the author does not rule: all three release modes, read side by side.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
