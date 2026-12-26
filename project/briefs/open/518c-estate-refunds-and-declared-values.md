# 518: Estate refunds and declared values in the new design

- **Status:** ready; agent 4 (author, 2026-12-26); before 508c S2; start with S2 and S3 while the Asks question is open
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** at death is the whole estate passing to the heirs a fall that refunds the deceased (proposal yes with the 5.4 floor) or is only the change at the final valuation refunded
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** 511c (merged)
- **Read:** `project/WDT.md` 3.2, 3.6, 4.6 to 4.8, 5; `results/516c-code-against-design/report.md` (on `code/516-code-against-design` until PR 337 merges); `core/kernel.py` (`step_death`, `declare`), `core/stepping.py` (`refusal`), `core/revenue.py`, `runner/switches.py`

## Goal
The model refunds an estate at death and can run misdeclared values in the new design, so 508c can report both.

## Decisions (author, 2026-12-26)
- The estate is refunded for the fall at death, within the cap; the heir is taxed on what is received, the refund included.
- The refund takes the usual routes (cash or units as 5.2 says).
- Declarations are fixed by a brief; model changes are approved.

- **Order at death (`WDT.md` 3.10):** final valuation, the deceased's tax out of the estate, then the split, then each heir's tax. A refund due to the deceased joins the inheritance and is taxed with it. The model keeps one heir per line and annual steps, so bringing the cycle forward and disputes are not modelled.

**Open before S1 (the Asks line).** "A refund is due for the deceased" can mean the fall to nothing when the estate passes, as ruled earlier the same day (516c), or only a fall found at the final valuation. S1 is not built until the author answers; S2 and S3 do not depend on it. If the answer is the final valuation only, S1 is: that last assessment, its refund added to what the heir receives, and no refund for the estate passing.

## Design
Three levers or fixes, each off by default and byte-neutral when off.

1. **`estate_refund`** (off, on). At a death: the death auction and its bill, then deferred balances (liens are reduced first, the pension lien included; note `revenue.run_lines` settles it after `step_death` today), then the refund for the fall of the holder's net worth to nothing, then the heir's tax on everything received, refund included, then the envelopes restart. The refund is split across routes as a fall in `assess` is; A and B take the input unit share, C units, D chooses (death auction). Cap as 5.3. Floor as 5.4 (**proposal**, since 5.1 applies it to every refund): the fund keeps F(tax paid and not refunded) - F(start), with `start` as the units path holds it. 3.6 alone rates nothing below the threshold but does not say what the fund keeps.
2. **Declared values in the new design.** (a) `declaration` runs in the stepped walk (so with `fund_units`): remove the "not tested" refusal once stepped equals passes on a case both can run. (b) Under `route_d_timing reset` a reset declares alpha x true value, not the true value; the death auction still reveals the true one.
3. **`route_d_auctions`** (off, on). Under `reset` timing the yearly hazard (`I-D14b`) re-prices that share of each holding: the basis moves up towards the true value and the rise is assessed that year. It never moves down (4.7), and with the lever on the same holds under `annual`. An honest holder's stale basis is raised too: that is 4.7, and it is why this is a lever and not on by default.

**After 519c (merged, PR 338).** Branch from a `main` that has it. Under `endpoint` with the floor on, every assessment bill, death and heir bills included, now stops at the threshold and the rest goes to `written_off`: the estate hand cases allow for it. New death or auction paths in the walks keep the unit values in the payer and base records (`u0`, `u1`).

## Touches
`model/model_v3/core/kernel.py`, `core/revenue.py`, `core/stepping.py`, `runner/switches.py`, `runner/runner.py`, `runner/arm.py`, `levers.json`, `lever_smoke/518c-*.json`, `tests/model/model_v3/`, `model-specs/lever-register.md`, the budget rows in `model-specs/architecture.md`.

## Stages and session budget
- S1: `estate_refund`. Checkpoint: code, hand cases, neutrality test; check: the new test file and the rough run with the lever on.
- S2: declared values (2a, 2b). Checkpoint: same; check: stepped against passes.
- S3: `route_d_auctions`. Checkpoint: same, pull request; check: a hand case up and down.

## Acceptance criteria
- Each lever off: byte for byte as before; each has a smoke entry.
- Estate hand cases: paid above and below the cap; the heir's tax includes the refund; a pension lien is paid before any cash leaves; the floor case shown in numbers.
- Declaration: stepped equals passes; alpha 1 equals `declaration off`; under `reset` alpha 0.5 declares half at each reset.
- Auctions: honest and low declarers pay more with the lever on; a high declarer gets no refund from an auction.

## Checks to run
The test files written here and the rough run; `standard-checks` on the pull request; `timing-check` dispatched, not waited for.

## Out of scope
The other 516c faults (windowed reset bills, liens by route, units in payer records); defaults; study runs (508c's); the papers.

## Open questions
The floor in Design 1: build the proposal unless the author rules otherwise.
