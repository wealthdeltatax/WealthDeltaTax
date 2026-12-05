# 278: Why a household-arm path depends on the other paths in its batch (diagnosis)

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done)
- **Read:** the "from 268c" entry in `project/brief-suggestions.md`; `results/council-scenario/checks.json` and `run.py` (`checks`); `model/model_v3/core/household.py`, `core/kernel.py`, `runner/arm.py` at their `np.any` branches; the numerics-path rule in `project/agents/reference/code/session-rules.md`

## Goal
Find why the same path gives different receipts and L when run in a different batch (one path: year-100 receipts 687 against 709% of GDP; success, replacement and years were identical in a 200-path check), and say whether it is a defect or amplified rounding.

## Design
Reproduce with one path run alone, in 100 and in 200. Find the first year, array and operation where its values differ, and the size of that first difference. Classify it: (i) a result that depends on other paths' values (a logic defect), or (ii) a rounding-level difference that later grows. Test the `np.any` branch hypothesis; it is not confirmed. Measure how many paths differ by more than 0.1% in receipts and L by year 100, and whether the split run and the unsplit run share batches (they are proven byte-identical; say why this does not conflict). Propose the smallest fix with its expected effect on pinned outputs.

## Touches
`results/batch-dependence/`, this brief file. No change under `model/`.

## Acceptance criteria
- A reproduction command, and the first differing year, array and operation with the magnitude.
- The classification (i) or (ii) with the evidence, or "not found" with what was excluded.
- A proposed fix and which pins it would move.

## Checks to run
Your own driver by hand (set the numerics variable); no test suite locally.

## Out of scope
Fixing the model: a kernel change is stop-and-report, and the guru briefs it.

## Open questions
None.

## Implementation notes
