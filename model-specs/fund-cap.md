# Excess release: a cap on the fund above its target (336c)

Brief 336c; notes OA-20261127-01 and -02. Off by default; nothing here chooses a design (the council decides, both uses are shown).

## Why
Where the surplus is held in the fund (extra-cut case E0, the council's), the long reserve L has no upper size: with returns above GDP growth the stock grows without bound (317c, 299c).

## Rule (`fund_cap` = c, a multiple from 1; `cap_release`)
At the end of the year, after the waterfall's steps and the planned cut:
`X = max(L - c L*, 0)`, only with a positive reserve unit and L* and S at its target; and `X <= S + L - floor - (refunds and costs still owed)`, the floor being 313c's `promise_cover x Lambda_t` (0 when off).
So L never falls below L* by a release (c >= 1) and the cover floor wins.
- `replace`: X buys cuts as the extra cut does (the same share of the original to every open tax; the first year's cost leaves the fund). A paused or unstarted path keeps its X. **Choice made in the code (the brief does not say):** where no tax is open to cut (all replaced), what is left goes back to the payers as under `rebate`, so the cap still holds; it is recorded in `rebate`.
- `rebate`: X goes back to the payers pro rata to the WDT they paid. It is an aggregate line: it lowers their net WDT, it is not counted as relief (M1c excludes it), it does not feed back into their wealth, and it is not limited to the year's WDT.

## Records
`cap_cut`, `rebate` (T, P, pounds), `cap_bound_year` (first year of a release, 0 never); present only with the cap on.

## Where it does nothing
With the waterfall's cap flag on (extra-cut case E1, the register central, or I-D8n 1) everything above S* + L* already leaves the fund, so `fund_cap` never binds.

## Study
`results/fund-cap/run.py`: c in {off, 2, 3, 5, 10}, both uses, situations a and b, 200 paths by three seeds, 300 years, the 268c council on the 299c base cell (tranche levy, net 1% of GDP, fixed threshold, no opening reserve, promise floor off).
