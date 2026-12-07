# 318: What "worse off" looks like in cash: a bill, a sale or a deferral

- **Status:** parked (author, 2026-12-07: keep the ambition constrained; revive when the headline asks for it)
- **Agent:** none
- **Needs:** 315c
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 305c, 315c
- **Read:** `results/stylised-households/report.md` (305c: the owner and the asset-rich pensioner are worse off in the middle years in (b)); `model-specs/inputs.md` (I-D13a to I-D13e: the route shares, Route B 25% paid by sale, Route D 17% by auction; I-D1m: the lien rate `r_def`); `model-specs/household-arm-paths.md` (the pension-secured lien, limited recourse, Route B `lien` and `income` modes); `core/kernel.py`, `core/household.py`, `core/pension_lien.py`

## Goal
305c measures a household's net position in pounds a year (saving less WDT) and does not say how the WDT is settled. The author's reading: an owner of a house on Route B or a business on Route D faces no liquidity problem until sale or death, so these are the households best placed to carry a higher burden than a minimum-wage renter. Test it: for each worse-off household, split the WDT into cash paid out of income or savings, paid by sale from the asset, deferred on a lien (accruing at `r_def`) and settled at death or sale.

## Design
1. For the five 305c households (with `etb` if 315c is merged, else `proportional`), both situations, fixed and one descent, at the years 30, 60, 100: the WDT split by settlement route and mode, and each as a share of the household's income and of its liquid wealth, in pounds a year.
2. Run Route B in its three modes (`sale`, the central; `lien`; `income`, with its cap) and say how each changes the split and the household's net position; the pension-secured lien for the pensioner.
3. The liquidity test: the year's cash due as a share of the household's income and its liquid assets, and the share of years a household is forced to sell (sale mode) or runs the lien up; how large the lien balance grows against the asset (limited recourse).
4. Verdict: for each household, whether "worse off" is an inconvenient bill (cash within income), a forced sale, or a deferral settled later, with the numbers; and the same for the minimum-wage renter (no WDT).

## Touches
`results/cash-settlement/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code unless a settlement split needs one accessor; if so one accessor and a test.

## Stages
- S1: the driver; dispatch with `[run]`; push. S2: read; report; change report; pull request.

## Acceptance criteria
- A table per household and year of the WDT by route and mode and its share of income and liquid wealth, both situations, with run id, brief and commit; the verdict in 4.
- The three Route B modes compared for the owner and the pensioner.

## Out of scope
Changing the route mix, new routes, the behavioural response of a household that can choose its route.
