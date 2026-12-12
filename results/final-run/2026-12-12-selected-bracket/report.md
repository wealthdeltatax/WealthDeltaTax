# 342c S2: the selected-effects bracket, change report

Run 48978048272 (dispatch from `main`, commit 046f515, no `[run]` token), two jobs, one per sheet; results branch `results/288c-342-48978048272`. Each job: the point x 10, levy N1, situations a and b, 10,000 paths, 300 years, chunks of 1,000, the same seed as run 8 (so the zero-effects column is run 8's point, read from its `headline.json` and the 382c tables, and the paths are the same random draws). Not a forecast: both bracket points are **the author's judgement, not a forecast**, illustrative scenarios from OA-20261211-04 (Packages 1 and 2), not evidence-led. The zero-effects point is the reference and is not replaced.

- **Upside:** E3 +0.5, B1 +0.25, T1 +0.25, S1 +0.05. **Adverse:** the exact mirror. Everything else the reference (E1, E2, E4, M1, S1d 0; e 1). Rulings: `keep E3`, `keep B1`, `keep S1` (sheets `model-specs/selected-effects-up.md`, `-adverse.md`).
- Failure is read on the three axes of 382c (author ruling 2026-12-12): severity, persistence, lowest runway from year 50, each as a share of all paths; breach above 0.01% of GDP; the 300-year horizon censors spells that start late. The old flags are shown labelled as retired numerical diagnostics.

## The answer to 379c's gate, plainly

**The failure map moves, but modestly, and not in kind.** At this size of bracket (about half a percent of output, a quarter of a point of payer return, a quarter of the refund dampening, five percent of the bill):

- Situation a: the share of paths that ever breach is 15.86% with no effects, 13.30% upside and 17.78% adverse: a move of -2.6 and +1.9 points, which is about -16% and +12% of the failures. The share still in a 100-years-or-more breach goes 9.72% to 6.92% and 11.82%; the share whose runway falls under 5 years goes 15.91% to 13.33% and 17.85%. The median completion of the six moves -5 and +6 years (95), of the nine -12 and +14 years (222).
- Situation b: failure stays about 1% of paths in all three (0.90%, 0.96%, 1.09% ever breach). The tier shares move by well under a point and by a handful to a few tens of paths, so the signs in b's small tiers (for example the 20%-or-more severity tier rising in the upside) are within what a few paths decide and should not be read as a direction.
- No tier appears or vanishes; the failure is the same slow late drain in every case, with the 100-years-or-more persistence and under-5-years runway tiers still the largest. A signed range of this size does not change what the failure looks like. Whether a move of 2 to 3 points of paths counts as "the map moves" for the gate is the guru's reading; the numbers are above.
- The moves are roughly mirror-image (upside -2.6, adverse +1.9 in situation a's breach share), not exactly: the response is a little stronger on the upside side.

Caveats: one seed, 10,000 paths a point (a tier share of 1% is 100 paths; the common seed makes the paired differences tighter than the shares alone suggest, but small tiers are still thin); the effects are four levers at small values, not the signed ranges of the sweeps; E3, B1, T1, S1 operate as described in `model-specs/effects.md` and the model measures the consequence of a stated effect, not whether the effect is real.

## Tables

## Situation a

| measure | zero effects | upside | change | adverse | change |
|---|---|---|---|---|---|
| six median, calendar years from launch | 95.00 | 90.00 | -5.00 | 101.00 | 6.00 |
| six median, years from the start of replacement | 87.00 | 82.00 | -5.00 | 93.00 | 6.00 |
| six never finish, share (retired flag, numerical diagnostic) | 0.68% | 0.18% | -0.50% | 1.16% | 0.48% |
| nine median, calendar years from launch | 222.00 | 210.00 | -12.00 | 236.00 | 14.00 |
| nine never finish, share (retired flag, numerical diagnostic) | 15.10% | 11.67% | -3.43% | 18.64% | 3.54% |
| political failure share, to the horizon (retired flag, numerical diagnostic) | 16.51% | 13.90% | -2.61% | 18.17% | 1.66% |
| paths with a government draw, share | 0.98% | 1.12% | 0.14% | 0.84% | -0.14% |
| paths with an unpaid refund, share | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| shortfall: maximum gap P90, % of GDP | 14.41 | 12.89 | -1.52 | 15.87 | 1.46 |
| shortfall: expected shortfall of the worst 5%, % of GDP | 26.46 | 26.16 | -0.31 | 27.72 | 1.25 |
| payer share at year 30 | 53.49% | 55.47% | 1.97% | 51.44% | -2.06% |
| bloc at year 30 | 38.93% | 40.55% | 1.62% | 37.19% | -1.74% |
| severity, maximum gap, % of GDP: under 5, share of all paths | 0.16% | 0.07% | -0.09% | 0.36% | 0.20% |
| severity, maximum gap, % of GDP: 5 to 10, share of all paths | 1.98% | 1.28% | -0.70% | 2.11% | 0.13% |
| severity, maximum gap, % of GDP: 10 to 20, share of all paths | 7.85% | 6.67% | -1.18% | 8.80% | 0.95% |
| severity, maximum gap, % of GDP: 20 or more, share of all paths | 5.87% | 5.28% | -0.59% | 6.51% | 0.64% |
| persistence, years in breach: 1 to 9, share of all paths | 0.17% | 0.17% | -0.00% | 0.28% | 0.11% |
| persistence, years in breach: 10 to 49, share of all paths | 1.22% | 1.45% | 0.23% | 1.48% | 0.26% |
| persistence, years in breach: 50 to 99, share of all paths | 4.75% | 4.76% | 0.01% | 4.20% | -0.55% |
| persistence, years in breach: 100 or more, share of all paths | 9.72% | 6.92% | -2.80% | 11.82% | 2.10% |
| runway, lowest from year 50, years: 30 or more, share of all paths | 81.72% | 84.35% | 2.63% | 79.99% | -1.73% |
| runway, lowest from year 50, years: 20 to 30, share of all paths | 1.59% | 1.61% | 0.02% | 1.48% | -0.11% |
| runway, lowest from year 50, years: 10 to 20, share of all paths | 0.66% | 0.58% | -0.08% | 0.59% | -0.07% |
| runway, lowest from year 50, years: 5 to 10, share of all paths | 0.12% | 0.13% | 0.01% | 0.09% | -0.03% |
| runway, lowest from year 50, years: under 5, share of all paths | 15.91% | 13.33% | -2.58% | 17.85% | 1.94% |

## Situation b

| measure | zero effects | upside | change | adverse | change |
|---|---|---|---|---|---|
| six median, calendar years from launch | 78.00 | 77.00 | -1.00 | 80.00 | 2.00 |
| six median, years from the start of replacement | 71.00 | 69.00 | -2.00 | 72.00 | 1.00 |
| six never finish, share (retired flag, numerical diagnostic) | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| nine median, calendar years from launch | 195.00 | 188.00 | -7.00 | 198.00 | 3.00 |
| nine never finish, share (retired flag, numerical diagnostic) | 0.04% | 0.18% | 0.14% | 0.03% | -0.01% |
| political failure share, to the horizon (retired flag, numerical diagnostic) | 1.22% | 1.09% | -0.13% | 1.36% | 0.14% |
| paths with a government draw, share | 0.07% | 0.04% | -0.03% | 0.04% | -0.03% |
| paths with an unpaid refund, share | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| shortfall: maximum gap P90, % of GDP | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| shortfall: expected shortfall of the worst 5%, % of GDP | 3.49 | 4.35 | 0.85 | 3.94 | 0.45 |
| payer share at year 30 | 61.03% | 61.71% | 0.68% | 60.28% | -0.75% |
| bloc at year 30 | 38.69% | 38.53% | -0.16% | 38.32% | -0.36% |
| severity, maximum gap, % of GDP: under 5, share of all paths | 0.04% | 0.05% | 0.01% | 0.08% | 0.04% |
| severity, maximum gap, % of GDP: 5 to 10, share of all paths | 0.08% | 0.02% | -0.06% | 0.10% | 0.02% |
| severity, maximum gap, % of GDP: 10 to 20, share of all paths | 0.35% | 0.26% | -0.09% | 0.47% | 0.12% |
| severity, maximum gap, % of GDP: 20 or more, share of all paths | 0.43% | 0.63% | 0.20% | 0.44% | 0.01% |
| persistence, years in breach: 1 to 9, share of all paths | 0.68% | 0.36% | -0.32% | 0.82% | 0.14% |
| persistence, years in breach: 10 to 49, share of all paths | 0.19% | 0.47% | 0.28% | 0.27% | 0.08% |
| persistence, years in breach: 50 to 99, share of all paths | 0.03% | 0.13% | 0.10% | 0.00% | -0.03% |
| persistence, years in breach: 100 or more, share of all paths | 0.00% | 0.00% | 0.00% | 0.00% | 0.00% |
| runway, lowest from year 50, years: 30 or more, share of all paths | 92.94% | 94.61% | 1.67% | 90.74% | -2.20% |
| runway, lowest from year 50, years: 20 to 30, share of all paths | 2.78% | 2.30% | -0.48% | 3.57% | 0.79% |
| runway, lowest from year 50, years: 10 to 20, share of all paths | 2.21% | 1.37% | -0.84% | 2.85% | 0.64% |
| runway, lowest from year 50, years: 5 to 10, share of all paths | 0.72% | 0.45% | -0.27% | 0.90% | 0.18% |
| runway, lowest from year 50, years: under 5, share of all paths | 1.35% | 1.27% | -0.08% | 1.94% | 0.59% |

