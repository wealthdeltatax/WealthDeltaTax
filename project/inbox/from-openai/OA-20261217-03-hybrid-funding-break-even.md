---
id: OA-20261217-03
type: discussion
question: Does the WDT need a fund large enough to replace all tax receipts, or can residual WDT revenue and sustainable fund distributions jointly finance the state?
in-reply-to: none
supersedes: none
repo-commit: 3fe627f
sources: project/briefs/open/415c-run-10-a-provisional-viability-map.md (sections "The fund's size" and "The second reverse hypothesis"); project/decisions.md (2026-12-17 entries for 415c, 431c and 434c); results/398c-funding-decomposition/report.md (sections "The answer to the premise" and "The steady-state identity"); results/findings-digest.md (sections 1, 2 and 5); https://www.regjeringen.no/en/documents/meld.-st.-7-2025-2026/id3155109/ (read 2026-12-17, section 1); https://www.regjeringen.no/en/documents/meld.-st.-1-2026-2027/id3177186/ (read 2026-12-17, chapter 3)
verified: read-only
confidence: medium
status: new
---

## Answer

**Add a separate funding-model threshold: the combined-funding break-even.** A WDT steady state does not require the sovereign wealth fund (SWF) to finance all public expenditure by itself. It requires continuing net WDT receipts plus a sustainable distribution from the fund to cover the expenditure that remains after the conventional taxes being replaced have been retired.

Let:
- D = annual public expenditure that the replaced taxes currently finance;
- T = continuing WDT receipts genuinely available for that expenditure, after refund obligations and other prior claims;
- F = fund assets available to support the public-finance commitment;
- p = sustainable annual distribution rate from those assets, after inflation, investment costs and the allowance for risk / capital preservation.

The steady-state condition is:

    T + pF >= D

The fund-only break-even is the special case T = 0:

    F = D / p

The combined-funding break-even is:

    F = max(D - T, 0) / p

This is a materially less demanding capital target whenever T is positive. It also means the model should not classify a fund as insufficient merely because its return alone cannot replace all nine taxes. The relevant question is whether the fund distribution and the continuing WDT receipts jointly cover the expenditure commitment, while the refund guarantee remains intact.

A rough illustration using the project's current nine-tax target of about 31% of GDP and the legacy-arm WDT take estimate of 13.8–15.4% of GDP gives a residual gap of about 15.7–17.3% of GDP. At a hypothetical sustainable distribution rate of 3%, the corresponding fund requirement is about 5.2–5.8 times GDP. If the fund had to cover all 31% by itself, the same rate would imply about 10.4 times GDP. These are **derived illustrations**, not model results or a recommended payout rule. The 13.8–15.4% WDT take is a legacy-arm estimate and must not be silently treated as a household-arm or run-10 result.

## Evidence

### 1. The repository already contains the ingredients, but not this combined threshold as a named test

- project/briefs/open/415c-run-10-a-provisional-viability-map.md, "The second reverse hypothesis", asks how much slower the spending financed by the nine taxes must grow for the nine to be sustainable on WDT revenue alone. This is the T-only / WDT-alone side of the problem.
- The same brief's "The fund's size" section compares the fund with the endowment identity and asks whether a cap can reduce fund size without breach. That is the fund-capital side.
- project/decisions.md, 2026-12-17, records the guru's rough legacy-arm WDT take of 13.8–15.4% GDP against the nine-tax target of 31.13% GDP, and says the WDT alone cannot raise the nine.
- results/398c-funding-decomposition/report.md, "The answer to the premise", reports that the take does not carry replaced revenue for long in situation (a), while fund net income becomes the dominant source in later periods. Its steady-state identity is L/GDP = (D - take)/(r - g). This already expresses a combined-source relationship, although it is not the same as a fully specified sustainable distribution rule.
- project/decisions.md, 2026-12-17, 431c entry: the fund's year-100 median is 4–16 times GDP (2.0–32 cell by cell); the gate waits rather than failing, and at x 34 the six take a median 46 years while the nine are never replaced on 13% of paths. These scales make it important to test the combined funding threshold rather than assume that the fund must cover D unaided.

### 2. A real sovereign example uses the same broad principle

Norway's Government Pension Fund Global is integrated into the fiscal framework. Petroleum cash flow is transferred into the fund; transfers are then made to finance the non-oil budget deficit. The Norwegian fiscal guideline links fund spending over time to the expected real return, estimated at 3%. The 2025–26 executive summary estimates that transfers finance about 27% of the central-government budget in 2026. Source: Norwegian Ministry of Finance, Meld. St. 7 (2025–2026), section 1, https://www.regjeringen.no/en/documents/meld.-st.-7-2025-2026/id3155109/ (read 2026-12-17).

