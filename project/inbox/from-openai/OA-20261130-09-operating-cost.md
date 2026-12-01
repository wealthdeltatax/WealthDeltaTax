---
id: OA-20261130-09
type: web-research
question: What evidence supports a defensible low, central and high operating-cost setting for the proposed fund?
in-reply-to: 218r
supersedes: none
repo-commit: d461bbba
sources: repo `project/briefs/open/218r-fund-operating-cost-evidence.md`; `papers/legacy/7_Constitutional_Governance.md` §§6.2–6.4; `papers/legacy/7b_Constitutional_Governance_Operational_Appendix.md` §§E.1, G.7; `papers/legacy/8_Rates_and_Revenue.md`; NBIM Annual Report 2025 (read 2026-11-30); NZ Super Fund Annual Report 2025 (read 2026-11-30); APFC Annual Report 2026 (read 2026-11-30); Somerset Pension Fund Committee pack 2026 (read 2026-11-30); FDIC Annual Report 2025 (read 2026-11-30)
verified: read-only
confidence: medium
status: new

## Answer

The best directly relevant large-scale comparator is Norway's GPFG at **3.9 bp of average AUM including performance fees (reported)**. Other broad all-in fund comparators span **26 bp (NZ Super Fund), 41–49 bp (Somerset LGPS) and 55 bp (Alaska APFC)**, but they differ in scale, asset mix and fee coverage. A provisional WDT scenario grid is **5 / 20 / 55 bp of average AUM (low / central / high, all guesses)**, with the model's GDP-denominated cost derived each year from average fund assets divided by GDP. The range is for all-in recurring fund costs, not pure administration; the model must first decide whether external manager fees and the Administrator are inside `o`.

## Evidence

### What the papers say

- **GOV glossary, “Sovereign Wealth Fund (SWF)” definition (read, main `d461bbba`):** “Its sole capitalisation purpose is pre-funding the refund liability.” It defines the fund as two reserves, SRR and LRR, under a Custodian and a hard solvency floor. This is a constitutional-purpose statement, not an operating-cost estimate. It is also narrower than the redesigned fund's new L role, which now backstops refunds and tax replacement; the redesign specification itself acknowledges the departure.
- **GOV §6.2 (Allocator; read):** the Allocator acts after “refund obligations, closure bond facility commitments, and operating costs are met”. It specifies a single-person recommendation role, but gives no staffing, remuneration or annual cost estimate.
- **GOV §6.3 (Custodian; read):** “The operating budget is drawn from surplus above the floor”. This describes the funding source and an automatic contraction in resources as the fund weakens, not the budget's size. It also says the UK Bank of England is a possible host institution, while a dedicated body ties its survival more tightly to the fund.
- **GOV §6.4 (Administrator; read):** the Administrator publishes system outputs on a fixed cycle and performs arithmetic consistency-confirmation rather than truth-discovery. No headcount, IT budget, unit cost or aggregate administration estimate is supplied in the passages inspected.
- **GOV.A:** not yet located/read. No claim about its contents.
- **GOV.B §E.1 (solvency floor; read):** the floor's denominator includes “refund obligations, active closure bond facility commitments ... and operating costs”. The ratio is a Phase One calibration parameter; this treats operating costs as a liability to be covered but does not quantify them.
- **GOV.B §G.7 (auction administration; read):** fees charged to the taxpayer should recover the actual administrative cost of the auction; the fee must not exceed cost, be a percentage penalty, or be unpublished. This is process-level cost recovery, not a fund-wide budget.
- **RATES §6 and glossary (read, targeted passages):** the paper says the Labour Relief Reserve (LRR) has a recommended floor of “three years of government expenditure at the prevailing rate”. This is a reserve sizing rule, not evidence that the fund's own operating costs equal government expenditure. It conflicts with the redesigned L's role and size, which is now linked to the tax revenue it protects.

### Comparable fund and institution costs

All figures below are **reported** unless explicitly marked derived. They are not like-for-like: some include external manager and performance fees, while others isolate the institution's own operating budget. They are scale/complexity comparators, not direct estimates for WDT.

