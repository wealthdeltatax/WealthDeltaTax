# 285: Corporate levy sensitivity: the levy rate, the listed base and the credited share at their ranges, and what the levy costs companies

- **Status:** done (retired, in `done/`); the Status line was left at `review (PR open)` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** whether the default `corporate_levy` becomes `credited`, once this reads
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done), 270c (done), 284c
- **Read:** `results/council-scenario/report.md` and `run.py` (the council cases and the two situations); `results/corporate-levy/report.md` and `levy.py`; 284c's change report and `model-specs/corporate-levy.md`; `research/notes/OA-20261205-07-corporate-levy-evidence.md` (283r); 284c's section "What 283r found"; `project/agents/agent-code.md` (study rules in `AGENTS.md`: one study run per brief, dispatch only)

## Goal
Show how much of the 268c headline (success, completion time of the six and the nine, fund failure) rests on the levy once it is built as paper 6 describes, across the range of the levy rate, and say what the levy costs the companies that pay it. The reference is 268c's constant 2.82% of GDP.

## Design
Analysis only: nothing under `model/`. Driver `results/corporate-levy-credited/run.py` on 268c's council (G1 plus the stall hold, ascending order, phase two as in 268c (no pace has been chosen: a council decision, 277c)), both situations (a, b), scenario none and A1 to A4, seed 20261118.
1. **Cases (same paths):** constant 2.82% (reference, today's default); credited at central; tau at 4% (central, the schedule's tau_0) and 15% (legacy RATES Balanced, labelled); MC_0 / GDP_0 at 63.6% and 175.3%; s_in at 41.2% and 11.6%; the low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy) and the high corner (tau 15%, MC 175.3%, s_in 11.6%); no levy. 283r has no distribution, so these are low and high values, not P10 and P90: say so. 284c's magnitude check puts the central net levy near 0.24% of GDP against 2.82%: extend the x grid downward until a cell reaches 75% or x reaches 1, and say which. Five seeds of 200 paths first to find the boundary x of each case (75% line), then 1,000 paths by three seeds at the three x nearest each boundary (270c's method).
2. **Report per case:** success (Wilson interval), fund failure, years to replace the six and the nine with the never-share, the boundary x, and the levy's share of receipts by decade (net, gross).
3. **The drain on companies.** For the gross levy: percent of GDP; as a share of the corporate profit base (gross operating surplus, 20.4% of GDP, range 20.4 to 23.2%); as a multiple of the corporation tax it replaces (3.37% of GDP, I-D7b) and of what companies pay today (£87.9bn in 2024-25, 19.3% of trading profits: a liabilities-to-trading-profits proxy, labelled so); by decade, P10, median, mean, P90; and in stall and crash paths (A1 to A4) against calm paths. State net of the credit what falls on shareholders inside the household base (nothing, by the credit) and outside it.
4. **Verdict table:** for each of the two situations, the 268c headline rows under the credited levy at the low corner, central and the high corner beside 268c's constant-levy rows.
5. Not splittable: one driver, one table.

## Touches
`results/corporate-levy-credited/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/` (the study and read callers for this driver, from the 268c caller), `project/agents/friction-log.md`. Not `model/`.

## Stages and session budget
- S1: driver, tables and caller; dispatch the 200-path boundary search (five seeds, all cases); push. Checkpoint: the run id.
- S2: read it; fix the three x nearest each boundary; dispatch the 1,000-path by three seeds run; push. Checkpoint: the chosen x and the run id.
- S3: read it; tables, the drain, the verdict table, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Acceptance criteria
- The neutral check: the `constant` case reproduces 268c's success and fund-failure figures for the same paths (0 differences), else stop and report.
- Every case in Design 1 reported for both situations; the ranges are those of 284c's section "What 283r found", quoted with the note id OA-20261205-07.
- The drain table exists for all four adverse scenarios and the calm base.
- Every figure names its run id, brief and commit; the study starts by dispatch; nobody waits.

## Out of scope
Changing the default; incidence on shareholders beyond the credit (270c did the pass-through case); the phase-in timing study (270c); the higher-rate frontier (286c).

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

