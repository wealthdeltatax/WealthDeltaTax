# Feasibility map: what fixes its cost (brief 197c)

**Result: adopted, byte-identical.** The map evaluates each grid point on 2 paths and repeats path 0 to `n2p`, instead of evaluating all `n2p`. The 27 points, every per-path array, F1, M2, M4a and the named schedules are bit-for-bit those of the full evaluation at `smoke`, `quick` and `final` size. Map time (same session, same machine, 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`): `quick` 51.6 s to 27.1 s (1.9x), `final` 248.4 s to 13.7 s (18.1x, 2 workers), `smoke` 36.0 s to 32.5 s (1.11x). The fixed cost that remains, about 26 s serial, is Python call overhead of the year loop; the one lever that would cut it again (batching the 10 phases) is estimated below and not built.

## 1. The profile (main e1145a4, rough size, 20 paths, 1 worker, cProfile; plan unit 46.3 s under the profiler, 33 s without)
- 27 grid points, 27 `core_run`, each 1.7 s under the profiler. `run_lines` is 43.2 s of the 45.8 s; the walk is 10 phases x 100 years = 1,000 `step_year` per point (27,000 in all, 34.3 s, 1.27 ms each).
- Inside the walk: `assess` 14.4 s, `arm.pre` 13.6 s (of which `_route_tax` 9.8 s), `household_step` 5.1 s, `arm.reconcile` 3.7 s, `arm.post` 3.0 s. `builtins.sum` is 5.9 s (1.25 million calls). The OF1 group's own work (`out_sweeps.per_path`) is 1.35 s, the burden `m2` 1.4 s: the group is 3%, the year loop is 94%.
- So the cost is the 27,000 year steps, and a step on 2 paths and on 20 paths takes nearly the same time.

## 2. What the cost depends on: the path count, then not
One point (the 14th), serial, `make_ev(..., only=('sweeps',))` on `n` paths (`model/studies/run-cost/map_path_count.py`):

| paths | 1 | 2 | 20 | 50 | 200 | 1,000 |
|---|---:|---:|---:|---:|---:|---:|
| seconds | 1.01 | 0.97 | 1.13 | 1.40 | 3.64 | 17.40 |

Below about 20 paths the walk is call-bound (about 1 s per point, 26 s for the map); at 1,000 paths (`final`'s `n2p`) it is array-bound, 17 s a point. 186c, 190c and the brief measured the first part (56 s at 20, 59 s at 50): "nearly path-independent" holds up to `quick`, not at `final`, where the plan job of run 46155421750 (181c) took 202 s on 4 vCPU, nearly all of it the map.
Bytes: the per-path P3, M2 and M4a have **one unique value** over all paths at every count (192c's finding, here for every key of OF1). Evaluated on 2, 20, 50, 200 or 1,000 paths the value is bit-identical (M2 `0x1.72b9d5d332cabp-2`); on **1 path it differs in the last digit** (`...332ca0p-2`), so 1 is not used. Different innovations (`eps`) change nothing.

## 3. The ideas, with the estimate first
| idea | estimate | result |
|---|---|---|
| (a) evaluate at fewer paths | `quick`: 27 points x (1.40 - 0.97) = 11 s of 52 s (1.9x seen); `final`: 27 x (17.4 - 1.0) = 440 s of 470 s serial | **adopted at 2 paths** (1 path is not bit-identical); measured 1.9x and 18.1x, byte-identical |
| (b) pool the points across workers | `pmap` already does it when `workers` > 1 (`run.py` passes `a.workers`; the plan job uses 4) | no change; after (a) the `final` map is about 27 s serial and 13.7 s on 2 workers |
| (c) share the year loop across points that differ only in unread fields | the loop reads all four grid fields: `ratio` through the base (`shaped`, `w_min`), `tau_0`, `tau_m`, `k_ln` through the rate function; `tau_0` has one value, so the 27 points differ in the 3 x 3 x 3 others | **nothing to share**, by reading `core_run`; not prototyped |
| (d) a coarser first pass for a rough run | 9 of 27 points saves at most two thirds of the 26 s, about 17 s, and S_low, S_central and S_high are chosen over all the feasible points, so they can change | not adopted: it changes the map points and possibly the named schedules (the brief's own rule). For the author if rough needs it |
| (e) found in the profile: the 10 phases of one walk batched into one book | the walk is call-bound: 10x the line count costs about +16% per step (0.97 s to 1.13 s, 2 to 20 paths), so one batched walk is about 0.1 to 0.12 s plus about 0.1 s that is not the walk: 0.2 to 0.25 s a point, 4 to 5x on the 26 s | not built: a change to `run_lines`, `step_death` (a mask per phase; two phases never die in the same year, since the phase offsets are 3, 6 ... 30 and G = 30) and the arm hook's per-phase state, so a byte-identity proof of its own. Level 1 and the tornado take the same walk. A brief |

## 4. The change
- `runner/sweeps.py` `map_ev(ev2, ev_full, n)`: evaluates a point on `ev2` (2 paths); if the two paths agree on every OF1 array (equal_nan) and `n` > 2, returns path 0 repeated `n` times (`np.repeat`, same dtype); otherwise `ev_full(spec)` on all `n`. The guard makes it safe for the legacy arm (its paths differ), where every point goes to `ev_full` at the cost of one 2-path evaluation (tested). The structural reason it holds for the household arm is 192c; the guard is a check of two paths, not a proof for all.
- `run.py` `plan_unit` uses it (`eps[:, :2]` for the 2-path evaluator); `named_specs.py` follows.
- Budgets: `sweeps.py` 198 of 280, `run.py` 212 of 215. Tests: `tests/model/model_v3/test_sweeps.py` (8: repeated arrays, nan, differing paths in the last bit and nan go to the full evaluator, n < 3, and the byte-equal map on both arms with the call counts).

## 5. The measurement (`results/192c-speedup/197c-evidence/proof_{smoke,quick,final}.json`, `model/studies/run-cost/map_paths_proof.py`)
Each size: the full map and the 2-path map in one session, `n2p` paths: 4,212 leaves (dtype, shape and bytes) compared, none differing; `choose` gives the same named schedules.

| size | n2p | workers | full | 2 paths | ratio | leaves differing | named schedules equal |
|---|---:|---:|---:|---:|---:|---:|---|
| smoke | 20 | 1 | 36.0 s | 32.5 s | 1.11 | 0 | yes |
| quick | 50 | 1 | 51.6 s | 27.1 s | 1.90 | 0 | yes |
| final | 1,000 | 2 | 248.4 s | 13.7 s | 18.07 | 0 | yes |

`named_specs.py` (16 feasible points, the named specs, F1, M2 and M4a of every feasible point) run on main and on the branch at the three sizes gives files equal to the byte (`197c-evidence/named_specs_{smoke,quick,final}.json`). End to end, the real plan unit (`run.py --size S --unit plan --workers 1`) on main and on the branch: `rough` 33.2 s to 28.0 s, `quick` 45.3 s to 28.8 s; the `body` of `plan.json` is equal in both. Suites: `tests/model/model_v3` (`-m "not converge and not split"`, `test_smoke.py` ignored, as the local script runs it): 464 passed, 8 deselected.

## 6. What it saves in a run
Mostly the `final` plan job, which every other job waits for: the job took 202 s (4 workers, 4 vCPU), nearly all the map; it should now be about 20 to 30 s with set-up (not measured on Actions), so about 2.5 min of the 64 min wall and about 760 of 43,054 job seconds (1.8%). A `quick` run saves 24 s of its map, a `rough` run 5 s. The large remaining costs are elsewhere (O1e, level 1).

## 7. Not examined, for the author
- One path differs in the last digit from two or more. 193c evaluates the groups other than `support` at one path; whether that last digit reaches any output was not looked at here.
- (e) above as a brief, if the call-bound year walk is the next target (it is the floor of the map, the tornado at small `n2p` and `quick`).
