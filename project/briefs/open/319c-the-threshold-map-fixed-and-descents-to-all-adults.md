# 319: The threshold map: fixed against descents, to "all adults", read against the visible-majority benchmark

- **Status:** underway
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author reads the map
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 298c, 299c, 303c (done), 312c (smooth pace), 315c (`maj50`, M16b)
- **Read:** `core/threshold.py` (`phase`, `w_start`, `years`, `shape`); `model-specs/phased-threshold-plan.md`; `results/phased-design/report.md` (299c); `results/path-aware-support/report.md` (303c); `results/stylised-households/report.md` (305c); `model-specs/metrics.md` (M16, M16b); `results/pace-rule-anomalies/report.md` (307c: under `fixed` payers reach 94 to 100% by year 100 because the lowest lines' wealth outgrows the index)

## Goal
The author asks for the threshold map before the headline. Show `fixed` as the reference line and a grid of descents over start, speed, shape and end, including an end that reaches all adults; and read it against the author's political benchmark: at least 50% of households with a net tax cut of at least half their old bill after the WDT (`maj50`), and against how fast the fund fills.

## Design
1. **Grid** (the 298c lever `threshold_path`): `fixed` (£150,000 end, indexed); start £1m, £2m, £10m; speed (years to the end) 20, 50, 100, 200; shape `log_linear`, `slow_early`, `slow_late`; end £600k, £300k, £150k, £75k and **"all adults"**: an end below the poorest line's wealth, so every household is a payer line (state the value used and how it relates to D1; a line with no wealth pays nothing). Where the grid is too large, run a stated sub-grid (the corners and the centre) and say so.
2. **Fixed settings:** the 268c council, both situations, 200 paths by three seeds, 300 years, `pace_carry: on` (312c) and `off` at the centre cell only to show the difference; tranche levy N 3, 2 and 1 and the constant levy as comparator; `fund_cost: government` g 1, Y 10; `incidence: etb` (315c) and `proportional` at the centre cell; the opening reserve as 310c found it.
3. **Outputs, by decade and cell:** the threshold, payers (share and number), the six's and the nine's replaced share, the net WDT as % of GDP, the fund's fill (S plus L as % of GDP, the first year the fund meets L*), fund failure (refund and cost split), political failure, the refund promise (310c severity), the bloc, `half`, `maj50`: the first year `maj50` reaches 50% and whether it holds or falls back, and the years `maj50` is above 50% as a share of the horizon.
4. **Reading:** a map of the first year `maj50` is met and its hold against the fund's fill time, per start, speed, shape and end; where lowering the threshold adds payers fast enough to pull `maj50` below 50% or lose it; whether any end below £150,000 (including all adults) is reached before 300 years and what it costs the six's time and the promise.
5. State what the map does not say: households not adults, the independence of wealth and income, the 14-line payer step.

## Added scope (author, 2026-12-08)
Also report `maj50` durability (the share of paths where it passes 50% and stays above for 10, 25 and 50 years, and the year it falls back) for every cell, and include the coupled-retirement cells (`threshold_path: triggered`, 317c: milestone 0.5 and 1, dwell 1 and 5) beside the decoupled descents. Reading only; no new lever.

## Touches
`results/threshold-map/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code unless the "all adults" end needs a value the lever refuses (a `w_end` below the poorest line): then one change in `threshold.py`, default unchanged, a test, a smoke entry and the guru checklist rows.

## Stages
- S0 (new, after 337r merged): enter the register rows I-D9i to I-D9n (D1 to D3 income and net financial wealth; research note `research/notes/337r-d1-d3-income-and-liquid-assets.md`, proposed rows in the note) in `model-specs/inputs.md` and the generated files (`data/input-register/inputs.json`, page cards, fixture, tripwire hash: the `session-rules.md` checklist); band D1-3 in `base.py` (`BANDS`, `IDS`), default unchanged, with a test; `ALL_END_GBP` in `results/threshold-map/run.py`. The liquid-asset reading is net financial wealth, which is negative for D1; settle in S0 how `base.py` uses it (the note says liquid assets cannot be read from it).
- S1: the driver and the grid (the branch `code/319-threshold-map` holds a first driver, tables and workflow; merge main into it first); dispatch with `[run]`; push. S2: read; report with the map, `maj50` durability and the coupled cells; change report; pull request.

## Acceptance criteria
- `fixed` and the descents in one table per situation by decade, with run id, brief and commit.
- The three readings (bloc, `half`, `maj50`) per cell; the first year `maj50` is met and whether it holds.
- The "all adults" end named with its value.

## Out of scope
Coupled retirement (317c), choosing a path (the council decides), the effects levers, redistribution (`tau_m` above 100%).

## Implementation notes
<!-- progress:start -->
- **Done:** S0 and S1 merged (PR 110, commit fc7ffb4). First study run 48258333713 (guru, dispatch from main, six stages, 300 years, 200 paths by three seeds, 0 failed jobs), read in this session from the job logs (`decode_read.py`, every printed sha256 checked; tables.md sha256: a_core 735306f8d671, b_core f80f0bd4f927, a_levy 41f31960f977, b_levy aaa608d0659a, a_var 2ca3cbcf56ef, b_var dc1219378e94). Result in doubt: it read `maj50`, bloc and `half` on the six taxes retired only, while 315c's headline (first year 62 a, 37 b) is the nine. Branch `code/319-s2-report` (commit aeca8ad) adds the nine to the driver and tables; reading only, no other number can change.
- **Findings so far (six, first run, to be re-read with the nine):** `maj50` is first met in year 76 to 150 (a) and 52 to 109 (b) and holds for 10 more years in under 0.5% of paths in every cell; the median path falls back the year after it first passes; it is above 50% for 2 to 6% of the horizon. The "all adults" end (GBP 1,500 an adult) reaches it earliest (year 39 a, 36 b; 18% and 17% of paths never) and also cuts fund failure to 0% in a and political failure to 41%; the opening reserve fills in year 6 (median) in every cell, so `maj50` comes 30 to 140 years after the fund fills.
- **Next:** read run 48285820652 (rerun with the nine; "result in doubt", the report cites both run ids and says the first run read the six only): decode the six job logs, write `results/threshold-map/report.md` and `tables.md` (the map: first year `maj50` and hold against the fund fill, per start, speed, shape, end; where a lower threshold adds payers fast enough to lose `maj50`; the all-adults end named with its value; what the map does not say), the change report, pull request.
- **Decisions:** fund settings are the author's confirmed point (opening reserve 0.5% of year-1 GDP, government pays the running cost for 20 years), not the brief's Y 10; pace `x_solved` (293c, carry off) used with `pace_carry` on; sub-grid, not the 180-descent grid; no lever-smoke entry (`--grid-point` takes lever-grid points only); the rerun is allowed because a result is in doubt (the six against the nine), not for any change of default.
- **Gotchas:** a commit message that contains the run token starts the whole study. The tripwire baseline was re-pinned by hand (its script runs the model).
- **Resume:** `git fetch origin code/319-s2-report`, branch `code/319-s2-report`; first action: `gh run view 48285820652` and read it.
- **Not run:** run 48285820652 (started, not read); standard-checks on the next pull request (not yet opened).
- **State:** in progress, S2 waits for run 48285820652
<!-- progress:end -->
<!-- progress:end -->
