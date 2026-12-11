# 362: Ledger meta fields in the run, and the measured sizes

- **Status:** ready (secondary; S1 touches `results/headline/run.py`: start with the analysis side and the ledger, and edit that file only after 288c PR 141 is merged)
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11 (suggestion from 358c)
- **Depends on:** 358c (done), 354c (done)
- **Read:** `model-specs/assumptions-ledger.md` (columns Size and Labelled; the rows named below); `project/agents/agent-code.md` (the ledger rule); `model/model_v3/out/final_run.py` (point.json `meta`); `results/headline/run.py` (the run-info and the point label); `model/model_v3/runner/runner.py:182`, `runner/arm.py`

## Goal
The author will read every assumption after the first headline run and judge whether it was too conservative. Two gaps stand in the way. First, three ledger rows change numbers on a sampled run and are labelled "code only" or "no": N10 (wealth scale: the I-D4a draw over its centre and one minus I-D5a), N12 (route units rescaled when a settlement or draw changes a line), N13 (`income_scale`). A reader of a run cannot see them. Second, seven rows have no measured size: N10, N12, N15, N17, N19, N22, N31. Close both.

## Design
Part 1, the meta fields. A run's `meta` (point.json; and the headline run-info) carries, per row, the setting or the measured quantity it used on that run: N10 the factor's mean, minimum and maximum across paths (1 on a default run); N12 the share of line-years in which a rescale fired and the mean absolute factor; N13 the value of `income_scale`. N11, N20 and N29 stay code-only (the guru's ruling). The ledger rows' Labelled column then points at the field. Analysis-side if the runner already returns the quantity; a small `model/` change only to return it, flagged in Touches, with the tripwire re-pinned once and no number changed (the fields are extra outputs).
Part 2, the sizes. One measuring study (analysis only; the headline setting; the 359c reference x 10, N1, both situations; 1,000 paths; a default run against the row switched off or set to the neutral value) for N10, N12, N15, N17, N19, N22, N31: the effect on the six and nine completion years, political failure, borrowing and the payer share at year 30, as differences against the default. Where a row cannot be switched off without a model change, say so and give the closest bound; do not change the model for it. Fill the Size column; keep any row that cannot be measured as "not measured" with the reason.

## Stages
- S1: the meta fields, the ledger rows' Labelled column, tests of the fields (a default run shows 1, 1 and the stated `income_scale`), tripwire re-pin if `model/` was touched
- S2: the measuring study on Actions, read, `results/ledger-sizes/report.md`, the ledger's Size column, the change report

## Touches
`model/model_v3/out/final_run.py` and the runner's returns (only if needed), `results/headline/run.py` (meta passthrough, coordinate with 288c's agent: do not edit while a 288c brief is in review), `model-specs/assumptions-ledger.md`, `results/ledger-sizes/`, the tripwire baseline.

## Acceptance criteria
- A default run is byte for byte unchanged except the new `meta` keys; the tripwire and budget pass.
- The three rows' fields visible in a dry run's point.json.
- The seven sizes filled or each with its reason; the report states for each whether the assumption is conservative, neutral or generous in the direction it moves the headline, as a measured difference only (the judgement is the author's).

## Checks to run
`python3 project/tools/check_agent_docs.py`; the model tripwire; `tests/model/model_v3/test_budget.py`; the model suite.

## Out of scope
Changing any assumption; the headline run; the unlabelled rows N3, N14, N20, N21, N26, N33 (a later pass).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 model side: `final_run.ledger_meta()` and an optional `meta.ledger` in point.json (N10, N12, N13; absent: byte for byte as before); N12 counters `rs` in the household hook (counted only); `test_ledger_meta.py` (5 tests); budget rows (`arm.py` 339); ledger Labelled column for N10, N12, N13; tripwire PASS, no re-pin. S2: full study read (run 48735690006, 1,000 paths, both situations); `results/ledger-sizes/` (`report.md`, `tables.md`, `sizes.json`); ledger Size column filled for N10, N12, N15, N19, N22 and "not measured" with reason for N17 and N31. Measured: completion years never reached in 300 years in default and every variant (no shift); N10 wealth scale no-op at the point (I-D4a not sampled); N10 payer loss off: payer share +0.9 pt (a), 0 (b), failure -0.1 pt (a); N22 off: failure +0.3 / +1.1 pt, payer share -1.8 / -0.4 pt; N12 0.000% after settlement, 3.33% at opening (mean abs 0.26); N15 not binding at the 0.15 bn threshold; N19 117 of 149 pairs kept.
- **Next:** guru merges. After 288c PR 141 merges: one line in `results/headline/run.py` passing `fr.ledger_meta(...)` into META (ledger rows already point at `meta.ledger`; a headline dry run shows the fields only after that).
- **Decisions:** quantities built in the driver (`out/` takes plain numbers, R4); N12 splits settlement from opening rescale; N12, N15, N17, N19, N31 have no switch and no model change was made: counters, static measures or "not measured".
- **Gotchas:** `results/headline/run.py` NOT edited (288c PR 141 open), so the acceptance item "fields visible in a dry run's point.json" is met through `final_run.ledger_meta` and the study's output (`tables.md`), not yet through the headline's own point.json. The study imports that file as a module; a 288c rename of `HM.cell`, `run_cell`, `extract`, `aggregates`, `H`, `DRY` would break it. Extra files outside Touches: `.github/workflows/ledger-sizes.yml`, `model-specs/architecture.md` (budget rows), `runner/arm.py`, `tests/model/model_v3/test_ledger_meta.py`.
- **Resume:** done on `code/362-ledger-meta`; no further run needed.
- **Not run:** no local study run; the model suite beyond the touched tests runs on standard-checks.
- **State:** done, waiting for standard-checks
<!-- progress:end -->
