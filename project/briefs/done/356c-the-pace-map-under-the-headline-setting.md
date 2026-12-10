# 356: The pace map under the headline setting (not a 75% solve)

- **Status:** done (PR 135 merged 2026-12-10; the author picks the headline x from the map)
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
- **Done:** the study was run, on Actions only (run 48626070308: the neutral check, 4 of 4 identical, and the full map, 36 jobs; two jobs re-run after a transient apt failure), and read. The map is in `results/council-scenario/pace-map.md` (table, seed means and spread) and `results/council-scenario/pace_map.csv` (a row per situation, seed and x). Merged with origin/main; the tripwire holds with no re-pin needed.
- **Next:** the author picks the headline x from `results/council-scenario/pace-map.md`.
- **Decisions:** map horizon 300 (as 341c); the bloc at year 30 uses the first 30 rows in 100-path slices.
- **Gotchas:** workflow_dispatch needs the file on main, so the trigger is a push to the branch; `gh run view --log` fails for 37 jobs, so logs are read per job.
- **Resume:** none.
- **Not run:** nothing locally by rule.
- **State:** done, merged
<!-- progress:end -->

Change report
- Task: 356c, the pace map under the headline setting (no 75% solve)
- Files changed: `results/council-scenario/run.py` (arguments `--anchor`, `--lines`, `--promise`, `--x`, off by default; stage `map`); `results/council-scenario/pace_map_tables.py` (builds the table and csv); `.github/workflows/council-pace-map.yml` (push-triggered: [smoke], [neutral], [run]); `results/council-scenario/pace-map.md`, `pace_map.csv` (the map, 36 rows in the csv: situation x seed x x); this brief.
- What is different now: the pace x can be read off a map under the headline setting (`line_anchor` external, `line_growth` cohort, `promise_regime` backstop unlimited). Political failure at the old x is about 61% in (a) (x 23.7) and 85% in (b) (x 49.4), by interpolation, in line with 341c's 57 to 60% and 83 to 87%. The largest grid x under 50, 33 and 25% failure: (a) 20, 15, 15 (linear crossings 20.7, 17.1, 15.5); (b) 25, 20, 15 (25.5, 20.9, 19.0). Fund failure and unpaid refund are 0 everywhere; the backstop's cost is in the gov-draw columns (for example (a) x 25: 3.0% of paths draw, median peak claim 1.5% of GDP; x 100: 12.9% of paths). No x is chosen.
- New or changed interfaces: `run.py` arguments above (defaults reproduce the old behaviour); the workflow `council-pace-map.yml`.
- Acceptance criteria: old solves reproduce with the arguments off: met (the four `NEUTRAL ... identical` lines, solve json equal to the committed files). A row per situation and x with every column, both seeds, and the seed spread of the median years: met (the md has the spread column, the csv one row per seed). No x chosen, no default or register row changed: met.
- Deviations from the brief: horizon 300 (as 341c) instead of the solve's 100, so political failure is not strictly comparable with the committed solve files; the workflow starts on a push (workflow_dispatch needs the file on main); the csv was rebuilt from the `ROW` lines of the 36 map jobs with the same script because the artifact download is blocked. The payer share at year 30 is read in 0.1 steps and does not vary with x.
- Risks / follow-ups: the nine's never-share includes paths that fail politically first; the nine median is over finishing paths only. The grid is coarse near the 25 to 50% crossings (steps of 5).
- Instruction friction: none
- Verification: `python3 -I project/tools/check_agent_docs.py` passes; the tripwire passes (no `model/` file touched). Smoke run 48623802111 read (one red job was a transient apt failure). Full run 48626070308: neutral 4 of 4 identical, 36 map jobs read; first run id as stated, no later commit reruns the study.
- Overview sections likely needing an update: none until the author picks x.
- Commit / branch: branch `code/356-pace-map`, PR below.

