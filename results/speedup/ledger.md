# Speed-up ledger

One row per merged speed-up lever (rules: `project/agents/reference/code/speedup.md`). Append-only: on a conflict take upstream and add your row again. Times are best-of-two wall seconds from `model/studies/run-cost/bench.py` unless the machine column says otherwise; `ratio` is after / before; `identical` is the result of `bench.py compare` (and the `quick` output file for the byte check).

| brief | lever | case | before | after | ratio | identical | machine |
|---|---|---|---:|---:|---:|---|---|
| 150c | none: the unoptimised baseline | eval_hh_20 (one household evaluation, 20 paths) | 8.9 s | 8.9 s | 1.00 | n/a | 2 cores, 150c session, CPU not recorded; 150c timing.py, not bench.py |
| 150c | none: the unoptimised baseline | eval_leg_20 | 2.9 s | 2.9 s | 1.00 | n/a | as above |
| 150c | none: the unoptimised baseline | tornado_1sched_20 (11 evaluations, serial) | 74.4 s | 74.4 s | 1.00 | n/a | as above (speedup.py) |
| 150c | workers = 2 | tornado_1sched_20 | 74.4 s | 42.4 s | 0.57 | yes (to the last digit) | as above (speedup.py) |
| 150c | none: the unoptimised baseline | level1_1sched_1000 (household) | 74 s | 74 s | 1.00 | n/a | as above |
| 150c | none: the unoptimised baseline | root_1_20 (O1e root, bracket check only, 2 evaluations) | 16.4 s | 16.4 s | 1.00 | n/a | as above |
| 154c | level 1 through `pmap` (units of chunk x schedule), `--workers` | level1_3sched_1000 (household, workers 1 to 2) | 327 s | 217 s | 1.51 | yes at workers 1, 2, 3 (test); `quick` at workers 1 byte-equal to main; smoke equal except the recorded `workers` field | 2 cores, 8 GB, `NPY_DISABLE_CPU_FEATURES=X86_V4`; not bench.py; `quick` serial 2,319 s to 2,412 s (unit path about 4% dearer) |
| 180c | numba-compiled `household_step` and `apply_payment` (spike, off by default, not adopted) | eval_hh_20 (household, 20 paths) | 9.35 s | 8.08 s | 0.86 | yes (hash equal; one evaluation at 200 paths 26.0 s to 22.2 s, also equal) | Xeon 2.30 GHz, 2 cores, 8 GB, numpy 2.5.3, numba 0.68.1, `NPY_DISABLE_CPU_FEATURES=X86_V4`; ab harness, not bench.py; see kernel-spike.md |
| 186c | feasibility map runs only the OF1 group (`evaluate(only=)`) | whole quick map (50 paths, household, workers 1) | 328.7 s | 61.5 s | 0.19 | yes (map points and OF1 byte-equal; test on both arms; `quick` output equal but for `run_date`, see the brief) | 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, `map_only.py`, best of 1 |
| 207c | none: the capped fund behind `design=` (off by default); the fund walk alone | `fund()` against `capped_fund()`, T = 100, P = 1000, one call | 38.7 ms | 8.6 ms | 0.22 | n/a (a different walk); off path unchanged: `rough` household run byte-equal to main but for `inputs_sha256` | 2 cores, 207c session, CPU not recorded; ad hoc timer, best of 3, not bench.py |
| 213c | none: the waterfall fund behind `waterfall=` (off by default); the fund walk alone | `fund()` / `capped_fund()` / `waterfall_fund()` / with a stub hook, T = 100, P = 1000, one call | 36.9 ms | 30.5 ms (11.8 capped; 21.5 with the hook) | 0.83 | n/a (a different walk); off path unchanged: `rough` household run byte-equal to main but for `inputs_sha256` | 2 cores, 213c session, CPU not recorded; ad hoc timer, best of 3, not bench.py |

## Actions timing, brief 177c (hosted 4-core runner, 15 GB, `--workers 4`, `NPY_DISABLE_CPU_FEATURES=X86_V4`, branch `brief/177-quick-budget`, never `--final`)

