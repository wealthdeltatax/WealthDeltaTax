---
id: OA-20261214-11
type: web-research
question: What actuarial and regulatory frameworks size assets against obligations, and how should they inform the WDT fund's reserve and solvency tests?
in-reply-to: none
supersedes: none
repo-commit: b12f88ad
sources: https://www.thepensionsregulator.gov.uk/en/document-library/code-of-practice/funding-and-investment/funding-defined-benefits/the-funding-regime (read 2026-12-14); https://www.thepensionsregulator.gov.uk/document-library/code-of-practice/funding-and-investment/funding-defined-benefits/long-term-planning/journey-planning (read 2026-12-14); https://www.legislation.gov.uk/ukpga/2004/35/part/3/2024-04-06 (read 2026-12-14); https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en (read 2026-12-14); https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2189_en (read 2026-12-14); https://www.govinfo.gov/content/pkg/FR-2026-06-30/html/2026-13192.htm (read 2026-12-14); https://www.gao.gov/assets/hrd-88-55.pdf (read 2026-12-14); repo: model-specs/swf-redesign.md, reserve-targets.md, promise-regimes.md, fund-cap.md, project/next-phase.md (main b12f88ad)
verified: read-only
confidence: high
status: new
---

## Answer

There is no universal actuarial rule saying a fund must hold a fixed multiple of GDP, annual outflows, or all possible future claims. Established practice separates at least four questions: (1) the present value of benefits/liabilities already earned or incurred; (2) capital against unexpected adverse experience; (3) liquid assets for near-term cash flows; and (4) the strength and availability of future contributions, sponsor support, reinsurance or a public backstop. The required asset stock depends on which of these the institution promises, the reliability of its future income/support, the time horizon, and the risk tolerance.

The closest practical framework for WDT is a **hybrid of pension funding, insurance solvency and deposit-insurance reserve management**, not a simple “fund all future refunds in advance” rule. It suggests that the current fund-size test may be conflating the refund guarantee, the capital buffer for unusually bad years, and the separate commitment to keep already-retired taxes retired. Those should be valued and tested separately. This does not establish that the current fund is too large or that a smaller fund is safe; it identifies the actuarial calculations needed to find a defensible range.

## Evidence

### 1. Defined-benefit pension funding: value the accrued promise, then plan the recovery path

The UK statutory funding objective for defined-benefit schemes is sufficient and appropriate assets to cover actuarially calculated technical provisions. The Pensions Act 2004 s.222 defines technical provisions as the amount required by actuarial calculation to make provision for scheme liabilities. Section 223 requires a funding-principles statement to specify the methods and assumptions and the period and manner in which any funding shortfall is to be remedied (reported; legislation, ss.222-223).

The Pensions Regulator's current funding code makes this a long-term plan rather than a single arbitrary asset multiple:
- Trustees set a long-term objective, a low-dependency funding target and a journey plan from the current funding position (reported; code, “The funding regime”, paragraphs 3-4).
- Assets must be sufficiently liquid for expected cash flows, with reasonable allowance for unexpected cash flows (reported; code, paragraph 30).
- The plan takes account of contributions and benefit payments, investment return and risk, and stress. During the reliability period the minimum downside stress expected is a one-in-six probability event; the employer or contingent support must be capable of repairing the resulting deficit (reported; journey planning, paragraphs 13-19).
- The minimum funding level is 1:1 at the relevant date, but the code allows a journey to that position. If the current valuation is below technical provisions, a recovery plan is required; the deficit is not automatically treated as an immediate cash insolvency (reported; funding regime, paragraphs 40-45; 2024 Regulations, regulation 3).

**Implication for WDT:** calculate the present value of the refund obligations already crystallised under the rules, separately from future refunds that have not yet arisen. Then calculate a recovery / funding path for any deficit, conditional on what future WDT receipts and any enforceable public support can actually provide. A pension scheme's employer covenant is analogous to a government backstop only if that support is legally and operationally credible; it should not be assumed merely because the state exists.

