# 446: Assessment windows: the refund-liquidity and reserve study

- **Status:** underway; assigned to agent 2; S1 approved (rulings W1 to W5); S2 (the lever) merged 2026-12-19 (PR 264); ledger rows N40 to N43 written by the guru; S3 now: normal paths first (`[run]` authorised for them after a `[dry]` read of the final tip), read, then the stresses
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 415c (run 10's base); 436c (the fund's reserve and the identity); 443c (the smoothed-bill code); OA-20261218-10; the old papers read for the equations only (`papers/legacy/5_Valuing_Wealth.md` sections 3.1, 3.2, 4.4 and 8; VAL.A section E, `papers/legacy/5a_*` and `5b_*`)
- **Read:** `project/inbox/from-openai/OA-20261218-10-assessment-windows-as-shock-absorber.md`; `model-specs/limitations.md`; `model-specs/assumptions-ledger.md`; `results/run10/report.md`; `results/fund-rules/report.md`; `results/route-split/report.md` (the routes); the model's yearly settlement (`model/model_v3/core/burden.py`, `runner/`): find where a year's delta is taxed or refunded

## Folder name (guru, 2026-12-19)
The results folder starts with the brief number: `results/446c-assessment-windows/` (rename the S1 folder with `git mv`, fix its references). New rule in `agent-code.md`.

## Goal
Find out whether taxpayer-elected assessment windows (1, 2, 3, 5 or 7 years) lower the refund liquidity the fund must hold and the breach of the refund promise, or only move the same cash to a later date. The model is annual today: every taxpayer is assessed and settled each year. The question has two halves that must stay apart: a **liquidity** effect (the date a refund is due) and a **solvency** effect (the accrued liability the fund must meet). A window that lowers the first and not the second is a timing effect. A window that nets offsetting gains and losses before they settle may lower both; the study measures which, and by how much.

## Decisions (author, 2026-12-19, and the old papers)
- Old papers are not updated; they are read here for the equations and the options only (the window lengths 1, 2, 3, 5, 7; one election for the whole portfolio, fixed for an election period; Route D excluded from ordinary windows; the premium is a deferral charge plus a flexibility levy, both council parameters).
- The premium is **not calibrated anywhere** (the papers exclude it from the reference revenue model; calibration needs Phase One data). It is a labelled switch with a range, never one value, no default chosen by the model.
- The election mix is not known. It is swept, with one labelled adverse-selection rule beside it. A range wherever the evidence gives no single value.
- Model focus only: political and practical implementation, valuation capacity and administration are out.

