# 318: What "worse off" looks like in cash: a bill, a sale or a deferral

- **Status:** review
- **Agent:** none
- **Needs:** none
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

## Implementation notes
<!-- progress:start -->
- **Done:** S1, S2. `results/cash-settlement/` (run.py, tables.py, report.md, tables.md, meta.json), `.github/workflows/cash-settlement.yml`. Study run 48284514325, 100 paths, 120 years, 4 cells by 3 modes, none failed.
- **Next:** pull request checks, the guru reads the report.
- **Decisions:** `etb` incidence; income cap 10% of the nearest line's income (pack value null); recorder wraps `kernel.assess`, `_route_tax`, hook `lien` and `run_lines`, no model code.
- **Gotchas:** the first smoke ran one mode only; widened to all three before the full run. The cap is the line's, not the household's income (report, Limits).
- **Not run:** model suite and tripwire: no model code touched (standard-checks on the pull request, not read).
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 318c, what "worse off" looks like in cash
- Files changed: results/cash-settlement/{run.py,tables.py,report.md,tables.md,meta.json}; .github/workflows/cash-settlement.yml; this brief
- What is different now: the cash settlement of the five 305c households is measured by route and Route B mode; "worse off" is mostly a cash bill, a quarter by sale and about a quarter deferred; strain only for the pensioner in b (57% of income at year 60, `lien` 39%); never over liquid wealth.
- New or changed interfaces: none; no model code
- Acceptance criteria: table per household and year of WDT by route and mode, share of income and liquid wealth, both situations, run id, brief, commit: met (tables.md sections 1 and 2); the verdict in 4: met (report.md); three Route B modes compared for the owner and the pensioner: met (report.md, sections 1 and 4); lien balance against the asset: met (section 3)
- Deviations from the brief: income cap uses the nearest line's income, not the household's (upper bound for ii and iii); income held at today's decile level so year 100 ratios are not read; death-time settlements not recorded; pension-secured lien shown as PL only
- Risks / follow-ups: rerun `income` mode with a cap on the household's own income; grow income with the path; record death settlements
- Instruction friction: none
- Verification: smoke runs 48259668453 and 48284183636 read; full run 48284514325 read; tables.md sha256 de5041be4100e2e23c43ca75d8a204ec87edf5ae2a6b358b3b3b10ee97d2c318, meta.json sha256 3836fb2972548389a4ab49c29d94f48cb467d4831b293741ce2a3ceae661c32f; later commits no effect on the run; check_agent_docs run
- Commit / branch: code/318-cash-settlement
```
