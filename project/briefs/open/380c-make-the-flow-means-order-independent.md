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
- **Done:** S1 and S2. `results/headline/run.py`: each chunk now returns per-year flow totals as exact integers (the flow, scaled by 2^80, summed as Python integers: `exact_totals`); the merge adds the integer totals over chunks and divides once, int over int (correctly rounded), so no chunking, chunk order or part split can move a digit. `--chunk` now also works in dry mode (`CHUNK` is the one source). Unit test `tests/model/model_v3/test_headline_flow_totals.py` (chunkings 1000 to 1 path and a reversed order give identical `repr`s; the mean agrees with `math.fsum` to 1e-12; a non-finite flow is refused). Dry run 48949504618 green: the dry run in 10-path chunks (`chunked` job) against 25-path chunks: fan, ribbons, cube, levers, m17, m2_reading, **flows**, completion, shortfall_fan and headline.json (chunk key masked) byte for byte the same; the one-part against two-part comparison still the same for all 13 files.
- **Next:** nothing in this brief. The next full run uses it: `flows.csv` values will differ from run 8's in the last printed digit in a few rows (run 8's were order-dependent); no other file changes.
- **Decisions:** the scale is 2^-80 of a percent of GDP (exact for any float64 above 1e-24); a non-finite flow now stops the run with an error instead of printing nan.
- **Gotchas:** the dry caller now also runs on `code/380-*` pushes with `[dry]`.
- **Not run:** any full-size run (out of scope).
- **State:** review
<!-- progress:end -->
