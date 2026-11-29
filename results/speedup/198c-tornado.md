# 198c: Tornado, fewer calls in the call-bound loop

Status: blocks 1 and 2 (per-input table, estimates), 2026-11-29. Brief: `project/briefs/open/198c-tornado-call-count.md`. Timings: 2 cores, household arm, `NPY_DISABLE_CPU_FEATURES=X86_V4`, best of 2 (scripts in the session scratchpad: `prof198.py`, `scale198.py`).

## 1. What the tornado runs and what each input changes
`S.tornado` runs, per distinct schedule, 1 + 2 x |`R.reads(ctx)`| = **11 heads-only evaluations** (central, then low and high of each input read). `reads` is five ids: three return-generator rows, two base-shaping rows. Every evaluation is one `core_run` (`ev(spec, over)` -> `evaluate(heads=True)`); at 50 paths one is 1.3 to 1.7 s, of which `step_year` is 76% (1,000 calls, about 860,000 Python function calls per evaluation).

| input | what it changes | reaches |
|---|---|---|
| I-D1a (return mean), I-D1b (sd), I-D1b2 (phi) | the return paths `g` (`paths(eps, mean, sd, phi)`); the base, rate, arm and lambdas are central | every year of the loop, through `g` |
| I-D4a (wealth scale), I-D5a (loss at launch) | `shaped()`: a per-line factor k on `b.wealth`, `b.wealth_bn` and `b.V0`; `w_min`, weights, labels and adults are unchanged; `g` is central | every year of the loop, through the lines' starting values |

Both kinds change the whole loop, so **(b) caching a part the input does not touch finds nothing to cache in the loop** (what is shared, `rate`, `ar.build`, `revenue` set-up, is under 0.3 s of 1.3 s). **(c) a lighter evaluation for tail-only inputs has no candidate:** no input read is a tail-only input (the incidence shares that would be, `patched`, are already not run).

## 2. Estimates for (a): batch the evaluations along the path axis
The kernel is flat over `n = P x L` lines and every path is independent (the ledger and the aggregates reshape to `(P, L)`), so the 11 evaluations (same `eps`, the common random numbers) can be stacked as 11 blocks of P paths: the six return variants only need a different `g` block; the four base variants need per-block starting wealth and V0 (a (V, L) array instead of `np.tile(v, P)` in `run_lines`, `arm.build` and `Tap`), since only those two arrays differ.

Cost of one evaluation by path count (heads, household, one schedule):

| paths | seconds |
|---:|---:|
| 50 | 1.32 |
| 100 | 2.13 |
| 350 | 4.58 |
| 550 | 6.62 |
| 1,000 | 12.16 |
| 2,200 | 27.34 |

A fixed cost of about 0.85 s per evaluation (the call overhead) plus about 0.0095 to 0.0127 s per path (array work, rising with array size).

| size (tornado paths) | now: 11 evaluations | stacked: one evaluation at 11 x P | saving |
|---|---:|---:|---:|
| quick, 50 | 14.5 s | about 6.6 s (the measured 550-path point) | **2.2x** |
| final, 1,000 | 133.8 s | about 139 s (extrapolated from 1,000 to 2,200 paths; larger arrays are slower per path) | **none (1.0x)** |

Return variants only (stack 7, leave the base variants separate): quick 4 x 1.32 + 4.58 = 9.9 s, **1.5x**; final: about the same as now.

So the call-count saving exists and is large only where the loop is call-bound (quick, 50 paths: the tornado is 352 of 1,942 s, 18%; stacking would take about 190 s off, about 10% of a quick run). At the final size (1,000 paths per evaluation) the loop is array-bound, as 179c found for level 1 (1.4x the floor), and stacking saves nothing.

Calls: the loop's 860,000 Python calls per evaluation become 860,000 per stack: from 9.5 million to 0.86 million per schedule at the cost of arrays 11 times as wide.

## 3. What was found instead: the return rows are not read by this arm
Checking what `ev(spec, {I-D1a: low})` returns in the household arm the run uses (`paths`, `fund_return` and `gdp_paths` off) gave the central result to the last byte, for all three return rows, low and high (`same198.py`: one hash for the central and the six). The household hook grows its classes by the scenario rates and takes the market paths `g` only under `paths` (mu), `fund_return` market and `gdp_paths`; the kernel's own use of `g` is bypassed by the hook. So **6 of the 11 evaluations per schedule return the central result.** (a) stacking is not needed, and it would have saved nothing at the final size.

The change: `S.tornado(..., same=ids)`: ids of `read` whose evaluation is the central one are not run and take the central result (swings against central are then exactly the old ones, 0.0 or nan alike). `run.py` passes `same = the return rows` when `flow_switches.reads_paths(arm)` is false (legacy arm: true; household: true under `paths`, `fund_return` market or `gdp_paths` on). 11 evaluations a schedule become 5.

## 4. Result against the 2x bar
`S.tornado` of one schedule on the household arm, 2 cores, forced numerics path, serial, `torn198.py`:

| tornado paths | old (11 evaluations) | new (5) | saving | rows |
|---:|---:|---:|---:|---|
| 50 (quick) | 16.6 s | 8.0 s | **2.07x** | byte-identical |
| 1,000 (final) | 138.1 s | 59.8 s | **2.31x** | byte-identical |

The 2x bar is met at both sizes, with no change of any number. Tests: `test_tornado_same.py` (the rule per arm, the full tornado equal to the reuse byte for byte with 5 calls, and the return rows do move an arm that reads the paths).
