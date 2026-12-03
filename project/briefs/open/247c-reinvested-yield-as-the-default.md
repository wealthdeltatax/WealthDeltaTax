# 247: Reinvest the yield: wealth that compounds (author's default), 0 to 100% of the yield

- **Status:** ready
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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
