# 209: Retired-tax switch: taxes that follow household wealth (per tax)

- **Status:** hold; waits for 200c and for the 188g specification
- **Agent:** none
- **Needs:** 200c, 188g
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29. A placeholder: which taxes follow wealth is decided by 188g from 206r
- **Depends on:** 188g, 206r (per-tax link to wealth), 175r (history)
- **Read:** the 188g specification; `research/notes/206r-nine-taxes-and-wealth.md` once written; `research/notes/174r-retired-tax-trends.md`; `project/decisions.md` entry of 2026-11-26 (the author's request for the switch)

## Goal
A switch that lets each retired tax follow household wealth (or stay at a fixed share of GDP), per tax, with the elasticity from 206r. Default off: retired taxes stay at a fixed share of GDP and all outputs are byte-identical.

## Method (to be fixed by 188g)
1. A per-tax setting (`gdp_share` or `wealth`, with the elasticity range from 206r); the forgone receipts M1e follow it.
2. Byte identity with the switch off; with it on, M1e changes only for the taxes set to follow wealth.
3. Tests; time against the budgets.

## Acceptance criteria
- To be set by 188g; at minimum switch-off identity, per-tax tests, decisions recorded.

## Out of scope
The replacement rule (208c); the fund (207c).
