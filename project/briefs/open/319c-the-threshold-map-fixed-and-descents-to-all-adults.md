# 319: The threshold map: fixed against descents, to "all adults", read against the visible-majority benchmark

- **Status:** underway
- **Agent:** 5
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
- **Handover (guru, 2026-12-09):** agent 2 is out of tokens; agent 5 takes S2. The full study was dispatched by the guru (run 48258333713, workflow_dispatch, six stages, 300 years). Read it, write `results/threshold-map/report.md` (the map, `maj50` durability, the coupled cells), the change report, the register row and the 288c description.
- **Done:** S0 (commit 031220c): register rows I-D9i to I-D9n with the generated files and the tripwire hash; `base.py` fills D1 to D3 only at or above W_min (default unchanged; liquid assets floored at zero); `test_base.py` and the row-count pin; `ALL_END_GBP` 1,500 an adult. S1: driver, tables and workflow in `results/threshold-map/` (sub-grid: centre, one-at-a-time moves, eight corners, four triggered cells; levy, carry and incidence variants). Smoke trial of the driver started on the branch (a `[smoke]` commit token, my addition to the workflow). Pull request 110 open.
- **Next:** read the smoke run (`gh run view 48239865723 --log`; per stage 20 paths, one seed, 100 years, three cells); fix the driver if a cell failed; then one commit with the run token for the full study (six stages, three seeds, 300 years); then S2 (read, report with the map, the durability and the coupled cells, change report).
- **Decisions:** fund settings are the author's confirmed point (opening reserve 0.5% of year-1 GDP, government pays the running cost for 20 years), not the brief's Y 10; pace `x_solved` (293c, carry off) used with `pace_carry` on; sub-grid, not the 180-descent grid; no lever-smoke entry (`--grid-point` takes lever-grid points only; 0.005 would change every sweep).
- **Gotchas:** a commit message that contains the run token starts the whole study; the smoke token is `[smoke]`. The tripwire baseline was re-pinned by hand (its script runs the model).
- **Resume:** start from the Next line.
- **Not run:** standard-checks on pull request 110 (started, not read: runs 48239855553 and 48239872531); smoke run 48239865723 (started, not read); the full study (not started).
- **State:** in progress, S1 smoke started
<!-- progress:end -->
