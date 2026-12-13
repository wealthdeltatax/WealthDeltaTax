# 398: What funds the replaced taxes, by decade: the take, the corporate levy and the fund return

- **Status:** ready
- **Agent:** 2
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

## Next in this agent's plan (guru, 2026-12-12 night)
The author is away; the guru merges only when the author asks, so do not wait for a merge. When this brief is finished (its PR open, its checks read, its progress block set to review), start the next brief on the list at once and keep going down the list:
1. 401c size-dependent return (`project/briefs/open/401*`)
Rules for the run of work: (1) If the next brief's Needs are not merged yet, stack: branch from your own open PR's branch, and say so in the PR; if the Need is another agent's, do the part of the next brief that does not need it (its S1 design note or reading), push it, and go to the one after. (2) Stop at any stage that says it stops for the author or the guru (a design note to be accepted, a grid to be approved, a ruling): push it, set the progress block to say what waits and for whom, and move to the next brief. (3) Poll your own runs to the end and read them (the author lifted the no-polling rule for this session for each agent). (4) Update every brief's progress block as you go; if all remaining briefs are blocked, write what blocks each in your last progress block and stop.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: driver, workflow and report (`results/funding-decomposition/`). Two Actions runs, both six jobs (a and b at x 5, 10, 30), 0 failures, read: 49077266609 (first) and 49077627515 (rerun adding the 383c stock identity and F4; numbers unchanged). Sources identity residual 0 (by construction); stock identity residual at most 4.7e-08 % of GDP; M1c re-derives with residual 0. The three tests are answered with numbers.
- **Next:** the author reads `report.md`.
- **Decisions:** x 10 is the reference; x 5 and x 30 read alongside. The D_MIN mask (0.05% of GDP) marks shares n/m where D is tiny.
- **Gotchas:** the sources identity is true by construction; the stock identity is the real check. Artifact download is blocked, so figures are from the logs. One seed.
- **Resume:** none.
- **Not run:** other seeds, the proactive council, any setting but run 8's.
- **State:** review (PR 184, `standard-checks` green, read; NEEDS THE AUTHOR to read the answer on the premise; diff inside Touches)
<!-- progress:end -->

## Change report
- **Files:** `results/funding-decomposition/run.py`, `tables.py`, `report.md`; `.github/workflows/funding-decomposition.yml`. No model file, default or number changed.
- **Runs:** 49077125023 (smoke, read), 49077266609 and 49077627515 (full, read). The rerun is cited because the first run lacked the stock-identity check; the numbers did not change.
- **Answer:** the take falls with wealth in a and rises then falls in b; the fund's net income carries D from about year 61-70 (a) and 81-90 (b), on a fixed 4.74% return at L of 1,800-3,100% of GDP, which 401c tests.
- **Not run:** see the report's last section.
