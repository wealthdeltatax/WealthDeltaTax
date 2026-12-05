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
Progress block (2026-12-05)
- **Done:** read the reports and drivers; branch `code/268-council-scenario`. No driver, workflow or run yet.
- **Next:** author's answers (below), then `results/council-scenario/` driver, neutral checks, workflow, `[run]`.
- **Ask:** (1) situation (b): all-class (+3.509 pp on every class, as the 12-05 decisions line says) or s 98.17% on net financial and pension; (2) the dashboard slot reads model `outputs.json` only, and `results/dashboard/` is not in Touches.
- **Decisions:** order = 266c one tax at a time, ascending (`ro.py` `S-asc`; decisions 12-05), so x is a step of one tax's own receipts, not comparable with the parallel x.
- **Gotchas:** build on `ro.py` `Ordered` (phase-two m 0.1) plus `detect.py` `D5_n10_m8`; both patch `st.Stall`, so compose one class. Levy 2.82 is already `theta['I-D7a']`. 274c not landed: flag O7 and OD1.
- **Not run:** everything. **Resume:** `git fetch && git checkout code/268-council-scenario`.
