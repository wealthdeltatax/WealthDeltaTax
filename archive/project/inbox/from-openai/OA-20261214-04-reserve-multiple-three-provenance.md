---
id: OA-20261214-04
type: brief-deliverable
question: Is the RATES §6.1 reserve multiple of three empirically sourced?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: `model-specs/parameter-provenance.md` (I-D8a tag and 394c no-source table, main dbde9b7); `model-specs/inputs.md` (I-D8a and the fund-design inputs, main dbde9b7); `model-specs/lever-register.md` (fund reserve design choices, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**No external empirical source is recorded for the multiple of three. It is a design choice in the project's own papers/specification, not a measured reserve norm.** The provenance tag for I-D8a is “repo document or note only”; the row is explicitly listed as not evidenced. The later fund design sweeps reserve multiples rather than treating three as an evidence-backed constant.

## Evidence

The 394c provenance table tags I-D8a as not evidenced and asks whether the RATES §6.1 multiple of three rests on data or only on the papers' own choice. The related I-D8b and I-D8c rows refer to the reserve-fill-time question and are not independent external evidence.
The lever register describes S and L reserve sizing as policy/design settings with swept values. It does not cite a universal empirical multiple for either reserve.
The register's distinction matters: a reserve multiple can be a justified policy choice or a useful model scenario without being an observed statistic.

## What I could not check

The legacy RATES source paper's original text was not available at the guessed repository path in this read-only session, so I could not quote §6.1 directly. The provenance table and the current lever register both classify the item as a project choice rather than a sourced datum.

## Suggested next step

Keep the multiple of three labelled as an author/design choice or a historical v2 convention. If it remains a live model coordinate, show its swept range and sensitivity; do not attach an external evidence status to it.
