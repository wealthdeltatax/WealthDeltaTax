# 398: What funds the replaced taxes, by decade: the take, the corporate levy and the fund return

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-12 (after the 364c, 370c, 378c retirements)
- **Depends on:** 383c (done: the growth of L); 235c (the effective rate drifts down); 342c and 288c (the run 8 cells)
- **Read:** `results/fund-size/report.md` and its driver; `results/rate-trace/report.md`; `model-specs/pace.md` (items 2 and 3); `results/failure-archetypes/report.md`

## Goal
383c decomposed L's growth but not what pays for the replaced taxes. The author's premise is that private wealth outgrowing GDP is what makes the WDT feasible; the decade table shows the fund's return, not the take, carrying the replacement from about year 20. This brief decomposes the funding of D by source and tests the premise against the paths.

## Design
At run 8's reference point (x 10, N1, situations a and b, the unreactive baseline) and at x 5 and x 30, by decade over 300 years, P10, P50 and P90 paths: the relief by source (M1a the individual take net of refunds, M1b the corporate levy, M1c the fund's income net of retention), the replaced revenue D, the fund return, the running cost; as shares of GDP and as shares of D. Also: payers' wealth over GDP, the net effective rate on gains (235c's drift) and the share of adults paying, by decade. Then three tests: (1) does the take as a share of GDP rise, fall or hold with private wealth, and why (the effective rate drift against the base growth); (2) the steady-state identity L/GDP = (D - take) / (r - g): compare it with each path's L/GDP at years 100 and 200 and with the paths that fail (is a failure a path whose L stays under the identity's value?); (3) what share of D the fund return carries at years 50, 100, 200. A short report with the answer to the author's premise in its first lines.

## Touches
`results/funding-decomposition/` (new: driver, report, tables, a caller workflow); no model file. If the run machinery does not expose M1a, M1b, M1c per year, say so in S1 and ask.

## Stages
- S1: the decomposition and the report. Checkpoint: pushed; check: the parts sum to D plus the change in L (the 383c identity)

## Acceptance criteria
The sources sum to the decade's flows with residual under 1e-6 of GDP; the three tests are answered with a number each.

## Checks to run
The identity; the Actions run.

## Out of scope
Any model change; a policy or setting.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** S1.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** not started
<!-- progress:end -->
