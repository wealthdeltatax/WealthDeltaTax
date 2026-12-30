# 543c S1 extension: choices

Brief "For S2" (author and guru, 2026-12-29) and `WDT.md` 4.7, 10.1 as reworded. No model change. `ext.py` draws the call events on the kernel; `ext_tables.py` reports. It supersedes S1's central case (`report.md`), which looked once at each declaration at 2 sigma and uncorrelated errors. `design.md` holds what is unchanged (the schedule, the auction) and the earlier sigma and their sources.

## Sigma (S1c)
545r's values, adopted by the author (2026-12-29). **They are judgement from proxies, not measurements** (`results/545r-valuer-error/report.md`).

| type | low, central, high | S1b (kept as comparison cases) |
|---|---|---|
| property | 0.07, 0.10, 0.17 | 0.07, 0.10, 0.15 |
| private company | 0.22, 0.30, 0.50 | 0.25, 0.45, 0.60 |
| chattels and art | 0.20, 0.40, 0.50 | 0.20, 0.30, 0.40 |
| other | 0.20, 0.35, 0.50 | unchanged (no source found) |

The margins are multiples of sigma, so the honest entry call rate does not move with sigma.

## Holders
- **Declares once:** the entry figure, then held. **Every 5 years:** soft reset at `ratio x true` in years 5 to 25.
- Both: after any call, later declarations are truthful. Case `keeps misstating after an auction`: a holder who redeclares goes on at the same ratio (S1b). A holder who declares once keeps the auction price as the standing figure, which ages again.
- Each compared with ratio 1 for the same holder, path by path and draw by draw.

## The check
- Entry: every figure looked at, margin 1 sigma for all three bodies.
- Later: each year 1 to 29, chance of a look = `hazard x age` of the standing figure in years (age 0 the year it is declared), margin 2 sigma, judged against the true value that year (the bodies' estimates err about it).
- Hazard 2% a year of age (10% a year for a 5 year old figure), confirmed for study (author, 2026-12-29); 1% and 5% beside it. No source. `I-D14b` (5% a year, itself a judgement) is the nearest setting.
- **Assumed:** a new declaration after entry gets no look in its own year; a case gives it one for certain.
- Errors: correlation 0.3 (author, provisional; 0 and 0.6 beside it, 0.8 as a stress case; no direct estimate exists), afresh at each look. "One draw for life" fixes the three errors per asset.

## The blind protocol (WDT.md 4.7, S1b)
No body sees the declared value. A first blind estimate across the margin (a flag) brings in two more; the auction needs all three across it the same way. The auction chance is therefore as before; the flag is one body's chance, `flag_chance`. Flags are added up as chances over the looks made (with one draw for life, as the first body's fixed error).

## Later entrants (S1b)
Wealth that enters later (from abroad, or by crossing the threshold) gets the same one-off 1 sigma check. Its figure is priced as the opening one, **on the assumption** that it too starts untaxed. No separate run.

## Paths
- Hand: the six of `run.py`, not weighted.
- Simulated: 1,000 paths of the study's level 1 generator on the central rows (`I-D1a` 4.74%, `I-D1b` 8.22%, `I-D1b2` 0.3), stream `level1_paths`, 4 draws of the looks each; hand paths 500 draws each. These are returns on wealth as a whole, so a single asset varies more than they show.

## Checks
`ext.py` asserts on every run: with no look and no entry check it equals `run.py`'s never-called cells; a line's result does not change when other lines are called.

## The state's side (S1d)
`state.py` runs `ext.simulate` at the S1c central values and keeps, year by year, tax collected (`book.paid`), refunds paid (`book.refunded`, fund units at their value when passed), call fees by who bears them, and valuations. `state_tables.py` reports. The fee does not touch wealth, so one run gives the holder's gain both ways.
- Fee: the state bears it when |ln(price / declared)| is at most margin x sigma (1 at entry, 2 later), the declared value being the one standing before the call; else the owner.
- State position: tax less refunds less state-borne fees. An owner-paid fee recovers a cost and nets to nothing. Against ratio 1, every quantity is signed so that positive is better for the state.
- Discount 4.74%, 1.75% and none, by year; the year after 30 is discounted as year 31. Ratios and draws are the same at each.
- Valuations: one per look, two more per flag (expected). Their cost per head at which the two holders change places = difference in state position / difference in discounted valuations.

