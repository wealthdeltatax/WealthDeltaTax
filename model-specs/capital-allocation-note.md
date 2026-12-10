# Capital allocation as a stage-two effect: design note

Guru, 2026-12-10, from OpenAI note OA-20261209-02 and the author's ruling that it is a stage-two mechanism. **Read-only: no lever, no code, no value.** Nothing here estimates an effect. It settles what the channel is, how it differs from E1 to E4, and what a brief would build. The zero case stays the default.

## 1. What the channel is
Replacing the six taxes (corporation tax, capital gains tax, inheritance tax, stamp duties, business rates, council tax) could change where capital sits, not only how much of it there is. Three different effects, never added without saying so:
1. **Allocative level (A):** the same inputs produce more output because capital and business assets move to better uses (less CGT lock-in, less stamp duty on moves, fewer asset- and finance-specific preferences). A level gain, ramped, then flat.
2. **Capital deepening (K):** lower wedges make more projects viable: a higher capital stock, a transition path, diminishing returns.
3. **Ongoing growth (G):** a permanently higher rate of productivity growth. The evidence does not support it. A stress test only; zero in every default and every sweep that is read as a map.

## 2. Which of the six old taxes feeds which effect (from the note's evidence; none is a UK estimate for this bundle)
| Old tax | Wedge removed | Wedge WDT or the levy puts back | Effect | Evidence strength |
|---|---|---|---|---|
| Corporation tax | uneven effective rates by asset and financing; debt subsidy | the corporate levy (tranche) on a different base; company and holder double exposure unless credited | A, K | direct for the mechanism (IFS), a 3% TFP figure for a heterogeneity model (not UK), OBR on specific reforms |
| CGT | lock-in on sale; incomplete loss relief | annual accrual: valuation and liquidity risk on illiquid assets; refund credibility | A | strongest (IFS lock-in) |
| Stamp duties | transaction cost, mobility, matching | none, unless WDT valuation or refunds make a move costly | A | direct on transactions, mostly timing; not a level gain |
| Business rates | premises choice, improvements | WDT on business capital and improvements | K (weak) | none that is standalone |
| Council tax | outdated valuations, arbitrary bills | owner-occupied housing under WDT | A (weak, sign unclear) | ambiguous (recurrent property tax is the least harmful in OECD work) |
| Inheritance tax | gifting and structures, timing | annual charge, no death trigger | A (timing, mostly not a level) | none quantified |

The net effect is the change in effective marginal wedges after WDT and the levy come in, not the gross distortion of the six removed.

## 3. Overlap with E1 to E4 (what would be counted twice)
- **E4** (`effect_efficiency_pct`) is "less friction in tax decisions and the end of NI on both sides". CGT lock-in and transaction friction are inside that wording. A new A lever would count them again.
- **E3** (`effect_productivity_pct`) is output per hour with a capital share of 0.4 reaching asset values: an A gain from allocation would show up as a productivity gain too.
- **E1** is a one-off level gain of any origin: A is a special case of E1 with a ramp and a named source.
- **B1, M1** (taxable base growth, inbound investment) are wealth-only channels: K deepening overlaps M1 if both are on.
- The receipts follow GDP, but the wealth tax base sees only `effect_asset_pass` of an output gain: a real A gain may speed replacement little. The model's time to replace is not a welfare measure.

## 4. Proposed treatment (for the author)
1. **Keep E1 to E4 as they are** (a generic sweep, source-agnostic) and add **no new default**. Add the channel as **two labelled levers, `effect_alloc_pct` (A) and `effect_deepen_pct` (K)**, each a ramped level gain (the same `effect_ramp_years` 20), pass-through as E3's rule (asset pass times capital share), K only through the capital stock path (a level on output with a larger capital share), G not a lever (a stress case is E2 run as a labelled row).
2. **Carve the overlap at the selection step, not in the code:** 342c's selection sheet carries a mechanism column; where A is set non-zero the sheet requires E4 and E3 to exclude the lock-in and transaction part (their selected value is the remainder), or A is left at zero. Never both on for the same gain. A short test that A, E3 and E4 together are refused unless the sheet marks them as disjoint.
3. **Sign:** swept both ways (annual accrual on illiquid assets and a delayed refund could lower allocation): A and K from -10 to 10 percent as a first range (the author, 2026-12-10: the same as E1, E3 and E4), no evidence; the note's one defensible anchor is that the gain is not 1 to 10% by evidence.
4. **Not before 288c reads:** the capital-allocation levers are added in a brief after 288c, with the selected-effects run (342c), not before.

## 5. What a brief would be (not written; the author decides)
**Length 1 to 2 (code).** The two levers and their tests and smoke rows, the overlap refusal, a spec section in `effects.md`, a register row each, a sweep on both sides, the break-even against the grounded point. Check the six-tax mapping above against the author's grouping first (the note's list is the retired six of `model-specs/`; remap if different).

## 6. Author's answers (2026-12-10)
The six-tax grouping is right; two levers, A and K; first range -10 to 10 percent. Built after 288c with the selected-effects run (342c).

## Questions asked
1. Is the six-tax grouping above right (corporation tax, CGT, IHT, stamp duties, business rates, council tax)?
2. Two levers A and K, or A only (K left to E3 and M1)?
3. Is the first range of -5 to 5 percent acceptable as a sweep with no evidence?
