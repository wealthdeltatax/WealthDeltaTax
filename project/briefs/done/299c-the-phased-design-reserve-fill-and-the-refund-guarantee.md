# 299: The phased design: reserve fill, refund guarantee and payers as the threshold falls

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06 (redrafted 2026-12-07)
- **Depends on:** 293c, 296c, 298c, 300c (done). Stage 3 uses 294c's reshaped schedules and 301c's levy phase-in: read them when merged, otherwise leave them out and say so
- **Read:** `model-specs/phased-threshold-plan.md` (the plan and the author's rulings); `results/threshold-path/report.md`, `run.py`, `tables.py` (298c: the driver pattern, the payer step function, the limits); `results/corporate-levy-tranche/report.md` (K and the net levy); `results/beneficiary-bloc/report.md` (the early-fill finding is in 301c's branch notes); `results/council-scenario/run.py` (the council, `fund_fail`, `insolvent_year`); `model/model_v3/core/threshold.py`

## Goal
Show what happens to the reserves, the refund guarantee, the payers and the corporate levy's share of inflow as the threshold is lowered along calendar paths, assuming political support, as a map for the council. Choose no path.

## Decisions (author, 2026-12-06)
- In the first phase the fill rate of the reserves matters more than tax replacement: it is the proof of the refund guarantee. Political support is assumed (no stall detector).
- Start about £10m (proof of concept, swept); end about £150,000 (half a house price: two buyers or a dependant, no mortgage; swept); calendar paths first, a council-triggered rule later. Retirement coupling is a council decision: show both when the model allows it.
- Success is the vector, as a map, no pass line (`project/decisions.md`, 2026-12-06).

## Facts from the merged briefs that shape this one
- 298c: `threshold_path: descending` (`w_start` a multiple of the end threshold, `years`, `shape`); the payer set moves in 14 steps; `fixed` already reaches 100% of adults as payers by year 100 (the threshold is indexed to GDP per head and wealth outgrows it), so the end state is not "half the households"; a 67-times start has 0% payers until about year 5.
- 298c limit: the bloc and burden were launch-flag outputs; 303c (merged) made M16 and M17 path-aware (`support.bloc`, `support.burden` take the payer flag of each year). Report them.
- 301c (branch notes): at a full-breadth launch with an empty fund, 22 to 23% of paths in (a) fail in year 2 at every levy size (3.8% in b; 0 with the constant levy): the first crash's refunds fall due before the fund fills. A high start threshold should shrink this, since few payers owe few refunds; this study measures how much.
- The retirement rule is decoupled today (the six retire as cash allows). A coupled rule is not implemented: show decoupled only, and name the coupled variant as a later brief.

