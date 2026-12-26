# 512c: is there a single winning way to declare

`hand.py`; full tables `tables.md`, rows `results.csv`, choices `design.md`. One holder, 10m, ten years, listed futures, not weighted. Hand cases, not forecasts. The 510c spike reproduces exactly (`tables.md`, first table).

## Answer

- **WDT, as ruled, end wealth: no.** No way of declaring gains in every future, at any size, on either self-declared route, with checks firing or not. The one row that never loses is entering 5% high at the grandfathered opening on Route C with checks firing (gains 11 of 18), which is the accepted residual.
- **WDT, discounted: no single choice either, but declaring a little low pays in most futures.** At 4.74%, 0.95 gains in 13 of 18 on both routes with no checks (11 on C and 13 on D with them). It loses where the value is flat or falls back and the asset is sold. The gain is small (at most 0.71 on 10).
- **Holding the last figure (or, on D, not resetting) is the nearest to a right choice.** End wealth, C, no checks: gains 8, loses 1, best +7.64, worst -0.51. This is the accepted delayed-declaration residual; no charge is proposed.
- **With the refunds form the model runs by default (today's refunds) there is such a row:** holding (C) and not declaring (D, no checks) never lose in end wealth. The ruled refunds form (units, lower-of cap) is what takes that away, by a few volatile futures. Discounted, they still lose in some.
- **Today's system: the right direction is set by the event being filed, not by what the asset does.** Sale: low gains in all six futures and high loses in all six. Gift or estate with no relief: low gains or is neutral, high never gains. **Exception:** a relieved estate whose heir sells reverses it (high gains, low loses), because relief makes the marginal inheritance tax 20% and capital gains tax is 24%. So "any dishonesty pays" holds for a sale, not for every filing.

## By strategy, WDT as ruled

| strategy | end wealth | discounted | fails in | needs |
|---|---|---|---|---|
| low 0.8, 0.95 | depends | pays in most with no checks | flat or falling value then sold; with checks, also flat | nothing |
| high 1.05, 1.2, 2 | depends (2 on D: never gains) | 1.2 and 2 rarely or never gain | nearly everywhere; gains only before a fall | knowing the fall in advance |
| hold last figure | depends; rarely loses | pays in most | volatile then sold; on D, a fall then death | patience; no need for the higher figure in borrowing |
| not declare (D) | depends | pays in most | as above | the same |
| enter high | depends | rarely gains | futures with no later rise to shelter | nothing; **accepted residual** |
| enter low | depends; loses more often on C | depends | rises | nothing |

**A trap on D:** a soft reset within the grace period waives the death auction. A holder who resets at the old high figure after a fall is then taxed, through the heir, on a value the asset no longer has (hold, fall, death: -3.12). The same waiver keeps a low reset from being corrected at death.

## Checks

- **First reading, no active detection:** death still auctions unreset D.
- **With checks** (5% a year, certain catch, trigger 10%, no charge; death checks C): big misstatements gain less; 0.95 and 1.05 are under the trigger and are never caught. The WDT has no penalty, so a catch costs only the tax, and nothing is refunded on a value marked down.
- **Today with detection:** penalties of 30%, 70% and 100% of the extra tax mean misdeclaring pays on average while the chance of being caught is under 77%, 59% and 50% (before interest). No yearly detection chance is published.
- **What detection costs:** money, a more adversarial relation between state and taxpayer, and a power either side can use strategically.

## The state

Net tax differences are in `tables.md` and `results.csv`. For low and holding rows the state usually collects less than from a truthful holder (by up to 3.5 and 10.8 on 10); in the minority of futures where the holder loses it can collect more. No pass band is applied.

## Limits

- Ten years, one asset, one holder; "nothing" endings leave tax uncollected that would fall due later, which flatters holding.
- Futures are a list: counts of wins are not probabilities.
- Check rate and trigger are scenario values. Route A and B holdings are priced, so there is nothing to declare.
- Route D soft resets are every year at the stated ratio; the kernel has no lever for this, so `hand.py` sets the basis and calls the kernel's assessment. D refunds after a soft reset are in units, as ruled.
- Today's system: a loss is assumed usable at 24%; donors survive seven years; no spouse, charity or trust.
- No wealth tax or heir-tax interaction under the WDT (inheritance tax is not applied beside it, as in 510c's hand cases; 506c found it absorbs about 40% of a death correction).
