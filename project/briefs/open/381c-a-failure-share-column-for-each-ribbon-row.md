# 381: A failure-share column for each ribbon row (so the ledger sizes can be ranked from the contract files)

- **Status:** ready (priority set by the author and the guru, 2026-12-12): after 380c
- **Agent:** 5
- **Needs:** none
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
- **Done:** S1: `results/headline/run.py` appends five columns to every `ribbons.csv` row (after `x` and `levy`; the contract columns keep their place): `political_failure_share`, `six_not_done_share`, `nine_not_done_share`, `government_draw_share`, `paths`, cumulative to the row's year (the time rows take the horizon; a skipped cell has blanks), from the cell's path records (`cell_shares`, `add_shares`). The writer `out/final_run.py` is unchanged. The contract note is in `model-specs/lever-register.md` (data contract, item 3). Test `tests/model/model_v3/test_ribbon_shares.py` (the shares equal a path-by-path count at years 1 to 300; the failure share never falls). Stacked on `code/380-fsum` (PR 155: the same driver).
- **Done (S2):** dry run 48951365119 green (study, parts 0 and 1, chunked, merge, compare, publish): the run's acceptance now reads the columns back from the merged `ribbons.csv` (`ribbon_share_columns_read_back`: present on every row, blanks only on skipped cells, shares within 0 to 1), and the dry run in 10-path against 25-path chunks, and in one against two parts, is byte for byte the same in every file including `ribbons.csv`.
- **Next:** nothing in this brief; the guru reads P15 when a full run has these columns.
- **State:** review
<!-- progress:end -->
