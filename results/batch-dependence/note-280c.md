# 280c: a tolerance for dust in `assess`. Stopped for the author

All figures: brief 280c, run by hand (no Actions run id), driver `tol_280c.py` and outputs `tol280_*.json` as of commit `17f0c16`; `model/` as on `main` `b1c5e0c` (279c in), unchanged. numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`. Setting: the 268c council (situation a, x 15, scenario none, seed 20261118, first 200 paths) and the parallel rule at x 5 with no council. Each candidate is one inserted line in `assess`, in memory:

```
d = {r: np.where(np.abs(v) < TOL, 0.0, v) for r, v in d.items()}      # before `up = delta > 0.0`; TOL = 1e-9, 1e-12 or 1e-12 * (W_new + W_prev)
```

## Why it stopped
Design 2 says to stop and ask if none or more than one family passes. **As written, every candidate passes (i) and (ii), and so does no tolerance at all**: the perturbation (route A's price on 278c's seed line, year 45, times 1 + 4.4e-16) moves nothing by more than 7.1e-15, on one path (the literal reading) or on that line of every path. The test cannot tell the candidates apart. **Applied to each of the 14 lines in turn** (not part of the bar), **no candidate passes**.

## The bar, as written

| tolerance | largest year-100 difference (perturbed) | paths over 0.1% | 2 x 100 | each path alone | success, fund failure, years |
|---|---:|---:|---|---|---|
| none (today) | 3.0e-16 | 0 | identical | only L, 1.6e-15 | (reference) |
| absolute 1e-9 | 3.0e-16 | 0 | identical | only L, 1.6e-15 | unchanged |
| absolute 1e-12 | 3.0e-16 | 0 | identical | only L, 1.6e-15 | unchanged |
| relative 1e-12 | 3.0e-16 | 0 | identical | only L, 1.6e-15 | unchanged |

Criterion (iii) is met as 279c's test holds it (L alone is held to a relative 1e-9 there). Batches: council only. The four criteria are met by all three candidates.

## Stronger test: every line in turn (route A, every path, year 45)
Worst line for each figure; the two settings give the same receipts and refunds.

| tolerance | lines that fail (i) or (ii), of 14 | receipts year 100, largest | paths over 1e-6, year 100 | receipts any year, largest | paths over 0.1%, any year (receipts or refunds) |
|---|---:|---:|---:|---:|---:|
| none | 12 | 5.6% | 94 | 110% | 93 |
| absolute 1e-9 | 2 (lines 9, 10) | 0.019% | 2 | 3.6% | 3 |
| absolute 1e-12 | 3 (8, 9, 10) | 0.073% | 7 | 29% | 7 |
| relative 1e-12 | 1 (line 10) | 0.012% | 3 | 2.7% | 2 |

So a tolerance removes nearly all of the sensitivity, but not all of it. What is left was **not diagnosed**; line 10 is the line on which 278c's jump grew. Only route A was perturbed.

## What adopting one would change, against today (279c)
The three candidates give nearly the same numbers.

- Success, fund failure, years to six and to nine: unchanged on all 200 paths.
- Receipts and refunds differ by more than 0.1% in some year on **103 of 200 paths**: receipts by up to 8.9% in year 100 and 189% in one year, refunds by up to 58% in year 100. L by up to 0.49% (council) and 0.70% (parallel) in year 100.
- Council, one path: share of the nine replaced differs by 0.022 and D by 0.70 points of GDP.
- Per path, largest absolute difference: L 45 points of GDP, L/L* 4.4, M2 0.49, M2b 50, receipts 5.2 points of GDP. Percentiles over paths were not computed.
- This is not small. Where dust used to take a whole refund or tax, the existing fallback (by declared route value) now does. Whether that is the intended allocation for those lines is a design question.

## Pins (`tol280_pins_*.json`)
Under all three candidates the legacy digest, the `test_groups` digest and the move tripwire's four household cases are unchanged. The rest of the tripwire and the test suites were not run.

## For the author
1. **Which tolerance, if any.** My suggestion: relative 1e-12. It fails on the fewest lines and does not depend on the money unit. Under the brief's own rule it cannot be chosen, because the absolute family passes too.
2. **Whether the bar should be the every-line test.** If so, no candidate passes as it stands, and line 10 needs a trace first.
3. **Whether the fallback is right for dust-only lines**, given that half the paths move.

Not done, pending the answer: the `kernel.py` line, the `test_kernel.py` test, the spec lines, `rough-run`, `timing-check`.
