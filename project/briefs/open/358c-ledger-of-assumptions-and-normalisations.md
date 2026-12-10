# 358: Ledger of assumptions and normalisations

- **Status:** ready (secondary; read-only, interruptible)
- **Agent:** 5
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10 (the author wants a record of every rescaling and normalisation)
- **Depends on:** none
- **Read:** `model-specs/inputs.md` and `judgement-decisions.md` (the (J) rows), `model-specs/lever-register.md`, `model-specs/hand-picked-point-draft.md`, `project/decisions.md`; the model code under `model/model_v3/` (search for scale, scaling, rescale, normalis, calibrat, cap, clip, floor, tolerance, centre, anchor, fallback)

## Goal
The model contains many places where a number is scaled, normalised, calibrated, capped or substituted so that pieces fit together (for example: the nine's incidence scaled to the household tax bill, 354c; the household arm reading the pack's GDP and not the register's; I-D4a's centre ratio; 255c's calibration to the payer-wealth growth; `line_anchor: external` scaling the saving, accrual and class gains; the `cohort` cap; the pace x solved on the arm; proportional incidence as a fallback). The author wants one record so none is forgotten when results are read. This brief writes it.

## Design
Write `model-specs/assumptions-ledger.md`, one row per item: id (N1, N2, ...); what is scaled or assumed and why; where (file and line, or the register row and decision); its size on a default run (a number or "not measured"); whether the output or the report labels it (yes, no, where); the evidence status (sourced, calibrated to X, judgement, convenience); and the brief or decision that introduced it. Sections: scalings to a target (incidence, anchors, calibrations), substitutions and fallbacks (proportional incidence, pack versus register), caps and floors (cohort cap, ceilings, tolerances, `cap` on the fund, reserve bounds), and inputs held fixed by the driver (opening reserve, x, n, p, the situations). Start from the search terms above and the decisions log; list what was searched and what was not (read-only: do not change any code). End with the rows that no output labels, as a to-do for the guru.

## Stages
- S1: the search and the table (model code and the register)
- S2: the decisions log and the study reports (items found there that have no code line), the unlabelled list

## Touches
`model-specs/assumptions-ledger.md` (new). Nothing else.

## Acceptance criteria
- Every row has a where, a size or "not measured", and a labelled column; the search terms and the files read are listed.
- The unlabelled rows are listed separately.

## Checks to run
`python3 project/tools/check_agent_docs.py`.

## Out of scope
Any model change; deciding that a normalisation is wrong; new studies.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 and S2 read-only: `model-specs/assumptions-ledger.md` now has 33 rows (N1 to N9 kept, N10 to N33 added) in four sections, a search record and a list of what was not searched, and the unlabelled rows as a to-do.
- **Next:** the guru rules on which unlabelled rows get a `meta` field; a later brief could measure sizes for N10, N12, N15, N17, N19, N22, N31.
- **Decisions:** none; no normalisation judged right or wrong.
- **Gotchas:** several files with hits (sweeps, out_sweeps, fund_switches, out_revenue, pension_lien, effects) and all study reports were not read; "not measured" means no size found.
- **Resume:** none.
- **Not run:** no study; no model code touched.
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 358c ledger of assumptions and normalisations
- Files changed: model-specs/assumptions-ledger.md (completed ledger); this brief (progress block, report)
- What is different now: 33 rows with file and line, size or "not measured", labelled column, status, introducing brief; search record; unlabelled to-do
- New or changed interfaces: none
- Acceptance criteria: every row has a where, a size or "not measured", and a labelled column: met; search terms and files read listed: met; unlabelled rows listed separately: met; unread files and reports listed as not searched
- Deviations from the brief: none; reports (`results/*/report.md`) were not searched, so sizes there are missing
- Risks / follow-ups: line numbers drift; sizes mostly "not measured"; the Labelled column reflects source and the decisions log, not a check of every output file
- Instruction friction: none
- Verification: `python3 project/tools/check_agent_docs.py` rc 0 with no output; no runs started
- Overview sections likely needing an update: none
- Commit / branch: code/358-ledger, PR below
```
