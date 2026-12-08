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
- **Done:** S1 code: `results/threshold-growth/run.py` (stages `contrib`, `replace`), `tables.py`, `.github/workflows/threshold-growth.yml`; one study run started at commit 3a7ed65e (id below), not read.
- **Next:** read run 48148754244 (`gh run view 48148754244 --log > run.log`, then `python -I project/tools/decode_read.py run.log outdir`; `tables.md`, `contrib.json`, `replace.json` are printed). If a stage failed, the cause is in the log (the driver catches per situation and per case); a failed run is the one allowed reason to rerun. Then S2: write `results/threshold-growth/report.md` (artefact, assumption or data feature, with the contribution table and the effect at 1.57%, 2.1% and the model's) and copy the small table; commit tables and report; push; open the pull request; change report.
- **Decisions:** (1) the split is exact on the untaxed mean path of the household arm (a line below the threshold pays nothing), parts: class returns at the year-1 weights, drift of the class weights, the debt rule (a negative property or net financial balance earns 0), new saving, pension accrual; the kernel's own 200-path run (the 307c measure) sits beside it to tie the split to 3.2 to 6.2%. (2) "pack's raw lines" read as situation `raw` (no reinvestment boost: the pack's lines with the household arm's class returns as set); (a) and (b) as 268c. (3) Replaced rate = a cap on the yearly growth of D1 to D5 (and, a second set, D1 to D10a) at 1.57% and 2.1%, applied as a per-line, per-year shift by the mean-path excess over the rate (driver patch of `HouseholdHook.pre`/`_year`; all four class balances scaled together; the account kept closed); off, the run is the model's. A cap on single paths would bias the mean low (up-years clipped, down-years kept), hence the shift. (4) Payer share = `payers / adults_k`, median over 1,000 paths; the nine's never-finish share = share of paths with `hk.time(1.0) == 0`.
- **Gotchas:** the run cannot be tested locally (AGENTS.md Tests); the driver raises if the hook patch is not the one the run uses (hook not seen, shift never applied). `.github/workflows/threshold-growth.yml` is outside the brief's `Touches` (the study rules need a caller workflow): flagged in the change report. The brief's `results/pace-jump/` is `results/pace-rule-anomalies/` (307c).
- **Resume:** start from `Next`; the branch is `code/335c-threshold-growth`.
- **Not run:** the study is started, not read (run 48148754244: stages `contrib`, `replace`); no model tests, tripwire or lever smoke (no model file or lever file changed; the pull request's `standard-checks` is the check); nothing waited for.
- **State:** in progress (S1 code pushed, run started, not read)
<!-- progress:end -->

```
Change report (stage 1 of 2: code and run; the report of the result is stage 2)
- Task: 335c, why the lowest wealth lines grow 3.2 to 6.2% a year against a threshold index of 1.57% (artefact check, no lever)
- Files changed: results/threshold-growth/run.py (study driver, stages contrib and replace), results/threshold-growth/tables.py (tables.md), .github/workflows/threshold-growth.yml (study caller, template 275c), this brief's progress block, project/agents/friction-log.md (one entry)
- What is different now: a study of the household arm's lowest lines is started. Nothing under model/ changed; no default, lever or test changed.
- New or changed interfaces: none (the driver patches HouseholdHook.pre and _year inside its own process only; off, the run is the model's)
- Acceptance criteria: none measured yet (run started, not read). Table of parts in a, b (and raw): the contrib stage; effect at 1.57%, 2.1% and the model's: the replace stage; the artefact / assumption / data-feature verdict: stage 2. No default changes: met (no model or lever file touched).
- Deviations from the brief: the workflow file is outside the brief's Touches (a study needs a caller workflow, AGENTS.md Runs); the brief's results/pace-jump/ is results/pace-rule-anomalies/. Situation raw (no reinvestment boost) added to a and b to answer "the pack's raw lines and after the scenario". A second replaced set (D1 to D10a) added beside D1 to D5.
- Risks / follow-ups: the driver was never run before this study (no local runs); a failed stage is caught per situation and per case and printed. The capped runs are a driver construction (a shift by the mean-path excess), not a model rule: the effect numbers are a bound on a replaced rate, not a calibration. 335c is not a gate for 288c.
- Instruction friction: one entry added to project/agents/friction-log.md (two wrong paths in the brief and the code guide)
- Verification: python -I project/tools/check_agent_docs.py exit 0; py_compile of both scripts and a YAML parse of the workflow only. Run 48148754244 (study 335c, stages contrib and replace, commit 3a7ed65e): started, not read. Artifact sha256: not yet (the job summary prints it). Standard checks on the pull request: not yet (no pull request until stage 2).
- Overview sections likely needing an update: none
- Commit / branch: 3a7ed65e and the commit after it, branch code/335c-threshold-growth; no pull request yet
```
