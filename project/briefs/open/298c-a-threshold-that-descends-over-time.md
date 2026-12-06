# 298: A threshold that descends over time (`W_min(t)`)

- **Status:** ready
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
- **Done:** S1: audit (`results/threshold-path/report.md`), `core/threshold.py`, `thr` through kernel, both revenue walks and runner, `threshold_path` lever (default fixed), budget row, `tests/model/model_v3/test_threshold.py` (entry year, no retroactive tax, degenerate equals fixed, identity).
- **Next:** S3: read the study run (decode with `project/tools/decode_read.py`), report payers by year, receipts, entrants' share, first year payers pass 1% and 10%, the fixed equality; `report.md`, `tables.md`, change report. Read the standard-checks result on PR 82 (S1 head) first.
- **Decisions:** schedule anchored at W_min(t); entry = first year wealth >= threshold, no retroactive tax, entry-year change taxed (alternative: none in the entry year, not built); `fixed` adds no key and no lever argument.
- **Gotchas:** `runner.py` is at its 400-line budget (Ctx field shares the `levy` line); the legacy `line_flows` refuses a path; the payer set is 14 steps.
- **Study run:** started, not read (S2 head, pushed with `[run]`; run 47701326038 on a166bda).
- **Not run:** tests and the neutral check (Actions only); nothing run by hand.
- **State:** S2 pushed (a166bda); study run 47701326038 started, not read; PR 82 draft.
- **Resume:** branch `code/298-threshold-path`, first action `git fetch origin main`
<!-- progress:end -->
