# 203: Full split run on Actions after 193c, 194c, 195c and 197c: the new baseline

- **Status:** author; ready to start
- **Agent:** author
- **Needs:** none
- **Length:** 1
- **Asks:** start the final-size split run on Actions (the 181c baseline is stale: 193c, 194c, 195c and 197c have merged since); say whether it replaces results/final-run
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** 193c, 194c, 195c, 197c (merged); 201c (soft: even batches would improve its wall time, but it need not wait)
- **Read:** `results/final-run/how-to-run.md`; `results/194c-final-run/base-main-6fbce5a/` (the same-code old-rule comparison file); `results/speedup/ledger.md`

## Goal
Measure the real saving of the four merged speed-ups at final size on Actions, and give the new baseline file: wall time, job seconds, CPUs per job, and the cell differences against the old-rule base (only S_central cells and the 152c cells should differ; O1e must be byte-identical wherever 195c applies).

## Method
1. The author starts the `split-run` workflow at final size (run.py refuses `--final`; this is not that). Agent 4 or any free agent writes the record from the run: times, CPUs, validation, comparison against the base file, new ledger rows.
2. Say whether `results/final-run/` is replaced by the new file (author's call, asked above).

## Acceptance criteria
- Run record in `results/final-run/` (or beside it) with the wall time, job seconds and the comparison; ledger rows; validation PASS.

## Out of scope
The first official run (`--final`, the author's act); the converge test and `accept.sh`.
