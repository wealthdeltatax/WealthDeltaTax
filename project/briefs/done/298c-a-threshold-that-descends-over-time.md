# 298: A threshold that descends over time (`W_min(t)`)

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** 5
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-06
- **Depends on:** 293c, 296c (done); merge main first: 294c and 295c may change `arm.py` `_check` (one comparison)
- **Read:** `model-specs/phased-threshold-plan.md`; `model/model_v3/core/base.py` (how lines below `W_min` are held), `core/kernel.py` (the index factor `idx`, entry and the lifetime reset), `core/schedule.py`, `core/revenue.py` (`wmin`, the `index` setting), `core/arm.py`; `model-specs/architecture.md` (budget table; `arm.py` is at 329 of 330 lines)

## Goal
The threshold can start high and fall along a path, so the study of the phased design (299c) has something to run. Default: no change, a constant threshold.

## Decisions (author, 2026-12-06)
- The WDT starts at a high threshold (about £10 million, a proof of concept; swept) and the threshold is lowered slowly and carefully. The end point is about £150,000 (half a house price, swept). Calendar paths first; a council-triggered rule later.
- The threshold path and the retirement coupling are council decisions, so the option is a parameter family, not one chosen path.

## Design
1. **Audit first (S1).** Today `W_min` is the lever ratio times the median house price per adult, moves with an index factor (`index: gdp_pc` or none), and the base holds payer lines only at or above `W_min` at launch (lines below stay nan). A descending threshold needs lines between the end threshold and the start threshold to exist from the launch and to enter the tax as the threshold passes them. Report, before any edit, exactly how each of these works now: where the index factor enters the schedule, the kernel's entry and reset handling, what a line below the threshold does today, and which modules would change.
2. **The lever.** `threshold_path`: `fixed` (default; today's behaviour, 0 differences) or `descending`, with parameters `w_start` (a multiple of the end threshold, so £10m is about 67 times £150,000), `w_end` ratio as today, `years` (duration N) and `shape` (`log_linear` in ln W; `slow_early`; `slow_late`: a named exponent on the log path). The threshold at year t is `W_min(t) = w_end x idx(t) x phase(t)` with `phase` falling from `w_start` to 1 over N years; after N years it is the fixed threshold.
3. **Entry (the design question, report your reading).** When the threshold falls past a line, that line enters. Default: it enters with its wealth at that year as the new basis (no retroactive tax on gain accrued while it was below the threshold), the same treatment the base gives a launch line; say if the kernel's reset makes another reading cheaper or more correct, and do not choose silently.
4. **What it must report.** Per year: the number and weight of payers, the net WDT receipts, the share of receipts from entrants. These are extra outputs; nothing existing changes.
5. **Budget.** If this needs more than the `arm.py` budget allows, stop at S1 and report lines needed; a new module is preferred to growing `arm.py`.
6. Not splittable: one option, one check.

## Touches
`model/model_v3/core/base.py`, `core/kernel.py`, `core/schedule.py`, `core/revenue.py` and `runner/` only as the audit shows; `model/model_v3/levers.json` (the lever and pin); `model-specs/architecture.md` (one line, the budget row); `tests/model/model_v3/` (tests below); `results/threshold-path/` (a small check: `run.py`, `report.md`, `tables.md`); `.github/workflows/threshold-path.yml` (study caller from 296c's); `project/agents/friction-log.md`.

## Stages and session budget
- S1: the audit report (in the brief's notes and `report.md`), the lever and the neutral check (`fixed` equals today's output on 1,000 paths, 0 differences); push. If the design needs a model change larger than a module, stop and report lines and files.
- S2: the `descending` path, entry handling, the tests, the check driver and caller (200 paths, the 268c council, situation a, `w_start` 67 and 20 times, N 20 and 60, `log_linear`); dispatch with `[run]`; push. Checkpoint: the run id as "started, not read".
- S3: read it; payers by year, receipts, entrants' share, the `fixed` equality; report, change report, pull request.
Stages are the order of work, not session limits (`AGENTS.md`, Sessions and stages): carry on through them, push after each, and end the session only where the next stage needs the output of a run just started. Nobody waits for any run but `rough-run`, and nothing runs by hand.

## Inputs and early check
268c's stored numbers. Early check: with `threshold_path: fixed` the output equals 268c's (236 and 2, 193 and 0). With `descending`, `years` = 1 and `w_start` = 1 it must equal `fixed` (0 differences). Stop and report if either fails.

## Acceptance criteria
- `fixed` is unchanged (0 differences); `descending` with a degenerate path equals `fixed`.
- A test that a line enters in the year the threshold passes its wealth, pays nothing before, and has no retroactive tax; a test that the wealth identity (the I1 check) holds on the descending path.
- Payers by year rise from a small number at the start threshold to the base's half of households at the end threshold on the 200-path run; the report states the first year the payer count passes 1% and 10% of households.
- The entry reading is stated with its alternative.

## Checks to run
The new tests and the neutral check through `standard-checks` on the pull request; the check run on Actions. Nothing by hand.

## Out of scope
The council-triggered rule; the retirement coupling; the study of the phased design (299c); the corporate levy and the cap.

## Open questions
Whether the schedule's shape (tau_0 at the threshold) should move with the threshold or stay anchored to the end threshold: take `W_min(t)` as the schedule's anchor (the threshold is where `tau_0` applies, as `schedule.py` says) and note that a fixed `tau_0` at a £10m start means entrants pay `tau_0` at £10m.

## Implementation notes
<!-- progress:start -->
- **Done:** S1 audit, lever, `core/threshold.py`, tests; S2 driver and caller, study run 47701326038 (a166bda) read in S3: `results/threshold-path/report.md` (Results) and `tables.md`. Checks on the pull request went green after four fixes (below). Main merged (295c's `arm.py` change and `horizon` brought in; `runner.py` 409 of 410).
- **Decisions:** schedule anchored at W_min(t); entry = first year wealth >= threshold, no retroactive tax, entry-year change taxed (alternative: none in the entry year, not built); `fixed` adds no key and no lever argument.
- **Gotchas:** the payer set is 14 steps (1%, 10% and 25% years coincide); the legacy `line_flows` refuses a path.
- **Study run:** 47701326038 (a166bda), read. Later commits: no effect on the run.
- **Verification:** `standard-checks` on PR 82: 47701373415 red (shadowed `ph` in `_walk_batched`), 47702624765 red (rule table lacked `core/threshold`; a currency symbol in a docstring), 47704500927 red (tripwire levers hash), 47705732293 green. After the merge of main: started, not read (id on the PR).
- **State:** S3 written; merge of main pushed.
<!-- progress:end -->

Change report
- Task: 298c, a threshold that descends over time
- Files changed: `core/threshold.py` (new: `phase`, `setting`); `core/kernel.py` (`thr` argument of `step_year`, `step_death`); `core/revenue.py` (`threshold_path` argument, `th = idx x phase` in both walks, `tax_entrants` only for a descending path); `core/burden.py` (`line_flows` refuses a path); `runner/runner.py` (Ctx field `thr`); `levers.json` (`threshold_path`, default fixed); `model-specs/architecture.md` (budget row, L1 list, totals); `tests/model/model_v3/test_threshold.py` (new), `conftest.py` (layer table); `project/restructure/move-tripwire-baseline.json` (levers hash); `results/threshold-path/` (driver, tables, report); `.github/workflows/threshold-path.yml`; friction log.
- What is different now: `threshold_path: descending` (with `w_start`, `years`, `shape`) runs a threshold that falls from `w_start` times the end threshold to the end threshold; the default `fixed` is unchanged.
- New or changed interfaces: the `threshold_path` lever; `tax_entrants` output (descending only).
- Acceptance criteria: `fixed` unchanged and degenerate = `fixed`: met (0 cells, run 47701326038); entry-year, no-retroactive-tax and identity tests: green in `standard-checks` 47705732293; payers by year and first years past 1% and 10%: met (report); entry reading with its alternative: met.
- Deviations from the brief: Touches extended to `conftest.py`, the tripwire baseline and the architecture layer list (required by the new module and lever).
- Risks / follow-ups: the payer set is a step function of 14 lines; outputs that read the base at launch (burden by decile, bloc) ignore the path; the alternative entry reading is not built.
- Instruction friction: one entry in the friction log (four gates the Touches list did not name).
- Verification: study run 47701326038 (a166bda, read); later commits no effect on the run; `standard-checks` 47705732293 green before the merge of main; after the merge: started, not read (see PR 82).
- Overview sections likely needing an update: the model's lever list and the layer table.
- Commit / branch: code/298-threshold-path, PR 82
