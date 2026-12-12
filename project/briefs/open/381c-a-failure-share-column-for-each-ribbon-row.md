# 381: A failure-share column for each ribbon row (so the ledger sizes can be ranked from the contract files)

- **Status:** ready (priority set by the author and the guru, 2026-12-12): after 380c
- **Agent:** 5
- **Needs:** 380c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (the 288c run 8 read)
- **Depends on:** 288c (merged); 380c (same driver, sequential)
- **Read:** `results/final-run/2026-12-11-run8/run-record.md` (P15); `results/headline/predictions.md` P15; `results/headline/run.py`; `model/model_v3/out/final_run.py`

## Goal
P15 (the ranking of one-at-a-time moves in political failure at the reference) could not be assessed: the ribbons carry quantiles across paths, not failure shares. Add the failure share so the lever ranking is read from the contract files, not from a separate study.

## Design
Add to `ribbons.csv`, appended after the contract columns (their place does not change): political failure share, the never-finish shares of the six and the nine, and the share with a government draw, each per row, with the path count. The ribbon year grid is 25, 50, 100, 300; the failure share is the cumulative share by that year. Document the columns in the data contract.

## Stages
- S1: the columns and a test that they equal the same numbers computed from the path records
- S2: a dry run; the columns read back from the merged file

## Touches
`results/headline/run.py`, `model/model_v3/out/final_run.py`, the contract note, a test.

## Acceptance criteria
- Every ribbon row has the four shares and the path count; the contract columns keep their place; a dry run in both chunkings is byte for byte identical.

## Checks to run
The dry run; `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any full-size run; reading P15 itself (the guru does that when the run exists).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1: the columns and a test that they equal the same numbers computed from the path records
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** hold
<!-- progress:end -->
