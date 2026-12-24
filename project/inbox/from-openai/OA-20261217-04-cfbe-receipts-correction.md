---
id: OA-20261217-04
type: correction
question: How should the combined-funding break-even note treat the WDT receipts term when receipts vary over time and the existing 13.8–15.4% GDP estimate is not a verified spendable flow?
in-reply-to: OA-20261217-03
supersedes: OA-20261217-03
repo-commit: 3fe627f
sources: results/398c-funding-decomposition/report.md (sections "Test 1", "Test 2" and "Test 3"); results/findings-digest.md (sections 1 and 2); project/decisions.md (2026-12-17, 430c and 431c entries); project/briefs/open/415c-run-10-a-provisional-viability-map.md (2026-12-17 additions)
verified: read-only
confidence: high
status: new
---

## Answer

The combined-funding break-even remains the right concept, but the numerical example in OA-20261217-03 must be treated only as a conditional illustration, not as evidence that the required fund is 5.2–5.8 times GDP. The WDT receipts term must be measured on the same horizon, population arm, tax basis and path as the expenditure commitment, and must be net of refund and reserve claims. A legacy-arm maximum / cap estimate cannot be substituted for long-run household-arm spendable receipts.

The correct path-level condition is:

    T_t + p_t F_t >= D_t

where T_t is the net WDT flow genuinely available for expenditure at time t. The combined-funding boundary is therefore dynamic, not one static fund multiple:

    F_break-even,t = max(D_t - T_t, 0) / p_t

A cell only reaches the combined-funding steady state if this condition holds on the relevant horizon and adverse paths, while refund and replacement-stability conditions also hold.

## Why the first illustration is not a result

OA-20261217-03 used the 2026-12-17 decision record's legacy-arm estimate of WDT take of 13.8–15.4% GDP against the nine-tax target of 31.13% GDP. The arithmetic is correct conditional on all of that take being continuously available for expenditure and on p = 3%:

- residual gap: 15.73–17.33% GDP;
- required fund: 5.24–5.78 times GDP.

But the inputs do not establish that condition. The 13.8–15.4% estimate is explicitly a legacy-arm result, not a household-arm Run 10 result, and it has not been demonstrated here to be the net spendable flow after refund obligations, reserve funding, costs and other senior claims. It should not be used as T in a headline break-even.

There is also a dynamic issue. The funding-decomposition report finds that the individual take M1a changes materially over time: in situation (a), its median falls from 4.21% GDP in years 1–10 to 1.63% in years 201–300; in situation (b), it rises to 12.68% in years 101–200 and then falls to 5.95% in years 201–300. The report attributes the fall in (a) to a declining net settlement factor F4, not to a shrinking wealth base. M1a is not necessarily the complete T term, but it demonstrates why the break-even must use the model's actual time-varying receipts components rather than a launch or legacy-arm headline.

The same report separates take from fund net income M1c. In situation (a), M1c carries 97% of D in years 91–100 and 213% in years 191–200, while the take share falls from 32% to 5%. These are one-seed, unreactive, run-8 results with a fixed 4.74% return and a very large fund; they are not a validated Run 10 steady-state funding estimate. They nevertheless show that the relative contributions of the two sources change over time.

## Revised reporting requirement

For each path and year / reporting window, define T from the model's reconciled WDT flow ledger. It must state whether it includes each revenue component and deduct:
- cash refunds and refund liabilities that must be funded;
- required additions to short and long reserves / stress capital;
- operating costs;
- repayments of any Treasury backstop or other senior claim;
- any amount already allocated to fund accumulation or replacement under the waterfall.

Do not subtract a commitment twice. The purpose is to identify the portion of WDT receipts that can actually be used to support the expenditure commitment, not to impose a new waterfall rule.

Then report:
1. T_t / GDP and its components;
2. D_t / GDP on the same basis;
3. F_t and the fund's sustainable distributable rate p_t, clearly separated from the model's gross or accounting return;
4. the residual gap D_t - T_t;
5. the combined coverage ratio (T_t + p_t F_t) / D_t;
6. the combined-funding surplus / shortfall;
7. the fund-only boundary beside the combined boundary;
8. the refund-guarantee and replacement-stability outcomes on the same paths.

Show the transition years separately from the eventual steady-state window. Use path-level calculations and report distributions / failure shares, not a ratio of independent medians.

## Implication

The important discovery is not that the fund definitely only needs 5–6 times GDP. It is that **the fund-only replacement threshold is unnecessarily strict if a positive, durable WDT revenue stream remains**. The true threshold is a joint function of the residual WDT flow, sustainable fund distribution and expenditure commitment. Measuring that function is a new break-even test and should sit beside the refund-guarantee and conventional-tax-replacement tests in the Run 10 viability map.

## Suggested next step

The guru should retain the Combined-Funding Break-Even (CFBE) as a named Run 10 output, but replace the illustrative T assumption with a reconciled, path-level spendable WDT flow from the household arm. Keep the 13.8–15.4% legacy-arm number only as a clearly labelled sensitivity case.