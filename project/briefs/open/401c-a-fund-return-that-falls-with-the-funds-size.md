# 401: A fund return that falls with the fund's size against the asset base

- **Status:** review; the change is PR 191 on main's base (PR 188 landed on the wrong branch); checks running
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c (L reaches 1,000% of GDP; the return is I-D1a, 4.74% mean); 395r; 398c; 391c
- **Read:** `results/fund-size/report.md` (S2 bases); `data/input-register/` rows I-D1a, I-D1a2, I-D1b; `model-specs/inputs.md` (D1); `project/inbox/from-openai/OA-20261212-01*.md`

## Goal
The model gives the fund the household-wealth return (4.74% real, mean) at any size. A fund of 15 or more times GDP would hold more than the UK listed market (about 84% of GDP) and, by 378c's reach table, about as much as all household wealth, so the return it earns at that size is not the return on the history it is drawn from. This brief adds a return that falls smoothly with the fund's size against an asset base, to see which results depend on the fixed return.

## Design
A lever `return_size_effect` (default off, every number as before): r_eff = r_floor + (r - r_floor) / (1 + (L / M)^q), a smooth decline from r at a small fund to r_floor as L grows against a base M; no steps. M is a labelled assumption (swept: the UK listed market at 84% of GDP, household wealth, a multiple of both); r_floor swept at the risk-free real rate and midway; q at 1 and 2. Run the 288c reference point (x 10, N1, unreactive and the proactive council) and read the three failure axes and L's path; the fixed-return cells are the baseline. The result says how much of the failure pattern, and of L's growth, is the fixed return; it is a stress, not a forecast, and no M is chosen. 395r's note on the return source and 398c's decomposition are read first.

## Touches
`model/model_v3/core/` (the return hook), `levers.json`, `lever-register.md`, `runner.py`, `conftest.py`, `architecture.md`, the tripwire, a study driver and caller workflow, tests.

## Stages
- S1: the lever, the identity (off equals run 8's cell), the tripwire re-pin. Checkpoint: pushed; check: the identity
- S2: the study on Actions, `results/return-size/report.md`

## Acceptance criteria
With the lever off the cells equal run 8's; with M very large they equal the off cells within 1e-9; the report reads each cell against the fixed return.

## Checks to run
The identity tests; the tripwire; the Actions run.

## Out of scope
An equity allocation of L; choosing M; price impact on the households' own returns.

## Open questions
None.

## Next in this agent's plan (guru, 2026-12-13 afternoon)
When this brief is at the point where you are waiting for a run or for the author or the guru, do the next item at once; do not wait idle. Your list from here:
1. 403c the older study printers on the three axes (`project/briefs/open/403c*`)
Rules: stop at any stage that stops for the author or the guru (push it, say what waits); stack on your own open PR's branch if a Need is unmerged; update every progress block as you go; mode is the author's (`AGENTS.md`, Modes), Manual unless named.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 (PR 188, stacked on 184; `standard-checks` green, run 49103935702). S2: study run 49106169073 (four jobs, 17 cells each, 0 failures, read from the logs), `results/return-size/report.md` and `tables.md`. The fixed-return cells equal 398c's (a 15.8%, 1,810%; b 0.6%, 3,140%).
- **Next:** the author reads the report; then retarget PR 188 to main once PR 184 is merged. `standard-checks` on the final commit green (run 49107346199, read).
- **What I would do next (code):** (1) retarget 188 after 184 merges and re-run `standard-checks`; (2) a second seed, or the 10,000-path point, for the two cells where the unreactive breach share sits near the fixed return (a, floor 3.10%, M 5.65 and 11.3) and the b cells at the safe floor with M 11.3, since one seed is all this reads; (3) if the author wants a spread-free form, a variant of the lever that scales only the mean and leaves the draw's spread alone; (4) find out why a lower return gives fewer breaches in a at M 11.3, floor 3.10% (13 to 16% against 15.8%): not tested here; (5) print the three axes for these cells in the dashboard (388c) once the author picks cells to show.
- **Decisions:** M swept 0.84, 1.68, 5.65, 11.3 x GDP (none chosen); r_floor 1.46% and 3.10%; q 1 and 2; the proactive council is 364c's `base_lag1`. The drawn return's spread falls with the fund too (lever note).
- **Gotchas:** a new lever needs a provenance row (375c's test) and a `levers_sha256` re-pin; `waterfall.py` budget 275 to 295. Artifact download is blocked: figures are from the logs.
- **Resume:** none.
- **Not run:** other seeds, other levies and paces, 10,000 paths, other M, floor, q, other proactive settings.
- **State:** review (NEEDS THE AUTHOR: reads the answer; the diff goes beyond the brief's Touches by `lever_smoke.json`, `fund_switches.py`, the provenance table; stacked on PR 184)
<!-- progress:end -->

## Change report
- **Files:** `core/waterfall.py` (the setting and the return step), `runner/runner.py` (context field and the waterfall check), `runner/fund_switches.py` (two lines), `levers.json`, `lever_smoke.json`, `lever-register.md`, `architecture.md` (budget and totals), `move-tripwire-baseline.json` (`levers_sha256`), `parameter-provenance.csv` and `.md` (four rows), `tests/model/model_v3/test_return_size.py`; `results/return-size/` (driver, tables, report, tables.md) and its workflow.
- **Default:** off; every number as before (a very large M equals off within 1e-9; the fixed-return cells reproduce 398c's).
- **Runs:** smoke 49103931661 (read), study 49106169073 (read), `standard-checks` 49103935702 (read; the first, 49103631176, failed on the provenance table and is fixed).
- **Answer:** the failure pattern and L's size depend strongly on the fixed return; see the report.
- **Not run:** see the report's last section.
