# 548c: second reading of the stacked builds (531c, 534c, 536c, 514c)

Read at main 69a73d5f; branches `code/531-split-runner` 88e724e4, `code/534-close-differences` a008bcf1, `code/536-route-moves` 31b21924, `code/514-unit-levers` 4d6849dc, each against the one before (531c against `code/508-new-design` 6f82faf). Line numbers are those of 4d6849dc, under `model/model_v3/`. No code changed.

## Short answer
- No double counting found between lien refunds, route moves and unit levers. A rough run with all the new levers on together (20 paths, one point) finished with 0 failed.
- No fault found with levers off. All four heads show `standard-checks` and `531c equality with parent` completed successfully (logs not read).
- Worth fixing before these levers are used: 536c finding 1 and 534c finding 1. The second may be a ruling rather than a fix.

Cases are hand cases on a one-line book at a flat rate of 0.5 unless said.

## 536c (route moves)

**1. A lien that moved to Route D never falls due at a sale.** `core/kernel.py` 413-420 (`sell`), `_lien_at_sale`. The lien is paid only from the proceeds of the Route B sale. The spec (`route-moves.md` 1.5, 2.3 [A4]) says the lien stays with the person when the asset moves and falls due when a price for the asset is realised.
Case: lien 0.3, the whole Route B holding moves to D, half of D is sold the same year or later. Lien after the sale: **0.3, paid 0**. Without the move: lien 0, paid 0.3. With both shares on, the B holding shrinks every year, so less and less of an old lien can ever fall due before death. Spec 4.3 item 4 ("the share of D sold each year ... and the same for B with a lien falling due") can be read as B only; if that is intended, the guru should say so.

**2. A refund on a D sale at a loss can be lost under `refund_form today`.** `core/kernel.py` 418-419 with 335-340. The sale moves the family's units and their record to Route A, so the loss is refunded on A, where a cash refund is capped by the state's stake on A. The state's stake stays on D.
Case: A and D worth 1 each, A never billed, the state holds 0.2 of the D units from an earlier bill, D falls to 0.6. Sale: owed 0.16, **refunded 0, lost 0.16**. The same fall taken by a soft reset (`route_d_resets fall`): refunded 0.12. In a population run most lines have some stake on A, so the loss there is partial. The same applies to a B sale at a loss. `refund_form units` is not affected.

**3. A move to D does not start the death grace period.** `core/kernel.py` 403-410 (`move_b_to_d` leaves `t_reset`). Spec 1.3: entering D is a soft reset and starts the grace period (WDT 4.8).
Case: `death_waiver any`, move at year 1, death at year 2: the line is auctioned at death, not waived. The lever's note in `levers.json` says this, so it is known; `t_reset` is one number a line and cannot mark only the moved part.

## 534c (close differences)

**1. Under `route_d_timing reset`, `auction_fall` takes the refund from any holder whose value fell, not only from over-declarers.** `core/kernel.py` 668-670. The fall is `lam_D x max(basis - value, 0)`, and the basis stands above the value after any market fall. Under annual timing the same lever touches only over-declarers (681-682, `aD > 1`).
Case: an honest holder, basis 1, value falls to 0.6, hazard 1, then dies. Off: refunded 0.12 (0.2 owed, capped by the state's stake). On: basis 0.6, **refunded 0**. Annual timing, honest holder: the same with the lever off and on. At a hazard of 0.1 and the value staying at 0.6, the basis goes 1 to 0.74 in ten years, so about two thirds of the unrealised loss is forfeited (register central hazard I-D14b: 5% a year).
WDT 4.7 says a lower bid refunds nothing and moves the basis down, so this follows the rule if every holding is open to a random corrective auction. It does not if the auction is aimed at suspect declarations. **Question for the guru.**

**2. With `units_in_base on`, a lien the classes cannot pay is written off although the holder has units, and the write-off leaves the floor's record.** `runner/arm.py` 305-310. Units are added to the room above the threshold, but settlement collects only from the classes and the pension. What is left goes to `rest` (the ledger's limited-recourse write-off), not to `book.written_off` (output `floor_wo`).
Case: classes 1, pension 0, units 10, threshold 0.5, pension lien 3. Off: 0.5 collected, 2.5 written off and recorded as the floor's. On: 1 collected, **2.0 written off in the ledger, `book.written_off` 0**, although net worth is far above the threshold.

**3. At death the forced Route D lien is collected before the death refund can cancel it.** `core/kernel.py` 901 (`settle_forced` runs before the death assessment at 920). WDT 5.1 says liens are reduced first.
Case: A and D worth 1, forced D lien 0.2, A down to 0.6 in the death year, A never billed. The lien is collected (0.2), then the 0.2 refund is **lost** for want of a state stake on A. Cancelling first would leave nothing to pay either way. The Route B lien is not affected (`settle_B` runs after). The order is older than 534c (500c).

## 514c (unit levers)

**1. The premium counts as money the fund received.** `core/kernel.py` 584. A unit pays a bill at `(1 + premium)` times its price; the cap (`E_cash`) and `paid` rise by the bill, while the units retired are worth the bill divided by `(1 + premium)`.
Case: bill 0.11, premium 10%: units worth 0.10 retired, cap up 0.11. A later fall can refund 0.11. WDT 5.3 caps refunds at "what the fund received from that person". It is defensible if the tax paid is the bill; the study of the premium's cost should say which it takes.

**2. `unit_price_rule` is neither read nor checked when `fund_units` is off.** `core/units.py` 22-23 (returns before line 32). Case: `{'fund_units': 'off', 'unit_price_rule': 'nonsense'}` gives no error. The other three unit levers refuse to run without their prerequisite.

## 531c (split of `runner.py` and `waterfall.py`)
No fault found. Every definition removed from the two files was compared by syntax tree with its new home. The differences are the intended ones: the prerequisite checks moved to `runner/prereqs.py`, the 15 `cfg.pop` lines became a loop over the same 15 keys, and `Ctx` has the same fields and defaults. The household checks now run in one block with the same conditions.

## Not checked
- No byte comparison of my own with levers off; I rely on the equality workflow and on reading that each new path is gated.
- No full-size run, no study cell, and not the declaration cells 534c was asked to add.
- 508c itself. 531c's workflow, test changes and `compare.py`.
- How the fund waterfall uses the dividend beyond `Units.redeem`; unit outputs in the ledger and the reports; the supply logic of the return-only price arm beyond `strike`.
- Route C verification combined with route moves; the batched walk with the move levers (the existing tests were run, 20 passed: close differences, route moves, unit levers).
