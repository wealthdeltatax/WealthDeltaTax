# 273: Non-payer wealth and saving paths: who crosses the threshold, and are their savings enough (259c follow-up)

- **Status:** done; retired 2026-12-05 (PR 56; non-payer crossings add 3.6 to 6.3% to the net wealth base by year 30; omission not harmless for the base, second order for the boundary)
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** 259c (done)
- **Read:** `results/welfare-check/report.md` section 5; register items I-D4b, I-D4c, I-H2a1..10; `model-specs/` household arm description

## Goal
The household arm follows 14 payer lines; non-payers (about 47.6% of adults at W_min £150,000, holding about 8.5% of wealth) have no wealth, saving, pension or age path. The author needs to know (1) how many non-payers cross W_min over 30 years as wealth grows, which adds to the tax base, and (2) whether non-payer savings are adequate and how WDT changes them.

## Design
Build, outside the model, a non-payer cohort by age and wealth band from the WAS tables already in the register (and the ONS and Resolution Foundation figures read in 259c, with new fetches cited): wealth path by age, saving rate by income decile, pension accrual. Project 30 years at the model's growth cases (1.1% and 2.1%). Report: share crossing W_min by year; the added tax base as a share of payer wealth; non-payer saving adequacy (the share with under £1,000 and under three months' income) with and without WDT, using M4a/M4b tax saving; whether pension wealth counts toward W_min (find the rule in the repo and state it; if none, flag NEEDS THE AUTHOR).
**Falsify:** if crossings add under 1% to the tax base over 30 years, say the arm's omission is harmless.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green.

## Touches
`results/non-payers/` (driver, tables, report, workflows). Nothing under `model/`.

## Acceptance criteria
- Crossing share by year at both growths, the added base, and the adequacy table.
- A plain verdict: does the omission of non-payer paths matter for the boundary.

## Out of scope
Changing the model; papers; the LDW 99% correction (author ruled: policy threshold is £150,000).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

```
Change report
- Task: 273c, non-payer wealth and saving paths
- Files changed: results/non-payers/crossing.py (driver), tables.py, report.md, crossing.json, crossing.csv, tables.md; this brief. No model/ change; no workflow (the driver takes 10 s, so it ran in the session).
- What is different now: the share of today's non-payers who reach W_min is projected 30 years at the two growth cases, with the added base and a tax-weight proxy; an adequacy table with and without WDT; the pension rule stated.
- New or changed interfaces: none.
- Acceptance criteria: crossing share by year at both growths, the added base, the adequacy table: met (report sections 1 and 2, tables.md), with two lenses (net, gross) and both readings of the growth (all-class, corrected net-financial-and-pension). Plain verdict: met: omission not harmless for the wealth base (net 3.6 to 6.3% by year 30; the falsifier fails), 0.6 to 1.2% on the revenue-weight proxy at year 30, second order for the boundary (arithmetic, not a model rerun).
- Deviations from the brief: no explicit saving-rate and pension-accrual paths: the repo holds no joint age, income and saving table, so the WAS age-wealth cross-section (Table 2.11) stands in and the saving flows enter only through M4b and M4c arithmetic; the Resolution Foundation figures are the 259c reading, not re-fetched; no Actions run.
- Risks / follow-ups: for the author: (1) pension counts in the base by decisions.md line 36 and in the model's threshold test; confirm the policy wording says so; (2) crossings depend on W_min being indexed to GDP per head (indexed to prices, they rise); (3) a bottom-up non-payer account (saving by income decile, inheritance) would need data not in the repo; (4) the share at or above the threshold from Table 2.11 is 55.7% against I-D4b 52.4%.
- Instruction friction: none
- Verification: driver and tables run (10 s); the above-threshold share and payer base compared with I-D4b and the model base (payer wealth 11,364 bn, 26.05 m adults); check_agent_docs.py and build_lane_plan.py --check: see the commit. Not run: any test, rough-run (no model change).
- Overview sections likely needing an update: the household arm's omission of non-payers (now sized).
- Commit / branch: brief/273-non-payer-wealth
```
