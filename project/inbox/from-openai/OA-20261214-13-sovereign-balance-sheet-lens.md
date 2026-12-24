---
id: OA-20261214-13
type: discussion
question: Should WDT's fund-size problem be reframed as consolidated sovereign asset-liability management rather than fund solvency alone?
in-reply-to: none
supersedes: none
repo-commit: b12f88a
sources: https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-psbs (read 2026-12-14); https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-fst (read 2026-12-14); https://www.imf.org/external/np/pp/eng/2014/061014.pdf (read 2026-12-14); repo: project/next-phase.md, results/292c-headline/run9-report.md, model-specs/swf-redesign.md, model-specs/promise-regimes.md (main b12f88a)
verified: read-only
confidence: medium
status: new
---

## Answer

**Yes, this is a distinct and potentially important lens, not a reason to assume the fund can be smaller.** The current question is often phrased as whether the SWF itself can meet refunds and replacement commitments. Sovereign asset-liability management (SALM) asks whether the consolidated public sector can meet those commitments after considering the fund, government debt, liquid assets, future tax receipts, public-sector assets, and explicit or contingent government support together.

The IMF's Public Sector Balance Sheet framework consolidates assets, debt and non-debt liabilities across general government and public corporations, and includes the present value of future revenues and payments under current policy. Its Fiscal Stress Test assesses solvency, liquidity and financing burden separately under combined macro-fiscal and contingent-liability shocks. The IMF's SALM guidance explicitly warns that optimizing isolated institutional balance sheets can be suboptimal from the sovereign perspective.

**Hypothesis:** some of the apparent fund-size requirement may be a consequence of treating the fund as a self-contained guarantor, rather than allowing a clearly specified sovereign financing structure to allocate risks across liquid reserves, long-term investments, tax receipts, borrowing capacity and a credible backstop. This is unproven. The same consolidated analysis could show that the fund's market risk and refund obligations are positively correlated in bad states, making the sovereign exposure worse than the isolated fund model suggests.

## Evidence

### What the external framework adds

- The IMF PSBS assessment combines public assets and liabilities, including public corporations, and considers the present value of future revenue and payments. It looks for interlinkages and mismatches, not merely a fund's asset total. Source: https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-psbs
- The IMF Fiscal Stress Test reports three distinct dimensions: government solvency, liquidity and financing burden. It combines macro-fiscal shocks with contingent-liability shocks and uses the result to inform fiscal buffers and prudent debt limits. Source: https://www.imf.org/en/topics/fiscal-policies/fiscal-risks/fiscal-risks-toolkit/fiscal-risks-toolkit-fst
- The IMF SALM guidance says isolated optimization of institutional balance sheets can be suboptimal for the sovereign as a whole. Its stylized sovereign balance sheet includes the present value of taxes and fees, cash, investments, public enterprises, infrastructure and natural resources on the asset side, and debt, nondiscretionary expenditure and contingent claims on the liability side. Source: https://www.imf.org/external/np/pp/eng/2014/061014.pdf

### What the current WDT record says

- Run 9 reports that the fund return, rather than the take, carries replacement in situation a after year 20, and that the fund reaches roughly 18 to 31 times GDP by year 100 in the tested configuration (project/next-phase.md, “The reading so far”; results/292c-headline/run9-report.md, prediction 14).
- The same report says the return exceeds the take in situation a over the later periods, but the fund's return does not cover replacement in years 21 to 100 at x 50 and x 70. This distinction matters: an accounting return flow, a cash distribution and the fund's ability to finance a scheduled transfer are not interchangeable (results/292c-headline/run9-report.md, prediction 14).
- The WDT design already distinguishes S (refund reserve), L (tax-replacement reserve), and government backstop claims (model-specs/swf-redesign.md; model-specs/promise-regimes.md). The next phase also proposes an endogenous interest-saving channel (410c). These are useful components, but they do not by themselves establish that the model reports a consolidated sovereign balance sheet or a joint solvency/liquidity/financing-burden stress result.

## What this could change

Do not collapse S and L or change the current fund rules. Add a reporting layer, initially with no new behavioural mechanism, that puts the same scenario on three ledgers:

1. **Fund ledger:** S and L assets, refund claims, replacement transfers, investment returns, liquidity and any shortfall.
2. **Government financing ledger:** debt issuance/repayment, interest, cash balances, taxes still collected, backstop advances, and repayment claims on the fund.
3. **Consolidated public-sector ledger:** eliminate internal claims and transfers; show net financial worth, gross financing needs, liquid resources, and the present value of future net primary flows under stated assumptions.

Then stress the ledgers jointly. In particular, test wrong-way risk: do wealth-market falls simultaneously increase refunds, reduce WDT receipts, lower fund assets, and raise government borrowing costs? If so, a large fund may be justified even where average cash flows look comfortable. If not, the current isolated reserve rule may be over-conservative or may be measuring the wrong commitment.

## What I could not check

- I did not inspect the current code paths to establish which consolidated balance-sheet quantities are already available.
- I did not calculate public-sector net worth, gross financing needs, the present value of the replacement commitment, or correlations between refunds, WDT receipts, fund returns and sovereign borrowing costs.
- The IMF frameworks are analytical approaches, not a ready-made WDT reserve multiple. Some public assets and future tax capacity are illiquid and cannot pay a refund on demand.
- No conclusion follows that future tax receipts or government borrowing can safely substitute for fund assets. Their credibility, legal authority, timing and market access must be stressed explicitly.

## Suggested next step

Before adding more fund-size constraints, ask a read-only model audit to map which fund and government cash flows can already be consolidated, then specify a three-ledger reporting study. Keep the existing fund-size and promise defaults unchanged. Compare isolated fund failure with consolidated sovereign solvency, liquidity and financing-burden outcomes under the same joint stress paths.