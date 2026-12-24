# The ten death phases as one walk (brief 200c)

**Verdict: adopted, on by default up to 150 paths; every output is bit for bit the same.** One `core_run` on the household arm costs 0.19 s on 2 paths (was 1.42), 0.42 s on 20 (was 1.70), 0.69 s on 50 (was 1.85). It stops paying near 100 paths and is slower at 1,000 (0.71x), so `run_lines` uses the phase loop above 150 paths. The 2x line (176c) is passed on every call-bound part. `quick` as a whole gains 1.15x, because its level 1 runs 1,000 paths, which is array-bound (section 4).
Machine: Intel Xeon (AVX512), 2 cores, numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`, branch from main. Times are paired runs in one session, serial; this machine's clock drifts by about 30% between sessions (`eval_hh_20` before: 10.2 s and 10.0 s; after: 3.7 s and 5.0 s in two sessions), so read the ratios, not the seconds.

## 1. What the walk did, and what was in the way
`run_lines` looped `for i in range(n_phase)`, one `K.Book` of `P * L` lines per phase, so a run was 10 phases x 100 years = 1,000 `step_year` calls. Per-phase state: the Book, the household hook (`_start` rebuilds it for each new Book), `book.ledger`, the death years `ph_i = ceil((i + 1) G / n_phase)`, and the burden tap (`Tap.year(i, ...)`). Places that loop over phases: `run_lines`, the tap, `burden.line_flows` (the legacy arm's own second walk, left as it was: the legacy arm is not the call-bound case and `line_flows` is not in the brief's walk).
198c (the tornado) batches along the **path** axis (11 evaluations stacked); this brief folds the **phase** axis. They do not overlap. 198c found 2.2x at 50 paths and none at 1,000, the same array-bound limit as here.

## 2. Design (`revenue._walk_batched`, `revenue._block`)
- One `Book` of `V * P * L` lines (V = `n_phase`). The hook is started once on it, so its per-line state (`q`, `PL`, `PK`, `rcv`, `inc`, `mix`, `ledger`) is V times as long. Per year the step runs once on every line; growth, thresholds and the index are tiled V times.
- **Death** (every `G` years per phase, never two phases in one year) and the **horizon's settlement** run on the dying phase's block alone: the block is cut out of the Book and the hook (every length-`N` array copied), `step_death`, `reconcile` and `settle` run on that block, and the result is written back into new arrays. No other phase sees it. This is what makes a mask unnecessary, and it costs 31 block runs per `core_run`, not 1,000.
- **Sums**: the year's per-phase sums are the same row sums as before (`(w * x.reshape(V, P, L)).sum(axis=2)`), added in phase order with `np.add.accumulate`, so the phase order of `out += agg` is kept.
- The tap files all phases at once (`Tap.batched`, `year(None, ...)`, death flows added on their block). After the walk the hook is left holding the last phase's state, as the loop left it (`class_paths`, `lien`, the market hook's `mk`).
- Switch: `run_lines(batch=None)`: `WDT_PHASE_BATCH=1` or `0` forces it, otherwise on when `P <= BATCH_PATHS` (150).
- Two things the proof found: (a) an in-place write-back let a stale copy of one array clobber another that the hook holds twice (map points 15 and 24 failed `I1`): write-back now makes new arrays; (b) the flow-switch hook (`flow_switches`, `gdp_paths`) checked `book.n == P * L`, now a multiple (tiled).

## 3. Identity (bytes), batched against the phase loop
| what | result |
|---|---|
| the 27 map points, 2 paths (hash of each point's `of1` per-path arrays) | **27 of 27 identical** (final code) |
| `eval_hh_20` (household, 20 paths) | identical, hash `059139aee5e6` |
| `tornado_1sched_20` (one schedule, 11 evaluations) | identical, `dc69de505513` |
| `level1_1sched_1000` (batch forced on) | identical, `24fb454c459a` |
| `quick --parts level1,map` (`bench.py quick_headlines`, default policy against `WDT_PHASE_BATCH=0`) | identical, `c1ba1953f6c8` |
| legacy arm through `run_lines` (`core_run(full=True)`, 20 paths) | all 109 arrays of the result byte-equal (the hash of the whole object is not stable: it holds a lambda's address) |
| `tests/model/model_v3/test_phase_batch.py` (three shapes, with and without market paths; the run, the tap's flows, the ledger, the hook's final state) | passes |
Both arms: the household arm on every line above; the legacy arm walks the years in `line_flows`, which is not changed, and in `run_lines` (`full=True`), shown above. No byte differs, so the 171c tolerance rule is not needed.

## 4. Time (one household `core_run`, `full=True`, best of 1, same session, serial)
| paths | phase loop | batched | ratio |
|---:|---:|---:|---:|
| 2 | 1.42 s | 0.19 s | 0.13 (7.5x) |
| 20 | 1.70 | 0.42 | 0.25 (4.0x) |
| 50 | 1.85 | 0.69 | 0.37 (2.7x) |
| 100 | 2.22 | 1.72 | 0.77 |
| 140 | 2.54 | 1.90 | 0.75 |
| 200 | 3.26 | 3.20 | 0.98 |
| 1,000 | 13.08 | 18.42 | 1.41 (0.71x) |
Why it stops: the arrays are `10 P L` long (14,000 lines at 100 paths, 140,000 at 1,000), past the cache, and each block cut, write-back and per-phase sum copies them. The phase loop's arrays are one tenth of that. So the batched walk is a gain while the walk is call-bound (below about 100 paths) and a loss when it is array-bound.

Where it pays, the household arm:
| part | before | after | ratio | note |
|---|---:|---:|---:|---|
| feasibility map, 27 points on 2 paths (`map_ev`, 197c) | 36.4 s | 5.75 s | 0.16 (6.3x) | per point 1.35 s to 0.21 s (197c estimated 0.2 to 0.25 s) |
| `eval_hh_20` | 10.2 s | 3.7 s | 0.37 (2.7x) | 10.0 to 5.0 s (2.0x) in a second session; includes the output groups |
| one schedule's tornado, 20 paths | 95.2 s | 45.9 s | 0.48 (2.1x) | 11 evaluations |
| level 1, 1 schedule, 1,000 paths | 47.7 s | unchanged | 1.00 | policy: phase loop above 150 paths (forced on: 58 to 65 s) |
| **`quick` (level 1 + map)** | **884.9 s** | **770.2 s** | **0.87 (1.15x)** | level 1 at 1,000 paths dominates; the map's share falls from about 56 s to about 9 s |
| `rough` (190c: 20 paths, map and level 1 about 56 s and 36 s) | | about 9 s and 9 s | about 4x | estimated from the 20-path ratio (4.0x); not run end to end |
| final-size plan unit (map on 2 paths) | | the map's 6.3x | | the 1,000-path parts (points, level 1) are unchanged |

## 5. The 2x line (176c)
Call-bound parts: map 6.3x, 20 paths 4.0x, tornado 2.1x, `eval_hh_20` 2.0 to 2.7x. All at or above 2x, so the work is not stopped. Array-bound parts (level 1, the final-size points, 1,000 paths): no gain, left on the phase loop. The remaining lever for `quick` and `final` is the array-bound loop itself (a compiled kernel was found to give 1.1x, 180c).

## 6. Budgets and files
`revenue.py` 303 to 459 lines (budget 520); `burden.py` 360 (budget 430); `flow_switches.py` +2. Unit list and file layout unchanged.
Tests adapted, because they count phases through spies: `test_household_tax.py`, `test_ledger.py` (`batch=False`: they check the loop's per-phase `_pay` calls and Books), `test_arm_switch.py` (one forces `WDT_PHASE_BATCH=0`, one counts years of the one walk). They say so in a comment; the batched walk is proved by `test_phase_batch.py`.

## 7. What I did not do
- `burden.line_flows` (legacy arm's second walk) is not batched.
- The O1e short-window walk (195c): it goes through `core_run` and `run_lines`, so it takes the batched walk with the same default; its tests (`test_short_m1.py`) pass. Its output is unchanged, but I did not time it.
- `quick` and `rough` were not run end to end on Actions (no dispatch from this session): `quick` was measured here; the Actions gain scales with the same ratio.