Sources: https://www.legislation.gov.uk/ukpga/2004/35/part/3/2024-04-06 ; https://www.thepensionsregulator.gov.uk/en/document-library/code-of-practice/funding-and-investment/funding-defined-benefits/the-funding-regime ; https://www.thepensionsregulator.gov.uk/document-library/code-of-practice/funding-and-investment/funding-defined-benefits/long-term-planning/journey-planning

### 2. Insurance solvency: expected liabilities plus a quantified adverse-loss capital buffer

Solvency II requires insurers to hold eligible own funds covering the Solvency Capital Requirement (SCR). Article 101 calibrates the SCR to a 99.5% one-year Value-at-Risk of basic own funds, on a going-concern basis. It covers quantifiable risks, including market, credit, underwriting and operational risks; for existing business, the SCR covers unexpected losses. Article 102 requires annual calculation, ongoing monitoring and recalculation without delay when the risk profile changes significantly (reported; EIOPA Rulebook, Articles 101-102).

This is not a rule that an insurer holds 99.5% of all future claims in cash. It is a capital adequacy standard for unexpected loss around a valuation of liabilities. The distinction between technical provisions (expected contractual obligations) and own funds / SCR (capital against adverse deviation) is central.

**Implication for WDT:** use a two-part test:
- A liability valuation for refunds that have already accrued or are legally due, with explicit payment timing.
- A separate solvency buffer for adverse deviations in future refund claims, fund asset values, market correlations, operating costs and other risks.

The 99.5% / one-year calibration is an established insurance standard, not automatically the right WDT target. A sovereign tax-and-refund institution differs from a private insurer, and a one-year horizon may not capture multi-year correlated market crashes or political / legal failure. But the architecture is directly relevant: expected obligation and unexpected-loss capital are not the same quantity.

Sources: https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2188_en ; https://www.eiopa.europa.eu/rulebook/solvency-ii-single-rulebook/article-2189_en

### 3. Deposit insurance: reserve against the insured exposure, with a replenishment rule

The FDIC's Deposit Insurance Fund is not sized as a fixed number of years of bank failures. Its designated reserve ratio is the fund's net worth divided by estimated insured deposits. The statutory minimum is 1.35%; the FDIC's long-run designated target is 2%. If the ratio falls below 1.35%, or is expected to do so within six months, the FDIC must adopt a restoration plan aimed at restoring at least 1.35% within eight years, absent extraordinary circumstances (reported; Federal Register, 30 June 2026, discussion and footnotes around pp.39799-39800).

At 31 March 2026 the ratio was 1.43% (reported), and the FDIC said it was progressing toward the 2% long-run target. The target is against insured deposits, not annual payouts. The system also has ongoing risk-based assessments on insured banks, so the reserve is supported by a continuing revenue stream and a statutory restoration mechanism (reported; same source).

**Implication for WDT:** a fund can have an exposure-based target and a defined repair mechanism rather than requiring every stress claim to be pre-funded permanently. But FDIC's insured-deposit base and levy power are not directly equivalent to WDT refund liabilities. The important transferable feature is the combination of (a) a reserve adequacy ratio, (b) automatic or statutory replenishment, and (c) a published restoration horizon.

Source: https://www.govinfo.gov/content/pkg/FR-2026-06-30/html/2026-13192.htm

### 4. Unemployment insurance: reserve against a historically severe claims year

A US unemployment-insurance reserve indicator, the High Cost Multiple (HCM), divides the reserve ratio by the programme's historically highest 12-month benefit-cost ratio. The generally accepted adequacy benchmark reported by GAO was 1.5 or above (reported; GAO/HRD-88-55, Appendix IV, p.90). The point is methodological: the denominator is a historically adverse benefit-cost year, not average expenditure. The GAO source is from 1988, so the 1.5 benchmark should be treated as a historical comparator, not a current universal standard.

**Implication for WDT:** a stress-year refund multiple is a legitimate actuarial-style comparator. The relevant stress should be based on the joint distribution of refund claims and fund asset losses, not a refund-only historical maximum if the two worsen together.

