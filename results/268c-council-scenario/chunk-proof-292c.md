# Chunk proof (292c): the 10,000-path council gives the same bytes at chunk 1,000 and chunk 5,000

Brief 292c. Setting: the 268c council `full` stage, both situations (a: 1.1% growth, x 23.7; b: 2.1% growth, x 49.4, the committed solves), 10,000 paths, seed 20261118, each situation in the scenarios none and A1 to A4 and every case of the stage. Code: `main` after 279c and 280c; the wrapper is `results/292c-headline/chunking.py` (`run.py` unchanged; it fixes `CHUNK = 1_000`, so the wrapper sets it). numpy 2.5.3, `NPY_DISABLE_CPU_FEATURES=X86_V4`.

## Result
Every array of both situations, joined over chunks as `merge.py` joins them, is equal byte for byte at chunk 1,000 (ten chunks) and chunk 5,000 (two chunks): situation a 1,260 arrays, situation b 1,260 arrays, none differing (`chunk_proof.json`, job `byte comparison`).

| Run | Brief | Commit | Job | Result |
|---|---|---|---|---|
| 47634615195 | 292c | 6f1a2fa | `chunk1000`, both situations, 4 workers, 40 min (09:43 to 10:24 UTC) | success |
| 47636104326 | 292c | 401c3bf | `chunk5000a`, `chunk5000b`, 1 worker each, 70 min (10:00 to 11:11 UTC) | success |
| 47636104326 | 292c | 401c3bf | `byte comparison` (the chunk-1,000 artifact of 47634615195 against both 5,000 jobs) | success: IDENTICAL |

The two commits differ only in the workflow file and the wrapper's `--sits` option and log line, not in the model or the driver.

## What it cost
A 5,000-path chunk needs about 9.5 GB per worker (peak 8.8 GB the first chunk, 9.5 GB the second, logged). The first start (4 workers, one job) was killed by the runner about 2 minutes in (run 47634615195, job `chunk5000`: shutdown signal, exit 143). So 5,000-path chunks run at one worker, one situation per job. Chunk 1,000 needs no more than the 268c matrix did.

## Not done (author's ruling, 2026-12-06)
The chunk-1,000 output was not compared with the stored 268c tables: those are run 47515711843 at `e7954f31`, before 279c and 280c moved the numbers, so the comparison is not meaningful. The merge and table steps were not run on this output.
