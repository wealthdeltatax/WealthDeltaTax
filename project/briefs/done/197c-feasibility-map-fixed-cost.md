# 197: Feasibility map: the 56 s floor

- **Status:** done, merged 2026-11-29
- **Agent:** 4
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 186c, 190c (merged: the map is 56 s at 20 paths, about 59 s at 50, so its cost is nearly path-independent); 192c (the map reads the tornado draws, not level 1 paths)
- **Read:** `results/speedup/profile-after-154c.md`; `results/speedup/192c-deterministic-paths.md` section 2; `model/model_v3/runner/sweeps.py` (the map, `n2p`, `map_summary`, `choose`); `model-specs/architecture.md` 2.8 and `model-specs/acceptance.md`

## Goal
The map is now a large share of a rough run (about 52 s of 52 s) and a fixed cost of every size. It evaluates 27 grid points over the OF1 group. Find out what fixes its cost and whether it can fall by 2x or more with no change to the map points, F1, the feasibility rule or the named schedules.

## Method
1. Profile the map: per grid point, per `core_run`, per function; how much is the year loop and how much is the OF1 group's own calls.
2. Check each as an idea, with the estimate first: (a) the household arm's paths are identical (192c), so evaluate each point at 1 path and not at `n2p`; (b) pool the 27 points across workers (is it serial in a run with workers?); (c) share the year loop across grid points that differ only in fields the loop does not read (as 152c and 191c did for specs); (d) a coarser first pass for a rough run only (never for `quick` or final).
3. Prototype the largest, measure, and check the map values byte-equal (or the 171c rule).

## Acceptance criteria
- A report `results/speedup/197c-map.md` with the profile, the estimates and the measurement; if adopted: map points byte-identical, named schedules unchanged (check `named_specs.py` at three sizes), ledger row.

## Out of scope
Changing the grid, the feasibility rule or F1 (F1 stays a yes/no for the household arm, ruled 2026-11-28); the tornado.

## Implementation notes
<!-- progress:start -->
- **Done:** profile, estimates, prototype and proof: the map evaluates each point on 2 paths and repeats path 0 (`sweeps.map_ev`, used by `run.py` plan and `named_specs.py`); byte-identical at smoke, quick and final; report `results/speedup/197c-map.md`; ledger rows; tests `test_sweeps.py`.
- **Next:** guru: decide (d) a coarser rough pass and (e) the phase-batched year walk (a brief); check the 193c one-path note.
- **Resume:** `results/speedup/197c-map.md`.
- **State:** merged (see the change report)
<!-- progress:end -->

Change report
- Task: 197c feasibility map: the 56 s floor
- Files changed: `model/model_v3/runner/sweeps.py` (`map_ev`); `model/model_v3/run.py` (plan uses it); `model/studies/run-cost/named_specs.py` (same call as the plan); `model/studies/run-cost/map_paths_proof.py`, `map_path_count.py` (new, the measurements); `tests/model/model_v3/test_sweeps.py` (new, 8 tests); `results/speedup/197c-map.md`, `197c-evidence/` (new); `results/speedup/ledger.md` (3 rows); `project/brief-suggestions.md`.
- What is different now: the feasibility map evaluates each of its 27 points on 2 paths and repeats path 0 to `n2p`, falling back to all paths where the 2 differ (the legacy arm). Map: quick 51.6 s to 27.1 s (1.9x), final 248.4 s to 13.7 s (18.1x, 2 workers), smoke 36.0 s to 32.5 s (1.11x).
- New or changed interfaces: `sweeps.map_ev(ev2, ev_full, n)`; no command or file format changes.
- Acceptance criteria: report written with profile, estimates and measurement: met. Map points byte-identical: met (4,212 leaves at each of 3 sizes, none differing). Named schedules unchanged at three sizes: met (`named_specs.py` files equal to the byte on main and branch; `choose` equal in the proof). Ledger row: met (3 rows).
- Deviations from the brief: the brief said the map is nearly path-independent; that holds to quick (50 paths) only. At final (1,000 paths) a point costs 17 s against 1 s, which is where the gain is. Idea (a) was adopted at 2 paths, not 1: one path differs from two or more in the last digit. Ideas (c) (nothing to share) and (d) (changes the points) were estimated and not prototyped; (b) already exists (`pmap`).
- Risks / follow-ups: the guard compares two paths; the reason all paths are equal is 192c's (the household arm does not read the path draws), checked here on every key at 2, 20, 50, 200 and 1,000 paths. (e) batching the 10 phases of the year walk: estimated 4 to 5x on the remaining 26 s, a kernel and hook change with its own proof (suggestion added). 193c evaluates other groups at one path, which differs in the last digit from two or more here: not examined.
- Instruction friction: none (the brief's "named_specs.py" ran its own copy of the map call, so it was updated with the plan's).
- Verification: `tests/model/model_v3` (not converge, not split, no smoke): 464 passed; `test_sweeps.py` 8 passed; `tests/model/tools` 16, `tests/project` 40 passed; `check_agent_docs` and the move tripwire pass. Not run: `tests/model/gate`, website suites (nothing touched), the converge and split markers, an Actions run.
- Overview sections likely needing an update: the speed-up lines and the run-cost plan (the map is no longer a fixed 56 s); `architecture.md` 2.8 map note.
- Commit / branch: `brief/197-map-fixed-cost`; brief 197 merged, ready to retire (if the merge below succeeds).

