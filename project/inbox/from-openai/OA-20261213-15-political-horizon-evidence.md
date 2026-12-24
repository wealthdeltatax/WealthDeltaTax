---
id: OA-20261213-15
type: brief-deliverable
question: Is the 100-year political horizon fixed by a register row or paper, or is it a model convention?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: project/briefs/done/295c-extend-the-horizon-past-100-years.md; results/295c-horizon/report.md; model-specs/parameter-provenance.csv row levers.horizon_years
verified: read-only
confidence: high
status: new
---

## Answer

The **100-year political horizon is a modelling convention, not an empirically fixed horizon**. Brief 295c introduced `horizon_years` with a default of 100 and an option from 100 to 300 years. The 75% political-failure line is explicitly evaluated over 100 years, but the brief does not cite a source or register row that establishes 100 years as the uniquely correct horizon. The longer-horizon study shows why the choice matters: in situation a, political failure rises from **25.5% at 100 years to 48.5% at 300 years**; in situation b, from **23.0% to 26.5%** (**reported model outputs**).

## Evidence

- `project/briefs/done/295c-extend-the-horizon-past-100-years.md`, implementation notes: `horizon_years` is “100 to 300, default 100”.
- `results/295c-horizon/report.md`: “the council's 75% line is a 100-year line”; it reports the failure shares above and explains that political failure rises with the horizon because more years can fail.
- `model-specs/parameter-provenance.csv`, `levers.horizon_years`: value 100, with the note “no row in lever-register.md names it”; it is a lever without a register row.

## What I could not check

I did not find an external standard or paper that establishes 100 years as the right political evaluation horizon. The 295c study compares 100 and 300 years, but does not choose a normative horizon.

## Suggested next step

Keep the 100-year line labelled as the project's current evaluation convention and show longer-horizon sensitivity beside it; do not describe it as an externally validated political horizon.
