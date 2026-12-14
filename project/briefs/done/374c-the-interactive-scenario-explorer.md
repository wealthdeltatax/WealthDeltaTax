# 374: The interactive scenario explorer (levers by outcomes)

- **Status:** done; S1 PR 203, S2 PR 207, S3 PR 211 merged; closed by the author 2026-12-14 (the 342c fan panel and replacing the old Map view are not done: later, with run 10)
- **Agent:** 2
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

## Author ruling on the S1 design note (2026-12-13, night)
The author accepted the design (`results/dashboard/explorer-design.md`, PR 203): parallel coordinates over the computed cells, selectors that offer only computed values, no interpolation. Answers to its six questions:
1. **Opening tier:** each outcome axis opens on "any breach" (`breach_pct`, the sum of the severity bands), so no tier is privileged; the viewer chooses a tier.
2. **Colour bins:** four (under 1%, 1 to under 10%, 10 to under 50%, 50% and over), one single-hue ramp with steps in lightness.
3. **Descent:** split into three axes (start, years, shape), the unused ones greyed when the threshold is fixed; order by start, then years, then shape.
4. **P10 to P90 per lever:** dropped from this view; the 342c fan is a separate panel in a later stage.
5. **One page with a study switch.** S2 builds the grid (385c) in `results/dashboard/`; S3 adds the 397c schedule study as a column set behind the switch. Always draw the reference cell as a strong line (OA-20261208-12).
6. **The old Map view:** keep both until the explorer is complete, then replace the Map view.
S2: the page reads the committed `cells.csv` through `slim.py`, a test that the page embeds exactly the committed rows and the stated bands and that no lever value outside the computed set is selectable, `check_headless.py` gets the view, a phone-width check. No new run. **Mode:** Manual. Run 9 or the 401c csv, when they land, are added as column sets, not new views.

## Next in this agent's plan (guru, 2026-12-13 afternoon)
Take this after 403c (`project/briefs/open/403c*`). S1 stops for the author. If agent 2 has no tokens, agent 6 takes it after 405c: say so in the progress block.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (PR 203) and S2 (PR 207) merged. S3: the 397c schedule study behind the study switch in `results/dashboard/explorer.html` (built by `explorer.py` from `results/schedule-authority/cells.csv`): 182 computed cells drawn; the one cell that did not converge (`matched|b|default|M2 1`) is named under the table and in the count line, not drawn. Its lever axes: situation, scored as (as built or matched to M2), matched to M2 (1, 1.5, or none), curve (logistic_ln, flat, ramp), anchor tau 0, ceiling tau m, steepness k, end threshold (pace x is 10 in every cell, so it has no axis); the reference cell is the default curve as built (both situations, two strong lines); the readout adds the cell name, the curve scale and the top effective rate. The outcome axes, the "any breach" opening, the four colour bins and the legend are the grid's. The explorer is now a list of study definitions (`STUDIES`) and the page switches between them; the grid is unchanged. `test_explorer.py` and the explorer block of `check_headless.py` run once for each study; the phone-width check covers both. The old Map view stays; the 342c fan panel is not part of S3.
- **Next:** the author reads the page; when S3 is merged and the author has read it, the brief is done (the guru retires it). Not started: the 342c fan panel, replacing the old Map view.
- **Decisions:** the schedule study keeps its own column set; flat and ramp cells show the logistic columns as stored (the 397c report defines each curve), said in the page note; no outcome is computed in the page for either study.
- **Gotchas:** the unconverged cell has no run, so it is listed and not selectable (only computed cells are reachable). The chart scrolls sideways inside its card at phone width; the page does not.
- **Resume:** branch `code/374-explorer-s3`; if more is wanted (the fan panel, the old view), name it in a new brief.
- **Not run:** the dashboard check and `pytest` on Actions are started by the `[run]` commit, not read. Locally: the explorer block of the headless check alone for both studies (all checks passed, desktop and phone, light and dark), the test logic as a plain script, `py_compile`.
- **State:** done
<!-- progress:end -->

## Change report
- Added `results/dashboard/explorer-design.md`, `results/dashboard/explorer_mock.py`, `results/dashboard/explorer-mock.html`, `tests/project/tools/test_explorer_mock.py`. No change to `build.py`, `index.html`, the model, any default or any study. Inside the brief's Touches (`results/dashboard/`, its test). No run started. READY: no, NEEDS THE AUTHOR (S1 stops for the author's ruling).

### S3 change report
- Changed `results/dashboard/explorer.py` (a table of study definitions; the page switches between the grid and the schedule study), the built `results/dashboard/explorer.html`, `results/dashboard/check_headless.py` (the explorer block runs for each study), `tests/project/tools/test_explorer.py` (both studies), one sentence in `explorer-design.md`. No change to `build.py`, `index.html`, any workflow, the model, any default or any study; inside the brief's Touches. No new run. NEEDS THE AUTHOR (reads the page).
