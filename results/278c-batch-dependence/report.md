# 278c: why a household-arm path depends on its batch

Diagnosis only; nothing under `model/` changed. All figures: brief 278c, `run.py` run by hand on code at `main` `3791548`, numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`. Setting unless said otherwise: the 268c council, situation a (1.1% growth), x 15, scenario none, seed 20261118, the first 200 paths of a 200-path draw.

## Reproduce

```
NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/278c-batch-dependence/run.py all      # about 5 minutes; or one stage: repro, trace, growth, jump, dust, counts, pins, pinned
```

## Answer

Two things in the code, one starting the difference and one enlarging it.

1. **Seed: a batch-wide gate** in `HouseholdHook.settle` (`runner/arm.py` line 230, `if not np.any(self.PL): return`). If any line of the call has a lien, every line is rescaled by `f = class total / family value` and has `pen` and `penp` rewritten, lines without a lien included. For those lines `f` is 1 up to rounding, so their prices move by a few units in the last place (ulp).
2. **Amplifier: an exact-zero test on dust** in `kernel.assess` (`w / tot`, with the pension fallback only when `tot <= 0.0`). A line that was emptied keeps route units of about 1e-18 or exactly 0, by rounding. When no other route changes in the direction of the year's tax or refund, the dust is the whole weight and takes the whole amount.

**Classification: (ii), a rounding-level difference that later grows.** No value of one path flows into another. But whether the rounding happens is decided by the other paths, so batch independence is broken by a code branch, and the growth is a second, independent weakness: it turns any 1-ulp change into a visible one.

## Path 59: alone, in 100, in 200 (`repro.json`)

| Batch | Receipts, year 100, % of GDP | Outcomes (political failure, fund failure, years to six) |
|---|---:|---|
| alone | 708.96 | no, no, 46 |
| paths 0 to 99 | 708.96 (bit equal to alone) | the same |
| paths 0 to 199 | 686.67 | the same |

In 100 against in 200: receipts first differ in any bit in year 52, by more than 0.1% in year 77, by at most 29.3% in one year, by 3.1% in year 100.

## First difference (`trace.json`, `growth.json`)

- **Where:** year 45, `HouseholdHook.settle` at the death of phase 5 of 10 (the first call of 1,388 at which any array of path 59 differs).
- **Gate:** in the 100 no line of the call has a lien, so `settle` returns at once. In the 200 one line of another path has one, so it runs on every line.
- **Operation:** `x.update({k: x[k] * f for k in ('V', 'dd', 'Wp', 'ppu')})`.
- **Arrays:** route prices `V`, `dd`, `ppu` and last declared values `Wp` of all five routes, 11 of path 59's 14 lines.
- **Size:** 2 to 4 ulp, relative 4 to 5 × 10⁻¹⁶. Largest absolute: `book.R.A.V` on line RL1, 48972.30987988657 against 48972.30987988659 (2.2 × 10⁻¹¹). On that line `f - 1` = 4.4 × 10⁻¹⁶ (family value 2220.2578382621864, class total 2220.2578382621873).

## How it grows (`growth.json`, `jump.json`)

- Year 53: line D10b of the phase-7 book pays all its non-pension wealth, the rest becoming a lien. What is left is dust of 10⁻¹⁶ or less, different in the two batches.
- Years 54 to 76: the line refills from saving; the two runs agree again to rounding.
- Year 77: the pension falls, the line is due a refund of 0.994 (millions of pounds per adult). In the 100, routes A and B hold changes of -2.1 × 10⁻¹⁹ and -1.1 × 10⁻¹⁹ (units of about 10⁻¹⁸ left from the emptying); they are the only changes with the sign of the refund, so A and B take 2/3 and 1/3 of it as cash and units. In the 200 those units are exactly 0, the weight total is 0, and the pension fallback sends the refund by declared route value, where it cancels Route D liability instead.
- Result: the line's net financial balance is 1.067 in one run and 0.073 in the other, with identical inputs to 13 or more digits. This is the year receipts first differ by more than 0.1%.

**Check on the amplifier (`dust.json`; an experiment, not a proposed value):** with every route change under 10⁻⁹ set to zero before each assessment, and today's gate, the 200 against 2 × 100 differences in year-100 receipts fall from at most 3.1% to at most 2.2 × 10⁻⁸ (relative), and paths over 0.1% from 28 to 0.

## How many paths differ (`counts.json`, `pins.json`)

Paths out of 200 differing by more than 0.1% (relative), today's code:

| Comparison | Receipts, year 100 | Receipts, any year | L, year 100 | L, any year | Largest receipts difference, year 100 |
|---|---:|---:|---:|---:|---:|
| council: 200 against 2 × 100 | 28 | 36 | 0 | 0 | 3.1% |
| council: 200 against each path alone | 82 | 102 | 1 | 2 | 7.5% |
| model's parallel rule, x 5, no council: 200 against 2 × 100 | 28 | 36 | 2 | 3 | 3.1% |

So it is not the council's doing: receipts come from the same line walk with and without the council (the receipts counts are equal); only L differs between the two. Success, fund failure, years to complete, replaced shares, D and unmet years are identical in every comparison above.

## The `np.any` hypothesis

Confirmed for one branch, `arm.py` `settle`. The other batch-wide branches on the path (`household.py` line 41, `kernel.py` lines 342 and 348) did not produce a difference in these runs: with only the `settle` gate changed, the 200 and the 2 × 100 are byte identical in receipts, refunds, L and every collected field, with and without the council. That excludes them for these runs, not for every setting. `kernel.py` 348 skips a route's settlement when no line has an amount, so it is the one to watch if a refund envelope ever holds negative dust.

## Split run against unsplit run

No conflict. The phase loop and the phase batch call `settle` on the same block (one phase, all paths), so they gate alike (`counts.json`: 200 loop against 200 batched, 0 paths differ in any bit). The split run's units are grid points and batches of O1e draws, never subsets of a path set (`results/182c-split-run/design.md` items 1 and 7), so split and unsplit walk the same path batches. The byte proof says nothing about a change of batch: studies that cut paths into chunks (268c) are exposed.

## Proposed fixes (for the guru; nothing applied)

**Fix 1, the seed (recommended, smallest): ask the gate once per path.** In `settle`, rescale and rewrite `pen` and `penp` only on lines whose own path (its 14 lines in that phase) has a lien:

```
own = np.repeat(due.reshape(-1, n_lines).any(axis=1), n_lines)        # n_lines = len(self.st['income'])
f = np.where(own, f, 1.0)
book.pen, book.penp = np.where(own, pen1 - self.PK, book.pen), np.where(own, pen1 - self.PK, book.penp)
```

`arm.py` is at its line budget (330), so the change has to be folded into existing lines. It was tested as a patch in memory (`per_path` in `run.py`, which restores the other lines after today's `settle`):

- 200 against 2 × 100: byte identical. 200 against each path alone: receipts and refunds byte identical; L still differs in the last bits on 39 paths (at most 1.4 × 10⁻¹⁵; source not traced, no growth seen in 100 years).
- A path run alone gives today's bytes.
- A multi-path run moves to the alone results. For the 200 batch under the parallel rule: 82 paths by more than 0.1% in year-100 receipts (largest 7.5%) and 15 in L (largest 0.44%); no outcome field moves.

The alternative, a gate per line (`per_line`), is as batch independent but also moves single-path results (48 of 200 paths run alone, by more than 0.1% in year-100 receipts). Not recommended.

**Fix 2, the amplifier (a kernel change; separate brief): do not let dust decide the allocation.** Either treat a route change below a tolerance as zero in `assess`, or set route units to exactly 0 where a cap empties them. The tolerance is a design choice (241c uses 1e-7 for a dead line) and belongs in a brief; the 10⁻⁹ used here was only for the experiment. Fix 2 alone does not make batches byte identical; Fix 1 alone does, but leaves late-year path values sensitive to any rounding change (a new numpy, a reordered sum).

## Pins the fixes would move

| Pin | Fix 1 (per path) | Fix 1 with the dust experiment | How known |
|---|---|---|---|
| Move tripwire, four household cases at 20 paths (M1a, M2, P6) | none | none | measured in memory (`pinned.json`): equal to the baseline; the gate fired in 10 of 860 calls, never with a path that had no lien |
| Legacy digest, `test_groups` digest | none | none expected for Fix 1; Fix 2 not measured | `settle` runs only in the household arm; Fix 2 changes `assess`, which the legacy arm also uses |
| Pack, input register, levers | none | none | no input changes |

Not measured: the test suites (they run on Actions only). Stored study results from multi-path household runs (268c and others) would not be reproduced bit for bit after either fix; the percentile moves seen between batchings in 268c (`results/268c-council-scenario/checks.json`: at most 0.02 in L/L*, 1.9% of GDP in L) show the scale for decade statistics.