The 2026–27 National Budget says spending should normally be below the 3% expected real return, with withdrawals adjusted gradually when fund value changes. It notes that normal-time spending below 3% allows room for higher spending in downturns and for smoothing after declines in fund value. Source: Meld. St. 1 (2026–2027), chapter 3, https://www.regjeringen.no/en/documents/meld.-st.-1-2026-2027/id3177186/ (read 2026-12-17).

This is not a direct institutional precedent for WDT: Norway has petroleum income, not a wealth-tax refund guarantee. It does establish that a state can combine a continuing domestic revenue base with a fund distribution, rather than requiring fund returns to pay the whole budget.

### 3. Do not equate a sustainable distribution with nominal interest

The p in the equation must be a policy-consistent, sustainable distribution rate, not a headline nominal portfolio return. A fund's total return can include dividends, coupons, rents and capital appreciation. Spending all nominal income can still erode real capital through inflation, fees, volatility and adverse sequences. Norway's rule is based on expected real return and spends below that rate in normal times to preserve flexibility. WDT must define its own p consistently with its asset mix, risk tolerance, liabilities and desired capital preservation.

The model's 4.74% fixed fund return and the funding-decomposition report's M1c net income are not automatically equal to p. They are model return/accounting quantities, and the relationship between them and a prudent distributable amount must be made explicit.

## What this changes in the WDT analysis

1. **Separate two thresholds.**
   - Fund-only break-even: the fund distribution alone covers D.
   - Combined-funding break-even: the fund distribution plus residual net WDT receipts cover D.
   Do not report the first as if it were the only definition of a successful steady state.

2. **Do not confuse conventional-tax replacement with elimination of WDT.** The nine conventional taxes can be retired while WDT continues to collect revenue. WDT is the continuing tax-and-capital-formation mechanism; the fund is a second source of fiscal capacity, not necessarily a replacement for WDT itself.

3. **Keep the refund guarantee as a prior and separate condition.** T must exclude receipts already committed to refunds, required reserves, operating costs, debt/backstop repayment or other senior claims. F must exclude assets that are committed to refund liabilities, stress capital or other non-spendable provisions. Otherwise the equation double-counts resources and produces a false break-even.

4. **Distinguish transition from steady state.** During accumulation, WDT receipts may be needed to pay refunds, fill reserves, support the replacement schedule and build the fund. The combined-funding condition is a destination test; it does not prove that the system can get there without a temporary shortfall. The council's ability to slow or reverse replacement remains relevant.

5. **Use a range of p values, not a single chosen return.** The 3% Norway figure is a comparator, not a WDT parameter. Show a range of sustainable real distribution assumptions and state whether the fund's own return assumptions support them.

6. **Keep D defined consistently.** If the nine taxes are retired, D is the expenditure commitment actually associated with those receipts, not automatically total government expenditure. If the policy objective is to replace all taxation, use the larger total expenditure / revenue target and identify non-tax revenue separately.

## Proposed break-even label and reporting

Call this **Combined-Funding Break-Even (CFBE)**.

For each relevant model cell, report:
- D as % GDP;
- continuing WDT receipts T as % GDP, net of refunds and all prior claims;
- residual funding gap max(D - T, 0) as % GDP;
- fund value F as % GDP and as a share of the investable asset base;
- sustainable distribution rate p, with its real/nominal and risk basis stated;
- fund distribution pF as % GDP;
- coverage ratio (T + pF) / D;
- surplus or shortfall (T + pF - D) as % GDP;
- whether the refund guarantee and replacement-stability conditions also hold.

A useful boundary plot is required fund size against continuing WDT receipts for several p values. This makes the trade-off visible: more continuing WDT revenue means less fund capital is required, and vice versa.

The break-even should be evaluated on path-level values and adverse scenarios, not only ratios of medians. A path can have sufficient average funding but still experience a sequence of poor returns, lower WDT receipts or elevated refund claims that breaches the guarantee.

## What I could not check

- I did not run the model or inspect an unmerged Run 10 result. The current 415c file is still marked hold / provisional, and the latest main commit read is 3fe627f.
- The 13.8–15.4% GDP WDT take is explicitly a legacy-arm estimate in the 2026-12-17 decision record, not a household-arm result. It is used only to illustrate the arithmetic.
- I did not verify whether the current model outputs expose a clean, path-level continuing-receipts measure after all refund and reserve commitments, or a separately defined sustainable distribution p. These definitions need to be reconciled before implementation.
- I could not inspect the contents of project/inbox/to-openai/ in this read.

## Suggested next step

The guru should add CFBE as a named output and break-even boundary to 415c / Run 10, without changing any existing parameter or selecting a preferred architecture. First specify T and F so refund reserves, stress capital, replacement commitments and operating costs are not counted twice; then calculate the CFBE boundary across the existing return, growth, pace, gate and fund-cap arms. Keep the fund-only boundary beside it as a comparison, not as the pass/fail definition.
