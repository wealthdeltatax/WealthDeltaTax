# 269: A re-entry valve: temporary partial restoration of a retired tax in a long stall

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 255c, 253c (reversals are counted), 256c if landed
- **Read:** `results/council-corrected/report.md` (reversals per path, the unmet commitment measures); `model-specs/swf-redesign.md` section 6 (phi_k, the reversal rule)

## Hypothesis
In a long stall the model lets a commitment be paused or reversed but never lets a retired tax come back, so the failure shows up as unmet commitments. A re-entry valve, a temporary partial restoration of the most recently retired tax (a share r of it, for a fixed term), could keep fund failure at zero at the cost of credibility. Test whether it is worth having, and what it costs.

## Design
Corrected inputs (255c), household arm, 200 paths, A1 to A4 and none. Valve rules: **V1** restore a share r (0.25, 0.5) of the last retired tax when L over L* falls below 0.5 for 2 years, for 5 years, then hold; **V2** the same but restore the tax with the smallest efficiency cost first (the order of 266c or of 261c if landed); **V3** phase two only (restore the VAT first). Measure: fund failure, unmet commitment (P14a to P14d), the restored share of D (so the replacement is shown as delivered net of the valve), how often the valve fires (per path and in the none scenario, the false alarm), and the replacement time with and without it. Count each use as a reversal, as the model does; also report the political-failure test with and without counting valve uses as failures, so the author can see how much of the success figure depends on the convention. Headline summaries are reported as **p10, median, mean and p90** over paths (the author, 2026-12-04), with the share of paths where a measure is never reached beside them.
**Falsify:** if the valve does not remove fund failure in the stall scenarios or fires in more than 10% of paths in the none scenario, say so.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/reentry-valve/` (driver, report, csv, workflows). Nothing under `model/` unless the valve cannot be a wrapper; then a default-off switch with a test.

## Acceptance criteria
- Three valve rules at two shares, five scenarios, both growths; the false-alarm rate; both success conventions.
- A plain verdict: is the valve worth its credibility cost.

## Out of scope
Constitutional or legal design of the valve; papers; the register.

## Report back
Change report as in `AGENTS.md`.
