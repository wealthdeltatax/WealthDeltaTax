# 421: Why the WDT receipts barely follow the asset index

- **Status:** ready; assigned to agent 2 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 419c
- **Read:** `results/productivity-trace/report.md`; `model/model_v3/core/revenue.py` (`run_lines`); `model/model_v3/core/effects.py`; `model/model_v3/core/threshold.py`

## Goal
419c found that with the payment threshold held in pounds and asset values 2% higher (x 1.02), WDT receipts in pounds change by x 0.993, and by only x 1.029 when asset values rise as much as GDP (full pass, +10%). A tax on a wealth gain should follow its base more closely. Say why it does not, and whether that is correct behaviour or a fault.

## Decisions (author, 2026-12-15)
New brief for an idle agent. Model only.

## Design
On the 419c cells (a, levy coupled to retirement, x 10, 1,000 paths, one seed; none, p10, p10 full pass, and the held-threshold pair), read the wealth path of `run_lines` year by year for a fixed set of lines: line wealth, wealth above the threshold, the delta taxed, the payer count, receipts per payer. Decompose the receipts ratio (p10 over none, years 91 to 100) into base growth, payer share and rate per payer. Check whether the delta (wealth minus the exempt threshold path, and the growth of the base) is damped by the cohort rules, the pension accrual, the exemption, or the cap. Report one mechanism with numbers and whether it is a fault. No model change unless a fault is found; a fault is reported, not fixed.

## Touches
A new `results/receipts-trace/` driver and `report.md`; the caller workflow named `421c receipts trace`.

## Stages and session budget
- S1: the decomposition and the report. Checkpoint: pushed; check: the three factors multiply back to the receipts ratio within 1e-8.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
The 419c cell settings in `results/productivity-trace/`. Early check: reproduce 419c's receipts ratios (x 1.033, x 1.029, x 0.993); stop and report if not.

## Acceptance criteria
The report names one mechanism, with the factor that carries it, and says fault or property.

## Checks to run
The driver's own smallest case (about 2 minutes) and its test file.

## Out of scope
Changing the threshold indexation (an author design question, not decided).

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/421c.md`.