| Comparator | Reported cost | Basis and interpretation |
|---|---:|---|
| Norway GPFG / Norges Bank Investment Management | 3.9 bp of average AUM in 2025 including performance-based external fees; 3.3 bp excluding those fees | **Reported**, NBIM Annual Report 2025, Note 12 / management-cost section. 0.038% (3.8 bp) appears in the narrative for Norges Bank alone; the consolidated figure including subsidiaries is 3.3 bp excluding performance fees and 3.9 bp including them. This is the strongest large-scale, globally diversified sovereign-fund comparator. Costs include staff, custody, IT/data, research/legal, allocated central-bank costs and external manager fees. https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/ (read 2026-11-30). |
| New Zealand Superannuation Fund | 0.26% of average net assets in FY2025 (26 bp), excluding a one-off impairment reversal | **Reported**, Guardians of New Zealand Superannuation Annual Report 2025, financial report, p. 108 / expense chart. Includes manager fees, performance fees, employee costs, investment-related and non-investment-related costs. Prior year 0.37%; the 2025 figure was lower mainly due to lower performance fees and impairment effects. This is broader than pure administration. https://www.nzsuperfund.nz/assets/NZ-Super-Fund-Annual-Report-2025_final-for-web.pdf (read 2026-11-30). |
| Alaska Permanent Fund Corporation | 0.55% of AUM (55 bp) total investment management fees in FY2026; split: 41 bp fees funded by investments, 12 bp funded by investment-management appropriation, 2 bp APFC operating appropriation | **Reported**, APFC 2026 Annual Report, management-fees section (FY ended 30 June 2026). The 2 bp line is the closest proxy for the corporation's own operating overhead; the 12 bp line includes portfolio-management systems, due diligence and custody; 41 bp includes external management/performance fees. Do not treat 55 bp as administrative overhead. https://apfc.org/reports/2026-annual-report/ (report released 28 September 2026; read 2026-11-30). |
| Somerset Council Pension Fund (UK LGPS) | 0.49% of average investment assets in FY2025/26 (49 bp); 0.41% in FY2024/25 | **Reported**, Somerset Pension Fund Committee public report pack, 11 September 2026, p. 102. FY2025/26 total £16.824m: administration £1.939m, investment management £14.101m, oversight/governance £0.784m. The FY2024/25 comparable was £13.121m and 41 bp. A local-government pension scheme is smaller and has member/benefit administration costs that a central sovereign fund may not share. https://somerset.moderngov.co.uk/documents/g8050/Public%20reports%20pack%2011th-Sep-2026%2010.00%20Pension%20Fund%20Committee.pdf (read 2026-11-30). |
| US FDIC Deposit Insurance Fund | $2.436bn operating expenses in 2025; 1.58% of year-end DIF balance of $153.854bn | $2.436bn and $153.854bn are **reported** in the FDIC 2025 Annual Report, financial statements and Note 13; 1.58% is **derived** ($2.435545bn / $153.854164bn). The 2025 budget separated ongoing operations ($2.362bn actual), receivership funding ($126m) and OIG ($48m). This is not an asset-management benchmark: it is a deposit-insurance and bank-resolution administrator with a different claims and supervisory workload. It is useful mainly as evidence that operational costs can be material where the institution administers contingent liabilities and resolution activity. https://www.fdic.gov/financial-reports/2025-annual-report.pdf (pp. 63, 68 and 79; read 2026-11-30). |

### Proposed form and range for `o`

**Use a percentage of average fund assets under management, not a fixed percentage of GDP or of refunds.** This matches how the best comparators report costs and allows the model to reflect the fund's changing scale. If the implementation interface requires `o` as a GDP share, derive the annual amount as:

`o_t (% GDP) = c (bp of average AUM) × average fund assets_t / GDP_t ÷ 10,000`.

This keeps the underlying assumption interpretable and prevents a constant GDP charge from implying that the fund's operating cost is unrelated to its size. A separate fixed institutional floor could be added if the model later needs to represent a minimum viable administrator, but the current evidence does not quantify that floor.

Provisional judgement grid for **all-in recurring fund operating and investment-management costs**, excluding transaction costs and unusual one-off restructuring/impairment events:

- **Low: 5 bp of average AUM (guess).** Anchored near the 3.9 bp GPFG comparator, with a small allowance for WDT-specific governance and administration.
- **Central: 20 bp (guess).** A deliberately cautious midpoint below the NZ 26 bp and Somerset 41–49 bp all-in observations, allowing for WDT's extra refund, reserve and council reporting duties but also for scale economies.
- **High: 55 bp (guess).** Anchored to APFC's FY2026 all-in investment-management-fee figure; this is a stress case, not an expectation. It includes performance and external management fees that may not be required under a passive or low-turnover WDT portfolio.

These are a proposed **scenario range**, not measured WDT costs or a central forecast. If `o` is intended to mean only the Custodian's corporate overhead and not portfolio-management fees, the APFC 2 bp line is a useful lower anchor, but the other fund reports do not cleanly separate a comparable overhead-only figure. The current model should state explicitly whether `o` includes external manager fees, custody, audit, data/IT, the Administrator and governance. Refund payments themselves are liabilities/outflows, not operating costs.

## What I could not check

The GOV.A appendix was not analysed for cost passages. The comparator set is small and not homogeneous; the Somerset committee pack and APFC annual-report web page were read, but the APFC fee split was surfaced in the linked annual-report web version. The branch is 26 commits ahead of and 102 commits behind current main (main read at `d461bbba`); this note was added to the existing branch without rebasing or merging it.

## Suggested next step

Ask the full agent/guru to decide the boundary of `o` (all-in management costs versus corporate overhead only), then convert the chosen basis-point grid to the model's GDP units using the modelled average fund balance. Before adopting the range, verify the APFC split against its PDF and decide whether the GOV Administrator is included in fund operating costs or budgeted separately.
