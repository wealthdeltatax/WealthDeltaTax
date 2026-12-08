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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
