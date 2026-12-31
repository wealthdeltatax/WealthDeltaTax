# 555c S1: strategies and choices

No model change. `run.py` holds the strategies and the simulation (kernel of `model/model_v3/core`, 543c's check); `hand.py` checks it by hand (`hand.md`). S2: `run.py --out`, `tables.py`, `report.md`.

## Holder and rules
- One Route D asset, sold at the true price in year 60; years 1 to 30 reported beside the whole horizon. **Assumed:** 60 as "the whole horizon"; no death or heir (see Open).
- Study schedule (4% entry, 90% ceiling), area and end-point. Opening value 0.5, 2, 10, 100, 1000 (GBP m), grandfathered at the entry figure, untaxed.
- Kernel switches as 508c's new design: units, lower-of cap, `reset` timing, floor at the threshold, and the refund floor's start at the earlier low (`refund_start low`, `WDT.md` 5.4). 543c ran without the last two, so its figures are not a like-for-like comparison.
- Paths: hand (rise and fall back; jump, held, fall; fall and recover; rise then flat), fixed gain (0, 3, 4.74, 10% a year), market (543c's AR(1) rows).

## Strategies
Each is compared with an honest holder declaring yearly, and with one declaring every five years, on the same paths and draws.

| strategy | what the holder must know |
|---|---|
| declare only at entry and at the sale; or once in year 10, 20 or 30 | nothing (date fixed in advance) |
| declare on a fall below the last figure; on a rise above it; once after a 10% fall from the peak | the past only |
| declare only at the peak of years 1 to 29 | the peak (foresight): an upper bound |
| 1.25, 1.5 or 2 times the true value in the peak year, then honest | the peak (foresight): an upper bound |
| 0.5, 0.8, 1.25, 2 at entry only; after an honest entry only; both | nothing |

- **Dates.** A soft reset is made on assessment day (`WDT.md` 4.6); the household's window is 1, 2, 3, 5 or 7 years (3.7). Choosing any year assumes the annual window. Against the five-yearly holder, a peak-year declaration is added between its days, which therefore assumes an annual window too.

## The check (`WDT.md` 4.7, as 543c S1c)
Entry: every figure looked at, margin 1 sigma. Later: chance 2% a year of the figure's age, margin 2 sigma, judged against today's value. Correlation 0.3. Fee GBP 20k, borne by the state when the price is within the margin. After a call the holder declares truly on the same days. Without checks: the bound. With checks: the central answer.

## A paper fall from an honest figure to a low one (from the code)
- The basis moves down to the low figure in full (`x['bp']`, then `rebase`).
- The refund is the area (or tax at the new rate) on the fall, but capped at what was paid and not had back (`_room`, `E_cash`) and by the floor of `WDT.md` 5.4; what is above is lost (`lost_refund`).
- The later honest declaration is a rise and is taxed again. After an honest, grandfathered entry nothing has been paid, so the fall refunds nothing and the return to the truth is taxed (`hand.md`: half then honest on a flat GBP 10m, tax GBP 3.1m area, 3.4m end-point).
- **Against `WDT.md` 5:** the cap agrees with 5.3. Section 5 does not say whether the basis moves by the whole fall when the refund is capped (4.7 says so for an auction only). Under end-point the code's floor is `(X - start) x tau(X)` (510c), not the area formula 5.4 states. The kernel's default start is the entry figure (`unit_start entry`); 5.4 says the earlier low, which this study sets.

## For S2
- **Present value can point the other way from end wealth.** `hand.md`, long rise from 10 to 30: held to the sale, the holder pays more in present value at 4.74% (12.7 against 9.5) and still ends with more (14.67 against 14.02), because the money kept grows faster than 4.74%. Report end wealth after tax beside present value at 4.74%, 1.75% and none.
- Sigma by asset type as 543c; holder sizes above.

## Open
- **Heirs.** The entry and later split is run for one holder to a sale. Whether a ratio kept by heirs is wanted (508c's cells) is not covered.

## Checks
`run.py --check`: on 543c's settings the two 543c holders reproduce `ext.simulate` line for line, with and without the check. `hand.py`: nine cases under both rules match year by year, and one auction case.
