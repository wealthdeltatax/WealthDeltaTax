# Promise regimes: a standing rule, a government backstop, a qualified promise (339c)

Brief 339c; the author's ruling of 2026-12-08 (`project/decisions.md`): 313c found no coverage floor `promise_cover` holds the refund promise where today's rule fails, so 288c reports three labelled regimes. All are levers, **off by default**, none a recommendation; `promise_regime = rule` is today's rule, byte for byte. The study (`results/339c-promise-regimes/`) measures them side by side on 313c's 72 cells.

## 1. `rule`: the strongest feasible standing rule
The 313c gate with a multi-year liability: `promise_k` k (default 1, needs `promise_cover` c > 0 when over 1). A planned step opens only if S + L after it is at least c times `Lambda_t(k)`, the sum of the reference falls' claims of years t to t + k - 1 (`replacement.ahead`; cut at the horizon). k = 1 is 313c's gate; c = 0 is today's rule. The claim series comes from the walk, which does not depend on the fund, so it is known ahead: **foresight, labelled** (a real rule would need a forecast). A rule change, flagged as such. Study: (k, c) = (3, 1), (5, 1), against today's rule.

## 2. `backstop`: an explicit government line
`promise_ceiling` b (percent of GDP a year, or `unlimited`). Step 1 of the waterfall: what S then L cannot pay of the year's refunds is paid by the government up to b % of that year's GDP (`gov_draw`); the rest stays a fund failure as before. What it pays is a **claim on the fund** (`gov_debt`), repaid without interest from the surplus above S* + L* (`gov_repaid`, ahead of release and of the extra cut, so the cuts and the budget see the surplus net of it) and never from the refund budget; the claim is not a fund failure. With `cap` false (the council's extra-cut cases E0, E2, E3) the surplus stays in L above S* + L*, and the claim is repaid from what L holds above that cap. Study: b in {1, 2, 5, unlimited}.

## 3. `capped`: the qualified promise
A refund is paid in full up to a cap: `promise_cap_form` `levy`: q (`promise_q`) times the year's levy receipts (deferred claims join the year's claim under the same cap); `share`: the share q (at most 1) of the year's claim, the deferred part paid in full the next year. The unpaid part is **deferred** (`promise_defer` true: paid later, without interest) or **lost** (false). Recorded per year: `claim_paid`, `deferred` (stock), `claim_lost`; invariant in every year: paid to date + deferred + lost to date = claims to date. A refund within the cap can still fail if S and L cannot pay it (a fund failure as before). Study: levy q in {0.5, 1, 2} deferred, q = 1 lost, share 0.5 deferred.

## 4. What each regime is
- `rule`: the fund's own promise, kept only where the fund can keep it; no one else pays; fails (313c) in 54 of 72 cells.
- `backstop`: the promise kept in full; the government carries the risk in the bad years and is repaid by the fund (its peak and cumulative draw, years, and draw by year are reported).
- `capped`: the promise is explicitly smaller: in a bad year a household is refunded up to the cap and the rest later or never. Reported: share of claims paid, worst-year share, deferral length, lost share.

## Not in
Any default change; the late-claim floor (316c); interest on the government's claim or on deferred refunds.
