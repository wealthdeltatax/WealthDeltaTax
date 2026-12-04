# 263: A funding-ratio pace for replacement (an actuarial rule): test, and try to falsify

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c (retired; `results/council-corrected/`), 253c (G1 to G5); read 256c (a council tuned to a stall) when it lands and reuse its detector if it is on main, but do not wait for it
- **Read:** `results/council-corrected/report.md` (G1 beat passive in 18 of 18 pairs; G2 and G3 no better; fund failure not zero in a stall); `results/council-two/report.md`; `model-specs/swf-redesign.md` section 6 (steps, the pause level, L* = max(3A, n(D + Delta)))

## Hypothesis
A step of replacement is taken only while a funding ratio FR = (L + the present value of expected net receipts over H years) / (present value of committed replacement over H years) stays above a margin. The expected receipts come from trailing realised receipts and trailing growth, with a haircut for volatility. A rule of this kind slows commitments before the fund is empty. Expected result: six taxes in 25 to 40 years, much less unmet commitment than G1, fund failure at zero in a stall.

## Design
Corrected inputs (255c: s 68.64% for 1.1%, 98.17% for 2.1%, net financial and pension), household arm, `median_mid`, the 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, 200 paths, then 1,000 for the best rules at the three x nearest each boundary. Rules (information up to the year only): **FR1** H of 10, margin 1.2; **FR2** H 20, margin 1.2; **FR3** H 20, margin 1.5; **FR4** FR2 with the expected receipts at the trailing mean minus one standard deviation of the trailing growth; **FR5** FR2 plus G1. Against P0, G1. Scenarios none, A1 (zero growth years 30 to 49), A2 (30% fall year 40), A3 (0.5% growth years 20 to 59), A4 (two 20% falls). Report fund failure to two decimals, delivered replacement (phi6 at years 30, 50, 100; years to complete the six), pauses and reversals, P14a to P14d, L over L* at the lowest point and recovery, success against 75%, and how far FR slows the plan in the none scenario (the cost of caution). Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if the best rule still has fund failure above zero in A1 or A2 at x 3, or its slowdown in the none scenario is more than 10 years for the six, say the hypothesis is false and say which part of the base fails (the base, not the pace). Report which rule parameter the result is most sensitive to.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/funding-ratio/` (driver, report, csv, workflows). Nothing under `model/`.

## Acceptance criteria
- Five rules and two bases, four adverse scenarios and none, at both growths, with the cost of caution.
- A plain verdict per growth: holds, partly, false, and what is not shown.
- With the rule neutral each equals the passive base (0 differences).

## Out of scope
Rate-cut rules (265c); phase two (260c); the register.

## Report back
Change report as in `AGENTS.md`, with the Actions run ids.
