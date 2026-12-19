# 442: Run 11 (provisional): the confirmation run

- **Status:** hold; assigned to agent 6 (author, 2026-12-18); starts when its Needs clear; provisional (author, 2026-12-18); run 10 merged (PR 251); waits for the audits (416r, 417c, 418c)
- **Agent:** 6
- **Needs:** 415c, 416r, 417c, 418c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-18
- **Depends on:** 415c (run 10: the design and driver this repeats); 416r to 418c (the audits); 437w; 434c; 435c; 440c; 441c
- **Read:** `results/run10/design.md` and `predictions.md` (415c); run 10's report; the audits' reports (416r to 418c); `project/coverage-gaps.md`; `project/brief-suggestions.md`; `project/agents/friction-log.md`

## Goal
Run 10 maps conditional viability on the inputs as they stand. Run 11 is the **confirmation run**: the same design on the **most up-to-date, defensible inputs the audits can find**, with bug fixes, and **no significant model change**. It is a tweaking and source-checking exercise, not a new study. Its job is to tell the author how much the run 10 headlines move when the inputs are corrected, so the model of record (438c) rests on a run whose inputs have been checked. Provisional: the author expects the list below to change as run 10 and the audits report.

## Decisions (author, 2026-12-18)
- Run 10 is accurate enough to move on; run 11 repeats it after the checks (416r, 417c, 418c), not before.
- No significant model change. A change that is more than a bug fix or an input refresh needs the guru's approval and runs as a labelled arm beside the base, never as the new base.
- A range wherever the evidence gives no single value (the author always wants a range).
- Old papers are not updated; model focus only.

## What goes in (the list grows; the guru keeps it)
1. **Refreshed GBR receipts pack** (`data/country-packs/GBR/receipts.csv`: fuel duty, total receipts, PAYE and self-assessment are at the March 2023 forecast; a coherent outturn vintage). The nine's pounds and the factor N1 are recomputed from it.
2. **The 268c stored counts re-pinned** (main gives political 212 and fund 2 in a, 184 and 0 in b).
3. **Cited external inputs checked** (416r): the sovereign-fund scale comparisons and infrastructure return envelopes (OA-20261217-05, -06), the Green Book discount (3.0% to year 30), the BoE 20-year real spot (2.40%), the HMRC tax gap (6.4%), the Rich List and ONS tables; each with its source and date, and a range where the sources differ.
4. **The audits' corrections** (416r to 418c): ledger and register rows, lever keys and defaults, run ids, judgement rows, the O7 unit, anything they find.
5. **Bug fixes**: the welfare scripts' `ext.uplift` fault, `burden.m12` (427c), the household closure tolerance (397c), `replacement.check()`-type range checks, the scipy pin on the runner (434c friction), and any defect a run 10 report lists.
6. **The route split as a range** (440c) and **the death-phase sensitivity** (441c), if their verdicts say the base should move; otherwise they stand as sensitivities.

## Reporting requirements and the evidence-integration register (guru, 2026-12-19, from OA-20261219-27, -28, -29)
- **S1 adds an evidence-integration register** to the change list: one row per post-run-10 study (416r to 418c, 434c, 435c, 436c, 437w, 440c, 441c, 443c, 444c, 445c, 446c, 448c, 449c): the finding, its evidence status (verified, reader-supplied, unresolved), whether it changes an input, a bug, the interpretation or the reporting, the headline affected, the baseline action (include, report only, labelled arm, defer) and who approves. Only verified corrections change the base; 446c's windows are a new lever and stay out of the base (a labelled arm only if the author says so); 448c's incidence cases are labelled arms unless a measured allocation replaces the gross-income fallback; 449c is a bug fix, not an input refresh. The paired run 10 / run 11 design is unchanged.
- **R1, the burden headline.** Report annual net cash WDT paid as a percentage of start-of-year total wealth (P10, P25, P50, P75, P90, P99 across payers, by wealth decile and by situation a/b), with the gross assessed amount shown apart from net cash, a multi-year average beside the annual figure, the denominator, household or individual unit and the refund and window treatment stated; and the same as a percentage of gross income where a compatible series exists (the income-tax equivalent). The success filter is named (nine complete; combined funding met; no refund shortfall), the share of paths kept is given, and the all-path result sits beside it. 286c's figures are history, not run 11 results. If the stored series do not carry it, S1 names the smallest extra extraction; if that needs a model change, it goes to the author.
- **R2, the output contract.** Alongside the report, a tidy export under `results/run11/` (CSV and a JSON manifest): one row per cell-seed with every axis as a typed column, the arm, the exact success flags (never one `success` field), the outcomes, and the paired run 10 value and change; a manifest of axes (label, unit, kind), computed combinations, fixed values, success definitions and horizons, failed cells and why, seeds per arm, and the statement that regions outside the grid are unknown, not failed. The compressed `.npz` stays the full source and its keys are documented. The author may want an interactive map later; this makes it possible without reading the artifacts.

## Design
1. **S1: the change list (read only).** Every input and fix to apply, with its source, its size where known and the headline it can move; what is excluded and why; the grid (run 10's, or a subset the guru names); the cost. Stop for the guru.
2. **S2: the driver.** Run 10's driver unchanged except for the inputs above; a paired design: every run 10 cell is repeated on the new inputs, so the difference is attributable. Early check: with the new inputs switched off, run 11 reproduces run 10 to the digit.
3. **S3: the run** (Actions; `[dry]`, then `[run]`; predictions first, as 415c).
4. **S4: the report.** For each headline (fund size, the nine, the tolerant zone, the block, the failure axes) run 10 against run 11, which input moved it, and a verdict: stable, or moved by X (a range). A table of inputs refreshed and the size of each effect. Anything that moves a headline materially is flagged for the author before the model of record is frozen.

## Touches
`results/run11/` (new: driver, report, tables, workflow `442c run 11 confirmation`); the receipts pack and the ledger and register rows the audits correct; bug fixes in `model/` with a test each; no other model change.

## Stages and session budget
S1 (stop for approval), S2, S3, S4; each ends with a push.

## Acceptance criteria
Every input change has a source and a stated effect; run 11 reproduces run 10 with the changes off; each headline has run 10 against run 11 with an attribution; no default changes except a bug fix or an input refresh the guru approved.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the model tests; the smoke size and the tripwire.

## Out of scope
New levers; a new schedule; the chamber measures (434c S5b); political and practical implementation; spouse transfers and defined-benefit schemes.
