# 247: Reinvest the yield: wealth that compounds (author's default), 0 to 100% of the yield

- **Status:** done; retired 2026-12-03 (reinvest sweep 0 to 100 percent of the yield; merged PR 34; equality with 217c differs by one path since 241c, accepted; the default question stays with the author)
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-02
- **Depends on:** 235c, 236r (retired), 237c (the driver override for wealth growth)
- **Read:** `results/wealth-growth/` (237c: the override and its calibration); `results/rate-trace/report.md` section 3 (the growth law: net financial and pension gain = real return 5.2% less the regime yield 4.26%, the yield consumed; the extra-gain table); `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`; `model/model_v3/runner/arm.py` lines 290 to 330

## Goal
The household arm treats the yield on net financial wealth and pension as consumed, so those classes grow only 0.94% a year and wealth over GDP stays flat. The author's view (2026-12-02): the default should be that all or nearly all of the yield is reinvested, because that is how private wealth compounds and concentrates; a flat wealth over GDP understates it. 235c's arithmetic puts full reinvestment at about +1.9 points a year on all wealth, near the high UK case in 236r (+2.1% a year of wealth over GDP). Test what the fund design does when wealth compounds this way, and say how far each reinvestment share lies from the UK history.

## Design
Study driver pattern as 229c, 235c and 238c: a driver in `results/<folder>/` that wraps or subclasses the existing hooks and restores them; **nothing under `model/` changes**. Base point: household arm, `median_mid`, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0, x of 1, 2, 3, 5, 10%; the no-change point must equal 217c (a count of differences, expected 0). Reuse 233c series and 240c measures (P14a to P14d) for the report. One seed and 200 paths are directional only; say so.
Reinvested share s of the yield on net financial and pension wealth: 0 (now), then a sweep of 10%, 20%, 30%, 40%, 50%, 60%, 70%, 80%, 90%, 100% (author, 2026-12-03), implemented through the driver override of 237c (no `model/` change); say whether the reinvested yield enters the wealth tax base as a gain in the arm (it raises net wealth, so it should) and whether the yield itself is taxed anywhere; if the arm treats it otherwise, report that as a finding, do not change it. For each s, report: wealth over GDP by decade (payer and all-line) and its growth against GDP and against the 236r range; the factor table of 235c (F1 to F4) by decade; M1a, receipts, D, net M1, L (median, p10, p90, share at zero) by decade; the 75% boundary x and political success at x 1, 2, 3, 5, 10; fund failure; the P14 measures. Compare with 237c's cases (flat, +1.1%, +2.1% a year) and say whether reinvesting the yield is one route to the same result. Say what s the guru would use as the default (the author leans to 100% or nearly) and what changes in the answer to "does L run dry".

## Touches
`results/reinvest/` (driver, report, csv). Nothing under `model/`.

## Acceptance criteria
- s = 0 equals 217c (0 differences).
- Wealth over GDP growth per s stated against 236r; the rate-trace factors by decade per s.
- The reader can see for each s whether L still reaches zero, where the boundary sits, and what the tax base does (payers, rate, M1a).
- Anything the arm does with the yield that the report did not expect is listed.

## Checks to run
`tests/project`; the equality check.

## Out of scope
Changing the register default (the author decides after this); consumption by the very rich; saving rates.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** driver `results/reinvest/run.py` (s 0 to 100 step 10, plus s 100 with `--fund-moves`), `tables.py`, `report.md`, CSVs. Realised growth −0.07% (s 0) to 2.62% (s 100); boundary x 2.2 to 6.7; success at x 5% 25% to 83%.
- **Next:** the author picks the default s (the report gives s of about 51 for the 1.1% central, about 85 for the 2.1% high, 100 above the high case); guru reads the three open points under Risks.
- **Decisions:** the fund's safe return held at its 217c value (it changes no measure, checked at s 100); s is a driver override of `arm.household_inputs`, nothing under `model/`.
- **Gotchas:** on main after 241c, s 0 differs from the stored 217c run in 1 of 340 headline measures and 40 per-path arrays (floor 1e-7); with the old floor 0 differences.
- **Resume:** none.
- **Not run:** more seeds or paths; other classes for the yield; the full model_v3 test suite (not touched).
- **State:** ready
<!-- progress:end -->

Change report
- Task: 247c reinvest the yield, 0 to 100% of the yield (study driver, report, csv)
- Files changed: `results/reinvest/run.py` (sweep driver); `results/reinvest/tables.py` (tables and equality check); `results/reinvest/report.md` (findings); `results/reinvest/*.csv`, `equality.json` (tables); `results/reinvest/s<PCT>_{points.json,paths.npz,series.npz,factors.csv}` and the `s100_fundmoves_*` set (run outputs); this brief.
- What is different now: the effect of reinvesting a share s of the regime yield (net financial and pension) on wealth over GDP, the 235c factors, M1a, D, L, the 75% boundary, fund failure and P14, for s = 0 to 100%.
- New or changed interfaces: `python -I results/reinvest/run.py [--s ..] [--paths N] [--workers N] [--fund-moves]` and `tables.py`. Nothing under `model/`.
- Acceptance criteria: (1) s = 0 equals 217c: **partly met**. 0 differences at the 217c commit floor (1e-12, checked by rerun); on current main (241c floor 1e-7) 1 of 340 headline measures (`D_over_3A_max_median` x 5%, 2e-4 relative) and 40 of 410 per-path arrays differ by up to 1e-4 relative, no failure or P14 measure. (2) Growth per s against 236r and factors by decade per s: met (`summary.csv`, `factors_by_decade.csv`). (3) L to zero, boundary, tax base per s: met (`summary.csv`, `boundary.csv`, `measures_by_decade.csv`, factors file has payers and rate). (4) Unexpected arm behaviour listed: met (report, five items).
- Deviations from the brief: none.
- Risks / follow-ups: one seed, 200 paths, directional only. s 100 overshoots the 236r high case (2.62% against 2.1%). Possible double counting of retained yield under convention A (not separated). F4 falls to 0.11 at s 100 late and its cause is not traced. The yield route's boundary is below 237c's all-class case at equal growth (3.2 against 5.2 at 1.1%), not decomposed.
- Instruction friction: none.
- Verification: `python -m pytest tests/project -q` 102 passed; `check_agent_docs.py` and `build_lane_plan.py --check` clean; s 0 equality as above; s 10 equals 237c `yield10`; P14c equals `raw.r['P3']` (diff 0.0); factor identity asserted in the driver. Not run: more seeds.
- Overview sections likely needing an update: the screening/results index for 247c; the default-yield question awaits the author.
- Commit / branch: see the PR, branch `brief/247-reinvested-yield-default`.
