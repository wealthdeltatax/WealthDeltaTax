# 288: The headline baseline run and the headline table (the numbers the first paper opens with)

- **Status:** hold; released by the guru when 350c, 354c and 356c are merged and the pre-release audit is done (the author wants as few headline runs as possible and accepts the delay)
- **Agent:** 5
- **Needs:** 359c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c, 277c, 279c (done), 280c, 284c, 285c, 286c, 287c (done), 293c, 294c, 295c, 296c (done: 293c, 296c); and the phased threshold plan (`model-specs/phased-threshold-plan.md`) decides whether it is released before or after that study
- **Read:** `results/council-scenario/report.md` and `run.py`; `results/final-run/README.md` and `how-to-run.md`; the reports of 285c, 286c and 287c (`results/replaced-revenue/report.md`); `project/decisions.md` (the author's headline list of 2026-12-05); `project/agents/agent-code.md`

## Decisions (author, 2026-12-06): these supersede the Goal and Design below until redrafted
- Six taxes first: they must go to avoid double counting. The headline is how long the six take to replace, then how much of the other three over what period, to judge the size of the public beneficiary bloc. Transition burden is reported as an output (peak and cumulative extra burden, net of retired taxes); compensation (rebates, loans for political stability) is an investigation, not a model concern.
- The 75% line has outlived its usefulness: new success criteria are being defined (guru and author); until then 288c reports distributions, not pass or fail.
- No single phase-two pace and no single net effective rate: present the information so later people can work within a defined space (293c, 294c).
- Horizon: extend past 100 years to put a number on completion (295c); report the median, the never-share and the share done by each of 100 to 300 years.
- The levy is being recalibrated (293c); `credited` is not the default until the author reads it.
- Pounds base: low priority, for scale; use the current GDP and state the year.

## Run it as few times as possible (author, 2026-12-07)
The headline is expensive to read and re-state, so it runs once, on the final levers, and again only when a later merge changes a number it quotes. It waited for 311c effects levers and 314c GDP draws (merged 2026-12-08) and still waits for 321c government spending that does not grow with GDP (the author's spending hypothesis, layer 2), 312c smooth pace rule, 313c promise for the whole life, 315c `maj50` and decile incidence, and 319c the threshold map. The author accepts that it is pushed back as the model is refined. Parked briefs (316c, 317c, 318c, 320c) do not gate it; the headline marks what they would have settled as open. Each run gets its own folder under `results/final-run/` and a row in its README.

## What the presentation will read (author, 2026-12-08; the data contract)
The final presentation work (after 288c) draws one explorable chart in three or four dimensions: the author's hand-picked, evidence-backed point, with the P10 to P90 range across paths at the point and the range across every lever. It adds no model run, so this run must write the data it needs. Read `model-specs/lever-register.md`: its last section lists five files to write under `results/final-run/<run>/` (`point.json`, `fan.csv` with quantiles by year not medians, `ribbons.csv` one-at-a-time sweeps around the point, `cube.csv`, `levers.csv`). The run's design (Design, item 1) therefore adds: the point plus one-at-a-time sweeps of every lever in the register across its range, at 1,000 paths a cell, and the point itself at 10,000. Every effect lever is swept on both sides of zero (author ruling 2026-12-08; 333c opens the three that were bounded at zero). Ribbons are labelled "range across the grid, not a probability". Until the author hands the point over, the run uses the grounded case (effects 0, environment from the pack, policy at the register's defaults) as a placeholder point.

## Goal
One baseline, a map and not a forecast: the grounded case (a pure continuation of today's data, every effect at zero), with situations (a) and (b) as the band ((b) the author's closer match to current UK reinvestment, the central reading; (a) the cautious bound). Never a single number, no pass line.

## Design
Analysis only: nothing under `model/`. Driver `results/headline/run.py` on the 268c council.
1. **The run.** Both situations, 10,000 paths in chunks of 1,000, seed 20261118, scenario none and A1 to A4, horizon 300 years. Levy: `tranche` (the default, N 3, 2 and 1) with the constant 2.82% beside it as a labelled comparator. Schedule ceiling: the 294c grid (3.5 to 7.3% of wealth a year), no single baseline. Cost rule `fund_cost: government` (g 1, Y 10) beside `own`. The redistribution regime (`tau_m` above 100%) is a separate labelled region, not in the headline. Trusted means: one commit; the same run in a different chunking (two chunks of 5,000 against ten of 1,000) is byte-identical in every output; no chunk has one path.
2. **The table (per situation), in the order the author set:** (1) the six first: the share of paths replaced by years 25, 50, 75, 100, 150, 200, 300, the median, P10, P90 and the never-share; then the three: the same, and the share of the nine replaced over what period. (2) The marks, as tiers: the promise (unpaid refunds: count, total, peak, run, 310c), running cost (the reliance on government, 304c), political failure (a pause: size and years), time to replace as a rate. (3) The payers and the net WDT by decade; the net effective rate (mean and median payer, in percent of wealth and income, by wealth band). (4) The beneficiary bloc as a curve by year, with `half` and `maj50` (the author's political benchmark, at least 50% of households with a net cut of at least half their old bill after the WDT; 315c) beside it, and the transition burden (M17). (5) `fixed` against one descent (the map is 319c). (6) The pounds are low priority: the current GDP, the year stated.
3. **Status of each number:** settled (reproduced across chunking and seeds), provisional, or open with the named dependency (the parked briefs, and any later merge). Nothing labelled settled rests on a lever that is not the default.
4. **Plain statements** the first paper may open with, each with its row and an interval; a statement that fails is written as it is, with the never-share.
5. **The official record:** `results/final-run/<date>-run<N>/` with a run-record.md saying which levers were in and which were open.

## Touches
`results/headline/` (new), `results/final-run/` (new run folder and its README row), `.github/workflows/` (the study and read callers for this driver, from the 268c caller), `project/agents/friction-log.md`. Not `model/`.

## Stages and session budget
- **S0 (set up now, author 2026-12-09; the run is not dispatched):** open the branch `code/288-headline`; build the driver, tables and caller on the final-run writer (334c, `out/final_run.py`) so the whole run is one command; the grounded point (the author's confirmed values, `model-specs/hand-picked-point-draft.md`: reserve 0.5%, £10m descent start, government grant 20 years, (b) central and (a) cautious), `line_growth` and `promise_regime` as parameters that read the merged levers when 338c and 339c land (an unset lever is a labelled gap, not a silent default); the ribbons both ways (e and S1 separate), the cube, the fixed plus named descents and one coupled cell, the `pace_carry` row, the `persons` row, the uncapped fund with the cap as a row, the fans to year 150 and the fund on a log axis; the tripwire and a tiny dry run of the whole driver (`results/final-run-dry/` method, 50 paths, 30 years) that writes all five files and reads them back; the workflow, with no `[run]` token and no dispatch. Push the branch with the progress block `State: set up, waiting on 319c, 338c, 339c`. The writer must accept a second point (a set of lever values) and write its point record and fans beside the first, without code changes, for 342c (OpenAI note OA-20261209-03; the selected-effects run after 288c). **Do not dispatch the 10,000-path run and do not put `[run]` in a commit message.** The guru releases the run when every Need is merged.
- S1 (after the author's rulings and the Needs merged): driver, tables and caller; dispatch the 10,000-path run in both chunkings; push. Checkpoint: the run ids.
- S2: read both; the byte-identity check; the table, status labels, statements, run record; change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The byte-identity check across chunking passes.
- The table and the status labels exist for both situations; every number has its run id, brief and commit.
- The statements list exists and each is supported by a row.
- The report says which of the author's three headlines are settled, provisional or open.

## Out of scope
Paper text; the dashboard (282c reads the result later); changing a lever to improve a number; a model change.

## Report back
Change report as in `AGENTS.md`. A target that is missed is reported with the numbers.

## Author rulings, 2026-12-08 (after the OpenAI notes 12 to 15)
- Chart: a heatmap explorer over `cube.csv` (two axes and a slice selector, an outcome selector, an optional 3D mode), the hand-picked point as a marker, the P10 to P90 bands beside it.
- Threshold descent: fixed plus a defined set (for example 40, 100 and 200 years, and one coupled cell); the full map stays in 319c.
- Promise: if 313c finds no coverage holds the promise in every path for 300 years, report three labelled regimes: the strongest feasible standing rule, an explicit government backstop, a qualified promise; the author frames after seeing them.
- Pace carry: default off; one extra labelled row with `pace_carry: on`.
- e (spending elasticity) and S1 (spending share): separate ribbons, never combined; the cube uses e only; a note says they overlap.
- 335c is not a gate; its result is reported beside the headline.
- Fund: `fund_cap` (336c) is built and swept; the fund is read on a log axis and the fan charts to year 150, the run goes to 300.

- Lines (335c, 2026-12-08): the headline point uses `line_growth: cohort` (lines keep their place); `persons` is shown once as the labelled row 'lines as persons' (the old arm: the lowest lines outgrow the index and `fixed` reaches 100% payers).

- Political block (author, 2026-12-09): 50% is a measure, not an indicator of sustainability; a block of 20 to 30% who benefit visibly is already influential. Report the bloc and `maj50` share as P10/P50/P90 fans by year (not only whether 50% is crossed), the first year the share is at least 20, 30, 40 and 50%, the lowest share after the first pass (P10 and median over paths), and the years above 25 and 33%. The writer (334c) carries the fans; add the thresholds to the headline table.
- Fund (author, 2026-12-09): S is sized to guarantee refunds and should rarely run dry; L is the leftovers. The headline reports how often L tops S up and S is short (340c), and the fund as a multiple of GDP, with the targets as 340c finds them.

- Wealth growth (author, 2026-12-09): the arm's aggregate wealth growth is anchored to the external evidence rate (341c). The headline point uses `line_anchor: external` and `line_growth: cohort`; the old arm shown once as a labelled row.

## Purpose of the speculative effects (author, 2026-12-09)
The effects levers are speculative on purpose. The sweeps, on both sides of zero, map what each assumed effect would do to the fiscal result and where it would break even; they are not forecasts and a ribbon's middle is not an estimate. 288c is the grounded reference (effects zero) with those sweeps around it. After the author has read the map, the author argues from the evidence for a likely combined set of effects, and that set is run once, together, against the reference (342c, after 288c). Nothing in 288c estimates an effect or settles which are likely. The capital-allocation channel (OA-20261209-02) is a stage-two mechanism the author accepts; it is not in 288c and is checked against E3 and E4 for double counting before any value is selected.

## Pre-release audit (guru, after 340c and 341c merge, before the run is dispatched)
The run is long, so before releasing it the guru reads the merged main against the S0 driver and answers: (1) any lever added, renamed or re-ranged since S0 (register, `levers.json`, the 333c ranges, the stale `effect_note`) that the driver or `levers.csv` misses; (2) the headline point's levers match `model-specs/hand-picked-point-draft.md` after 339c, 340c and 341c (promise regime rows, `line_anchor`, `line_growth`, fund cap row, the old arm row); (3) the fund and the cap readings stay sane at year 300 under the 341c anchor (receipts and fund at a credible multiple of GDP); if not, 288c waits; (4) the writer takes a second point (342c) and the tiny dry run still equals a direct run; (5) the descent set, `maj50` durability and coupled cells are the 319c rows wanted; (6) the run budget and job split are re-estimated and the `[run]` token is used once. Anything found goes into a short brief or a driver fix first. The aim is one run, not a rerun.

- Fund (author, 2026-12-09): 349c (S sized on the refunds, L bounded) gates this run and the headline runs with the cap flag on (register central I-D8n); the setting 349c recommends and the author rules on is the headline's fund, the council's old cap-off case a labelled row.

- Refund promise (author, 2026-12-09): the refund promise may fail; failures are minimised and measured. Every headline output reports the government borrowing that would cover refund failures (`promise_regime: backstop`, unlimited, 339c): the share of paths and by year, the peak year's borrowing and the total (% of GDP), the peak outstanding claim and whether it is repaid, as P10, median, P90 and worst path, against 3.5% of GDP (debt interest). It is a point record and fan output (`point.json`, `fan.csv` series 'borrowing'), a ribbon output (the borrowing share and peak across each lever) and a cube column. The refund-unpaid share stays as a secondary count. The writer (334c) must be able to carry the series; S0 checks and, if the claim series is not in the writer's contract, adds it to the contract and the dry run.

- Pace x (author, 2026-12-10): x is a swept council parameter, not a picked number; fan, ribbons and cube carry it as an axis (grid 5, 10, 20, 30 at least, 356c map). The point needs one labelled reference x or the same few x; the author rules after the 350c read. The pre-release audit waits until 350c is merged.
- Author 2026-12-10: the levy is `tranche`, N 1, 2, 3 swept with the constant 2.82% as comparator; x swept; both are council parameters and the point is a labelled reference, not a choice. S1 adds the with-death reading (M5d, a second line on O5 and O8, never shown unlabelled). 359c maps x by N first.
- Audit started 2026-12-10: `model-specs/288c-pre-release-audit.md` (verdict so far no-go until S1; levy differs across 356c, 350c and the S0 point; S1 contents and five rulings listed there).
- Audit additions from OpenAI notes OA-20261210-05 and -06 (recorded 2026-12-10, not rulings): (1) freeze a machine-readable point record (value, class, source per coordinate) that reconciles with the register and `hand-picked-point-draft.md`; (2) record a judgement on the year-100 and year-300 wealth/GDP paths, (b) labelled a mechanical extrapolation, author to rule; (3) reconcile the whole flow (levy, refunds, returns, costs, grants, borrowing, reserve, closing stocks), borrowing never shown as revenue; (4) M17 transition burden, net effective rates and the borrowing series present in point, fan, ribbons and cube, read back; (5) corporate levy configuration sign-off; (6) lever coverage against levers.json, register, 333c ranges and the ledger, every fixed coordinate labelled; limits to state: one-seed point vs three-seed sweeps, M5 and M8 in-life only (author to accept for the first run), income-by-wealth approximation, durability proxies, transition burden prominent; the written go/no-go goes in the progress block. No new study.

## S1 instruction (guru, 2026-12-11; after 359c's numbers are read for the grid values)
Author rulings 2026-12-10/11: the levy is `tranche`, N 1, 2, 3 swept, constant 2.82% a comparator; x swept (5, 10, 20, 30); both are council parameters, the point is a labelled reference, nothing is chosen. Scope: (1) the x by N grid, both situations, gives the headline outcomes in full; the one-at-a-time lever ribbons run around the labelled reference, with x and N as their own ribbons. (2) Wire `o` and the fund size s; the rest of the unwired levers (tau_m, k_ln, tau_0, route shares and r_def, GDP draw history, n, p) are wired from stored solves if cheap, else written as skipped cells with a reason and a ledger row. (3) Add `line_anchor external`, `line_growth cohort`, `promise_regime backstop` unlimited, `incidence_scope nine`, the fund as A2 s 6 cap off (a labelled choice), `l_bound`, `cap_release`. (4) Carry x and N as axes in fan, ribbons and cube; headline pages per situation get x and N dimensions. (5) Borrowing series, M17 and the with-death reading (M5d, second line on O5 and O8) in point, fan, ribbons and cube. (6) `point_record.json`: value, class, source per coordinate. (7) The run's metadata lists the ledger rows that move numbers. (8) Return route: prove on the dry run that the full outputs reach the repo (artifact host is blocked from agent workspaces): a results branch commit or another tested route. (9) Dry-run acceptance: a per-year flow identity (receipts, refunds, returns, costs, grants, borrowing, reserve release, closing stocks), the second point through the writer, read-back of every file, dry equals a direct run. (10) Run plan: budget with the grid, job split under the 355-minute cap, one `[run]`; report before dispatch. The `fund_cap` `replace` rows wait for 360c's verdict to be labelled.

## Implementation notes
<!-- progress:start -->
- **Done:** S0. `results/headline/` (run.py, dry_tables.py; 292c's tables.py kept), `.github/workflows/headline.yml` (the full run: `[run]` or dispatch, with a `chunk` input; not released) and `headline-dry.yml` (the tiny dry run: `[dry]` only). Dry run 48305720709: 86 jobs in 9 s, 50 paths, 30 years, all five contract files written and read back, no cell failed.
- **Next:** S0 merged (PR 116). Wait for 341c and 351c (fund checks) to merge, add 350c if the author rules it gates; then S1: wire `line_growth` (338c) and the 339c regimes, read 294c's solved schedules for the schedule levers, dispatch the 10,000-path run in both chunkings (`--chunk 1000` and `--chunk 5000`).
- **Decisions:** `--mode` has no default and `full` needs `--confirm-full 288c`. Point 10,000 paths of seed 20261118 in chunks; ribbons and cube 1,000 paths a cell pooled over three seeds. Payer flag of each year as 303c and 317c (not 334c's `payer0`). Unwired levers are skipped cells with a reason in ribbons.csv.
- **Gotchas:** first dry run failed on a 1-D `payer0` sliced as 3-D; second failed only the effects both-signs check because the dry sweep took two values on one side. Both fixed; the full run is unaffected.
- **Not run:** the 10,000-path run (not released), the byte-identity check, the model suite and tripwire (no model code touched; standard-checks on the pull request, not read).
- **State:** set up (S0 merged), waiting on 341c, 351c; the borrowing measure, `line_anchor` and the 349c fund setting are to be wired in S1
<!-- progress:end -->

```
Change report
- Task: 288c S0, set up the headline run (not dispatched)
- Files changed: results/headline/{run.py,dry_tables.py} (292c tables.py untouched); .github/workflows/{headline.yml,headline-dry.yml}; this brief
- What is different now: the whole headline run is one command (`run.py --mode full --confirm-full 288c`) writing point.json, fan.csv, ribbons.csv, cube.csv, levers.csv, headline.json and run-info.json; a dry run of the same driver passes on Actions.
- New or changed interfaces: `headline.yml` (not started by a plain push; `[run]` or dispatch, input `chunk`); `headline-dry.yml` (`[dry]` or dispatch)
- Acceptance criteria: S0 only: driver, tables, caller and dry run built and read back: met (run 48305720709). The criteria of the full run (byte identity, table and labels, statements, headline status) are not yet applicable.
- Deviations from the brief: levers not wired in S0 and written as skipped cells: tau_m, k_ln, tau_0 (294c schedule rebuild), fund running cost o, route shares and r_def, GDP draw history, promise regimes (339c study underway), line_growth (338c not merged), fund reserves n, p, s; the coupled cell is 317c's milestone 1, floor 0, dwell 5 (a choice, to be confirmed); transition burden M17 and the net effective rate are not in headline.json yet
- Risks / follow-ups: wiring of the skipped levers in S1; run time of the full run is unknown (dry is 9 s); memory of a 5,000-path chunk; the point is one seed against the contract's three (ribbons and cube pool three)
- Instruction friction: none
- Verification: dry run 48305720709 read (run-info.json, headline.json, tables.md decoded, sha256 checked); the full-run caller skipped on every push (no `[run]`); check_agent_docs run
- Commit / branch: code/288-headline
```

- Levers record (344c, 2026-12-10): `levers.csv` is built from the register's tables, not from `levers.json`; 20 keys had no row. The register now has rows for the merged levers (fund cap, reserve and l bound, promise regime, levy phase, retirement order and pace); S1 adds a test that every key of `levers.json` is named in a register row or listed as a constant, and reads `levers.csv` defaults from the run's actual values, not the register's words. `schedule_family` and `threshold_basis` have no reader: leave them out of the record or label them.

- Promise regime (author, 2026-12-10): the headline's main reading is `backstop` unlimited (the government borrowing a failure needs); the fund-only `rule` and the `capped` form are labelled rows. The nine's non-payer saving (354c) gates this run.

- Pace (341c S3): the headline point uses the pace the author picks from the pace map under the headline setting (356c), not a 75% solve. The old x (23.7 and 49.4) stays as a labelled row.

- Scope statement (author, 2026-12-10): the nine taxes stand; the other receipts (behavioural and consumption excises, non-tax receipts) do different jobs and stay. The headline and its table state it plainly: the nine are 31.46% of GDP, about 10 points of GDP remain unreplaced (exact split from 357r). 'Full replacement' means the nine.

- Scope statement, numbers (357r, OA-20261210-04, 2026-12-10): the nine are about 31% of GDP (30.96% on the OBR October 2026 outturn; the pack's 2025-26 forecast says 31.46%); about 9% (9.14% outturn; 9.74% on the pack) of GDP stays standing: consumption and behaviour excises at least 2.2%, environmental receipts 0.6%, non-tax receipts (interest, dividends, operating surplus) 4.1%, the rest labour, financial-sector and sectoral levies and unitemised taxes. ATED (about £0.2bn, 0.007% of GDP) is the one remaining property-ownership tax and is named, not replaced; dividend and savings tax are inside income tax; student-loan repayments are not a tax. The pack's receipts source, vintage and denominator are not recorded: the headline quotes the pack's figures and says so.
- Fund cap (OA-20261210-01 flagged): the earlier ruling that the headline runs with the cap on stands only until 350c reads; the author rules the headline's cap setting after reading 350c (349c found the cap on fails the promise and empties the fund).
