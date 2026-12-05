# 268: The hypothetical governing council: a settled set of parameters in a stated economic situation (combined test)

- **Status:** ready
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** the briefs listed in Needs; their reports say which ideas worked
- **Read:** each of those reports; `results/final-run/` (the full split run, run 5) and `results/dashboard/` (258c's full-run slot)

## Goal
When the individual ideas have been tested or falsified, combine the most effective ones into one hypothetical scenario: a governing council that has settled on particular parameters, given a particular economic situation. The question is: what is the end state and how does it look across paths? **The four headline results of the whole scenario are the p10, median, mean and p90 over paths** (the author, 2026-12-04), for each measure below, from a full run (10,000 paths, the split run), not a screen.

## Design (fixed by the author, 2026-12-05)
1. **Economic situation:** two full runs, 10,000 paths each: (a) 1.1% growth, net financial and pension reading (s about 68.6%); (b) 2.1% growth, all-class reading (s about 98.2%); household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118. Adverse scenarios none and A1 to A4 reported as separate rows (the base case is none).
2. **Council settings:** pace governor G1 plus the stall hold with detector D5_n10_m8 (272c: 8 of the last 10 yearly five-year wealth-growth readings below 0.5%); the pace x the largest with 75% political success under that rule (solve it, with intervals; do not assume 3 to 5); phase two at m 0.1 of x; the corporate levy fixed at 2.82% of GDP from year 1 (270c); the retirement order chosen from 266c's report (pick the best by its verdict and say why); lien settlement as now (262c: no change); no rate trim, no re-entry valve (265c, 269c); tolerance zone as in 267c (report O7 and OD1 on the model's own settings if 274c has landed, else flag).
3. **Outputs:** for each run the p10, median, mean and p90 of: years to replace the six and the nine (and the share never reached), L over GDP and L over L* by decade, fund failure, political success, P14a to P14d, delivered replacement, mean wealth-tax and income-tax equivalent, the burden on the median payer, non-payer savings (273c), taxpayer welfare priced at the supported risk prices (271c), the end-state rate multiple. Compare with the passive base (P0) and with G1 alone, same paths.
4. **Robustness:** the adverse scenarios A1 to A4 on the council; one other seed set at 1,000 paths for the boundary; the levy at 0, 2.82 and 4% of GDP as a sensitivity row (270c).
5. **Dashboard:** both runs appear in the full-run slot as labelled runs.

## Touches
`results/council-scenario/`, a full-run record under `results/final-run/`, the workflow(s) needed.

## Acceptance criteria
- Two full runs (10,000 paths) read and recorded in `results/final-run/`, each with p10, median, mean and p90 for every output in step 3, from the same paths as the P0 and G1 comparison.
- The pace x solved under the council rule, with intervals; the retirement order named with its reason.
- A plain verdict per situation: does a sustainable route exist, at what pace, how many years, with what failure and what burden; and which single lever mattered most (ablate one lever at a time at 1,000 paths).
- Dashboard slot works with both runs; sha256 of the artifact against the log.
- Tests on Actions only (Tests rule 2); start the long runs there and end the chat.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes
Change report
- Task: brief 268c, the hypothetical governing council (combined test).
- Files changed: `results/council-scenario/` (driver `run.py`, `merge.py`, `probe.py`, `report.md`, tables and data); `results/final-run/2026-12-05-run6/` and `-run7/` (the two records) and `README.md` (two rows); `results/dashboard/` (`studies.py`, `studies.js`, `check_headless.py`, `index.html`, `report.md`); workflows `council-scenario.yml`, `-read.yml`, `-dashboard.yml`; `project/brief-suggestions.md`, `project/agents/friction-log.md`.
- What is different now: both situations are run at 10,000 paths with verdicts in `results/council-scenario/report.md`; the dashboard's Full runs tab has a labelled council-scenario table. Nothing under `model/` changed.
- New or changed interfaces: `run.py checks|solve|full|side`, `merge.py DIR`, `probe.py SIT X...`; new record file `results/final-run/<folder>/council.json`.
- Acceptance criteria:
  - Two full runs read and recorded with p10, median, mean, p90, same paths as P0 and G1: **met** (run 47515711843; runs 6 and 7). Shares (success, fund failure) have Wilson intervals instead, and welfare is a one-asset model with no path distribution.
  - Pace solved with intervals: **partly met**. Solved 23.7 (23.2 to 24.0) and 49.5 (49.2 to 49.7), but success steps at x 25 and 50, so the largest x is just under those and the intervals are of an interpolated crossing (report, "The pace").
  - Retirement order named with reason: **met** (ascending, one at a time; but see the report's warning).
  - Verdict per situation and the lever that mattered most: **met**. (a) route in the base only (and A3), the levy, then the stall hold; (b) route in the base only, levy and G1 not separable.
  - Dashboard slot with both runs; sha256 against the log: **met** (records equal the hashes of the merge and read jobs; dashboard check run 47517618490).
  - Tests on Actions: **met** for the dashboard check; `standard-checks` on the pull request: see the pull request.
- Deviations: situation (b) is the all-class reading (author, 2026-12-05); O7 and OD1 not reported on model settings (274c not landed); P0 and G1 run in the same order and x, plus `P0par` at x / 6; the dashboard is outside `Touches` (author agreed); "end-state rate multiple" read as receipts and replaced revenue over today's income tax; `probe.py` was run by hand after the study.
- Risks / follow-ups: phase two under a one-at-a-time x is about six times faster than under the parallel rule, and parallel did better on the six; year-100 levels in (b) are extrapolation; batch dependence of household paths; both follow-ups are in `project/brief-suggestions.md`.
- Instruction friction: one entry (situation (b) contradiction).
- Verification: study run 47515711843 (commit `e7954f31`, artifact zip sha256 `84c1b64136344adf2422d011304342415548574c6d57781d443dcb10038781a2`), read run 47516754226, dashboard check 47517618490 (commit `f88c465`). Later commits: no effect on the run. Local: document check and lane-plan check.
- Overview sections likely needing an update: the replacement results and open questions (council scenario, retirement order, phase-two pace).
- Commit / branch: `code/268-council-scenario`, pull request.
