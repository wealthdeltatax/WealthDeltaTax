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

## Evidence from the research (2026-11-29)
- The author's mechanical rule: x% a year per tax, bounded by cash from revenue plus the fund release, paused when the long reserve is below a threshold, resumed when it recovers; all taxes (the six, then income tax, NI, VAT) follow one rule, the long reserve smooths. Council weights divide the relief; the council's order is a labelled option set (no precedent exists for taxpayers choosing the order, 204r).
- Step size: precedent steps are 0.8% to 22% of the remaining rate (UK corporation tax 4 to 9%); the author's example is about 1.4% a year. Test both definitions (share of the remaining tax, share of the original) over that range.
- Pause: one threshold against a lower pause and higher resume level; an optional maximum pause. Precedent: schedules are suspended under stress (Estonia, Kansas, Australia, Sweden); North Carolina's automatic revenue trigger is the nearest.
- Outcome ids: replacement time per tax (P5) and the time to a given share replaced; add the number of paused years and the longest pause. F1 is secondary (the feasibility rule is open in 188g).
- Realism check against history: typical movement 0.3 to 0.4 points of GDP a year for the six together and for income tax (206r); a stylised run must stay inside it.
- Notes: see the list in 188g.

## Method (to be fixed by 188g)
1. The rule as a switch (off by default: the current trigger stays); the weights as a labelled option set; income tax, NI and VAT as retirable lines with their base receipts from the held series.
2. New outcome ids in `model-specs/outputs.yml`, hooks and the validator; the feasibility rule as 188g settles it (the author's open question).
3. Tests: with the switch off all outputs byte-identical; with it on, P3 (no shortfall) holds and the fund never breaches the short reserve.
4. A synthetic check (as CK1) for the staged path: a constant economy gives a smooth schedule, and the author's example (six in 10 years, then income tax halved over 50) is reproducible with the council inputs.

## Acceptance criteria
- To be set by 188g; at minimum switch-off byte identity, P3 zero, the new ids validated, the example reproduced, tests, time against the budgets.

## Out of scope
The wealth-following switch (209c); changing the household arm; the first official run.
