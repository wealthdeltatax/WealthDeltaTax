---
id: OA-20261226-10-company-burden-incidence
type: web-research
question: Who ultimately bears corporation tax, business rates and the proposed listed-company gains levy, and does the incidence evidence support treating them as equal burdens?
in-reply-to: 520r
supersedes: none
repo-commit: db67a02
sources: https://onlinelibrary.wiley.com/doi/10.1111/joes.12557 (read 2026-12-26); https://oxfordtax.sbs.ox.ac.uk/the-direct-incidence-of-corporate-income-tax-on-wages (read 2026-12-26); https://post.parliament.uk/impacts-of-taxation-on-small-businesses-business-rates-in-the-uk/ (read 2026-12-26); https://warwick.ac.uk/fac/soc/economics/staff/blockwood/tax_and_occupancy_nov_24.pdf#page=4 (read 2026-12-26); https://www.gov.uk/government/statistics/hmrc-tax-and-nics-receipts-for-the-uk/hmrc-tax-receipts-and-national-insurance-contributions-for-the-uk-new-annual-bulletin (read 2026-12-26); https://www.sciencedirect.com/science/article/pii/S0304405X24001508 (read 2026-12-26); https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/the-taxation-of-labour-vs-capital-income_0d35e3e3/04f8d936-en.pdf (read 2026-12-26); repo: project/WDT.md §9.4; results/517c-open-items/report.md §9; model-specs/corporate-levy.md
verified: unverified
confidence: medium
status: new
---

## Answer

The incidence evidence does **not** support treating corporation tax, business rates and the proposed gains levy as interchangeable burdens. Their legal payers differ, and their ultimate economic incidence is spread differently across shareholders, workers, consumers, landlords and occupiers. The strongest conclusion is not a single percentage split: it is that “companies carry the same burden” needs a precise definition. If it means cash remitted by the legal payer, it is measurable but the current datasets do not isolate the same listed-company population. If it means the ultimate burden on people, the evidence is heterogeneous and there is no defensible common incidence rate.

## Evidence

### Corporation tax: company remittance is not the final incidence

- Corporation tax is legally paid by companies, but the economic burden can be borne by shareholders through lower after-tax returns, workers through lower wages, and consumers through higher prices. The OECD's 2023 working paper summarises the theoretical and empirical literature as mixed: the division depends on capital and labour mobility, market conditions and price responsiveness. Source: https://www.oecd.org/content/dam/oecd/en/publications/reports/2023/08/the-taxation-of-labour-vs-capital-income_0d35e3e3/04f8d936-en.pdf (read 2026-12-26).
- Arulampalam, Devereux and Maffini use company data for 55,082 firms in nine European countries over 1996-2003. Their estimated long-run wage-bill elasticity implies that an exogenous £1 increase in tax reduces the wage bill by about 49p at the mean (reported by the Oxford Centre for Business Taxation). This is a specific firm-level estimate, not a universal incidence share. Source: https://oxfordtax.sbs.ox.ac.uk/the-direct-incidence-of-corporate-income-tax-on-wages (read 2026-12-26).
- A 2024 meta-regression of 31 studies finds strong heterogeneity and evidence of publication bias. Once corrected for that bias, the average association between corporate income tax and wages is not statistically distinguishable from zero. It does not prove that labour bears none of the burden; it says a single large wage-incidence estimate should not be treated as settled. Source: https://onlinelibrary.wiley.com/doi/10.1111/joes.12557 (first published 7 May 2023; read 2026-12-26).
- UK-specific work by Brooks et al. finds no discernible relationship between corporation-tax rates and stock returns in its sample, despite other findings on tax-related news and risk. This is a useful counterweight to assuming that all corporate tax is mechanically capitalised into share prices. Source: https://research-information.bris.ac.uk/en/publications/do-investors-care-about-corporate-tax/ (read 2026-12-26).

**Reading:** corporation tax is not simply “a cost borne by companies”. Its legal incidence is on the company, but the final burden can be divided across factor owners and consumers. Estimates depend materially on method and setting.

### Business rates: occupier remittance, property-market incidence

- The UK Parliamentary Office of Science and Technology's May 2026 briefing describes business rates as a tax on non-domestic properties. The occupier pays when the property is rented; the owner pays when owner-occupied. It describes rates as a fixed cost affecting occupancy, employment and rents. It reports UK revenue of around £28.8bn in 2024-25 and notes that reliefs materially altered receipts during and after the pandemic. Source: https://post.parliament.uk/impacts-of-taxation-on-small-businesses-business-rates-in-the-uk/ (published 22 May 2026; read 2026-12-26).
- Lockwood, Simmler and Tam's UK study exploits variation from Small Business Rate Relief, Retail Relief and Empty Property Relief. The authors find that retail relief reduces vacancies by 85%, Small Business Rate Relief by up to 49%, and empty-property exemption increases them by up to 89%. Their rental analysis finds that relief-induced changes in rents differ by relief type. Source: https://www.ifo.de/en/cesifo/publications/2023/working-paper/tax-and-occupancy-business-properties-theory-and-evidence-uk (read 2026-12-26).
- A more recent version of the same research reports that a £1 reduction in retail business rates is associated with a £0.70 to £1.00 rise in rent; for Small Business Rate Relief the implied rent rise is £0.15 to £0.32 per £1 of relief (reported by the authors). The authors caution that the SBRR measure is a targeted relief for one class of occupier and is not directly comparable with the retail relief estimate. Source: https://warwick.ac.uk/fac/soc/economics/staff/blockwood/tax_and_occupancy_nov_24.pdf#page=4 (read 2026-12-26).
- The older claim that roughly 75% of a business-rates change is capitalised into rents over three years appears in written evidence to Parliament, but the same submission notes that the relationship weakened after 2008. Treat this as historical and context-dependent, not a current universal split. Source: https://committees.parliament.uk/writtenevidence/100978/html/ (read 2026-12-26).

