# 279c: the settlement gate asked per path

All figures: brief 279c, run by hand (no Actions run id) on `model/model_v3/runner/arm.py` as of commit `435e08f` (base: `main` `dd46c4a`), numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`. Setting unless said otherwise: the 268c council, situation a (1.1% growth), x 15, scenario none, seed 20261118, the first 200 paths of a 200-path draw. "Parallel, x 5" is the model's own rule with no council.

## The change

`HouseholdHook.settle`: the gate is asked per path (its 14 lines in a phase). A path with no lien of its own keeps `V`, `dd`, `Wp`, `ppu`, `pen`, `penp` and its classes as they were. The early return for a call with no lien is unchanged. `arm.py` stays at 330 lines.

## Reproduce

```
export NPY_DISABLE_CPU_FEATURES=X86_V4
python -I results/278c-batch-dependence/check_279c.py STAGE --out results/278c-batch-dependence     # tripwire, batches, calls, moved, full, percentiles
python -I results/278c-batch-dependence/run.py counts --out DIR                                 # and `pins`; copied here as counts_279c.json, pins_279c.json
```

In `counts_279c.json` and `pins_279c.json` the rows named `today` are the fixed model; `per_line_gate` and `per_path_gate` are 278c's patches laid on top of it.

## Results

| Check | Result | File |
|---|---|---|
| 200 against 2 × 100, all 244 arrays of the run and of the 268c `collect` at float64 (council) | identical | `check_full.json` |
| 200 against 2 × 100: receipts, refunds, L, collected fields; council and parallel x 5 | identical | `check_batches.json`, `pins_279c.json`, `counts_279c.json` |
| 200 phase loop against 200 phase batch | identical | `counts_279c.json` |
| 200 against each path as a batch of two copies | identical (all 200 paths on receipts, refunds, L, D, M1d and collected fields; 8 paths on all 244 arrays) | `check_batches.json`, `check_full.json` |
| 200 against each path alone: receipts, refunds | identical | `check_batches.json` |
| 200 against each path alone: collected fields as stored (float32), M2 and M2b among them | identical | `check_batches.json` |
| 200 against each path alone: full precision | **not identical**: 46 of 244 arrays differ, largest relative difference 4.5 × 10⁻¹³ (see below) | `check_full.json` |
| Calls with no lien (14 of 43 in the 200) and with a lien on every path (26 of 43 for path 59 alone) against the base `settle` | same bytes | `check_calls.json` |
| Move tripwire, four household cases | equal to the baseline | `check_tripwire.json` |
| Paths 40 to 79 against 2 × 20, base `settle` | 20 paths differ in receipts, 14 in L | `check_moved.json` |
| The same, new `settle` | identical | `check_moved.json` |

## A path run alone: what still differs

With one path numpy adds an array of shape (9 taxes, 1) along axis 0 pairwise (the nine values are contiguous); with more paths it adds row by row. The two orders round differently. Nothing flows between paths: the path as a batch of two copies equals the path in the batch of 200.

| Series | Paths of 200 differing alone (council) | Source line |
|---|---:|---|
| yearly L | 39 (largest 1.6 × 10⁻¹⁵) | `model/model_v3/core/replacement.py` line 111, `(self.phi * base).sum(axis=0)`; the council runs use its copy, `results/253c-council-two/council_two.py` line 94 |
| yearly D (`fund`) | 200 | the same lines |
| yearly M1d | 200 | `replacement.py` line 150, `m1d()`: `(self.PHI * self.pct[None, :, None]).sum(axis=1)` |

Parallel x 5: L differs on 150 paths (largest 2.4 × 10⁻¹³). Tried in a scratch copy under the parallel rule: with line 111 summed row by row, L and D are identical alone; with every such sum along that axis changed, M1d is too. Under the council, changing `council_two.py` line 94 alone removes the L differences. No growth of these differences was seen in 100 years. Other full-precision arrays that differ alone (M2, M2b and others, listed in `check_full.json`) were not traced one by one.

Both lines are outside `arm.py`, so by the brief they are named here and not changed.

## Stored results that would move

A stored figure can move if it came from a household-arm run on more than one path with per-path returns, in which some paths held a lien in a settlement call and others none. Whether liens were mixed was **measured only** for the two settings below. Nothing was rerun or rewritten.

Distance moved by one fixed batch (new `settle` against base), share of paths differing by more than 0.1% (`check_moved.json`):

| Batch | Quantity | In the last year or decade | In any year or decade | Largest relative difference, last |
|---|---|---:|---:|---:|
| council x 15, 1,000 of the 10,000-path draw (268c chunk 0) | receipts | 44% | 54% | 96% |
| | L | 1.1% | 1.5% | 0.54% |
| | M2 | 29% | 42% | 59% |
| | M2b | 41% | 48% | 10% |
| parallel x 5, the same paths | receipts | 44% | 54% | 96% |
| | L | 7.8% | 13% | 2.7% |
| council x 15, 200 of a 200-path draw | receipts | 41% | 51% | 7.5% |
| | L | 0.5% | 1.0% | 0.11% |

Political failure, fund failure and years to six and to nine did not change on any path in any of these.

Summary statistics move much less (council x 15, the same 1,000 paths, largest change over P10, P50, P90 and the decades, `check_percentiles.json`): receipts 0.37% (0.07 of a point of GDP on 28%), L 0.02%, L/L* 0.38%, M2 0.54%, M2b 0.96% (0.43 on 45), median payer 0.71%; D, replaced shares and M4c at year 100 not at all.

Stored results in this class:

- `results/268c-council-scenario/` (268c), with its run records `results/181c-final-run/2026-12-05-run6/` and `run7/`; `results/277c-phase-two-pace/` (277c); `results/267c-tolerant-zone/` (274c).
- By their drivers, household-arm studies with per-path returns: `boundary`, `commitment-brake`, `corporate-levy`, `council-corrected`, `council-rule`, `council-stall`, `council-two`, `double-count` (the corrected runs), `funding-ratio`, `gap`, `headline-cases`, `headline-corrected`, `household-faults`, `household-headline`, `index-sensitivity`, `l-diagnostics`, `nine-taxes`, `p-trace` (household arm), `phase-two`, `population`, `rate-trace`, `rate-trim`, `reentry-valve`, `reinvest`, `retired-tax-switch` (the market-path rows), `retirement-order`, `robustness`, `screening`, `settlement`, `stall-detector`, `wealth-growth`, and the `dashboard` built from them.
- The model's own household runs on market paths: `results/181c-final-run/2026-12-02-run4/` and `2026-12-03-run5/` (neither is a baseline), and the market-path checks under `household-arm-lien` and `f1-household`.
- Probably in the class, setting not checked: `057c-evidence`, `fund-cap` (household option), `household-refunds`.

Expected not to move (not rerun to confirm): fixed class gains, where every path is the same and so are its liens (the current baseline `results/181c-final-run/2026-11-29-run2/` and the runs before it); legacy-arm results.

## Which to rerun

None is needed for a stored conclusion on the evidence here: no outcome moved, and the percentiles moved by under 1%. Recommendation: rerun only when a new study compares **path by path** with a stored one (a paired difference against 268c, 277c or 274c, say), and then run both sides on the same commit. For the author to decide.

A study that cuts its paths into chunks now gets the same numbers for the split tested here (2 × 100, 2 × 20); a chunk of one path is the exception above.
