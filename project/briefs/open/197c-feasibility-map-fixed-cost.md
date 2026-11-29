# 197: Feasibility map: the 56 s floor

- **Status:** ready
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
