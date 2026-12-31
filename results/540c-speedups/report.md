# 540c: the speedups applied

## Proof (run 52286362366, commit e9468afa)
508c's cells at 2828ece3, first seed, 1,000 paths. `before` is that tree; `after` adds what 537c and 540c changed in the model. Each row ran both on one runner.

| cell | seconds before | after | peak RSS before (GB) | after | rows.csv, series.csv |
|---|---|---|---|---|---|
| end-point arm | 1,081 | 272 | 10.74 | 7.11 | identical |
| area, heavy loss (`X1-1929-y30-a`) | 1,495 | 335 | 10.75 | 7.12 | identical |
| `route_d_timing annual` | 939 | 236 | 10.74 | 7.11 | identical |
| refunds today | 173 | 175 | 9.42 | 5.77 | identical |
| cap `received` | 118 | 112 | 9.47 | 5.85 | identical |
| units off | 953 | 236 | 10.72 | 7.06 | identical |

Identical means every column but seconds, block seconds and peak memory.

**Two workers** (job 6 of the same run: the area and `annual` cells at once): 7.12 and 7.11 GB, 260 and 255 s. Their `rows.csv` and `series.csv` are identical to the one-worker `after` outputs (run 52291815061).

**Point 2** (batched walk, merged in pull request 348): runs of up to 150 paths under `refund_cap_shares lower` now give the phase loop's numbers. No published figure was found that this moves.

## Sizing a full 508c rerun
Cell-seeds (508c's plan and brief S3): core 999 (333 control, 666 new-arm), central 168, tails 84 to 168 (6 to 12 scenarios).
Seconds a cell-seed: new-arm 300 (measured 236 to 335), control 160 (537c's run 52254875522, before the memory change).

| block | cell-seeds | jobs of 24 | runner-hours, two workers |
|---|---|---|---|
| core | 999 | 42 | 35 |
| central | 168 | 7 | 7 |
| tails | 84 to 168 | 4 to 7 | 4 to 7 |
| total | 1,251 to 1,335 | 53 to 56 | about 48 to 51, with 2 min setup a job |

- **Per job:** 24 cell-seeds, `--workers 2`, `timeout: 150` (12 rounds of 335 s is 67 min).
- **Clock:** about 4 to 5 hours at 20 jobs at once (assumed, not checked; other runs share it). Tails start after core, which picks their scenarios.
- **Against 508c:** its brief put the same rerun at about 235 runner-hours.
- **Not measured:** declaration and levy cells; control memory and seconds after this change; spread between runner CPUs (one area cell took 335 s alone and 260 s in the pair).
