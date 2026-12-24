---
id: OA-20261214-07
type: brief-deliverable
question: Is the logistic-in-log schedule shape evidence-fixed or only a model/design choice?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: `model-specs/lever-register.md` (schedule family and k_ln, main dbde9b7); `model-specs/parameter-provenance.md` (schedule_family tag, main dbde9b7); `results/397c-schedule-authority/report.md` (397c, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**The logistic-in-log schedule family is not evidence-fixed. It is a chosen functional form used to map the schedule's control authority.** The evidence in 397c concerns which existing schedule levers move outcomes; it does not establish that the logistic-in-log curve is the uniquely correct or empirically estimated functional form.

## Evidence

The provenance table says `levers.schedule_family` has no row in the lever register and tags it “not evidenced”; its question asks whether the logistic-in-log shape is fixed by evidence or only by 397c's control-authority map.
The lever register describes `k_ln` as the schedule's steepness lever and gives the tested values, but does not cite an empirical estimate for the family itself.
The 397c result is a sensitivity/authority map over the schedule already implemented: it reports how `k_ln` and the threshold move the breach share, with `tau_m` moving it least. A sensitivity map cannot validate the underlying functional form.

The register also records that `schedule_family` and `threshold_basis` have no reader and are to be deleted or read (344c M14). Thus the immediate issue is whether the metadata lever is actually used, not a research case for retaining it.

## What I could not check

I found no empirical paper in the cited model record estimating a logistic-in-log wealth-tax schedule from observed taxpayer behaviour or statutory tax schedules. I did not conduct a broad literature review because the provenance question is whether the current model has a source for this particular choice.

## Suggested next step

Keep the schedule family labelled as a model-design choice. If the lever is not read by the implementation, follow the 344c M14 finding and remove the dead metadata rather than treating it as an evidenced parameter.
