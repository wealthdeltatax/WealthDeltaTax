# 505: The area rule beside the end-point rule

- **Status:** done; PR 322 merged and retired 2026-12-25
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-24
- **Depends on:** none
- **Read:** `model/model_v3/core/kernel.py` (`assess`, `refund_claim`, `step_death`); `core/schedule.py`; `core/window.py` docstring; `project/decisions.md` 2026-12-24; `results/488c-confirmation/report.md`

## Goal
The author is likely to switch the tax to the area under the marginal-rate curve across the change in wealth ("integrated marginal rate"). Build it as a switch and measure what changes, before anything is switched or any paper says it.

## Decisions (author, 2026-12-24)
- Under study: tax = F(new wealth) - F(old wealth), F(W) the area under tau from the threshold to W. A loss refunds by the same area. The end-point benefits are no longer significant enough to him.
- WDT payments and refunds are left out of the change in wealth (as the model does).
- The rates may be recalibrated; that is part of the work, not an objection.

## Design
1. **S1.** Lever `assessment_rule`: `endpoint` (default, byte-identical) or `area`, used by every personal assessment: annual, death, heir, windows. Proposed with an index factor i: L = i x (F(W_new / i) - F(W_old / i)); check it and say so if it is wrong. Every rate form the schedule supports (a table or quadrature where there is no closed form; state the error). The lifetime refund caps stay. The corporate levy's flat rates do not change.
2. **Hand cases, both rules:** 5 to 8; 10, 100, 10 paid in cash, in shares and deferred; heirs from zero at 1, 10, 100, 1000; one jump against the same growth over five years. The guru's figures (`decisions.md`) are a reconstructed schedule, not a run.
3. **S2, study,** recommended policy (Fast T2, band 40 to 80), the two centrals and 489c's six, 3 seeds of 1,000 paths: receipts, refunds, tier 1, tier 2, short paths, retirement year, unfinished, fund, the burden by wealth. Windows: the two bases under `area`.
4. **Recalibration read-out:** what change of rate parameters brings `area` receipts to `endpoint` receipts, and who then pays more or less. Show options; choose none.

## Touches
`results/505c-area-rule/`, a workflow named `505c-*`; `model/model_v3/core/{kernel,schedule}.py`, `levers.json`, the runner, their tests, a smoke file and `model-specs/` rows.

## Stages and session budget
- S1: lever, tests, hand table. Push, pull request (merge early: 499c waits for it). S2: run and report.

## Acceptance criteria
- `endpoint` is byte-identical on the rough run.
- Under `area`, with nothing paid between, a rise and fall to the same value nets to zero; a test.
- A flat rate gives the same numbers under both rules; a test.

## Checks to run
The changed test files and the rough run; `standard-checks` on the pull request.

## Out of scope
Switching the default; the papers; the share-route refund rule (499c).

## Open questions
None.
