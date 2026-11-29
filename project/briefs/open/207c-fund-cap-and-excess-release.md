# 207: Fund cap and excess release (switch, default off)

- **Status:** hold; waits for 200c (author: nothing that touches code starts before it finishes) and for the 188g specification
- **Agent:** none
- **Needs:** 200c, 188g
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-29. A placeholder: the goal and method are fixed by 188g, which defines A, the cap and the release rule
- **Depends on:** 188g (the specification), 200c (batched walk: this changes the same loop), 205r and 206r (evidence for A)
- **Read:** the 188g specification once written; `project/decisions.md` entries of 2026-11-25 (fund capped, release reading 1 to 4) and 2026-11-29; `model-specs/architecture.md` sections 2 and 3

## Goal
Implement the fund as 188g specifies it: the short and long reserves sized by A, the fund capped at short plus long, every pound above the cap released to tax replacement. Behind a switch that is off by default, so every existing output stays byte-identical with the switch off.

## Method (to be fixed by 188g)
1. Switch and the A options named in the specification; the cap and the release as new fields of the fund state; the release as an input to the replacement rule of 208c.
2. With the switch off: all outputs byte-identical (proof as 193c and 195c did: before-file, `cmp`).
3. With it on: the fund never exceeds the cap; the short reserve is never breached by the release (P3 and P7 style checks); new tests.
4. Time cost reported against the quick and rough budgets (the redesign must not undo the speed-ups).

## Acceptance criteria
- To be set by 188g; at minimum the switch-off byte identity, the cap invariant, tests, the ledger row for the run time, and decisions recorded.

## Out of scope
The replacement rule (208c) and the outcome ids (208c); the retired-tax switch (209c).
