# 562: How far a declaration can be wrong, and what the best cheat gains

- **Status:** ready; S1 (design, no runs) may start now and stops for the author
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2027-01-01
- **Depends on:** 543c
- **Read:** `project/WDT.md` 3.2, 3.6, 3.10, 4.6 to 4.8, 5, 10, 11.4; `project/inbox/from-openai/OA-20270101-01-562c-design-review.md` on `inbox/openai`; `results/543c-declaration-envelope/design.md`, `design-ext.md`, `ext.py`, `state.py`, `report-ext.md`, `tables-state.md`; `model/model_v3/core/check.py`

## Goal
Two boundaries for a Route D holder, under both assessment rules: the **neutral band** (how wrong an honest declarer can be before either side meaningfully gains or loses) and the **best cheat** (the most a holder can gain with every penalty paid, and what the state loses).

## Names (author)
Claim ratio: declared over true value. Neutral band. Catch point: where an auction becomes likely. Only an auction counts as caught; looks and flags are routine and the owner rarely knows of them. Best cheat. State loss. Reset rhythm: years between declarations.

## Decisions (author, 1 January)
- Neutral band is judged as a share of tax paid ("I paid 3% more tax than I should have"). Save raw money and opening value too, so any unit can be worked out later.
- Both discount rates are shown, as a range (4.74% and 1.75%; undiscounted beside them).
- A soft reset before death stays sufficient (no forced auction). Test entry-level scrutiny of the estate declaration beside it.
- Test a time charge. It must be automatic.
- A false high figure that was never paid on refunds nothing beyond tax paid: working as intended.
- Area and end-point are both shown, to settle that choice.
- Hiding below the threshold is not studied: an unmodelled residual. Near the threshold the effective rate is very low, so little tax is lost; destroying one's own wealth to stay under is not an evasion strategy.

## Design
Single holders on the same paths, extending 543c's drivers. No change under `model/`; if a case cannot be built without one, stop and say which.

**Errors for the neutral band.** Claim ratio 0.7 to 1.4, step 0.05, two kinds: random (drawn afresh at each declaration, median on true: mean log ratio 0) and lean (one draw per asset, held for life). Say the distribution and its width per asset type. Report the widest range where holder and state both stay within 1%, 3% and 5%.

**What is compared.** Holder: tax less refunds plus fees and charges the holder pays. State: tax less refunds less fees it bears, plus charges. Each is the signed money difference from an honest holder of the same kind, and that difference as a share of the honest holder's figure, with the money shown beside the share. Present value at each discount rate.

**Strategies.** Entry ratio by later ratio, each 0.5, 1, 2 (nine), at rhythms of 1 and 5 years; declare once and hold at 0.5, 1, 2; honest, then a low reset just before death (last word); a gift at a low agreed figure.

**Adaptive.** Redeclare only when it helps: reset after a fall to claim the refund, stay quiet while values rise, every figure honest on its day. Also high at entry, then low when the true value or the figure's age passes a stated trigger.

**Best cheat.** A wider grid, 0.25 to 4, for entry and later ratio. It is the best among the strategies tested, not an optimum; say so. Choose it on one set of paths and score it on another (OA-20261231-04), so that luck on the paths does not count as a gain.

**Endings.** Sale (reveals the true price), death with an heir (the heir then holds and later sells, or holds on), gift. Heir's own wealth varied, since it sets the end-point rate.

**Paired transfers.** A gift is counted for giver and recipient, each and together, with the refund cap and the agreed figure applied. At death, settle the deceased (final valuation, any scrutiny, tax and refund) before the heir's own path begins.

**Across.** Area and end-point; the four asset types with 543c's sigmas; wealth GBP 10m, 100m, 1bn; rising, flat and falling paths.

**Checks.** 543c's blind three-body rule, margins 1 sigma at entry and 2 after, chance rising with age. Variants: look rate 1, 2, 5% a year of age; correlation 0, 0.3, 0.6; and bodies' errors drawn once per asset for life (543c), beside fresh draws.

**Catch point, precisely.** Report the chance of an auction by declaration, its cumulative chance by year and the expected time to it. Looks and flags are listed apart.

**Assessment window.** Held at 1 year; the most important strategies again at 5.

**Matched paths (OA-20261231-05).** Same opening and closing value reached by steady growth, by one jump, and by a jump then a fall, under both rules: tax, refunds, present value and end wealth, for an honest holder redeclaring each year and at 5, and holding. Also an asset assessed every window (Route A or B) at windows 1, 3 and 7, since a longer window lumps gains together under end-point; if the driver cannot hold such an asset without a change under `model/`, work it by hand.

**Estate scrutiny variant.** The estate declaration is looked at like an opening figure: certain look, margin 1 sigma.

**Time charge variant.** Off by default (as today). On: missed tax x ((1 + r)^n - 1), r the return the lien carries, n the years since the value was last proven (sale, auction, or unchallenged entry declaration), not since the last declaration. Only where the price is outside the margin, only on the tax owed on the corrected value (not on the value gap). An unchallenged entry declaration counts as the starting point although nobody verified it: say so. It must not charge again for delay already charged as window interest (3.7). Say whether it accrues on each year's shortfall or on the total at discovery, and show the difference. A second case counts n / 2. Computed in the driver.

## Touches
`results/562c-claim-ratios/`, a workflow named `562c-*`.

## Stages and session budget
- S1: `design.md`: how each strategy and ending is computed, one hand-worked case for the five that matter most (high then low, hold, last word, gift, redeclare only when it helps), a short definitions section, and the report's tables drawn empty with their columns. Say what the model cannot represent. Push and stop for the author.
- S2: driver, small case, runs.
- S3: report in plain words: neutral band by asset type; best cheat and catch point; state loss; area against end-point; what the time charge and estate scrutiny change.

## Acceptance criteria
Claim ratio 1 with no error gains exactly zero. 543c's matching cells are reproduced. Every headline has raw figures behind it in a CSV, with the median, 5th and 95th percentiles, the share of paths where the holder gains and where the state loses.

## Checks to run
The driver's smallest case; `standard-checks` on the pull request.

## Out of scope
Changing rules, defaults or the model; a mix of behaviour across the population; portfolios of several assets; giving before death as a population share (561c); hiding below the threshold.

## Open questions
The author has not set how large a share counts as "meaningful": show 1, 3 and 5%.