## Design
1. **Base cell.** The 268c council (x solved at the 268c pace for the fixed end state, then also x 10 and 20 as fixed paces), situations a and b, scenario none; the central schedule; the tranche levy at net 1% of GDP (K from 293c); end threshold £150,000 (ratio 1.0); decoupled retirement.
2. **Threshold paths (the core grid, 200 paths).** `w_start` in {6.7, 13.3, 33.3, 66.7} times the end threshold (£1m, £2m, £5m, £10m), `years` N in {20, 40, 60, 100}, `shape` in {log_linear, slow_early, slow_late}, plus `fixed`. Both situations.
3. **One at a time around the base cell (200 paths).** End threshold ratio {0.5, 1, 2, 4} (£75k to £600k, as many as the base builds: say which do not); net levy {0, 0.5, 1, 2}% of GDP; the pace x {5, 10, 20}; at the two paths nearest the extremes of the core grid.
4. **Reported per cell and decade:** the fund (size in % of GDP and years to a stated reserve, say 5% of GDP: name the field of the record you use); the refund coverage: the share of paths with no unpaid refund or cost in years 1 to 5, and by year 30, and the share where a stated crash (A1 to A4 at x 10) is fully refunded; payers (% of adults, by decade) and net WDT receipts; the levy's share of inflow; the six's replacement median and never-share as a secondary row.
5. **Seed reserve.** For each path, the smallest launch reserve (% of GDP) that gives 99% and 99.9% of paths no unpaid refund in years 1 to 5 (solve by search over the seed; the model's reserve opening balance, say which parameter). The guarantee's cost in the early years and how a high start shrinks it.
6. **Stage 3 (when 294c and 301c are merged).** Repeat the base cell with 294c's mid and steep reshaped schedules at M2 2 and 3, and with 301c's levy phase-in (`ramp`, P 10 and 20). If not merged, leave them out.
7. Not splittable: one map.

## Touches
`results/phased-design/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/phased-design.yml` (study caller, from 298c's), `project/agents/friction-log.md`. Nothing under `model/`; if the seed reserve cannot be set without a model change, stop at S2 and report the exact change.

## Stages and session budget
- S1: the driver, caller and a 40-path smoke of the base cell and one descending path; the early check; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S2: read it; the core grid and the one-at-a-time sweeps at 200 paths (split across jobs if one exceeds the Actions limit); dispatch; push. Checkpoint: the run id.
- S3: read it; the seed-reserve search at the cells that matter (the grid's extremes, the base cell); stage 3 if 294c and 301c are merged; dispatch; push. Checkpoint: the run id.
- S4: read it; tables, the map, the report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run.

## Inputs and early check
268c's stored numbers. Early check: `fixed` with the constant levy reproduces 268c's boundary row (the 298c driver did, 0 differences); a degenerate descending path (`w_start` 1, `years` 1) equals `fixed`. Stop and report if not.

## Acceptance criteria
- The early checks hold.
- For the core grid, both situations: fund fill (years to the stated reserve), refund coverage in years 1 to 5 and by year 30, payers by decade, net receipts, the levy's share, with run ids, brief and commit.
- One-at-a-time sweeps for the end threshold, the net levy and the pace.
- The seed reserve for 99% and 99.9% for the extremes and the base cell; the report states how the starting threshold changes it.
- The report says plainly which outputs are not reported (none; bloc and burden are path-aware after 303c) and that retirement is decoupled only.

## Checks to run
The study on Actions; `standard-checks` on the pull request (it runs the lever smoke). Nothing by hand.

## Out of scope
The council-triggered rule and coupled retirement (a later brief); behavioural response, restructuring ahead of an announced path; a chosen path; 

## Open questions
If the 14-step payer set makes the paths indistinguishable below a certain `w_start` or N, report which cells coincide, not a spurious difference.

## Implementation notes
<!-- progress:start -->
- **Done:** S1: driver, tables, caller. Smoke run 47775156721 (commit 72e1696) read: green, every early check 0 cells differing, stored D5 row difference 0, seed 0 equals unset, ~1 s a cell at 40 paths. S2 launched: a `[run]` push runs core, crash and oat as three matrix legs at 200 paths.
- **Next:** open the PR, read standard-checks once, then say READY TO MERGE or NEEDS THE AUTHOR.
- **Smoke notes (40 paths, not conclusions):** fund 265% (a) and 420% (b) of GDP at year 30 on fixed; year 1-5 refund cover 70% (a) and 92.5% (b) on fixed; a 2% seed did not raise cover in a (67.5%); 5m/N40 start has 0% payers in year 1.
- **Decisions:** all thresholds in pounds, model `ratio` = pounds / 300,000 (the brief's "ratio 1.0 = 150k" is a factor 2 from the lever: 150k is ratio 0.5; the end sweep 75k, 150k, 300k, 600k is ratio 0.25, 0.5, 1.0, 2.0; levers.json lists 0.25, 0.5, 1.0, so 600k may not build: the run reports it under "failed"). Base x = 293c stage-1 `x_star` interpolated in K = 1.0 / 6.09, floored to a tenth. w_start = start pounds / 150,000 (exact, not 6.7). Stated reserve = closing stock S + L at 5% of GDP (`r['S_gdp']`). Seed reserve = `S0` of `waterfall_fund`, wrapped from the driver (no model change needed). OAT extremes: `w10m_n100_log_linear`, `w1m_n20_log_linear`; the OAT keeps the base x and the paths' multiples. Stage 3 (294c, 301c) left out: both are unmerged branches.
- **Gotchas:** the workflow can start only by `[run]` push until it is on `main` (dispatch 404s). The base cell's x is interpolated, not re-solved: say so in the report.
- **S2 read (run 47776972501, commit 79dbdd6, green, no failed cells; early checks all 0):** refund cover in years 1-5 is 83-84% in (a) and 97.5% in (b) in EVERY cell, fixed or descending, whatever the net levy (82.5% at 0%): the start threshold does not raise it, against the brief's expectation. Fund fill 2 years (fixed) vs 3 (10m start); fund at y10 65% GDP fixed vs 23% at 10m/N100. Payers: 0% until year 5-10 at 5-10m starts; by year 100 payers 100% (fixed too). The cause of the unpaid items (refund vs cost, and why a 0-payer path has them) is not yet known: S3 prints it (columns refund/cost unpaid in `tables.md`). 600k end built (no failed cells). The legs' artifacts cannot be downloaded from here (blob host blocked): read from the log.
- **S3 smoke read (run 47789201790, 40 paths, green):** the unpaid items in years 1-5 are running-cost shortfalls (30% of paths at seed 0 in (a)), not refunds (5% at seed 0, 0% from a 0.5% seed): `cost_unpaid` is the operating cost o x (S+L) not met from the year's cash or L (S is for refunds only), in crash years of low receipts. The brief's measure (refund or cost) therefore plateaus (about 80% at a 20% seed); report BOTH it and refund-only cover (tables now carry both). A seed raises the cost base, so it does not cure the cost shortfall. The support stage runs (bloc, burden path-aware).
- **S3 added:** driver stages `seed` (grid of S0 0-20% of GDP on base and the two extremes, both situations, per-path scalars) and `support` (path-aware bloc M16 and burden M17, 303c merged: the brief now asks to report them); merged main (303c, 294c).
- **Not run:** core, crash, oat, seed search; nothing run locally.
- **State:** full run 47791186489 read; report, tables and change report written; PR next.
- **S3 caution:** 99.9% of paths needs at least 1,000 paths to resolve (200 paths cannot show 0.1%); read the S2 failure shares first and size the search accordingly.
- **Resume:** branch `code/299-phased-design`, first action `git fetch origin main`

Change report
- Task: 299c, the phased design: reserve fill, refund guarantee and payers as the threshold falls (map, no path chosen)
- Files changed: `results/phased-design/{run.py,tables.py,report.md,tables.md,run-47791186489/*}` (driver with stages smoke, core, crash, oat, seed, support; tables; report; the five legs' tables and csv), `.github/workflows/phased-design.yml` (study caller), `project/agents/friction-log.md` (one entry), this brief's notes. Nothing under `model/`.
- What is different now: a map of fund, refund cover, payers, receipts, levy share, bloc and burden along calendar threshold paths; a seed-reserve search.
- New or changed interfaces: none (analysis only).
- Acceptance criteria: early checks hold (0 cells differing, stored D5 row 0): met. Core grid both situations with fund fill, cover in years 1-5 and by year 30, payers by decade, net receipts, levy share, run id, brief, commit: met (`run-47791186489`). One-at-a-time sweeps end threshold, net levy, pace: met (all four end thresholds built). Seed reserve for 99% and 99.9%, extremes and base cell, with how the start changes it: met for the refund guarantee (0.5% of GDP, the same at every path); the brief's combined refund-or-cost measure does not reach 99% at any seed to 20% (a cost shortfall the seed worsens): reported, not met as a target. Outputs not reported: none (bloc and burden reported, four cells a situation); retirement decoupled only: stated.
- Deviations from the brief: stage 3 (294c reshaped schedules, 301c phase-in) not run: 301c not merged. The base pace x is interpolated, not re-solved. Bloc and burden at four cells, not the whole grid. The seed stage reports refund-only cover beside the brief's measure.
- Risks / follow-ups: the cost-shortfall rule (S is for refunds only; cost is a share of S + L) drives the early failures and is not a reserve-size question; a brief on it, and the coupled retirement rule, are the follow-ups. 99.9% needs the 1,000-path seed stage only.
- Instruction friction: one entry added (legs print same-named files; artifact download blocked).
- Verification: studies on Actions only: smoke 47775156721 (read), S2 47776972501 (read), S3 smoke 47789201790 (read), full run 47791186489 (read; green, no failed cells). standard-checks on the pull request: not yet read. Nothing run by hand.
- Overview sections likely needing an update: the phased-threshold plan; the fund and refund guarantee.
- Commit / branch: `code/299-phased-design`, PR to be opened.
<!-- progress:end -->