### Progress block (code, 2026-12-06, after S2)
- **Done:** S1 read (study 47646139086, commit `a94f7c8`, green, artifact files sha256 on the log: `boundary.json` b2e33ef6..., `checks.json` d9d1d347..., `tables.md` af2272f5...). Neutral check: **0 differences** (a: 236 political failures and 2 fund failures; b: 193 and 0; first 1,000 paths, seed 20261118, 268c's x_used 23.7 and 49.4). Wiring check true. The 75% boundaries (x*, a / b; five seeds x 200 paths, scenario none): constant 23.30 / 48.92; credited central 16.69 / 36.41; tau 15% 16.97 / 38.50; MC 63.6 16.57 / 36.27; MC 175.3 16.61 / 37.41; s_in 41.2 16.67 / 36.32; s_in 11.6 16.80 / 36.57; low corner 16.56 / 36.17; high corner 19.51 / 41.50; no levy 16.94 / 35.77. All 20 searches solved (the x grid was extended down to 1 and no case needed it below 10). Copies of the S1 files are in `results/corporate-levy-credited/stage1/`.
- **S2 written and pushed (`7404b23`):** `stage.json` = `final`; `run.py` `final()` (387 runs of 1,000 paths, seeds 20261118, 20261125, 20261201: the three x nearest each boundary for all 20 searches; the verdict cases constant, low corner, central, high corner at their own x and at 268c's, calm and A1 to A4); `tables.py` builds the per-case report, the levy share by decade, the verdict table, the drain tables, `summary.json` and `cases.csv` in the same run.
- **Run:** study **47648161003**, **started, not read**. Artifact `corporate-levy-credited-results`; the log prints `summary.json`, `cases.csv` and `tables.md`.
- **Next (S3):** `gh run view 47648161003 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir`; read `tables.md`; write `results/corporate-levy-credited/report.md` (verdict, drain, ranges as low and high values of 283r, OA-20261205-07), commit `tables.md` and `cases.csv`; change report; pull request. If the run failed or `final.json` says runs were skipped, report it and rerun only for that reason.
- **Decisions:** 268c's adverse scenarios shock the households' growth and the fund's return, not the return the levy reads, so a crash leaves the levy as in calm paths. The driver therefore also shocks the levy's return with the scenario (A1 years 30 to 49 no gain; A2 year 40 minus 30%; A3 years 20 to 59 at 0.5%; A4 years 30 and 60 minus 20%): `shock` runs are the drain and the main verdict reading, unshocked runs (268c's reading) sit in brackets. Stated as a judgement in the report. 268c's conclusion in S1: the credited levy (net about 0.14% of GDP against 2.82%) moves the boundary to nearly the no-levy value; fund failure at the credited boundary is 32 to 40% (a) and 12% (b), against about 0% at the constant levy.
- **Gotchas:** nothing is run locally (only `check_agent_docs.py` and `build_lane_plan.py --check`); a commit message with `[run]` starts the study. A later change to the driver changes the run only if it alters numbers: say "no effect on the run" for anything else.
- **Not run:** everything that needs the model.
- **State:** branch `code/285-corporate-levy-credited`, `7404b23` pushed.

- **S3 done:** study 47648161003 (commit `7404b23`, success) read by 47653013283 (artifact files sha256: `tables.md` e6b01148..., `summary.json` 724078c4..., `cases.csv` 2ff654a4...). Report `results/corporate-levy-credited/report.md`; `tables.md`, `cases.csv` committed.

## Implementation notes

```
Change report
- Task: 285c, corporate levy sensitivity: the 268c headline under the credited levy, and what the levy costs companies
- Files changed: results/corporate-levy-credited/ (run.py, tables.py, stage.json, stage1/ boundary.json checks.json tables.md, tables.md, cases.csv, report.md); .github/workflows/corporate-levy-credited.yml (the study caller); this brief
- What is different now: the 268c headline has a second reading under the credited levy. At the central credited levy (about 0.2% of GDP gross, 0.14% net) the 75% pace falls from 23.3 to 16.7 (a) and 48.9 to 36.4 (b); fund failure at that pace is 34% (a) and 12% (b) against about 0%; the nine does not complete in a (never 100%). Only the levy rate matters across the 283r ranges; the high corner (tau 15%, MC 175.3%, s_in 11.6%) gets 19.5 and 41.5, still under the constant.
- New or changed interfaces: none (analysis only, nothing under model/)
- Acceptance criteria: neutral check, constant reproduces 268c: met, 0 differences (a 236 and 2, b 193 and 0). Every case of Design 1 for both situations: met (20 searches, 387 runs, ranges quoted with OA-20261205-07). Drain table for A1 to A4 and calm: met (tables.md section 4, central and high corner; the low corner and constant in the calm table). Run id, brief and commit on every figure; study by dispatch/[run], nobody waited: met.
- Deviations from the brief: (1) the levy's return is shocked with A1 to A4 (shocked rows main, unshocked in brackets): 268c's scenarios do not touch the return the levy reads. (2) Adverse-scenario drain tables are given for central and the high corner, not all ten cases. (3) "no levy" added by the brief; x grid extended to 1 as asked: no case needed it below 10.
- Risks / follow-ups: fund failure at the credited boundary (34% a, 12% b) is not what the 75% line tests; a joint rule would lower the pace. The net-share mean at decade 90 (central, a) is distorted by near-zero denominators: use medians. Ask for the author: whether the default corporate_levy becomes credited (this says it cuts the pace by about a quarter and the nine does not finish in a).
- Instruction friction: none new (asked: the read and study workflows worked as documented).
- Verification: local, only check_agent_docs.py and build_lane_plan.py --check. Actions: boundary search 47646139086 (a94f7c8) read; final study 47648161003 (7404b23) read by 47653013283. Later commits touch the brief and report only: no effect on the run.
- Overview sections likely needing an update: corporate levy status; 268c headline caveat
- Commit / branch: code/285-corporate-levy-credited, PR below
```
