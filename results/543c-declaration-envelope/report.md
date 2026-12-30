# 543c S1: how far a declaration can stray, and what that is worth

**Superseded as the central case** by `report-ext.md` (the check as ruled on 2026-12-29). Kept as S1's first answer.

Run 52392506935, brief 543c, commit d58490f, artifact sha256 56a0c0f2402e4d0c0b820e9f5a6d338e33081617b9abdad2b180f99c0a2d8b6f. Full tables: `tables.md`; rows: `envelope.csv`; choices and sources: `design.md`. One holder, hand paths, not weighted by probability. No model change.

## Answer
At the central margin (2 sigma), independent errors:

| type (sigma) | redeclares every 5 years: best | chance ever called | gain | declares once at entry: best | chance called | gain |
|---|---|---|---|---|---|---|
| property (0.10) | 0.90 | 3.0% | 0.73% | 1.25 | 21% | 1.7% |
| private company (0.45) | 0.60 | 4.3% | 2.9% | 3 | 30% | 8.0% |
| chattels and art (0.30) | 0.70 | 5.3% | 2.1% | 2 | 24% | 6.2% |
| other (0.35) | 0.65 | 6.3% | 2.3% | 2 | 12% | 7.2% |

Ratio is declared over true. Gain: expected present value at 4.74%, per cent of the opening value, GBP 10m, mean of six paths.

- **The direction depends on the strategy.** Redeclaring, only a low figure pays on the path mean; entering once and holding, only a high one does (the accepted concession of `WDT.md` 10.2).
- **Honest holders at 2 sigma** are called 0.002% of the time per look and 0.014% over six looks. With correlation 0.6: 0.47% and 2.8%.
- **A wider sigma means a wider envelope**, so the gain is largest where valuation is hardest.
- **The ±10% hypothesis** (no check, redeclaring): 0.9 gains 0.8% and 1.1 loses 1.8% of the opening value on the path mean; the large rise gives +2.7% and -2.8%. Entry only: -1.4% and +0.9%.
- **VAL.A §A.6** (tolerated 0.8 to 1.5, a mild lean to 1.1): no lean upward for a holder who redeclares (1.1 loses, 1.5 loses 9.9%). It appears only for the entry figure. The measure here is not §A.6's, so this is not a like-for-like test.
- **Repetition.** The bodies judge the figure, not the step, so a gradual drift gains nothing: a constant ratio faces the same chance at each look, and the chances add up.

## What moves it
- **Margin.** At m = 0 nothing pays for a redeclarer, but honest holders are called 25% per look. At m = sigma and correlation 0.6, honest holders are called 43% of the time over six looks. At 3 sigma the private-company best is 0.40, gain 4.0%.
- **Correlation 0.6** shrinks the redeclarer's gain (property 0.34%, private 1.4%) and barely moves the best entry figure.
- **Share of declarations looked at.** At 5%, the redeclarer's best is property 0.80 (1.35%) and private 0.50 (3.9%). The entry figure goes to the top of the grid (10 times, 35%): a call on a high figure only moves the basis down and charges the fee.
- **A held figure judged again every 5 years** : a holder who declared the true value at entry and never again is called with chance 83% (property) and 27% (private company) over 30 years.
- **Auction price and fee** move little (tables, Variants).

## For the author
1. **Which margin is central.** Proposed: keep 2 sigma. At sigma it calls honest holders too often if errors are shared; at 3 sigma the room to under-declare grows.
2. **Which correlation is central.** Proposed: 0.3. No source; it is the middle of the brief's three.
3. **Do the bodies judge a held figure between declarations?** Proposed: yes in S2 as a variant only, central at declarations. `WDT.md` 10.1 accepts holding an old value; a body judging it against today's value would call most honest holders of property within 30 years.
4. **The model change (S2).** As brief point 6, with sigma and m as inputs and the chance from `tables.py` `chance`. Ratios proposed: 0.6, 0.9, 1, 1.25, 2.

## Limits
- The sigma values are proxies or assumed (`design.md`); none measures a body's error, and sources were read through fetch summaries.
- The flagging body draws from the same error spread as the other two.
- The best ratio is on a grid and on the unweighted path mean; flat and falling paths lose from a low figure.
- A call ends misdeclaration in this computation: the holder declares truly afterwards.
