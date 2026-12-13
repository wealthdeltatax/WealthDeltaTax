# 404c S2: the check run on the pack with the five lines on the outturn

By `code`, 2026-12-13. Branch `code/404-s2` (commit `ac87510f` = main after 404c S1, PR 200). Same study as 389c S2: run 8's headline run (`results/headline/run.py`, workflow `headline.yml`), **part 0 only** (`parts 4`, `only_part 0`; no merge). It holds both reference cases (x 10, N1, situations a and b).

## Run
- **49166583600: started, not read.** Dispatched 2026-12-13 about 23:40 Kyiv time. Expected about 7,100 s (389c part 0: 7,113 s).
- Compared with: 389c S2's part 0, run 49089376567, and its full grid (`run/headline.json` here, run 49103799839).

## What to read when it finishes
- The five lines (`paye` 9.137, `self_assessment` 1.762, `fuel_duty` 0.801, `total_hmrc` 29.023, `total_current` 31.759) do not feed the nine taxes (30.958) or the six (7.701); expect every failure axis equal to 389c S2's reference cases to the digit, not "negligible". Any difference is then not the pack lines.
- **Not a pure pack comparison.** Main moved since 389c S2's commit `b13a4e25` (391c, 401c, 396c, 399c, 392c wiring; defaults unchanged, flow-off identity shown for 396c only). Read an equal result as covering all of it; read a difference as needing the commit list before it is put to the pack.
- Only the two reference cases are in part 0; the 32-case grid is not run. A full run is the author's word.

## Result
Not read.