| run id | CPU | `quick` wall | eval_hh_20 | eval_leg_20 | root_1_20 |
|---|---|---:|---:|---:|---:|
| 46065482351 | Intel Xeon 6975P-C | 975 s | 9.90 s | 2.31 s | 19.60 s |
| 46065485244 | AMD EPYC 9V74 | 954 s | 11.66 s | 2.67 s | 23.31 s |
| 46065488130 | AMD EPYC 7763 | 1335 s | 17.97 s | 4.10 s | 35.95 s |

Median 975 s; slowest 1335 s. Budget `QUICK_BUDGET_S` = 1670 s (slowest plus 25%; the brief's rule, median plus 25%, gives 1219 s, which the EPYC 7763 run would fail). All three are over the author's target of 10 minutes (600 s) by 1.6 to 2.2 times. The Xeon 8573C named in the brief did not come up in these three runs.
| 178c | `--parts level1,map` (skips the tornado and O1e) | quick, five points, workers 1 (`quick_headlines`; bench.py not merged, wall time of `run.main`) | about 2,350 s (full `quick`, 151c/154c session figure, not re-timed) | 1,875 s | 1.25 | yes: default smoke byte-identical (`cmp`); every id a partial smoke ran equals the full smoke's | 2 cores, 8 GB, `NPY_DISABLE_CPU_FEATURES=X86_V4`; target 3 to 5 min not met; Actions figure is the author's |

## Profile after 154c, brief 179c (measurement; no lever)

| brief | lever | case | before | after | ratio | identical | machine |
|---|---|---|---:|---:|---:|---|---|
| 179c | none: re-profile | `quick` serial, split by part | 1,942 s (level 1 1,465, tornado 352, map 59, roots 61) | 1,942 s | 1.00 | n/a | 2 cores, 8 GB, X86_V4, one run, not bench.py |
| 179c | workers 0 (2 cores) | `quick` | 1,942 s | 1,210 s | 0.62 | not checked (measurement only) | as above |

Level 1 is array-bound (9% fixed time, 1.4x the floor at 1,000 paths); tornado, map and roots are call-bound (3.5 to 4.1x the floor). See `profile-after-154c.md`.

| 189c | `asum` (left-to-right add) instead of `builtins.sum` at 12 sites (tried, reverted, not adopted) | `core_run` 1,000 paths; full evaluation 1,000 paths | 14.9 s; 91.4 s | 17.0 s; 96.2 s | 1.14; 1.05 | yes at `eval_hh_20` and `eval_leg_20` (hash equal); not run further | 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, `scale` best of 2; within the machine's 5 to 10% spread, so no gain seen; see array-passes-189c.md |
| 189c | `_div` by `np.divide(where=)` (micro-test only, not applied) | one call, 280 and 14,000 elements | 2.9 us; 64 us | 2.3 us; 71 us | 0.78; 1.11 | yes (bytes) | micro-test, `array_pass_micro.py` |
| 152c | one year loop for the household arm (`burden.Tap` fed by `revenue.run_lines`) | one `core_run` plus headlines, household, 1,000 paths, 2 cores, best of 2 | 18.25 s | 11.0 s | 0.60 | tolerance rule (author): byte-equal on 25 of 27 grid schedules, 1e-7 of the net scale on 2; `quick`: 41 of 45 outputs byte-equal, O2 1 value (3.5e-4), O2b 7 (6.9e-2), O2c 6 (1.1e-2), O2d 6 (4.4e-3); legacy arm byte-equal | 20 paths 1.97 to 1.14 s; 200 paths 4.97 to 2.79 s |

| 190c | new size `rough` (20 paths, central point, level 1 + map) | one rough run, household arm | quick central point, same parts: 280 s (2 cores) | 52 s (2 cores); 96 s serial | 0.19 (2 cores) | named values bit-identical to quick's (9 of 9; also across seeds and 20 against 200 paths) | 2 cores, 8 GB, X86_V4, one run each, not bench.py; hosted runner not measured; `190c-rough/rough-study.md` |
| 191c | a spec two named schedules share (S_low = S_central) is computed once in level 1, the tornado and the roots (`pool.reps`) | `quick` (five points, household, workers 1; wall time of `run.main`, not bench.py) | 2,056 s | 1,380 s | 0.67 | yes: `quick` and smoke `outputs.json` byte-equal, run date fixed (`cmp`); split-run tests green | 2 cores, 8 GB, `NPY_DISABLE_CPU_FEATURES=X86_V4`; workers 2 not measurable here (OOM at 1,000 paths); hosted runner (4 cores, 15 GB, workers 4, `quick`, same CPU model): EPYC 7763 1,058 s and 1,065 s before, 751 s after (0.71); EPYC 9V74 1,017 s before, 577 s after (0.57); see the brief |
| 181c | none: the final-size baseline (split run, 4 vCPU hosted runners, 2 workers per point unit) | one point, level 1 and tornado, 10,000 paths | 4,730 s (150c projection, 1 process) | 1,431 to 1,935 s (mean 1,662) | 0.35 | n/a (baseline; merged sha256 564392c1...) | ubuntu-latest 4 vCPU, EPYC 7763/9V45/9V74, Xeon 6975P-C/8573C, `X86_V4` off; run 46155421750 |
| 181c | none: the final-size baseline | O1e, 603 roots, 200 draws of 1,000 paths, 24 batches of 25 draws plus the point roots | 230,000 s (150c central projection) | 34,228 s of job time | 0.15 | n/a | as above |
| 181c | none: the final-size baseline | whole run, 32 jobs | 64 h central (150c) | 43,054 s of job time; 64 min wall | 0.19 in work; 0.017 in wall | n/a | as above |

| 193c | level 1 runs `support` at n paths and every other group at one path (household arm, no path switch on) | `quick` level 1 + map, serial, 2 cores | 662 s | 385 s | 0.58 | yes (all 9,179 output leaves byte-equal; smoke 12,534 leaves byte-equal; only the new `level1_paths` record field differs) | 2 cores, X86_V4, one run each |
| 193c | same | `quick` full, 4 workers, hosted EPYC 9V74 (runs 46193597810, 46193611571) | 349 s | 268 s | 0.77 | yes | `speed` job; QUICK_BUDGET_S 1,670 to 1,589 s |
| 194c | cost, not a speed-up: S_central is the median feasible point, so the three named specs are distinct and 191c's dedupe finds nothing | `quick`, five points, workers 1 (wall time of `run.main`, this machine) | 824 s (main `6fbce5a`, S_low = S_central, deduped) | 1,181 s | 1.43 | no, by design: only S_central cells change (199 cells in 26 ids), S_low and S_high cells and 15 ids are byte-equal | 2 cores, 8 GB; the saving 191c gave (about a third) is spent; hosted runs landed on different CPUs and are not a pair (434 s EPYC 9V74 main, 644 s EPYC 7763 branch) |

| 199c | none: cost of the numerics pin (`X86_V4`) on an AVX512 chip, measurement only | `bench.py` default cases, serial, best of 2 | AVX512 on: 76.5 s (eval_hh_20 7.87, eval_leg_20 2.82, root_1_20 13.62) | pin: 72.7 s (7.19, 2.89, 13.68) | 0.95 | no, by design: the pin moves the digest for 2 of 3 cases | Xeon (AVX512) 2.10 GHz, 2 cores, numpy 2.5.3, one run each; Actions chips not measured; see `199c-runners.md` |
| 197c | map evaluated on 2 paths, path 0 repeated to `n2p` (`sweeps.map_ev`) | feasibility map, 27 points, `quick` (50 paths), 1 worker | 51.6 s | 27.1 s | 1.90 | yes (4,212 leaves bytes; named schedules equal) | 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, same session; 197c `map_paths_proof.py` |
| 197c | as above | feasibility map, `final` (1,000 paths), 2 workers | 248.4 s | 13.7 s | 18.07 | yes (as above) | as above |
| 197c | as above | feasibility map, `smoke` (20 paths), 1 worker | 36.0 s | 32.5 s | 1.11 | yes (as above) | as above |
| 195c | O1e roots evaluate the short window of M1 over the first 30 years of the walk (`runner.short_m1`), not all 100 | one root, S_low, draw 0, 1,000 paths, 13 evaluations, this machine | 145.4 s | 41.1 s | 3.54 | yes (same root; 168 of 168 and 18 of 18 per-path M1 identical; `quick` O1e outputs.json byte-equal) | 2 cores, X86_V4, one run each, suite running alongside both; projected final-size job seconds 34,228 to about 9,500 for O1e, not measured on hosted runners |
| 198c | the tornado reuses the central evaluation for the return rows when the arm does not read the market paths (`same=`) | one schedule's tornado, household, 1,000 paths, 2 cores | 138.1 s | 59.8 s | 0.43 | yes (rows byte-identical; `quick` output equal but for `run_date`, see the brief) | 50 paths 16.6 to 8.0 s |
| 203c | all merged speed-ups together (152c, 193c, 194c, 195c, 197c, 198c) | full split run, final size, Actions run 46250340949 (4 vCPU hosted, five CPU models) | 64 min wall, 43,054 job s (181c) | 12 min 25 s wall, 6,986 job s | 5.2 wall, 6.2 job seconds | yes: 0 of 12,503 leaf values differ from the 194c final-size run | the first run with the 194c rule on main; point units (361 to 671 s) are now the critical path; the 181c figures were under the old S_central rule |
| 200c | the 10 death phases walk as one book (`run_lines` batched, phase axis in the line axis; on up to 150 paths, `WDT_PHASE_BATCH`) | feasibility map, 27 points, 2 paths, 1 worker | 36.4 s | 5.75 s | 0.16 | yes (27 of 27 `of1` hashes) | 2 cores, `NPY_DISABLE_CPU_FEATURES=X86_V4`, same session, serial |
| 200c | as above | eval_hh_20 | 10.2 s | 3.7 s | 0.37 | yes (hash `059139aee5e6`) | as above; 10.0 to 5.0 s in a second session |
| 200c | as above | tornado_1sched_20 | 95.2 s | 45.9 s | 0.48 | yes (`dc69de505513`) | as above |
| 200c | as above | one household `core_run`, 20 / 50 / 200 / 1,000 paths | 1.70 / 1.85 / 3.26 / 13.08 s | 0.42 / 0.69 / 3.20 / 18.42 s | 0.25 / 0.37 / 0.98 / 1.41 | yes (see report) | as above; above 150 paths the phase loop is kept |
| 200c | as above | `quick` (level 1 + map, `quick_headlines`) | 884.9 s | 770.2 s | 0.87 | yes (`c1ba1953f6c8`) | as above; level 1 runs 1,000 paths, unbatched |
| 212c | none: check that the full run after 200c reproduces the baseline | full split run, final size, Actions run 46291247976 (4 vCPU hosted) against run 46250340949 | 12 min 25 s wall, 6,986 job s (203c) | 10 min 57 s wall, 6,560 job s | 0.88 wall, 0.94 job s | yes: merged files byte-equal (sha256 3ccd3955) | different CPU draws, not a paired timing; the batched walk reaches only evaluations of up to 150 paths; see `results/final-run/2026-11-29-run3/` |
| 208c | replacement rule behind `repl=` (default off), the hook of 213c's waterfall; `after()` gets S* and L* | waterfall walk, T = 100, P = 1,000, best of 3 | 15.8 ms (no hook) | 85.2 ms (replacement hook) | 5.4 | switch off: yes (outputs hash `18a9b448a123`, legacy arm, equal to main) | the off path is the same code path (`NoHook`); no run timed, the runner does not pass `repl` (216c); household arm not run |
