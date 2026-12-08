# 335: Why the lowest wealth lines grow 3.2 to 6.2% a year against a threshold index of 1.57%

- **Status:** ready
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08
- **Depends on:** 307c (done), `research/notes/OA-20261208-01-*`
- **Read:** `project/decisions.md` (307c entry); `model/model_v3/core/threshold.py`; `model/model_v3/core/base.py`; `results/pace-jump/`

## Goal
307c found that `fixed` reaches 100% payers because the lowest lines' wealth grows 3.2 to 6.2% a year while the threshold index grows 1.57%. Why the lowest lines grow that fast is unexplained. If it is an artefact (a pack construction, a class-return assumption, the line weights) it makes the payer share, the nine and the bloc look better than the data allow; if it is real it should be said in plain words. It is an artefact check, not a new lever.

## Design
Trace the lowest wealth lines (the pack's lowest lines and the household arm's lowest lines) through the 268c scenario in (a) and (b): the per-class returns, reinvestment, the saving rate, any floor or top-up, and the line weights; compare with the UK evidence in `research/notes/OA-20261208-01` (aggregate wealth over GDP: 0, 1.1, 2.1% a year) and the register rows for the saving and return of low-wealth groups. Report where the 3.2 to 6.2% comes from in a table of contributions (return by class, new saving, mix drift), and whether it is the same in the pack's raw lines and after the scenario. Say plainly whether it is an artefact, an assumption, or a data feature, and what a more defensible rate would be, with the effect on the payer share and the nine if replaced. Change no default; if a fix is needed, propose it in the change report.

## Stages
- S1: the contribution table in both situations
- S2: the report, and the effect at replaced rates

## Touches
`results/threshold-growth/` (report and a small table); a test only if a bug is found; no model change by default.

## Acceptance criteria
- A table splits the lowest lines' growth into its parts in (a) and (b).
- The report states artefact, assumption or data feature, with evidence.
- The effect on the payer share and the nine's never-finish share is given at a replaced rate of 1.57%, 2.1% and the model's.
- No default changes.

## Checks to run
The model test suite, `tests/project`, the tripwire, and the lever smoke where a lever file is touched.

## Out of scope
Any change to a default; any headline run; any claim about the real world (the model maps a space).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2. Run 48148754244 (commit 3a7ed65e) read: both stages green. `results/threshold-growth/` holds `report.md`, `tables.md`, `growth_parts.csv`. Verdict: a construction of the household arm and its assumptions (saving 1% and pension accrual 5% of income paid to a persistent representative adult, flow over a tiny stock), not a code defect.
- **Next:** pull request standard-checks to be read by the guru or the author; nothing else for code.
- **Decisions:** (1) the split is exact on the untaxed mean path of the household arm; parts: class returns at year-1 weights, drift of the class weights, the debt rule, new saving, pension accrual, and in situation a the 255c reinvested yield (the residual). (2) "pack's raw lines" = situation raw (no reinvestment boost), beside a and b. (3) Replaced rate = a cap on yearly growth of D1 to D5 (second set D1 to D10a) at 1.57% and 2.1%, a per-line per-year shift by the mean-path excess (driver patch; off, the model's run). (4) Payer share = payers / adults_k, median over 1,000 paths; the nine's never-finish share = share of paths with time(1.0) == 0.
- **Gotchas:** the workflow file is outside `Touches`. The brief's `results/pace-jump/` is `results/pace-rule-anomalies/`. The printed `tables.md` of the run holds only the `replace` stage (two jobs, one file name); the committed `tables.md` was rebuilt from the printed json with `tables.py` after the run (one column added; no effect on the run).
- **Resume:** none.
- **Not run:** no model test, tripwire or lever smoke (no model or lever file changed); the pull request's `standard-checks` is not read.
- **State:** done, pushed, pull request open (NEEDS THE AUTHOR: the diff touches `.github/workflows/`)
<!-- progress:end -->

```
Change report
- Task: 335c, why the lowest wealth lines grow 3.2 to 6.2% a year against a threshold index of 1.57% (artefact check, no lever)
- Files changed: results/threshold-growth/run.py, tables.py (study driver and tables), report.md, tables.md, growth_parts.csv (the result); .github/workflows/threshold-growth.yml (study caller); this brief's progress block and report; project/agents/friction-log.md (one entry)
- What is different now: the growth of the lowest lines is split and explained; nothing under model/ changed, no default, lever or test changed.
- New or changed interfaces: none
- Acceptance criteria: (1) a table splits the lowest lines' growth in a and b (and raw): met, report.md and growth_parts.csv (D1 raw 5.78 = -0.69 class returns + 1.53 mix drift + 0.03 debt rule + 0.85 saving + 4.06 pension accrual; a and b in the same table). (2) artefact, assumption or data feature with evidence: met, a construction of the arm plus assumptions (saving 1% and accrual 5% of income to a persistent line), the starting wealth of D1 to D3 a small data feature. (3) payer share and the nine's never-finish share at 1.57%, 2.1% and the model's: met. a: payers year 100 100% / 60% / 50%, nine never 43.6% / 50.3% / 50.5%; b: 100% / 60% / 50%, 3.8% / 6.4% / 6.4% (D1 to D5 capped). (4) no default changes: met.
- Deviations from the brief: the workflow file is outside Touches (a study needs a caller workflow); the brief's results/pace-jump/ is results/pace-rule-anomalies/; situation raw and a second capped set (D1 to D10a, a sensitivity that also moves the scenario's aggregate growth) added.
- Risks / follow-ups: the cap is a driver construction (a shift by the mean-path excess), a bound and not a calibration; one seed; the line-as-a-person reading is from the code, not tested. A design decision for the guru and the author: leave the arm as is and state the payer share of fixed as a property of the arm, or scale saving and accrual with wealth rank (report.md, Proposal).
- Instruction friction: one entry in project/agents/friction-log.md (two wrong paths in the brief and the code guide).
- Verification: run 48148754244 (study 335c, commit 3a7ed65e, contrib and replace), both green, read. Artifact sha256 of its json: contrib.json 1bac6f98, replace.json a81dc333, tables.md 2727cecb (printed in the log). tables.py gained one column after the run: no effect on the run. check_agent_docs exit 0. Standard checks on the pull request: started, not read. No model test, tripwire or lever smoke needed (no model or lever file changed).
- Overview sections likely needing an update: the 307c finding that the lowest lines' growth is unexplained (decisions entry): it is the flow of saving and pension accrual over a small stock.
- Commit / branch: code/335c-threshold-growth, pull request below
```
