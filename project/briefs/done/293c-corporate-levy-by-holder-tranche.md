# 293: Corporate levy by holder tranche: recalibrate `credited` and sweep the space

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none; the reconciliation reading in Design 1 is the default, the agent states if the register or paper 6 says otherwise
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 284c (done), 285c (done)
- **Read:** `model-specs/corporate-levy.md`; `model/model_v3/core/levy.py` and `revenue.py` (levy argument); `results/corporate-levy-credited/report.md` (what 285c found, and its old single-rate rule); `papers/legacy/6_Corporate_Architecture.md` and `6a_Corporate_Architecture_Appendix.md` (tranches, section F `tau_f`, B.2 the final charge); `research/notes/OA-20261205-07-corporate-levy-evidence.md`; `website/notes/pages/CORP.md`

## Goal
Replace 284c's one-rate rule (`tau_0` on every holder, a judged `s_in` credit) with the tranche structure of paper 6, and sweep its parameters, so the corporate levy's contribution is mapped as a share of GDP and set beside what UK companies pay today.

## Decisions (author, 2026-12-06)
- The 285c/284c calibration to today's UK corporation tax was only an anchor; it is being refined. 285c's levy rate was one `tau_0` on all holders: a bound, not a calibration.
- Native attributed holders: the company pays, the holder reclaims it against their own WDT; net to the fund zero. Assume 100% native attribution (conservative: unattributed native pays the higher rate).
- Foreign attributed holders pay `tau_f`. Foreign unattributed holders pay `tau_h` (the final charge). `tau_m` is anchored to `tau_h`, so that nobody can gain by moving assets into a company and owning them unattributed from abroad.
- The company chooses its provisional rate `tau_prov` to match its expected cash flows as well as it can, since it has the information. If every holder were native taxpayers it could set `tau_prov` = 0: it owes nothing and the holders get no credits.
- The aim is a valid region where the levy contributes up to x% of GDP, shortening the replacement time, compared with current UK business taxes to estimate magnitude and behavioural effect; ideally the gross drain on companies is on par with current business expenses. Sweep as many of the variables as is feasible so the author sees how they interact.

