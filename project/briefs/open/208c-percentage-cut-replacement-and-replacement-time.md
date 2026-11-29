# 208: Percentage-cut replacement rule and replacement time as the headline outcome

- **Status:** hold; waits for 200c and for the 188g specification (and 207c for the release input)
- **Agent:** none
- **Needs:** 200c, 188g, 207c
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-29. A placeholder: the rule is fixed by 188g
- **Depends on:** 188g, 207c, 204r (precedents for step size and order), 206r (the historical bands)
- **Read:** the 188g specification once written; `model-specs/metrics.md` M1e, P2, P3, P5; `project/decisions.md` entries of 2026-11-25 and 2026-11-29

## Goal
Replace the one-tax-at-a-time trigger with one rule for all taxes: each year the released relief reduces each tax by a percentage set by the governing council (weights as 188g defines), the six double-counting taxes first and income tax, NI and VAT after, the long reserve smoothing the pace. Add replacement time (the retirement year of each tax, P5, and the time to a given share replaced) as the headline outcome by schedule and scenario; F1 becomes a secondary check.

## Method (to be fixed by 188g)
1. The rule as a switch (off by default: the current trigger stays); the weights as a labelled option set; income tax, NI and VAT as retirable lines with their base receipts from the held series.
2. New outcome ids in `model-specs/outputs.yml`, hooks and the validator; the feasibility rule as 188g settles it (the author's open question).
3. Tests: with the switch off all outputs byte-identical; with it on, P3 (no shortfall) holds and the fund never breaches the short reserve.
4. A synthetic check (as CK1) for the staged path: a constant economy gives a smooth schedule, and the author's example (six in 10 years, then income tax halved over 50) is reproducible with the council inputs.

## Acceptance criteria
- To be set by 188g; at minimum switch-off byte identity, P3 zero, the new ids validated, the example reproduced, tests, time against the budgets.

## Out of scope
The wealth-following switch (209c); changing the household arm; the first official run.
