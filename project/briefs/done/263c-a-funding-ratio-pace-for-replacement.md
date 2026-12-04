# 263: A funding-ratio pace for replacement (an actuarial rule): test, and try to falsify

- **Status:** done; retired 2026-12-04 (PR 52; FR3 and FR4 give zero fund failure in A1, A2 at x 3 at a cost in never-finish paths; author keeps all four slowdown statistics)
- **Agent:** 4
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

## Implementation notes

### Progress block (2026-12-04)
- **State:** done. The study ran (green) and was read; `report.md` written; change report below.
- **Done:** `results/funding-ratio/fr.py` (rules FR1 to FR5 as a subclass of the 256c council hook; scenarios none, A1 to A4; both growths; stage 1 at 200 paths, stage 2 at 1,000 paths for P0, G1 and the two best rules at the three x nearest each boundary and x 3; one-at-a-time sensitivity around FR2 at x 3), `tables.py`, `.github/workflows/funding-ratio.yml`. Neutral-rule check (a margin that never binds, and FR5 with a G1 that never binds, against P0 at x 5, both growths): 0 differing per-path fields. A 129-run trial (x 2, 3, 4, code 1, none, A1, A2, 300 paths in stage 2) ran in 167 s on 2 cores; the full study is about 1,300 trial-sized jobs, so it goes to Actions.
- **Rule as implemented** (docstring of `fr.py`): FR = (L + PV of expected net receipts over H years) / PV of committed replacement (D plus the step under test, grown at trailing GDP growth); expected receipts = the trailing 5-year mean of net WDT receipts grown at its own trailing 10-year growth (clipped to +-5%); FR4 subtracts one standard deviation of that growth; discount 1% real; the step is held when FR is below the margin, never sped up. FR1 to FR3 carry no separate volatility haircut (the margin is the haircut).
- **Next:** the author reads the verdict and decides which slowdown statistic settles the brief's 10-year test; then merge.
- **Resume:** `git checkout brief/263-funding-ratio`; the artifact name is `funding-ratio-results`.
- **Runs:** funding-ratio study (263c), run id 47405012226, started 2026-12-04, not read. read with `funding-ratio-read.yml` (run 47408349542). `standard-checks` on the pull request: started by itself, not read.

```
Change report
- Task: 263c, a funding-ratio pace for replacement: test, and try to falsify
- Files changed: results/funding-ratio/fr.py (rules FR1 to FR5 on the 256c hook, scenarios, neutral check); tables.py; table_all.csv, boundary.csv, tables.md (outputs, from the artifact); report.md (rule, results, cost of caution, falsification, verdict); .github/workflows/funding-ratio.yml and funding-ratio-read.yml; this brief; project/lane-plan.html (regenerated); project/agents/friction-log.md; project/brief-suggestions.md
- What is different now: the funding-ratio rule is tested. At x 3, 1,000 paths, FR3 and FR4 have fund failure 0.00 in A1 and A2 at both growths (P0 0.6 and 0.2 at 1.1%), success 0.79 to 0.98, and L reaches zero in 5 to 15% of stall paths instead of 18 to 58%. The cost: the six taxes finish at the median in 34 to 35 years but the mean is +4 to +7 years, the p90 +11 to +20, and 6 to 7% of paths never finish in 100 years (1.1%, none); in the stall scenarios 9 to 50% never finish. Reversals are 2 to 3 a path. Most sensitive: the margin and H (about 7 years of mean slowdown each).
- New or changed interfaces: none (python3 -I results/funding-ratio/fr.py --workers 4 --out DIR, then tables.py DIR)
- Acceptance criteria:
  - five rules and two bases (P0, G1), four adverse scenarios and none, both growths, cost of caution: met (tables.md; FR3 and FR4 at 1,000 paths, FR1, FR2 and FR5 at 200 paths)
  - a plain verdict per growth: met. 1.1% partly, 2.1% holds with a cost, and what is not shown (report.md)
  - neutral rule equals the passive base: met, 0 differing per-path fields at x 5, both growths, for the FR rule and FR5
  - falsification: fund failure above zero in A1 or A2 at x 3: not crossed (0.00 at 1,000 paths). Slowdown above 10 years: not crossed on the median (+1, 0) or the mean (+4 to +7), crossed on the p90 (+11 to +20) and by the never-finish share. The brief does not say which statistic: NEEDS THE AUTHOR
- Deviations from the brief: the rule's forecast, window, growth clip, discount and hold-or-take form are my choices (docstring of fr.py); "two bases" read as P0 and G1; stage 2 ran two best rules (FR3, FR4), not all five
- Risks / follow-ups: the held plan has a tail cost the success measure does not show; a smoother rule (a ramp, a hold that releases) could cut the reversals and the never-finish share (suggestion logged)
- Instruction friction: one line added to friction-log (lane-plan files outside Touches, third time)
- Verification: study run 47405012226 green and read (run 47408349542); neutral checks in the run log; the driver ran on Actions (708 s); no tests run locally; check_agent_docs.py and build_lane_plan.py --check run; `standard-checks` on the pull request started by itself, not read
- Overview sections likely needing an update: the replacement-pace governor line (FR3 and FR4 against G1)
- Commit / branch: see PR 52; branch brief/263-funding-ratio
```