## Design
1. **Rule (default reading, stated in `corporate-levy.md` at S1).** Per path and year the gain `dMC_t` is as in 284c. Holder shares come from the ONS data of 283r: native `n` (41.2%, all native attributed), foreign `f = 1 - n` (58.8%), of which a share `a` is attributed. Net to the fund: `M1b = f * (a * tau_f + (1 - a) * tau_h) * dMC / GDP`. Gross cash the company pays: `tau_prov * dMC`, with `tau_prov = n_cred + f*(...)` the blend that matches expected liabilities (so native credits and foreign final charges reconcile to it); report gross, credit and net separately. A loss year pays and refunds nothing, as in 284c. State the reading in one paragraph and put the formula in the spec before any code.
2. **Lever.** `corporate_levy: constant | credited | tranche`; `constant` stays the default and its outputs are unchanged (neutral check, 0 differences against 268c on the same 1,000 paths). `credited` keeps working as 284c so 285c reproduces.
3. **Register rows** (`tau_f`, `tau_h`, `a`, `n`, `m`) with ranges: `tau_f` and `tau_h` as ratios of one another (tau_h anchored to the schedule's `tau_m`; the author wants the ratio swept, not a point); `a` from 0 to 1; `n` 41.2% central with the ONS range; `m` as 285c (63.6, 84.1, 175.3).
4. **Sweep.** The 268c council, both situations (a, b), scenario none, 200 paths for the grid and 1,000 for the nearest cells to each boundary (the 285c method). The grid crosses `tau_f`, the `tau_h` to `tau_f` ratio, `a`, `m`, and `n`. Report for each cell: net levy and gross cash as % of GDP (mean and by decade), the boundary pace, success, fund failure, six and nine completion times, and the drain on companies against the corporation tax it replaces (3.37% of GDP) and against what companies pay today (£87.9bn in 2024-25), as 285c's drain table. Name the region where net levy is 0.5, 1, 2 and 3% of GDP and where the gross drain is within 1x and 2x of current business taxes.
5. Not splittable: one rule, one sweep.

## Touches
`model/model_v3/core/levy.py`, `core/revenue.py`, `runner/` (the lever only), `model/model_v3/levers.json`, `model-specs/corporate-levy.md`, the register rows file, `results/corporate-levy-tranche/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `.github/workflows/corporate-levy-tranche.yml` (the study caller, from 285c's), `tests/model/model_v3/` (the levy test), `project/agents/friction-log.md`. The model budget table in `architecture.md` may need a row change.

## Stages and session budget
- S1: spec and register rows, the `tranche` rule and its unit test, the neutral check as part of the test; push. Checkpoint: spec and code pushed; check: `python -I project/tools/check_agent_docs.py`.
- S2: the study driver, caller and the 200-path grid; dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S3: read it; fix the cells nearest each boundary; dispatch the 1,000-path run; push. Checkpoint: the chosen cells and the run id.
- S4: read it; the regions, the drain table, report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
`m`, `n`, overseas share 58.8%: `research/notes/OA-20261205-07-corporate-levy-evidence.md`. Early check: at `a = 0` and `tau_h = tau_0` with `n` = 0 the rule must equal 284c's `credited` at `s_in = 0` (0 differences); at `n = 1` net is zero. Stop and report if either misses.

## Acceptance criteria
- `constant` and `credited` outputs unchanged (0 differences); the two special cases above hold.
- The spec states the reconciliation reading; the report names where it departs from paper 6 if it does.
- The regions for net levy 0.5, 1, 2 and 3% of GDP are given with their parameter ranges, both situations, with run ids, brief and commit.
- The drain on companies is reported against today's UK business taxes for every cell in a named region.

## Checks to run
The levy unit test and the neutral check through `standard-checks` on the pull request; the study runs on Actions. Nothing run by hand.

## Out of scope
Making `tranche` the default (the author decides after reading the report); `tau_h` as a deterrence calibration (paper 6a); incidence beyond the credit; changing the schedule.

## Open questions
Whether `tau_prov` should be an output of the rule (the blend) or a free parameter swept for the cash-flow match: do the blend and say so.

## Implementation notes
<!-- progress:start -->
- **Done (S1, code, 2026-12-06):** spec of the `tranche` rule in `model-specs/corporate-levy.md` (written first, `4f39041`); rows `I-D7g` tau_f (4/15/70), `I-D7h` ratio tau_h/tau_f (1/2/6), `I-D7i` a (0/50/100), `I-D7j` n (41.2/41.2/46.3), with display, judgement list, count pins (330), page cards, fixture, tripwire hashes (inputs and levers) re-pinned; `core/levy.py` (66 of 80 lines): `setting` returns `kind: tranche` and the `tau_m` ceiling, `lines` branches to `tranche()`; `credited` keeps its expression order, so it is bit-identical; `runner.RUN` reads the four rows; `tests/model/model_v3/test_levy.py` T1 to T5 (special cases, hand case and blend, equal K gives equal net, refusals, revenue wiring), budget row 70 to 120 in `architecture.md` with the three totals. Local: `check_agent_docs.py` and `build_lane_plan.py --check` exit 0; the register was regenerated with `model/tools/build_inputs.py` and the cards with `website/build/page_cards.py` (generators, no model run).
- **Next (S2):** `results/corporate-levy-tranche/` `run.py` (reuse `results/corporate-levy-credited/run.py`), `tables.py`, `.github/workflows/corporate-levy-tranche.yml`; the 200-path grid; push with `[run]`; record the run id as "started, not read". **Design:** the council sees the levy only through the net receipt, so the five-way grid acts on pace, success, fund failure and completion times through `K = (1 - n)(a tau_f + (1 - a) tau_h) m` alone; gross and credit are memo lines. S2 runs the boundary on a K grid (two situations, five seeds of 200 paths), then `tables.py` maps every five-way cell to its K (net, gross, tau_prov and the drain exactly from `lines`; pace by interpolation). Checks in the run: the neutral check (`constant` against 268c's stored counts, 0 differences), the two special cases through the council (n 0, a 0, tau_h = tau_0 against `credited` at s_in 0; n 1 net zero), and pairs of different cells with equal K giving equal runs.
- **Decisions:** `tau_prov` is the blend (an output), as the brief says. tau_h = ratio x tau_f, refused above the lever grid's largest `tau_m` (0.9). Native credit rate is `tau_0` (paper 6's floor for the provisional levy). `n` low equals central (41.2: the ONS 2024 value is the lowest of the series), high 46.3 (2014).
- **Outside Touches, needed by the register checklist (`session-rules.md`):** `project/restructure/move-tripwire-baseline.json` (inputs and levers hashes), `tests/model/data/` (count pin, fixture hash), `data/input-register/inputs-display.yml`, `model-specs/judgement-decisions.md`, `model-specs/inputs.md`, `website/notes/pages/{CORP,FISC,UNCER}.md` (generated cards). 284c's commit changed the same set. `revenue.py` needed no change: it already takes the dict.
- **Not run:** the unit tests and every model run (Actions only; `standard-checks` on the branch is the first test).
- **Resume:** branch `code/293-corporate-levy-tranche`, first action `git fetch origin main`
- **S2 read (code, 2026-12-06):** study 47670560243 (commit d40347f, stage `boundary`) green and read. Neutral check 0 differences (a 236/2, b 193/0); special cases 0 and 0 in both situations; equal-K cells (K 0.14 realised three ways) 0 paths differing; `levy.lines` net = K U, gross = m tau_prov U. 17 K cases + the constant levy, both situations, all boundaries solved. Boundary x* (200 paths x 5 seeds): constant a 23.3 / b 48.4; K 0 a 16.9 / b 35.6; K 0.5 (net 3.0% of GDP) a 23.3 / b 47.2; K 0.9 a 29.2 / b 56.8. Sweep: 900 feasible cells of 1,200; regions for net 0.5, 1, 2, 3% of GDP in `stage1/tables.md`. Stage-1 files copied to `results/corporate-levy-tranche/stage1/`.
- **S3 (code):** `stage.json` set to `final`; `tables.py` gains a stage-2 section (`final.csv`, x* at 1,000 paths x 3 seeds feeding the pace of the regions); caller prints `final.json final.csv tables.md cases.csv`. 324 runs of 1,000 paths (18 cases x 2 situations x 3 x x 3 seeds).
- **S3 run:** study 47673345418 (stage `final`, branch `code/293-corporate-levy-tranche`, commit 878d56c), started, not read. **Resume (S4):** `gh run view 47673345418 --log > run.log`, `python -I project/tools/decode_read.py run.log outdir` (`final.json`, `final.csv`, `tables.md`, `cases.csv` printed); copy `final.npz` is in the artifact only (tables.py reads `out/final.npz`, or `stage2/final.npz` if copied); then the regions at the final x*, the drain table, `report.md`, change report, pull request. A section that failed is printed in `tables.md` ("This section failed").
- **S3 run read (code, 2026-12-06):** 47673345418 green, 306 of 306 runs, 18 minutes; outputs copied to `results/corporate-levy-tranche/stage2/`. S4 done: `report.md`, `tables.md`, `cases.csv`.
<!-- progress:end -->

### Change report
```
Change report
- Task: 293c, the corporate levy by holder tranche: recalibrate `credited` and sweep the space
- Files changed: model/model_v3/core/levy.py (tranche rule), runner/runner.py (lever rows), levers.json, tests/model/model_v3/test_levy.py (T1 to T5), model-specs/corporate-levy.md, register rows I-D7g to I-D7j and their pins (inputs-display.yml, judgement-decisions.md, inputs.md, fixture, count pin, tripwire hashes, website cards CORP, FISC, UNCER), architecture.md budget row; results/corporate-levy-tranche/ (run.py, tables.py, report.md, tables.md, cases.csv, stage1/, stage2/, stage.json); .github/workflows/corporate-levy-tranche.yml; this brief; project/agents/friction-log.md (none added).
- What is different now: `corporate_levy: tranche` exists (default stays `constant`); the sweep shows the levy's effect is K = (1 - n)(a tau_f + (1 - a) tau_h) m alone, and maps K to pace, success, fund failure, completion times and the drain on companies. Pace follows net levy: about +2 (a) and +4 (b) per 1% of GDP; tranche at net 3% matches the constant 2.82% levy within a point. Fund failure is 33 to 37% (a) and 9 to 12% (b) at the tranche boundaries, 0% with the constant levy.
- New or changed interfaces: lever `corporate_levy: tranche`; rows I-D7g (tau_f 4/15/70), I-D7h (ratio tau_h/tau_f 1/2/6), I-D7i (a 0/50/100), I-D7j (n 41.2/41.2/46.3).
- Acceptance criteria: `constant` and `credited` unchanged, 0 differences, both special cases 0 paths differing: met (run 47670560243 for the neutral check and special cases; the levy unit test and `credited` bit-identity through standard-checks on the pull request: started, not read). The spec states the reading; the report names the departures: met. Regions for net 0.5, 1, 2, 3% of GDP with parameter ranges, both situations, run ids, brief, commit: met (ONS-range cells; the all-n sweep in tables.md). Drain against today's UK business taxes for every cell in a named region: met (cases.csv, gross_over_ct_today for all 900 cells; the regions table).
- Deviations from the brief: the five-way grid is mapped to one-dimensional K (tested: equal-K cells give 0 differing paths) instead of run cell by cell; n 30 and 60 added as a stress outside the ONS range; stage 2 ran 306 runs (not all x brackets the line).
- Risks / follow-ups: regions are calm-path means; where stage 2 does not bracket, stage-1 boundary used; fund failure 33 to 37% in (a) with the tranche levy needs a reading beside the 75% line; no avoidance response.
- Instruction friction: none.
- Verification: check_agent_docs.py and build_lane_plan.py --check run locally (exit 0); study runs 47670560243 and 47673345418 green and read; neutral check 0 differences; standard-checks on the pull request: started, not read. The later commits (copies, report) have no effect on the run.
- Overview sections likely needing an update: corporate levy (tranche rule, K reduction, drain table); the register (I-D7g to I-D7j).
- Commit / branch: code/293-corporate-levy-tranche; PR below.
```

