# 401: A fund return that falls with the fund's size against the asset base

- **Status:** hold; after 395r (the return source re-read) and 398c
- **Agent:** 2
- **Needs:** ~395r, ~398c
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

## Next in this agent's plan (guru, 2026-12-12 night)
This is the last brief on your list tonight. When it is finished (PR open, checks read, progress block set), poll your runs to the end and read them (the author lifted the no-polling rule for this session), then write what you would do next in the progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 pushed (PR 188, stacked on 184): the lever `return_size_effect` (+ `return_size_base`, `_floor`, `_q`), off by default, in `core/waterfall.py` with the wiring in `runner.py`, `fund_switches.py`, `levers.json`, `lever_smoke.json`, the register, the architecture budgets, the four provenance rows and the tripwire re-pin; tests in `test_return_size.py`. `standard-checks` green (run 49103935702, read; the first run 49103631176 failed on the provenance table, fixed). S2 driver, tables and workflow pushed; the smoke run 49103931661 read (three cells, the lever acts).
- **Next:** read the study run, write `results/return-size/report.md` and the change report.
- **Decisions:** the return earned is r_eff on the opening fund S + L over GDP; the drawn return's spread falls with the fund as well as its mean (stated in the lever note). M swept 0.84, 1.68, 5.65, 11.3 (x GDP); r_floor 1.46% (bills and safe assets, S10) and 3.10% (midway to I-D1a 4.74%); q 1 and 2. Proactive council = 364c's `base_lag1`. One seed, 1,000 paths.
- **Gotchas:** a new lever needs a provenance row (375c's test) and a `levers_sha256` re-pin; `waterfall.py` budget raised 275 to 295.
- **Resume:** the study run is "started, not read" (below).
- **Not run:** the study's other seeds; any M choice.
- **State:** in progress (study started)
<!-- progress:end -->
