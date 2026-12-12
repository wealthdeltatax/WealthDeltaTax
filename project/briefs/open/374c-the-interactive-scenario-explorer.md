# 374: The interactive scenario explorer (levers by outcomes)

- **Status:** hold; 288c and 373c are merged; released by the author after reading the dashboard and 364c's study
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 ("fixed views for now, plan interactive")
- **Depends on:** 288c, 373c, 342c (for the effects comparison)
- **Read:** `project/inbox/from-openai/OA-20261208-12-parallel-coordinates-chart.md`, `OA-20261208-13-288c-interactive-scenario-explorer.md`; `model-specs/lever-register.md`; `project/decisions.md` heading "2026-12-08: the lever register and the presentation data contract"

## Goal
One explorable chart in three or four dimensions over the levers and the headline outcomes, built on the data contract (`point.json`, `fan.csv`, `ribbons.csv`, `cases.csv`). The reference point is one strong line; each lever's P10 to P90 is a band on its axis; one outcome sets the colour.

## Design
To settle after 288c: parallel coordinates (OA-20261208-12) against sliders over the swept levers (OA-20261208-13); which outcomes are the axes (political failure, completion year, expected shortfall, peak L); whether a slider may move to a cell the run did not compute (no: only computed cells are selectable, no interpolation). Stages to be written when released.

## Stages
- S1: to be written when released

## Touches
`results/dashboard/` (a new view), its test.

## Acceptance criteria
To be written when released.

## Checks to run
`python3 project/tools/check_agent_docs.py`

## Out of scope
Any model change; interpolating between computed cells.

## Open questions
Parallel coordinates or sliders (settle with the first 288c numbers in hand).

## Guru update 2026-12-12 (new information)
Since this was held: the three-axis failure reporting is ruled (severity, persistence, lowest runway from year 50; breach 0.01% of GDP; censored at 300 years), so the explorer shows those axes and not the old political-failure flag. Its data sources are now the 288c run 8 tables, the 342c bracket (zero, upside, adverse effects at x10 N1) and, when merged, the 385c threshold grid and the 378c and 364c studies. The map colours by a stated tier, not by political failure (author rule: no labelling the space before we map it; a tier is a stated threshold on one axis). Stay held until 385c S2 and 364c S3 land, so the explorer is built once against the final column set.

## Author ruling 2026-12-12 (map)
The map colour is user-selectable between the three failure axes (severity, persistence, runway tier), with a visible legend of the stated bands. No default tier is privileged in wording.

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
