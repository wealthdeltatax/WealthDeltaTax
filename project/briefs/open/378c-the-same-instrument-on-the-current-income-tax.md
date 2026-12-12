# 378: The same instrument on the current income tax (does it erode too?)

- **Status:** ready: S1 now (the real series from 377r, OA-20261212-03); S2 after the 342c bracket is read (assigned to the free agent 4 by the guru, 2026-12-12)
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (the discussion of a full equilibrium model, self-limiting taxes and real data; held to refine over time)
- **Depends on:** 288c; 377r; 376r; 342c; `results/current-system-comparator/`
- **Read:** `results/current-system-comparator/report.md` and `run.py`; `results/headline/`; `model-specs/effects.md`; 377r when it exists

## Goal
Run the real current system through the same accounting instrument, the same situations and the same swept response ranges as the WDT, so the result is a relative claim: at the same behavioural response, which system's receipts and base erode faster and which stays fundable. No result is labelled in advance.

## Design
After 288c's map and 342c's effects levers exist. Replace the comparator's assumed inputs with the real series 377r names (the parameter table, 375c, records each source). Report, for both systems on the same axes: receipts as a share of GDP by year, the base the system can reach, the effect of each response lever across its evidence range, and the cells where either system fails, as magnitudes. Include the slow erosion of the income-tax base when wealth grows faster than income and gains go unrealised, with its size measured, not stated. Stages to be refined when released.

## Stages
- S1: inputs replaced with real series
- S2: the paired run and the tables
- S3: the dashboard view and the report (373c)

## Touches
`results/current-system-comparator/`, the dashboard (373c), `project/decisions.md`.

## Acceptance criteria
To be written when released: every number is a committed csv cell; both systems use the same horizon, situations and response ranges.

## Checks to run
To be written when released.

## Out of scope
Any effect given a central value the evidence does not support; choosing which system "wins".

## Open questions
The yardstick: the real current system (settled by the author, 2026-12-11).

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** none until released.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
