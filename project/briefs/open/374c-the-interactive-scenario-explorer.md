# 374: The interactive scenario explorer (levers by outcomes)

- **Status:** review; S1 (design note and mock) stops for the author
- **Agent:** 2
- **Needs:** ~403c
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
- S1: the design note: the data contract from the merged studies (288c run 8, 342c, 385c, 397c when its report is read, 391c, 364c), the view (parallel coordinates against sliders, with the outcomes on the three failure axes, the colour user-selectable among them with a legend of the stated bands, no default privileged), which cells a slider may reach (only computed cells, no interpolation), and a mock on real data. Checkpoint: pushed; the author reads it and rules before S2
- S2: the view in `results/dashboard/` and its test; the headless check
- S3: the author's review pass: what to cut or add

## Touches
`results/dashboard/` (a new view), its test.

## Acceptance criteria
The view opens on the committed data; moves only to computed cells; the three axes and their bands are legible; the colour switch works; the headless dashboard check passes; no number is computed in the page.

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

## Next in this agent's plan (guru, 2026-12-13 afternoon)
Take this after 403c (`project/briefs/open/403c*`). S1 stops for the author. If agent 2 has no tokens, agent 6 takes it after 405c: say so in the progress block.

## Implementation notes
<!-- progress:start -->
- **Done:** S1, the design note `results/dashboard/explorer-design.md` and a mock on real data (`results/dashboard/explorer_mock.py` builds `explorer-mock.html` from `results/threshold-grid/cells.csv`, 228 computed cells). Parallel coordinates with stepped selectors that reach only computed cells, the three failure axes on the outcome side, a colour switch (none, severity, persistence, runway) with a stated legend, no tier the default colour, no number computed in the page. New test `tests/project/tools/test_explorer_mock.py`.
- **Next:** the author reads the note and rules on its six open questions (opening tier per axis, the colour bins, the descent axis, P10 to P90 per lever, one page or two, the old Map view). Then S2: the view in `results/dashboard/`, its test, the headless check.
- **Decisions:** the 385c grid is the data source (the only merged grid with the three axes as stored shares); the 397c schedule study has the axes on other levers (a second page); run 8's cube, the proactive council, the fund-cap council and the 401c tables lack the axes or a csv. Selectors replace sliders so no uncomputed cell is reachable.
- **Gotchas:** the stored bands close to 1e-3, not 1e-6 (six-digit storage). The mock opens each outcome axis on its worst tier, which is a choice (question 1). It does not yet mark the reference cell.
- **Resume:** branch `code/374-explorer-design`; if agent 2 has no tokens for S2, agent 6 takes it after 405c.
- **Not run:** the test (Actions only; its logic ran as a plain script and passed), the headless dashboard check, phone width, Firefox and Safari.
- **Checks:** `standard-checks` green on PR 203 (run 151244027396, read; it includes `test_explorer_mock.py`).
- **State:** review (S1 stops for the author)
<!-- progress:end -->

## Change report
- Added `results/dashboard/explorer-design.md`, `results/dashboard/explorer_mock.py`, `results/dashboard/explorer-mock.html`, `tests/project/tools/test_explorer_mock.py`. No change to `build.py`, `index.html`, the model, any default or any study. Inside the brief's Touches (`results/dashboard/`, its test). No run started. READY: no, NEEDS THE AUTHOR (S1 stops for the author's ruling).
