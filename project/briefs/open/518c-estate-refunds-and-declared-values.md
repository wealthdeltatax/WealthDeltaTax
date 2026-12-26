# 518: Estate refunds and declared values in the new design

- **Status:** ready; agent 4 (author, 2026-12-26); before 508c S2
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 511c (merged)
- **Read:** `project/WDT.md` 3.2, 3.6, 4.6 to 4.8, 5; `results/516c-code-against-design/report.md` (on `code/516-code-against-design` until PR 337 merges); `core/kernel.py` (`step_death`, `declare`), `core/stepping.py` (`refusal`), `core/revenue.py`, `runner/switches.py`

## Goal
The model pays any refund due from a final assessment at death to the heir, and can run misdeclared values in the new design, so 508c can report both.

## Decisions (author, 2026-12-26)
- The passing of the estate is not a fall that is refunded. Only a refund due from the final valuation is paid; it joins the inheritance and the heir is taxed on it.
- The refund takes the usual routes (cash or units as 5.2 says).
- Declarations are fixed by a brief; model changes are approved.

- **Order at death (`WDT.md` 3.10):** final valuation, the deceased's tax out of the estate, then the split, then each heir's tax. A refund due to the deceased joins the inheritance and is taxed with it. The model keeps one heir per line and annual steps, so bringing the cycle forward and disputes are not modelled.


## Design
Three levers or fixes, each off by default and byte-neutral when off.

1. **`estate_refund`** (off, on). The deceased's final assessment: the change since their last assessment at the final valuation (the death auction for unreset Route D). If it is a fall, it is refunded as any fall in `assess` is (cap 5.3, floor 5.4, route and unit choice 5.2, liens reduced first, the pension lien included; `revenue.run_lines` settles that lien after `step_death` today), and the refund is added to what the heir receives and is taxed. No refund for the estate passing. First say what `step_death` and the year's assessment already do with such a fall, and build only what is missing; if nothing is missing, add the tests, no lever, and report it.
2. **Declared values in the new design.** (a) `declaration` runs in the stepped walk (so with `fund_units`): remove the "not tested" refusal once stepped equals passes on a case both can run. (b) Under `route_d_timing reset` a reset declares alpha x true value, not the true value; the death auction still reveals the true one.
3. **`route_d_auctions`** (off, on). Under `reset` timing the yearly hazard (`I-D14b`) re-prices that share of each holding: the basis moves up towards the true value and the rise is assessed that year. It never moves down (4.7), and with the lever on the same holds under `annual`. An honest holder's stale basis is raised too: that is 4.7, and it is why this is a lever and not on by default.

**After 519c (merged, PR 338).** Branch from a `main` that has it. Under `endpoint` with the floor on, every assessment bill, death and heir bills included, now stops at the threshold and the rest goes to `written_off`: the estate hand cases allow for it. New death or auction paths in the walks keep the unit values in the payer and base records (`u0`, `u1`).

## Touches
`model/model_v3/core/kernel.py`, `core/revenue.py`, `core/stepping.py`, `runner/switches.py`, `runner/runner.py`, `runner/arm.py`, `levers.json`, `lever_smoke/518c-*.json`, `tests/model/model_v3/`, `model-specs/lever-register.md`, the budget rows in `model-specs/architecture.md`.

## Stages and session budget
- S1: the refund from the final assessment (`estate_refund`). Checkpoint: code, hand cases, neutrality test; check: the new test file and the rough run with the lever on.
- S2: declared values (2a, 2b). Checkpoint: same; check: stepped against passes.
- S3: `route_d_auctions`. Checkpoint: same, pull request; check: a hand case up and down.

## Acceptance criteria
- Each lever off: byte for byte as before; each has a smoke entry.
- Estate hand cases: a fall at the death auction is refunded and the heir's tax includes it; a pension lien is paid before any cash leaves; an estate passing with no change since the last assessment refunds nothing.
- Declaration: stepped equals passes; alpha 1 equals `declaration off`; under `reset` alpha 0.5 declares half at each reset.
- Auctions: honest and low declarers pay more with the lever on; a high declarer gets no refund from an auction.

## Checks to run
The test files written here and the rough run; `standard-checks` on the pull request; `timing-check` dispatched, not waited for.

## Out of scope
The other 516c faults (windowed reset bills, liens by route, units in payer records); defaults; study runs (508c's); the papers.

## Open questions
None.
