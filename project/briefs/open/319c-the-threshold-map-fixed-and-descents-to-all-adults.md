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
- **Done:** S0, S1 merged (PR 110). Run 48285820652 (six and nine, commit aeca8ad0, 0 failed jobs) read, every sha256 checked; `results/threshold-map/report.md` and `tables.md` written; change report below; pull request opened.
- **Next:** the author reads the map; the guru merges once `standard-checks` on the pull request is green and retires the brief.
- **Decisions:** fund settings are the author's confirmed point (reserve 0.5%, government pays the running cost 20 years); the benchmark is the nine, the six are reported beside it; sub-grid of 21 descents, not 180.
- **Gotchas:** the six jobs print files of the same name: split the run log by job name before `decode_read.py`; a commit message containing the run token starts the whole study.
- **Resume:** none; nothing is left to build.
- **Not run:** `standard-checks` on the pull request: started, not read.
- **State:** pushed, pull request open, NEEDS THE AUTHOR (reads the map)
<!-- progress:end -->
<!-- progress:end -->

### Change report (S2)
```
Change report
- Task: brief 319c S2: read the threshold-map run and write the report
- Files changed: results/threshold-map/report.md (answer, map per situation, what the map does not say); results/threshold-map/tables.md (the six stage tables as printed); this brief
- What is different now: the map exists: first year `maj50` (nine and six) and its hold, against the fund fill, for fixed, 20 descents and 4 coupled cells in both situations; "all adults" is named (GBP 1,500 an adult)
- New or changed interfaces: none
- Acceptance criteria: fixed and the descents in one table per situation by decade with run id, brief and commit: met (tables.md, run 48285820652, 319c, aeca8ad0); the three readings per cell, first year of maj50 and whether it holds: met; "all adults" named with its value and its relation to D1: met (1,500 against about 2,670)
- Deviations from the brief: sub-grid of 21 descents, not 180; fund settings the author's confirmed point (government pays 20 years, not Y 10); both the six and the nine are read (the first run, 48258333713, read the six only)
- Risks / follow-ups: the hold of `maj50` is a per-path event near a crossing (noisy at 600 paths); the by-decade tables carry horizon artifacts at year 300 that are not read
- Instruction friction: the decoder overwrites same-named files when one run log holds several jobs: one entry added to `project/agents/friction-log.md` (the decoder on a multi-job log)
- Verification: no code changed in this stage; check_agent_docs passes; run 48285820652 read with every printed sha256 checked (a_core cabd3ab2d384, a_levy 4542000141b7, a_var 47668bf6cadc, b_core 1493b2cad55a, b_levy bdbd91630b0f, b_var 7b46db80654c); standard-checks on the pull request: started, not read
- Overview sections likely needing an update: the threshold map and the maj50 benchmark; STATUS runs
- Commit / branch: code/319-s2-report; PR below
```
