# 255: The headline boundary and the council study at the corrected reinvestment shares (1.1% and 2.1% growth), with graceful-slowdown measures

- **Status:** ready (starts when PRs 43 and 42, briefs 251c and 253c, are merged; the guru merges them when `standard-checks` is green)
- **Agent:** 3
- **Needs:** 251c, 253c (merged)
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** 251c (`results/headline-cases/`), 253c (`results/council-two/`), 254c (`results/double-count/corrected.py` and `mapping.csv`), 252c (`results/gap/`)
- **Read:** the three reports above; `results/double-count/report.md` (what the corrected s means: the total share of the yield the household reinvests, the overlap taken out); `project/inbox/from-openai/OA-20261203-01-two-reinvestment-headlines-and-proactive-council.md` on the `inbox/openai` branch

## Goal
251c and 253c used the 247c reinvestment share, which double counts (254c). Their "50% and 85%" cases reach only about 0.4 to 0.5% and 1.5 to 1.6% growth, so neither run answers the author's hypothesis at the real headline cases, 1.1% and 2.1% a year. 254c puts the corrected shares at about 71 and about 100. Run both studies there, at scale.

## Design
Use the corrected inputs of 254c (`corrected.py`: the overlap taken out) at **s of 71 and 100** (with s 0 as the reference), and calibrate the s at 1,000 paths so the realised growth (the 237c measure) is 1.10% and 2.10% within 0.05 points; say which s was used and the match.
1. **Headline boundary (251c's method):** 1,000 paths, three seeds, x of 1 to 10 (the 251c grid), boundary with a 95% interval, success and fund failure with Wilson intervals, P14a to P14d, L by decade, the rate trace. Also the same at the **all-class reading** (252c): the extra gain on all four classes matched to 1.10% and 2.10%, so the author's range (net financial and pension against all classes, **the author asked to quote the range**) is measured at both growths. Four cases in all: two growths by two readings.
2. **Council (253c's method):** P0 (passive), G1 (pace governor on the forecast), G2 (k 3), G3, at x of 2, 3, 4, 5, 6, 8, 200 paths first, then 1,000 paths for P0 and G1 at the three x nearest the boundary. With the adverse scenarios A1 (zero growth years 30 to 49) and A2 (a 30% valuation fall in year 40). G4 is out (it breaks the fund at every case in 253c). G5 only if cheap.
3. **Graceful slowdown (author, 2026-12-03: design for a stall).** The design question is not survival at 75% in a stall but a clean slowdown. For every case and adverse scenario, report: fund failure (refunds or running costs unpaid; the one thing that must not happen), the share of paths where commitments are paused or deferred in an orderly way (not abandoned after being delivered), reversals per path, the years a commitment is unmet and the share of committed revenue unmet (P14a to P14d), and L over L* at the lowest point and its recovery. State what 1.1% and 2.1% growth do to each, and whether G1 keeps fund failure at zero in A1 and A2.
4. **No fixed pace (author):** the target is not a pace. Report for every case the delivered replacement (share of the six taxes replaced by years 30, 50 and 100, years to complete) beside the boundary, so the reader can pick a pace; do not recommend one.
5. A two-by-two for the paper: growth (1.1%, 2.1%) by council (passive, G1) at the boundary x with its interval, and a line for what fails under each adverse scenario.
Clean up: the stale header comment of `council-two.yml` ("x of 1, 2, 3, 5 and 10") if it is still there; no change to rules.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with the workflows 251c and 253c added (`headline-cases.yml`, `council-two.yml`, and their read jobs), write the run ids as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when they are green. Nothing under `model/` changes.

## Touches
`results/headline-corrected/` and `results/council-corrected/` (drivers that import the 251c, 253c and 254c ones, reports, csv), their workflows under `.github/workflows/` (outside the usual Touches, approved as for 249c). Nothing under `model/`.

## Acceptance criteria
- Four headline cases (two growths by two readings) at 1,000 paths and three seeds, each boundary with an interval, and the match error of the growth.
- P0, G1, G2, G3 at the corrected shares with A1 and A2, with delivered replacement and the graceful-slowdown measures beside every success figure.
- The two-by-two table, and the plain statement on the hypothesis at each growth: what the council changes and what it costs, and what is still not shown.
- Equality: the s of 0 point equals the 251c s of 0 point (count of differences, expected 0).

## Out of scope
A recommended pace; reversing replaced taxes; adjusting A; changing the register or the model.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.