## S3 go-ahead (guru, 2026-12-19)
1. `[run]` for the normal paths is authorised: first `[dry]` on the post-merge tip (the equivalence unit and the smallest cell per arm; report the timing). Estimates from the second dry run: the normal-paths grid is about 430 cells at about 35 s on 4 workers (about 70 minutes), the premium sweep about 50 minutes more. Split the run so no job nears the six-hour limit.
2. The ledger rows N40 to N43 are in `assumptions-ledger.md`; do not add rows for the same numbers. A new number the study adds gets its own row (the dashboard test count is the guru's).
3. The results folder is `results/446c-assessment-windows/`: `git mv` the S1 and S2 folder (`results/assessment-windows/`) and fix every reference (driver, tables, workflow, tests) in the same commit, before the first `[run]`.
4. Report the premium break-even (the premium at which the window's receipts-timing cost equals its smoothing gain), the PV-to-year-300 diagnostic apart from solvency, and the `volatile` selection switch beside `even`, never pooled across situations a and b.
5. Under the proactive council (lag 1) the windows delay the receipts the council reads: report the council's reversal year and its runway reading with and without windows, per arm, so the premium's cost to the council is visible (the same interaction 450c measures for the cap).
6. Read the normal-paths run (log decode, print list written before the run per `agent-code.md`) and stop for the guru before the stresses.

## Guru's rulings on S1 (W1 to W5, 2026-12-19; S2 may start)
S1 is approved: the silent points are named, the mechanism sits at the sort in `core/revenue.py`, the arms and the predictions are good. Rulings on the five questions:
1. **W1: both readings, a labelled switch.** Build O1 (the timing overlay) and O2 (the window delta base, the paper's reading) with `window_base` = `overlay` or `delta`; no default on which one is the answer. O1 carries the equivalence claim and its test; O2 carries the progressive-schedule question. Every table that shows a window result shows both side by side.
2. **W2: the approximation is confirmed and labelled.** Cash and the fund see the window; the household's wealth path keeps the kernel's annual year; `kernel.py` is not touched. State in the report that deferral does not feed back into the household's balance sheet (silent point 5), and report the size of the approximation from the S2 equivalence check as promised.
3. **W3: your section 4 choices stand** (levy phi1 x (n - 1) per cent of the window's gross settled tax, paid on a positive settlement only; the deferral charge symmetric, on the running unpaid net balance from the window's first year). **Add one point to the deferral grid:** a charge equal to the **fund's return** (4.74, and 3.5 beside it), the point at which the fund is repaid for the delay. The break-even premium per window length (how far the charge has to rise before the windows cost the fund nothing, with phi1 as set) is a reported result, not a recommendation. Prediction 1's equivalence holds when the charge equals the discount rate; test it at each.
4. **W4: both phases.** Run each stress at the crash's own phase and at the worst phase shift for the synchronised arms (define the worst phase as the shift that maximises the peak refund at a window end, and say how it is found); the staggered arms have no such dependence.
5. **W5: two jobs.** Normal paths first, read, then the stresses. Dispatch by stage as 444c did (a cheap `[dry]` of the smallest cell per arm plus the equivalence unit first; the timing reported before `[run]`).
- **Also:** any file that passes its architecture budget gets its row raised in the same PR, stating the numbers; the lever and its register row are one PR, the ledger rows are the guru's after the merge (write the wording you propose in the progress file). The study (S3, S4) starts after the lever PR merges. 446c has no paper headline; the premium has no default.

## Design
1. **S1: read, define, predict (read only), then stop for the guru.** (a) Confirm from VAL.A section E and `5a` and `5b` the settlement equations: how the net change over a window is taxed (one rate on the net, or the progressive schedule at the window's end), how a refund over a window is paid, and the deferral charge and flexibility levy formulas. Quote them; say where they are silent. (b) Find where the model settles a year and say how a window would enter it: the cash each taxpayer line pays or receives, by year, becomes the net over its window, paid at the window's end plus the premium. State the mechanism in the model's own terms (lines, death phases, routes). (c) The arms: **A0** annual for all (today, reproduced exactly); **A1** all one window length (2, 3, 5, 7); **A2** mixes of 1, 2, 3, 5, 7 (swept shares; a few labelled mixes, for example the papers' preference for annual, a spread, a long-window-heavy mix); **staggered** (election start dates spread evenly over the window) against **synchronised** (all start in the same year); **adverse selection** (a labelled switch: the lines with the more volatile wealth path elect longer windows; the other lines shorter). Route D excluded from the window and stays as the model has it. (d) The premium grid: the deferral charge at the safe return 0, 1, 2% real and the flexibility levy at a swept range of shares of the deferred amount per window-year; no default. (e) The stresses: the normal paths and the model's correlated adverse paths (the named crashes A1 to A4 and the stalls; `model-specs` lists them). (f) The predictions, written before any run. Stop.
2. **S2: the model change and its tests.** A lever `assessment_window` (off = today, byte for byte, as every earlier lever; a mix and a stagger switch) with the settlement netting and the premium; the register and ledger rows are the guru's. Tests: off equals main; **the equivalence check**: a deterministic single line with a premium equal to the time value gives the same present value (at the safe rate) of receipts less refunds as annual assessment; windows of 1 equal annual; the net over a window equals the sum of its years' deltas before tax on a path with a flat rate; a progressive-schedule case where netting changes the result, named as such.
3. **S3: the study** (`[dry]`, `[run]`; the caller from the current template: branch `code/NNN*`, the tag in the concurrency group; three seeds). Cells: the arms above x the premium grid x the stresses x pace (10, 34, 70, as 440c) x the situations a and b, never pooled; the fund return at 4.74 with 3.5 beside it. Staged: normal paths first, read, then the stresses.
4. **S4: the report.** The measures below as ranges; the answer in plain words: liquidity, solvency, or timing only; the cells where windows hurt (receipts deferred, adverse selection); the unknowns.

## What to measure (each by arm, as ranges, a and b apart)
(a) cash refunds due by year (mean, p90, the largest year); (b) the **total accrued but unpaid refund liability** by year, the real solvency measure, not the refunds paid inside the horizon; (c) tax receipts delayed, by year; (d) the reserve the fund needs: its minimum and peak use, the identity (436c) with windows; (e) breach and its duration, against the promised replacement and the refund promise (zero unpaid refunds is the first line); (f) the premium income and the refund adjustment; (g) the election composition by arm. **The diagnostic that separates timing from solvency:** the present value at the safe rate of receipts less refunds to year 300 against the annual arm's, and the same at year 100 (a window can look better only because the horizon ends before the deferred cash falls due); report both with the year-300 value as the check. A result "windows lower the peak refund" with an unchanged present value is stated as a timing effect.

## Touches
`model/model_v3/` (the lever, S2; budgets in `model-specs/architecture.md` rows to be raised by the agent where a file passes its max: report the row and the numbers); `tests/model/model_v3/`; `results/assessment-windows/` (driver, report, tables; workflow `446c assessment windows`).

## Stages and session budget
S1 (stop), S2 (a PR for the model change, merged before the run), S3, S4; each ends with a push.

## Acceptance criteria
The off state reproduces main byte for byte; the equivalence tests pass; the diagnostic is in every table; every measure above with seeds and ranges; the premium and the mix labelled switches with no default; the predictions scored (wrong ones as findings); the unknowns named (the premium calibration, the election mix, the selection rule, the progressive-schedule effect).

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the touched tests and the lever smoke entry for the new lever; the driver's tests.

## Out of scope
Valuation and administrative capacity, Route D's window, political and practical implementation, updating the old papers, calibrating the premium from outside data, a council rule for the premium.
