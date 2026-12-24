# O1e draw units: where the job seconds go, and the cheapest cut (brief 195c)

Machine: 2 cores, 8 GB, numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`, main `e1145a4`. Evidence: `results/195c-evidence/`; scripts `model/studies/run-cost/o1e_short.py` (identity and timing) and `o1e_noise.py` (root noise).

## Verdict
**Adopted: lever (e), found in the profile, 3.5x to 3.9x on an O1e root and byte-identical.** The O1e evaluation is data-bound, not call-bound, so the brief's (c) is worth at most 3% and (b) at most the same. (a) is a noise question for the author and is not needed.

## 1. Profile of one O1e evaluation (S_low, 1,000 paths, `heads=True`)
| paths | seconds per evaluation |
|---:|---:|
| 100 | 1.5 to 1.9 |
| 250 | 2.7 to 2.95 |
| 500 | 5.3 to 5.6 |
| 1,000 | 11 to 12 |

That is about 11.8 ms per path plus about 0.36 s that does not depend on the paths: **3% at 1,000 paths**. cProfile of one evaluation (9.9 s): `core_run` 8.7 s (`step_year` 6.9 s over 1,000 calls, `assess` 3.1 s, `_route_tax` 2.2 s, `arm.pre` 2.4 s) and `headlines` 1.19 s, of which `burden.m2` 1.13 s, which O1e does not read. A root is 13 evaluations (measured: 13 at tol 1e-2).

## 2. The three levers
| lever | estimate from the profile | verdict |
|---|---|---|
| (c) the 200 draws of a batch into the line axis | the per-call part is the 3% fixed cost; the rest scales with paths, so a wider axis saves at most that | **about 3% at most, dismissed** |
| (b) work shared by the 13 evaluations of a root | what does not depend on the paths is the same 3%; the rest follows the return path, which moves with the mean the bisection changes (153c: fewer evaluations is not the lever either) | **about 3% at most, dismissed** |
| (a) fewer paths per draw | time is linear in paths: 250 paths is about 4.5x. It changes the sampling noise of the range, an output | **needs the author's ruling; not taken** (section 3) |
| (e) the walk cut to the short window (not in the brief) | the short window of a path is the years fill+1 to fill+10; fill is 4 to 11, so the window ends by year 21 of 100. The walk is forward-causal, so 30 years give the same M1 | **adopted: 3.5x to 3.9x** |

## 3. Lever (a): noise of the root against paths (S_low, independent innovation blocks, 6 replicates each)
| draw | 100 paths | 250 | 500 | 1,000 |
|---|---|---|---|---|
| 0 | mean 14.21, sd 0.37, 2 of 6 no root | 14.52, 0.30 | 14.34, 0.39 | 14.56, 0.26 |
| 60 | 0.89, 0.82, 2 no root | 0.11, 0.16, 4 no root | 0.33, 0.22, 1 no root | 0.35, 0.20, 1 no root |
| 120 | 13.87, 0.46 | 13.58, 0.44 | 13.43, 0.26 | 13.39, 0.32 |

The sd of a root does not fall much from 250 to 1,000 paths here (0.3 against 0.2 to 0.3, six replicates each, so the ratio is uncertain), but the share of draws with no sign change on 0 to 15 rises as paths fall (draw 60), and the means drift by up to 0.4 between 250 and 1,000 paths on draws 0 and 120. A range built from 250-path roots would differ from the 1,000-path range by about that much and have more draws dropped. That is an output change; I did not take it. The truncation makes it unnecessary.

## 4. The cut walk (e)
`runner.short_m1` runs `core_run` on the first Y rows of the paths and the per-path GDP growth, Y = 30; if any path has not filled or its window ends after Y it tries 60, then 100. It returns the short-window M1 of `evaluate(..., heads=True)`. `make_ev(..., m1=True)` returns `{'M1': {'short': ...}}` only, which is all `breakeven_return` reads. `run.o1e_unit` builds its evaluator with `m1=True`; the tornado and the map evaluators are unchanged. The household arm with `gdp_paths` off only: the legacy arm and a per-path GDP switch take the full evaluation, whole.

**Proof (written before measuring):** `core_run` walks the years forward; a year's M1 uses the inputs of that year and earlier; so rows 1..Y of M1 are the same whether the walk runs to Y or to 100, and the window of a path ends at fill+10 <= Y. The check is empirical, not a proof of causality of the code: bit equality against the full evaluator.

| check | result |
|---|---|
| 250 paths, 3 schedules, 8 draws, 7 means (168 cases, `identity-250.json`) | **168 of 168 bit-identical**, Y = 30 every time; 518.8 s full against 144.3 s cut (3.6x) |
| 1,000 paths, 3 schedules, 2 draws, 3 means (18 cases, `identity-1000.json`) | **18 of 18 bit-identical**, Y = 30; 203.8 s against 52.6 s (3.9x) |
| forced escalation and fallbacks (`test_short_m1.py`, 7 tests) | steps (3,), (15, 40), (30, 60) all equal the full result; `gdp_paths` on and the legacy arm go to the full evaluation |
| one root, S_low, draw 0, 1,000 paths, 13 evaluations | root 14.454345703125 in both; **145.4 s before, 41.1 s after, 3.54x** (both while the test suite ran on the same two cores) |
| `quick` size, 250 paths, 3 draws, parts map and o1e, same run date | `outputs.json` **byte-identical** (sha256 5a51c705...), 5 points |

Escalation beyond 30 never occurred in the identity runs (the reserve fills by year 11 on every spec tried). The 100-path study with `weak` and `none` specs (a reserve that fills late or never) was meant to exercise it; it crashed on the invalid `none` spec before writing, I fixed the spec and did not repeat the run. So the escalation is exercised by the forced-escalation unit test only, not on model data.

## 5. Final-size projection
The first final-size run: O1e draw units 34,228 of 43,054 job seconds. At 3.5x to 3.9x: **about 8,800 to 9,800 job seconds, the total about 17,600 to 18,600** (about 2.3x). Caveats: (1) the 34,228 comes from the old rule in which S_low = S_central; since 194c only S_low has roots at the first point at final size, so the real O1e cost is lower and so is the absolute saving, and the factor holds; (2) the factor on the hosted runners is not measured; (3) the other 8,826 s (level 1, map, tornado) are untouched.

## 6. Not done
- A hosted `final-size` run of the split units after the change (about 36 min wall); the factor is measured on this machine only.
- The unit list is unchanged; the root tolerance, the 200 draws and the compiled kernel are untouched.
