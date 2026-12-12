# 380: Make the flow means order-independent (fsum) so the next identity pair is exact

- **Status:** ready (priority set by the author and the guru, 2026-12-12): first for agent 5
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the 288c run 8 read)
- **Depends on:** 288c (merged)
- **Read:** `results/final-run/2026-12-11-run8/run-record.md` (the byte-identity pair); `results/headline/run.py` (`flows`, the merge around line 613)

## Goal
Run 8's chunk 1000 and chunk 2000 runs are byte for byte identical in nine of ten files; `flows.csv` differs in 6 of 153,600 rows in the last printed digit (at most 1e-9 on a flow near 184% of GDP) because a mean of chunk means is summed in a different order. The author accepted it to rounding for run 8 and asked for the fix for the next run.

## Design
In the merge, sum each flow's per-path totals with `math.fsum` (or an exactly-rounded sum) over all paths before dividing, so the result does not depend on how the paths were chunked. The weighted mean of chunk means (`sum(wi * p['flows'][name]) / w.sum()`) is replaced by a sum over per-chunk path totals. No model change; no change to any value beyond the last digit.

## Stages
- S1: the change and a unit test that two chunkings of the same small input give byte-identical flows
- S2: a dry run in two chunkings compared byte for byte, `flows.csv` included

## Touches
`results/headline/run.py` (the merge), a test under `tests/`, `.github/workflows/headline-dry.yml` only if the comparison needs it.

## Acceptance criteria
- Two chunkings of the same input give identical `flows.csv` bytes in the dry run and the unit test.
- No other file changes.

## Checks to run
The dry run in both chunkings; `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any full-size run; any model change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1: the change and a unit test that two chunkings of the same small input give byte-identical flows
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
