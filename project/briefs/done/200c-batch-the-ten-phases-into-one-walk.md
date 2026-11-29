# 200: Batch the 10 phases of the year walk into one book

- **Status:** done, merged 2026-11-29
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 197c (merged: idea (e), the estimate and the profile), 192c, 193c, 195c (merged). 198c (tornado call count, Agent 5) is in the same loop: read its findings note before starting and say if it already batches anything
- **Read:** `results/speedup/197c-map.md` sections 1, 3 (e) and 7; `results/speedup/kernel-spike.md`; `model/model_v3/core/` (`run_lines`, `step_death`, `step_year`); `model/model_v3/runner/arm.py` (the household hook's per-phase state); `project/agents/reference/code/speedup.md`

## Goal
The year walk is 10 phases x 100 years = 1,000 `step_year` calls per `core_run`, call-bound: 10x the line count costs only about +16% per step at 20 paths. 197c estimated one batched walk at 0.2 to 0.25 s a point against about 1 s, 4 to 5x on the map's 26 s floor, and level 1, the tornado and the roots take the same walk. Run the 10 phases as one book of lines with a phase axis (a mask per phase for death: two phases never die in the same year, since the offsets are 3, 6 ... 30 and G = 30), keeping every output bit-identical.

## Method
1. Read the walk and the arm hook; list every per-phase state and every place a phase is looped over.
2. Prototype the batched walk behind a switch (off by default); prove bit equality against the unbatched walk on the 27 map points, on `quick` level 1 and on one tornado schedule, on both arms, before timing.
3. Time one `core_run` at 20, 200 and 1,000 paths (the batched gain shrinks as paths grow: array-bound above about 200 paths). Say where it pays: the map, rough, quick, the tornado, level 1.
4. Stop rule (176c): under 2x on the call-bound parts, or any byte difference not within the 171c rule, then stop and write the report.

## Acceptance criteria
- Report `results/speedup/200c-batched-walk.md` with identity evidence, the timings by path count, and the effect on `quick`, `rough` and the final-size plan.
- If adopted: the switch on by default only if byte-identical; unit list and file layout unchanged; ledger row; budgets in `architecture.md` kept.

## Out of scope
A compiled kernel (180c stopped); changing any output value; the O1e short-window walk (195c) unless it is the same code and unaffected.

## Implementation notes
Report: `results/speedup/200c-batched-walk.md`. Identity bytes on the 27 map points, `eval_hh_20`, a tornado schedule, level 1 and `quick`; legacy arm's 109 arrays equal. Call-bound parts 2.1x to 7.5x; array-bound (1,000 paths) 0.71x, so the walk is batched up to 150 paths only.

```
Change report
- Task: brief 200c, batch the 10 phases of the year walk into one book
- Files changed: core/revenue.py (`_walk_batched`, `_block`, `_cut/_sub/_put`, switch `batch`, `BATCH_PATHS`); core/burden.py (`Tap.batched`, block `add`, `year(None)`); runner/flow_switches.py (tiled path check); tests: new test_phase_batch.py; test_household_tax.py, test_ledger.py, test_arm_switch.py adapted to count the phase loop; results/speedup/200c-batched-walk.md; ledger rows
- What is different now: up to 150 paths `run_lines` walks the phases as one book (death and horizon on the dying block alone); outputs bit-identical. Map 6.3x, 20 paths 4x, tornado 2.1x, quick 1.15x; 1,000 paths unchanged (phase loop)
- New or changed interfaces: `run_lines(batch=None)`, env `WDT_PHASE_BATCH=1|0` forces; default on for P <= `BATCH_PATHS` (150)
- Acceptance criteria: report with identity, timings by path count, effect on quick/rough/final plan: met (rough and final plan estimated from ratios, not run end to end). Byte-identical: met, so on by default. Unit list and file layout unchanged: met. Ledger row: met. Budgets: revenue.py 459/520, burden.py 360/430: met
- Deviations from the brief: default is on only up to 150 paths (slower beyond); three existing tests changed to count the loop
- Risks / follow-ups: `burden.line_flows` (legacy second walk) not batched; the array-bound 1,000-path parts (quick's level 1, final points) are the remaining cost; any new hook that keeps per-year lists of per-line arrays must be cut to the last phase (done generically for lists); Actions `quick` not run
- Instruction friction: none
- Verification: model_v3 suite minus test_converge: after fixes, the failing subsets (arm_switch, flow_switches, switches, short_m1, smoke, phase_batch, rules, budget) pass; full suite not rerun after the last two fixes; rebased on main and re-run: 79 tests pass
- Overview sections likely needing an update: speed-up plan (map and rough costs)
- Commit / branch: brief/200c
```
