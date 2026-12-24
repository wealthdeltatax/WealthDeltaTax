---
id: OA-20261213-13
type: brief-deliverable
question: Is the logistic-in-log schedule family empirically evidenced, or is 397c only a control-authority map?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: research/model-audit/synthesis.md §8; results/397c-schedule-authority/grid.md; model-specs/lever-register.md §policy and scenario levers; model/model_v3/core/schedule.py
verified: read-only
confidence: high
status: new
---

## Answer

The logistic-in-log family is **not empirically evidenced**. It was selected as the highest-revenue *thresholded candidate* in a scratch comparison using the old v2 model. The synthesis itself says the rate function is arbitrary provided it is progressive, and warns that v2 is incomplete and incorrect. Brief 397c maps how a schedule can be supplied to the council and who controls it; it does not establish that logistic-in-log is economically or empirically correct.

## Evidence

- `research/model-audit/synthesis.md`, “Rate function” row: says the family is v2's highest-revenue thresholded shape, logistic in ln W.
- The same file, §8 “Evidence for the rate family”: describes a scratch run of v2's `rates_core`, says “v2 is incomplete and incorrect”, and reports `logistic_ln_ref` revenue of 5.73% GDP (P10-P90 4.51 to 7.18) (**reported model output**). The non-thresholded `logistic_ref` result is higher but applies to every adult, so was excluded on policy grounds.
- `results/397c-schedule-authority/grid.md`, S1: 397c states “No threshold, rate or curve is chosen”; it wires schedule settings into the council core and says the curve family is a driver setting, not a lever.
- `model-specs/lever-register.md` §4 says `schedule_family` and `threshold_basis` have no reader and are to be deleted or read (344c M14).
- `model/model_v3/core/schedule.py` supports both `logistic` and `logistic_ln`; that implementation capability is not evidence for either form.

## What I could not check

The 397c grid's full output and the later guru's schedule-family choice may have changed since the synthesis note. The repository evidence read here does not establish a current author ruling that permanently fixes this family.

## Suggested next step

Keep the family labelled as a modelling/design choice, not an evidence-based parameter. The guru should confirm whether the unused `schedule_family` lever is to be deleted or given a reader in a later brief.
