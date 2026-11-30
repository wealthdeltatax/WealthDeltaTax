# 208: Percentage-cut replacement rule and replacement time as the headline outcome

- **Status:** author; 2026-11-30: rule built on `brief/208-percentage-cut-replacement`, not merged; waits for your answers and the guru amendment text for the new output ids
- **Agent:** 2
- **Needs:** none
- **Asks:** When the short reserve S is empty may the long reserve L pay refunds (the OpenAI notes say you said yes. The specification and your 207c ruling say no)?; Is all of the excess above the cap released or a fixed percentage of it (OpenAI note 03 says a percentage)?; What is the central cut a year x (208c report 6.3: the grid is 1 2 5 10 per cent)?
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 207c, 204r (precedents), 206r (bands)
- **Read:** `model-specs/swf-redesign.md` sections 6, 7, 9 and 11; `model-specs/metrics.md` M1e, P2, P3, P5, F1; `model-specs/outputs.yml` (header and the P5 and OF1 entries); `model/model_v3/core/revenue.py` M1e trigger; the 207c fund state (`release`, `Lbar`)

## Goal
Replace the one-tax-at-a-time trigger with the one rule of the specification: each eligible tax is cut by a fixed share `m_k x` of its original base per year, scaled to the cash bound, gated by the pause and by `S >= S*`. Add replacement time as the headline outcome. Behind a switch, off by default (the current trigger stays).

## Design
Section 6, all of it, with D2 as the only step form (author, 2026-11-30: a fixed percentage of the original).
- State `phi_k`, `paused`, council vector `m_k`, phase rule (`theta = 1.0`), `x` grid 1, 2, 5, 10%, `p`, `r`, optional maximum pause.
- Cash bound `H_t` and `X_t`, pro rata scaling; a gap `H_t < 0` is drawn from L and counted in P3 when L cannot cover it.
- Income tax, NI and VAT are retirable lines with base receipts from the held series (174r, 206r, the IFS sheet); the six keep the M1e levels.
- Outcomes per section 9: `T_G(q)` for q in 0.5, 0.9, 1.0 and G in the six, all nine, each tax; paused years; longest pause; share of paths not reaching q by year 100 (a stated marker). P5 is `T(1.0)`. F1 stays a secondary check with the confirmed thresholds.
- The author's example (six at 10%, then income tax at `m = 0.1`) is a test of shape only: its figures are guesses and are not targets.

## Touches
A new `model/model_v3/core/replacement.py` (budget 250; row in `architecture.md` 6.1 and 5.1), `model/model_v3/core/revenue.py` (switch hook only), `model/model_v3/runner/out_revenue.py` (56 lines; new ids), `model-specs/outputs.yml` and the output validator and manifest amendment it needs (the agent names the files and asks the guru for the amendment text, as 086c did), `tests/model/model_v3/conftest.py` and `test_groups.py`, a new `tests/model/model_v3/test_replacement.py`, `data/input-register/inputs.md` with the register row checklist (rows: `x`, `m_k`, `p`, `r`, maximum pause, `theta`, phase rule), `results/replacement-time/` (report), `results/speedup/ledger.md`.

## Inputs and early check
Rows added here; base receipts for income tax, NI, VAT must exist in the pack or the register (check first; a missing one needs its own research or data brief, stop and report). Early check, stop and report the numbers if it misses: with the Proposed defaults at `median_mid`, the year `Phi_six` reaches 0.5; if no step is made in 100 years, stop.

## Acceptance criteria
- Switch off: all outputs byte-identical (`cmp`).
- Switch on: P3 is zero on the constant path at the central setting; the fund never breaches S; `phi_k` in [0, 1] and non-decreasing; a constant economy gives a smooth schedule (a synthetic check as CK1).
- The example reproduced in shape with the council inputs, and its replacement time reported as measured.
- New ids validated and in the manifest; register rows pass the checklist; time against the budgets.

## Checks to run
As 207c, plus `--final` validation of a smoke output with the new ids.

## Out of scope
The fund cap and release (207c); the wealth-following switch (209c); the household arm; the first official run.

## Open questions
The base receipts and series for income tax, NI and VAT, if not already in the pack. Values of `m_k` for NI and VAT (the author's example gives income tax only): use `m = 0.1` as the placeholder and label it.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** draft
<!-- progress:end -->