Source: https://www.gao.gov/assets/hrd-88-55.pdf

### 5. What the existing WDT specification already distinguishes

The current repo specification already separates several functions:
- S is the first-line reserve for refunds; L backs S when S is empty and also supports the revenue replacement commitment (model-specs/swf-redesign.md, sections 1 and 3).
- L's target includes a multiple of the taxes already retired and the next planned step, n(D + Delta), with n = 3 as a working comparator (model-specs/reserve-targets.md; swf-redesign.md, section 4).
- The specification records fund failure (refund or cost unpaid after S and L) separately from political failure (a tax already cut is not replaced because L is empty) (swf-redesign.md, sections 3 and 11).
- promise-regimes.md already defines three different promise structures: fund-only rule; a government backstop, with the amount becoming a repayable claim on the fund; and an explicitly capped / deferred refund promise.
- The next phase identifies the large fund return and asset-base assumption as the weakest part of Run 9, with the fund reaching 18-31 times GDP in the tested configuration (project/next-phase.md, “The reading so far”).

These are useful separations, but the current targets remain policy rules and scenario levers, not a full actuarial valuation of accrued refund liabilities or a risk-based capital requirement.

## What this means for the WDT sizing question

The model should not be asked one question called “how large must the fund be?” It should answer four different questions.

1. **Accrued refund liability (technical provisions):** What is the present value of refunds already earned / claims already crystallised, allowing for the actual settlement timing? This is a liability, not a stress margin. It may be small or large depending on whether losses create an unconditional claim immediately or only after annual assessment and settlement. That legal timing needs to be specified.
2. **Near-term liquidity:** How much cash or readily realisable low-risk assets are needed to meet refunds over the next 12 months, plus a reasonable unexpected timing buffer? This is not the same as the whole fund's market value.
3. **Solvency capital / adverse-deviation buffer:** How much extra capital is needed to survive a chosen tail of joint scenarios (for example 1-in-6, 1-in-20, 1-in-100 or an insurance-style 1-in-200 one-year loss), allowing for the fact that refunds may rise when the fund's risky assets fall? Report the confidence level and horizon, not just a multiple.
4. **Long-run tax-replacement commitment:** What is the present value or stress value of future revenue the fund has committed to replace, net of future WDT receipts, future contributions and any credible public backstop? This is closer to a pension funding / long-horizon fiscal liability than to a short-term refund reserve. It should not be mixed into the short-reserve target.

A defensible system could therefore hold a relatively small liquid reserve, a separate risk-based capital buffer, and a long-term investment portfolio, while using future WDT receipts or an explicit government line to repair deficits. Whether that produces a smaller total asset requirement depends on the strength of the future income stream and the legal enforceability of the backstop. It cannot be assumed to do so.

## What I could not check

- I did not inspect the current model code or calculate WDT accrued liabilities, cash-flow profiles, tail losses, or a new fund-size range.
- The repo's current promise timing and settlement design need to be translated into a legal cash-flow definition before an actuary could value the refund liability.
- The one-in-six TPR stress is a minimum expectation for a defined pension-scheme reliability-period assessment, not a universal actuarial confidence standard.
- Solvency II's 99.5% one-year SCR is an insurance regulatory standard, not a WDT prescription.
- The GAO HCM benchmark is old; no current all-state HCM distribution was checked.
- FDIC's reserve target relies on a continuing assessment base and statutory restoration powers. Those institutional features need a WDT equivalent before copying the ratio.

## Suggested next step

Extend the planned fund-asset-base work with a separate actuarial sizing study. Ask it to construct (a) accrued refund technical provisions, (b) 12-month liquidity cover, (c) a joint-stress capital requirement at several confidence levels and horizons, and (d) the present value / stress value of the already-committed tax-replacement stream. Compare these with the current S and L targets without changing defaults. The key question is whether Run 9's 18-31x GDP is genuinely required to meet accrued and stressed refund obligations, or is instead the consequence of how the current L target, accumulation and replacement rule interact.
