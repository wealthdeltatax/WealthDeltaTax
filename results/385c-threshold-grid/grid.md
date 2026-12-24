# 385c S1: the joint grid of coverage pace and replacement pace on the 288c settings (the proposal for the guru to approve)

Nothing is run and nothing is chosen. This page proposes the cells, counts them, estimates the cost from run 8's own figures and states the check that the fixed cell reproduces run 8's. The run (S2) waits for the guru's approval of the grid. Sources read: `results/292c-headline/run.py` (cells, mutators, plan weights), `results/319c-threshold-map/run.py` and `report.md` (319c), `results/181c-final-run/2026-12-11-run8/run-record.md`, `model/model_v3/core/threshold.py`, `levers.json` (`threshold_path`), `.github/workflows/headline.yml`.

## The cells

The 288c settings unchanged: council scenario (268c), zero effects, the unreactive baseline, `pace_carry` on, `line_anchor` external, `line_growth` cohort, backstop unlimited, `incidence_scope` nine, fund A2 s 6 with the cap off, horizon 300 years, situations (a) and (b), tranche levy N1 as the reference. The only axes that move are x, the end threshold, the descent and (in one block) the levy. A descent is `descending` from a start in pounds to the end threshold, so `w_start` = start / end (319c's `cell()`); this keeps the start in pounds when the end moves (run 8's ribbon `descent()` holds `w_start` at £10m / £150,000 whatever the end, so I do not reuse it for the end sweep).

| block | what | cells (1,000 paths, one seed) |
|---|---|---|
| A core | 2 situations x pace x 5, 10, 20, 30 x end £75k, £150k, £300k, £600k x {`fixed`; `descending` from £10m over 20, 50, 100, 200 years, log-linear}, levy N1 | 2 x 4 x 4 x 5 = **160** |
| B shapes | `slow_early` and `slow_late` at 50 years only, from £10m, end £150k, x 5, 10, 20, 30, N1 | 2 x 4 x 2 = **16** |
| C starts | start £1m and £2m (the £10m is in A), over 20, 50, 100, 200 years, at the centre (x 10, end £150k, N1) | 2 x 2 x 4 = **16** |
| D levy | N2 and N3 at `fixed` (end £150k) and at the centre descent (£10m over 50 years, end £150k), x 5, 10, 20, 30 | 2 x 2 x 2 x 4 = **32** |
| E points | the reference points at 10,000 paths (10 chunks of 1,000), seed 20261118, x 10, N1, end £150k: `fixed` and the centre descent, both situations | **4 cases** |

Total 224 cells at 1,000 paths plus 4 point cases of 10,000 paths. The 8 `fixed` cells of A at end £150k (x by situation) are the limiting case that each descent is read beside; the 4 point cases carry the 288c outputs at full size.

**Listed, not in the grid, with the reason.**
- End £1,500 ("all adults"): 319c's earliest cell, but outside the brief's end set (£75k to £600k, the register's range) and the brief says the register range.
- The `triggered` (coupled) path: not named in the brief's descents; it couples the path to the replaced share and the fund, which is a response rule (364c, 386c).
- Blocks B, C and D at the other x or ends: the brief limits them to the centre (C, and D's descent) or to 50 years (B). B is crossed with x here so the shape can be read against the pace; it can be cut to the centre only (4 cells) if the guru prefers.
- Start £1m and £2m beside the other ends: not crossed (centre only, as ruled).
- Behavioural response to an announced path (restructuring ahead of a coming threshold): outside the model, named as a limit in the report.
- The reactive council: 364c, 386c.

## What each cell reports

The 288c outputs (the case table: six and nine completion times and never-shares, political failure, refund failure, borrowing, L over GDP, severity tiers) and, per case, beside them: the 382c failure archetypes and runway tiers (`results/382c-failure-archetypes/analyse.py`), the 319c payer share by decade, the first year half of households are payers and the beneficiary bloc with the `maj50` visible-majority benchmark (`results/319c-threshold-map/run.py` `support_record`, `durability`), and the fund's payments as a share of receipts (383c: `results/383c-fund-size/run.py` `bases`). The driver is new code reusing these; the model is untouched (the threshold path lever exists: 298c, 317c).

Report layout (S2): one panel per end threshold; rows = coverage pace (the descent length: `fixed`, 20, 50, 100, 200 years), columns = replacement pace x; failure and completion in each cell; the `fixed` row is the limit; each descent beside the same case's `fixed` cell. One seed, 1,000 paths: about 1.5 to 3 points of sampling error in a cell, stated in the report.

## Cost

From the driver's own plan constants (`results/292c-headline/run.py`): a 1,000-path, 300-year council cell is weight 1 = about 55 core-seconds on Actions (359c: 46 to 68 s a job; the ribbon cells of run 8 took about 55 s a weight), a 1,000-path point chunk weighs 1.17, and run 8 used three workers.

- Weight: 224 cells + 4 cases x 10 chunks x 1.17 = 224 + 46.8 = **270.8**, about 14,900 core-seconds, about 83 minutes of wall time on three workers.
- As parts: **2 parts of about 42 minutes each** (a part's cap is 355 minutes: headroom 8 times). Run 8's four parts took 108 to 126 minutes each for 614 jobs (run 48854526971), so the same machinery at this weight is far inside the cap.
- The descending cells are not heavier than `fixed` by the code (the phase is a vector computed once), but it is unmeasured: S2 starts with one part at full size as a timing run (`only_part`), as 288c did, before the second.
- **Option, for the guru to choose: three seeds** (20261118, 20261125, 20261201 as run 8's ribbons), 672 cells + 46.8 = **719 weight**, about 40,000 core-seconds, about 220 minutes of wall time: 4 parts of about 55 minutes. Sampling error in a cell falls from 1.5 to 3 points to about 1 to 1.7. The brief's design is one seed; this is only the cost of the alternative.

## The check that the fixed cell reproduces run 8

1. The block E `fixed` cases are exactly run 8's point cases (x 10, N1, end £150,000, 10,000 paths, seed 20261118, chunk 1000): the driver's merge compares them with the merged files on `results/288c-48854526971-chunk-1000` through the existing `identity_against` step of `headline.yml` (byte for byte except the files that name the run), and the report quotes the reproduction counted from the start of replacement as 359c did (run 8: six 87 (70 to 112), nine 214 in (a)).
2. The 8 `fixed` cells of block A at end £150,000 use run 8's `cell()` unchanged, so they are one chunk of run 8's grid case of the same x, situation and seed; S2 compares each with that chunk (which file carries it is the first thing S2 reads; if the chunks are not separable in the merged files, the comparison is the case's sampling interval, stated).
3. A mismatch stops the run: no descent is read against a `fixed` cell that does not reproduce.

## For the guru to decide before S2

1. One seed (the brief) or three (the option above).
2. Block B across x (16 cells, here) or the centre only (4).
3. Block D's "centre descent" at all four x (as here) or at x 10 only.
4. Whether the 382c archetype and runway outputs are computed for every cell or only the four point cases (the per-path series are held in the chunk for the point cases only; for the 1,000-path cells they are computed in the job and written as a row).
