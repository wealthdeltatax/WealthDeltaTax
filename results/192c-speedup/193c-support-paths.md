# Level 1: the support group at n paths, every other group at one path (brief 193c)

**Change (option B, author ruling 2026-11-28).** `runner.level1` runs each (chunk, schedule) unit as two evaluations while no switch reads the return paths: `evaluate(only=<every group but support>)` on the chunk's first path, repeated over the chunk's paths (`tile`), and `evaluate(only=('support',))` on all n paths. `one_path_ok(arm)` is true only for the household arm with `paths`, `fund_return` market and `gdp_paths` all off; with any switch on, or the legacy arm, every group keeps n paths (test `test_a_run_with_market_paths_on_keeps_n_paths_for_every_group`). Ids, unit list, file layout unchanged; the arm label gains `level1_paths = {support: n, others: 1 or n}`; `run.paths` is the support group's count. `architecture.md` section 3 amended (N1 may be lowered for groups that are scenario constants, never for `support`), `runner.py` budget 368 to 382 (block totals 6,773 to 6,787). Not touched: tornado, level 2 and the map (their path counts are 192c's other questions).

## Identity (2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, seed 20261118, before-files made on main `6fbce5a`)
| check | result |
|---|---|
| smoke, whole outputs file (12,534 leaves) | **byte-identical**; the only difference is the new `run.arm.level1_paths` field (2 leaves) |
| `quick` level 1 + map, 5 points (`--parts level1,map`, 9,179 leaves) | **byte-identical**: max absolute difference 0; the same two record leaves differ |
| O7, OD1, OW2 | byte-equal to the before-files (they are among the identical leaves) and, in `test_support_paths`, byte-equal at 6 paths, 2 chunks, 2 schedules |
| other ids (unit test, 6 paths) | within 1e-9 absolute, and equal in shape; the 192c last-bit differences did not appear in the two real files |
| split-run proof (`test_split_proof.py -m split`, 4 tests) | passed: the merge equals the unsplit run, byte for byte |
| `fast` (`pytest tests/model/model_v3 -m "not converge and not split"`, 456 tests) | 454 passed on the first run; the two failures were `test_pool` stub contexts with no `arm` (fixed: `getattr(ctx, 'arm', None)`); then green |

Nothing needed regenerating: no output value moved, so the author-accepted 1e-9 tolerance was not used. The 171c count rule is untouched.

## Time
| case | before | after | ratio |
|---|---:|---:|---:|
| `quick` level 1 + map, serial, this machine (one run each) | 662 s | 385 s | 0.58 (1.72x) |
| smoke, serial | 110 s | 108 s | 0.98 (N1 is 50 and the tornado and O1e dominate) |
| `quick` full, 4 workers, hosted runner, EPYC 9V74 (the same CPU, within minutes: runs 46193597810 and 46193611571) | 349 s | 268 s | 0.77 (-81 s) |

Other hosted runs, not a pair (different CPUs): main 434 s (EPYC 9V74, run 46189960198) and 644 s (EPYC 7763, run 46189941487); the branch 178 s (EPYC 9V45, run 46193062622). The hosted figure is the full `quick`, so the tornado and O1e (unchanged) dilute the level 1 gain; level 1 itself falls to 0.58 here.

`QUICK_BUDGET_S` lowered by the saving, 1,670 to **1,589 s** (never raised). It is still about 2.5 times the slowest recent real time (644 s), so a 2x slowdown would pass; tightening it is the author's call (177c's rule, slowest plus 25%, now gives about 800 s).

## Final-run effect (estimated, 2 cores, from the unit times of 192c: support 31.6 s plus the one-path groups about 5 s per 1,000-path unit, against about 62 s)
Level 1 serial at final size (30 units per point, 5 points): about 1.5 h, against about 2.6 h before. The other final parts are unchanged.
