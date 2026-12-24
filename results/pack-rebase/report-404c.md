# 404c S2: the check run on the pack with the five lines on the outturn

By `code`, 2026-12-13. Branch `code/404-s2` (commit `ac87510f` = main after 404c S1, PR 200). Same study as 389c S2: run 8's headline run (`results/292c-headline/run.py`, workflow `headline.yml`), **part 0 only** (`parts 4`, `only_part 0`; no merge). It holds both reference cases (x 10, N1, situations a and b).

## Run
- **49166583600: green, read 2026-12-14** (plan, part 0 and the results-branch publish green; merge and identity skipped, as asked). Files read from `results/288c-49166583600-chunk-1000` against `results/288c-49089376567-chunk-1000` (389c part 0), commit column masked.
- Compared with: 389c S2's part 0, run 49089376567, and its full grid (`run/headline.json` here, run 49103799839).

## What to read when it finishes
- The five lines (`paye` 9.137, `self_assessment` 1.762, `fuel_duty` 0.801, `total_hmrc` 29.023, `total_current` 31.759) do not feed the nine taxes (30.958) or the six (7.701); expect every failure axis equal to 389c S2's reference cases to the digit, not "negligible". Any difference is then not the pack lines.
- **Not a pure pack comparison.** Main moved since 389c S2's commit `b13a4e25` (391c, 401c, 396c, 399c, 392c wiring; defaults unchanged, flow-off identity shown for 396c only). Read an equal result as covering all of it; read a difference as needing the commit list before it is put to the pack.
- Only the two reference cases are in part 0; the 32-case grid is not run. A full run is the author's word.

## Result
**The failure axes are identical; the by-decade bloc measures and the decile burdens moved a little. The "to the digit" expectation above was wrong for those.**
- **Identical** to 389c part 0, byte for byte once the commit column is masked: `paths.csv` (the 10,000 reference paths: breach years, first breach, peak claim, per path), `completion.csv`, `flows.csv`, `m2_reading.csv`, `shortfall_fan.csv`, `cube_cells.json`, `numerics.txt`. In `part.json` every grid field except `by_decade` is equal: political failure share, borrowing (fund draw, peak claim), six, nine, axes, severity, refund, from-start. So the three failure axes of 389c S2 (political failure, fund draw, peak claim; six and nine medians) do not move, for both reference cases and all 8 cells of part 0.
- **Moved:** the `by_decade` shares `bloc`, `half` and `maj50` (24 leaves a decade, 28 decades of the 300 years) by at most 0.004 absolute (0.4 points; `half` and `maj50` in the fan at most 0.03 at one year), in `fan.csv` (5,309 rows of 33,600) and `tmpfan/fan.csv`; and `m17.csv` decile burdens (219 of 480 rows): peak burden, cumulative burden and years in burden move at most 0.3% (the never-in-burden share, a count of a few paths, up to 0.1 on one cell). Direction not summarised.
- **Not attributed.** I cannot say whether the five rebased lines or the model commits since `b13a4e25` (391c, 401c, 396c, 399c, 392c wiring) cause these. The failure axes being equal to the byte favours a distributional input (the decile and bloc layer reads receipts by line), but that is a reading, not a test. The split needs a run of part 0 on `b13a4e25` plus S1's pack, or on main with S1 reverted: Actions only, the author's word. Not run.
- Wall time: see `part.json` `wall_s`; nothing else read.
- The 32-case grid is not run; a full run is the author's word.
