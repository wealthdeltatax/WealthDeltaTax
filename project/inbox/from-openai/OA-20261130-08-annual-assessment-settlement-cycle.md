# OA-20261130-08: Annual assessment and settlement cycle

**Status:** Author clarification recorded  
**Date:** 2026-11-30  
**Scope:** SWF refund settlement, annual WDT assessment, and liquidity modelling  
**Supersedes:** None. Read alongside OA-20261130-06 and OA-20261130-07.

## Author clarification

There is one fixed date each year on which the system performs the common annual assessment for every individual and company. On that date:

- net worth is assessed;
- tax liabilities and refunds are calculated; and
- all related decisions for the year are made, including each taxpayer's cash-versus-SWF-units election for any refund.

The refund election is made when the refund is calculated and is fixed for that refund.

Settlement timing differs by direction:

- **Refunds:** paid as soon as possible. Immediate repayment is the ideal, but practical constraints may affect the actual payment time.
- **Tax payments:** have a one-year settlement period.

The author describes refund repayment performance as part of the fund/mechanism's health. The design objective is therefore not merely eventual payment, but prompt payment, with immediate settlement as the target where practicable.

## Implications for the model and specification

1. **Separate assessment from settlement.** The annual assessment date fixes the valuation basis, tax/refund amounts, and refund election. Cash settlement can occur later without reopening those decisions.
2. **Model two settlement schedules.** Tax receipts are distributed over the following one-year settlement period. Refunds are paid as quickly as operationally feasible, subject to available liquidity and payment-system constraints.
3. **Track refund service performance.** Fund health should include at least the time from refund calculation/entitlement to payment, the proportion paid immediately or within defined service windows, and any outstanding unpaid refund balance. Solvency alone is insufficient.
4. **Preserve the refund priority.** Consistent with the author's earlier clarification, S remains the first-line refund reserve and L is the second-line backstop. Refunds take priority over using L for tax-replacement stabilisation. A reserve target shortfall is a warning; failure occurs only if all permitted liquidity is insufficient and a refund remains unpaid.
5. **Do not assume immediate settlement in every path.** Immediate payment is the target, not an unconditional operational assumption. The model should be able to represent settlement delays or queues under constrained liquidity or practical processing limits.

## Remaining specification questions

- What is the exact annual assessment date, and what valuation timestamp/convention applies to assets and liabilities?
- What operational rule determines "as soon as possible" for refunds? The specification could define a target service window and a stress-case maximum delay.
- Are the refund's elected SWF units valued using NAV on the annual assessment date, with beneficial allocation fixed then, even if transfer/custody settlement occurs later? This is distinct from the date on which the units are physically transferred.
- Does the one-year tax settlement period mean payment can be made at any point during the following 12 months, or is there a defined schedule (for example instalments or a final due date)?

## Modelling recommendation

Represent the annual assessment as a single cohort event. At that event, calculate each taxpayer/company's net-worth change, tax/refund liability, and (for refunds) elected cash share. Then schedule the resulting cash flows separately:

- tax liabilities: collect over the one-year settlement window;
- cash refund component: settle as early as possible, with delay/queue parameters available for operational stress tests;
- unit refund component: calculate the sterling entitlement at assessment and specify the NAV/ownership timestamp separately from custody or transfer completion.

For liquidity stress testing, retain a 100% cash-election case. The observed or assumed average unit election reduces expected cash demand, but it must not be treated as reducing the maximum contractual cash exposure because taxpayers may elect 100% cash.

This note records the author's clarification; it does not amend the main specification or model code.
