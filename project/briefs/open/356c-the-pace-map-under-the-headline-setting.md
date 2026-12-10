# 356: The pace map under the headline setting (not a 75% solve)

- **Status:** ready (gates 288c and 350c S2)
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none; the author picks the headline x after reading the map
- **Author/date:** K. Ogata with the guru, 2026-12-10 (from 341c S3 and its brief suggestion)
- **Depends on:** 341c (done), 268c, 292c
- **Read:** `results/line-anchor/report.md` (S3, 'What this does not say'); `results/council-scenario/run.py` (the `solve` stage, lines 222 to 273) and `solve_a_20261118.json`; `model-specs/pace.md`; `model-specs/line-anchor.md`

## Goal
The council's pace x (23.7 in (a), 49.4 in (b)) was the largest x with 75% political success on the arm as it was. The 75% line was retired as a success test (decisions 2026-12-06: criteria are a map, not a pass line) and the author ruled on 2026-12-10 that the 75% rule is no longer important; failures are measured, not forbidden. Under the headline setting (`line_anchor: external`, `line_growth: cohort`, `promise_regime: backstop` unlimited) the old x gives political failure 57 to 60% in (a) and 83 to 87% in (b) (341c). So do not solve for a target. Map the pace: show what each x does under the headline setting, and the author picks the headline x by reading it.

## Design
The `solve` stage's grid of x (5 to 100) and the scenario none, 1,000 paths, the two seeds 20261118 and 20261125, both situations, with the three levers above set (arguments, default off, so the committed solves reproduce byte for byte). The 75% interpolation is not the product: the curve is. Per situation and x: the six's and the nine's median year to replace, P10 and P90 and never-share; political failure; the government borrowing a refund failure needs (the share of paths, the peak year and the total, % of GDP, the peak outstanding claim: the 339c backstop measures); fund failure; unpaid refund; the payer share and the bloc at year 30. Mark, only as information, the old x (23.7 and 49.4) and the x where political failure first falls below 50, 33 and 25% if any does. If no x gives a result the author would call workable, say so with the curve.

## Stages
- S1: the arguments, the tiny dry run, the workflow `council-pace-map.yml` (dispatch only, name `code 356c pace-map`)
- S2: the full map on Actions (both situations, both seeds), read it, write `results/council-scenario/pace-map.md` (a table and a chart-ready csv, `pace_map.csv`) and the change report; the committed `solve_*_*.json` are not overwritten

## Touches
`results/council-scenario/run.py` (arguments only), a new workflow, `results/council-scenario/pace-map.md`, `pace_map.csv`.

## Acceptance criteria
- The old solves reproduce with the arguments off.
- A row per situation and x with every column above, both seeds, and the seed spread of the median years.
- No x is chosen and no default or register row changes: the author picks the headline x.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire (no `model/` file is touched).

## Out of scope
The headline run; a pass line; changing a default; the register row (the guru enters it after the author rules).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 code pushed: `run.py` arguments `--anchor/--lines/--promise` (default off, ctx unchanged), stage `map` (one row per sit, seed, x), `pace_map_tables.py`, workflow `council-pace-map.yml` (push with [smoke], [neutral] or [run] in the head commit message). Smoke dry run (run 48623802111) read: both situations give a row, the tables job builds the table; the one red job was a transient apt failure in an idle cell. Full map and neutral check dispatched with [run]: started, not read.
- **Next:** S2 reads the full run (the `neutral` jobs print `NEUTRAL ... identical`; the `tables` job prints pace-map.md and the CSV; use `read.yml` if over the print limit) and writes `results/council-scenario/pace-map.md`, `pace_map.csv` and the change report.
- **Decisions:** map horizon 300 (as 341c), so political failure is not strictly comparable with the 100-year solve files; the bloc at year 30 uses the first 30 rows, per 100-path slices.
- **Gotchas:** workflow_dispatch needs the file on main, so the trigger is a push to this branch.
- **Resume:** `gh run view 48623802111 --log` then `project/tools/decode_read.py`.
- **Not run:** everything but the dry run; no study run locally.
- **State:** in progress
<!-- progress:end -->
