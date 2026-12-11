# 363: Reporting severity, not pass or fail, and which of our assumptions lean conservative (a second angle)

- **Status:** ready (research note; no repo file changes)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-11
- **Depends on:** `model-specs/assumptions-ledger.md`; `results/council-scenario/pace-map-tranche.md`; `results/fund-cap-fix/report.md`; `results/ledger-sizes/report.md`
- **Read:** `project/agents/agent-research.md`; the files above; `model-specs/lever-register.md`

## Goal
The author is mapping the space the council works in. The model is not being tuned to "succeed" in every scenario, and the author worries that legacy pass or fail tests hide useful information. Give a second angle on two questions, from outside the project's own framing.

## What the conversation found (2026-12-11, for the researcher to test, not to accept)
**Pass or fail.** Two kinds exist. Invariants (accounting identities, byte equality of a split run, the line budget, the tripwire) must hold and stay. Classifiers (political failure, fund failure, "never finishes", the `maj50` bloc test, the old 75% pace solve) turn a continuous outcome into yes or no and report a share of paths. Examples: at x 5, tranche N1, situation (a) the pace map reports fund failure in 25.8% of paths while total borrowing is 0.0% of GDP (the flag trips above 1e-9); "never finishes" at x 5 is a 300-year cutoff, not a property of the scheme; political failure counts "ever unmet" the same whether the gap is a rounding error or a 200-year collapse; a size study of the ledger ran the headline driver in a dry mode and reported "never complete" where the pace map reports a median of 87.5 years.
**Conservative assumptions (lean towards failure looking more frequent), from the ledger and the studies:**
1. The failure measure is "ever unmet in any year of 300", at any size (tolerance 1e-9); a longer horizon raises the share by construction.
2. Replacement follows a fixed pace x and a fixed rate schedule with no policy response: no re-tuning of rates, no slowing on a bad year beyond the fund's pause rule (p 0.75, n 3), no discretion.
3. The refund promise is whole life and paid in full (heirs included); the opening reserve is 0.5% of year-1 GDP, low in the seed precedents' range of 0.2 to 1.8%.
4. Wealth growth over GDP is anchored at 1.1 (a) and 2.1 (b) points (the author called (a) the cautious bound); `line_anchor: external` scales the lines' flows to 81% of their own growth in (a) from year 1 (ledger N4) and `line_growth: cohort` stops a line outgrowing the aggregate (N5): the payer share falls to 80% (a) by year 100.
5. Payer wealth is scaled by 0.88 at launch (N10, the I-D5a loss); removing it lowers failure slightly in (a).
6. Corporate levy by tranche: native holders pay and reclaim (net 0), 100% native attribution assumed, labelled "conservative" (N21); market cap over GDP held at its opening level (N14).
7. Returns are a bootstrap of the JST sample, 1870 to 2019 (arithmetic mean 4.74%, geometric 4.42%, sd 8.22%, 21% of pairs dropped for missing values), which includes both world wars and the 1970s.
8. Death timing in the household arm is lumpy (six phases), which made receipts lumpy every fifth year (140c; the 149c outcome not confirmed here).
9. Every behavioural effect (E1 to E4, B1, inbound investment, shock dampening, the spending share, debt-service inflow) is set to zero: neutral, not conservative, but it leaves out any upside as well as any downside.
Assumptions that lean the other way (generous): the tail pension ceiling (N22: removing it raises failure by 0.3 and 1.1 points), government meets the fund's running cost for 20 years with cooperation on, an unlimited backstop meets any shortfall.

## Design
A web-research note in the `OA` form (read-only, sources with dates, confidence):
1. **Reporting.** How do fiscal-risk, pension-fund, central-bank and stress-test studies report a failure outcome without a pass line: severity (shortfall depth, duration, expected shortfall or tail conditional means), fan charts and survival or completion curves with censoring at the horizon, "risk of ruin" against "shortfall at risk"? Give three or four named, sourced examples (for instance public-pension solvency projections, sovereign wealth fund drawdown studies, debt sustainability analysis fan charts), what each shows that a share of failed paths hides, and one or two concrete table or chart layouts the project could copy. A flag for the pass or fail pitfalls named above, if the literature names them.
2. **Direction of each assumption.** For each of the nine items above, say from sources whether the evidence-backed value is higher, lower or the same as what the model uses, and in which direction that moves failure, with a range where one exists. "No evidence found" is a valid answer for any item. Add any further assumption you think leans towards failure that the list misses (and any that leans the other way).
3. A one-paragraph statement the author can use: which three assumptions you judge matter most for how often failure appears, and why.

For every figure give the source, the date read and the basis.

## Touches
A note on `inbox/openai`. No repo file otherwise.

## Acceptance criteria
- Three or four reporting examples, each with a source and what it shows, and a layout suggestion.
- Each of the nine items has a stated direction with a source or "no evidence found".
- The closing paragraph names three assumptions and why.

## Checks to run
None (read-only note).

## Out of scope
Changing any model setting or choosing values; the 288c run.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** nothing yet.
- **Next:** the note.
- **Decisions:** none.
- **Gotchas:** none.
- **Resume:** none.
- **Not run:** everything.
- **State:** ready
<!-- progress:end -->
