# Excess release: a cap on the fund above its target (336c)

Brief 336c; notes OA-20261127-01 and -02. Off by default; nothing here chooses a design (the council decides, both uses are shown).

## Why
Where the surplus is held in the fund (extra-cut case E0, the council's), the long reserve L has no upper size: with returns above GDP growth the stock grows without bound (317c, 299c).

## Rule (`fund_cap` = c, a multiple from 1; `cap_release`)
At the end of the year, after the waterfall's steps and the planned cut:
`X = max(L - c L*, 0)`, only with a positive reserve unit and L* and S at its target; and `X <= S + L - floor - (refunds and costs still owed)`, the floor being 313c's `promise_cover x Lambda_t` (0 when off).
So L never falls below c L* of the release year by a release (c >= 1) and the cover floor wins. **That sentence holds only against the L* of the release year** (360c, `results/fund-cap-trace/report.md`): under `replace` the release X buys cuts whose cost joins D the next year, so next year's L* = n (D + X + Delta) can be far above c L*.
- `replace`: X buys cuts as the extra cut does (the same share of the original to every open tax; the first year's cost leaves the fund). A paused or unstarted path keeps its X. **Choice made in the code (the brief does not say):** where no tax is open to cut (all replaced), what is left goes back to the payers as under `rebate`, so the cap still holds; it is recorded in `rebate`.
- `replace_safe` (361c; default off, `replace` and `rebate` are unchanged): `replace` with the release limited so that L after it holds the L* it will have to carry: `X <= (L - n (D' + Delta)) / (1 + n)`, floor 0, so that `L - X >= n (D' + Delta + X)`. `L` is the reserve at the end of the year, after the waterfall's refunds, costs, the replaced revenue, the planned and the extra cut and the repayment of the government's claim, so no other use of L in the year is still to come and the formula needs no term for them; the S and cover floors still apply, as the smaller of the two limits wins. `D'` is the replaced revenue after this year's planned and extra cuts (the D the release will join, at this year's receipts base), `Delta` the planned step as `demand` read it, `n` the cover multiple (`I-D8l`; no limit at n = 0). The corrected sentence: **L never falls below n times the D it will carry, by a release.** Where `replace_safe` limits X the rest stays in L, above c L*, and the cap binds less than c says. Same cuts, same return of the rest to the payers where no tax is open, same records (`cap_cut`, `rebate`).
- `rebate`: X goes back to the payers pro rata to the WDT they paid. It is an aggregate line: it lowers their net WDT, it is not counted as relief (M1c excludes it), it does not feed back into their wealth, and it is not limited to the year's WDT.

## Records
`cap_cut`, `rebate` (T, P, pounds), `cap_bound_year` (first year of a release, 0 never); present only with the cap on.

## Where it does nothing
With the waterfall's cap flag on (extra-cut case E1, the register central, or I-D8n 1) everything above S* + L* already leaves the fund, so `fund_cap` never binds.

## Study
`results/fund-cap/run.py`: c in {off, 2, 3, 5, 10}, both uses, situations a and b, 200 paths by three seeds, 300 years, the 268c council on the 299c base cell (tranche levy, net 1% of GDP, fixed threshold, no opening reserve, promise floor off).