**Reading:** business rates are initially paid by occupiers or owners, but the burden can move through commercial rents and property values. Some of the cost is borne by landlords; the share varies by relief, property type and market conditions. It is not a clean company-only burden.

### Listed-company gains levy: likely equity incidence, but not a known split

- The levy in `project/WDT.md` §9.4 is paid by listed companies on positive market-value gains. The UK-holder element is credited against holders' WDT; the net receipt is intended to come from foreign holdings. `results/517c-open-items/report.md` §9 gives a hand case in which the company remits £14.9m on a £100m rise and the state keeps £13.2m. This is a legal payment and model accounting convention, not an incidence estimate.
- A 2024 Journal of Financial Economics study of the 2013 change allowing AIM shares to be held in tax-exempt ISAs finds that excess stock returns fell by the pre-change effective personal tax rate after the reform, and that affected firms adjusted capital structure and increased spending on dividends, capital and labour. The paper explicitly interprets the results as taxes being capitalised into share prices. This is useful UK evidence that investor-level taxes can affect listed-equity pricing and company decisions. It is **not** an estimate of the proposed company-paid gains levy: the tax change was personal capital-gains and dividend tax treatment, not a corporate charge on market-cap appreciation. Source: https://www.sciencedirect.com/science/article/pii/S0304405X24001508 (published December 2024; read 2026-12-26).
- A 2023 German event study finds that firms in higher-tax local jurisdictions outperformed lower-tax firms during a corporate tax reduction decision, consistent with firm owners bearing part of the local corporate-tax burden. This is further evidence that corporate taxes can be capitalised into equity values, but it is a different tax and jurisdiction. Source: https://www.sciencedirect.com/science/article/pii/S2667319323000101 (published Spring 2023; read 2026-12-26).
- The proposed levy is different again: it is imposed on the company, varies with the listed market-cap gain, has no payment in a loss year, and credits UK holders. The immediate economic effect could reduce the value accruing to equity holders, but company responses, investment effects, wage and price pass-through, ownership changes and the value of the credit are not modelled. No source found directly estimates the incidence of this particular design.

### What follows for the equal-burden assumption

The equal-burden premise is ambiguous in at least three ways:

1. **Legal company cash cost:** what the company itself remits. Corporation tax and the proposed levy are both paid by companies, but business rates are paid by non-domestic occupiers and property owners; the occupier base includes public and charitable properties as well as businesses. A same-population comparison would need to isolate listed-company business-rate payments and listed-company corporation tax.
2. **Shareholder burden:** what is capitalised into lower share values or returns. This is likely relevant to the gains levy, but it is not the only incidence channel for corporation tax, and it does not capture the UK-holder credit or the levy on foreign holders.
3. **Ultimate household burden:** the combined effects on owners, employees, consumers and property owners. The existing literature gives no single stable split for corporation tax; business-rate incidence depends on property-market adjustment; the proposed levy has no direct incidence estimate.

The current model compares the gross levy paid by a company with existing Corporation Tax and business rates, but the latter are not all borne by the same companies, and the final burden is not necessarily borne by the remitting entity. This means the model may compare cash flows while describing them as an equal economic burden. Those are different propositions.

## What I could not check

- I did not find a study estimating the incidence of a levy on listed-company market-cap gains with a UK-holder WDT credit and foreign-holder tranches.
- I did not find a complete dataset that identifies Corporation Tax and business-rates payments for the same set of UK-listed companies.
- The corporate-tax wage literature is not unanimous; the 2024 meta-regression's publication-bias correction should be read alongside firm-level studies, not as proof that labour bears no burden.
- The German stock-price event study and the UK AIM personal-tax study are adjacent evidence, not direct estimates of the WDT levy.
- The business-rates incidence estimates are specific to particular reliefs and commercial-property markets; they should not be averaged into a single national pass-through rate.

## Suggested next step

Keep the equal-burden figure explicitly labelled as a **model assumption**, not an empirical finding. Ask the full agent to present two distinct calibrations: (a) a statutory cash-cost comparison, using the same listed-company population where data permit and clearly labelling any proxy; and (b) an incidence sensitivity in which the existing taxes and the proposed levy are allocated across shareholders, workers, consumers and landlords using evidence-bounded ranges. Do not select one common pass-through percentage. The council's levy scale should be shown as conditional on these assumptions.

### Proposed references for the project bibliography

- Knaisch, J. and Pöschel, C., *Wage response to corporate income taxes: A meta-regression analysis*, Journal of Economic Surveys, first published 7 May 2023.
- Arulampalam, W., Devereux, M.P. and Maffini, G., *The direct incidence of corporate income tax on wages*, European Economic Review 56(6), 2012.
- Lockwood, B., Simmler, M. and Tam, E.H.F., *Tax and Occupancy of Business Properties: Theory and Evidence from UK Business Rates*, CESifo Working Paper 10252, 2023 (updated working-paper version November 2024).
- Kontoghiorghes, A.P., *Do personal taxes affect investment decisions and stock returns?*, Journal of Financial Economics 162, December 2024.
- Hourani, D., Millar-Powell, B., Perret, S. and Ramm, A., *The taxation of labour vs. capital income: A focus on high earners*, OECD Taxation Working Papers No. 65, 2023.
- UK Parliamentary Office of Science and Technology, *Impacts of taxation on small businesses: Business rates in the UK*, 22 May 2026.
