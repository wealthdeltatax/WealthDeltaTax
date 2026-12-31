---
id: 535r
brief: project/briefs/open/535r-systematic-novelty-review.md
question: What originality can the rebuilt papers claim for each mechanism in their outline?
repo-commit: 3dc650a4, 2026-12-28 (outline read at cb2f598e, draft 4)
status: current
---

# 535r: novelty review of the mechanisms

## Answer

**Claim priority for no single mechanism.** The most that the search supports is the wording of OA-20261218-07: established mechanisms combined in a distinctive long-horizon framework. Even that is "we found no proposal with this combination", not "there is none".

Three precedents the drafts should cite, and probably do not yet (no match for "Besitzsteuer" or "Zuwachs" in `papers/legacy/`):

1. **Germany's Besitzsteuer of 1913** taxed the *increase* in a person's net wealth between assessment dates, with multi-year periods, an exemption, inheritances counted in the increase, and rates rising with both the increase and the wealth held. It refunded nothing on a loss (2.1).
2. **Missouri's proposed Amendment 7 (2026)** built a state fund whose earnings would replace named taxes in a fixed order, the income tax first. Voters rejected it (2.5).
3. **Saez and Zucman** already propose that owners pay in stock where value is disputed, and that the government sell it to create the price (2.2).

One counter-argument also needs an answer in FUND: Governor Hammond regretted that Alaska repealed its income tax once oil revenue arrived, because the repeal removed a check on spending (2.5).

## 1. Method

**Date of all searches and reads:** 2026-12-28. **Scope:** the Design line of brief 535r; no separate scope template was put to the author.

**Databases.** A US web search engine, and the OpenAlex API (`api.openalex.org/works?search=`). No Scopus, Web of Science, JSTOR or SSRN search. No forward or backward citation chasing. English queries, with a few German terms. So this is a structured search with recorded queries, **not a systematic review** in the PRISMA sense, and a "not found" below is weak evidence.

**How sources were read.** WebFetch returns a reader's rendering, sometimes of a stored copy or of only part of a long file. Claims marked **read** are *verified-by-reader*, not checked against the file (research guide, rules 1 and 6). **Search only** means a title or snippet was seen and nothing is concluded from it. **Recalled** means from memory, unchecked.

**OpenAlex queries** (hits are broad matches; only first pages were screened): "self-assessed wealth tax auction" (16,652); "self-assessment property tax auction owner keeps asset" (2,548); "accrual wealth change tax loss refund sovereign fund" (1,241); "sovereign wealth fund replace taxes" (42,721); "political support dynamics tax reform microsimulation winners over time" (415); "wealth tax valuation auction owner retains asset" (4,073); "tax on increase in net worth refund on decrease" (16,376).

**The project's own deposit** appears in the first and third of these: "Wealth Delta Tax" (2026), [doi:10.5281/zenodo.21964118](https://doi.org/10.5281/zenodo.21964118). Not opened.

**Web queries** (subject of each; wording as run, lightly shortened): Vickrey cumulative averaging and accrual tax on changes in net worth with refunds; Saez Zucman wealth taxation, pay in kind and auction; self-assessed property tax auction, owner retains asset; Galle Gamage Shanske ULTRA; Netherlands Box 3 actual return law (two queries); sovereign wealth fund to replace taxes; citizens' wealth fund units usable to pay taxes; Alaska income tax repeal and Permanent Fund; Fernandez Rodrik status quo bias; tax reform political support microsimulation and winners over time; Missouri Amendment 7 result; auction with taxpayer's right to keep the asset; annual tax on unrealised gains paid in shares; averaging elections over several years; Mirrlees accessions tax and deemed disposition; Bastian Jones EITC; tax credit certificates and fiscal money; progressive tax on change in wealth rated by starting wealth; Domar Musgrave loss offsets and capped refunds; tax on listed companies' market gains credited to shareholders; fiscal council setting rates, and fund raids; exit tax security bond (three queries, including 877A); privacy-preserving tax assessment; Meade social dividend; generational accounting; Trabandt Uhlig and self-financing tax cuts; two-reserve buffers for refund guarantees; Besitzsteuer 1913 and other historical wealth-increment taxes (two queries); competing valuation bodies and second-price auction assessment; sovereign fund political sustainability; independent committee setting tax rates; Hammond and the dividend constituency; lottery-selected chamber governing a wealth fund; derivatives and institutional holders under mark-to-market, and voluntary pilot wealth taxes.

## 2. Verdict for each mechanism in the outline

"Priority" is what a paper may say. **No** = cite the precedent and claim nothing. **Variant** = the precedent is close; say what differs. **Unsearched** or **not found** = claim nothing either; more work is needed before "new".

### 2.1 WHY and MECH: the base, rates and refunds

| Mechanism (outline) | Closest source found | What differs | Priority |
|---|---|---|---|
| Tax on the change in net wealth (WHY 2, MECH 1–2) | Besitzsteuer 1913 [S1]; Haig and Simons accrual income (bib `Haig1921`, `Simons1938`; recalled) | 1913: low rates, three-year periods, no refund | **No** |
| Gifts raise the recipient's figure and lower the giver's; a passing estate refunds nothing (MECH 4) | Besitzsteuer counts inheritances in the increase [S1]; lifetime receipts tax [S2]; US Billionaires Income Tax bill, not enacted [S3] (its gift and death rules were not checked) | A fall from giving counts for the giver | **No** |
| Rates rise with the change and with wealth held; area rule or end-point (MECH 5, RES 3) | Besitzsteuer's double progression, 0.75% to 2.5% [S1] | Integrating one schedule between old and new wealth: **not found** | **No** for double progression; area rule: not found, unsearched in the optimal-tax literature |
| Threshold, and no bill below it (MECH 5) | Besitzsteuer: wealth up to 20,000 marks and increases up to 10,000 marks untaxed [S1] | Threshold tied to house prices | **No** |
| Elected assessment windows of 1–7 years, with interest at the fund's return (MECH 6) | UK farmers elect two- or five-year averaging [S4]; Vickrey's averaging with interest [S5]; Auerbach's interest charge on realisation [S6] | Taxpayer picks the window; the rate is the fund's return | **Variant** |
| Refund when wealth falls, capped at tax received from that person, with a floor (MECH 9) | Mark-to-market carryback capped at earlier marked gains [S3]; loss carrybacks as partial refundability [S7]; Domar and Musgrave on loss offset (bib `DomarMusgrave1944`; recalled, not read) | Cash refund, no time limit, against all tax paid | **Variant**; the floor rule: not found |

### 2.2 MECH and VAL: valuation, declaration and payment

| Mechanism | Closest source found | What differs | Priority |
|---|---|---|---|
| Self-declaration kept honest by exposure to sale (VAL 2–3) | Self-assessed tax with a duty to sell at the declared price [S8]; Harberger (bib `Harberger1965`; recalled) | No forced sale at the declared price | **No** |
| Corrective auction: owner keeps the asset; a higher result raises tax, a lower one only moves basis (VAL 5) | [S8]; government purchase at the reported value, noted by [S9] fn. 67; auctions to create missing values [S9] p. 440 | The retained asset and the one-sided effect | **Variant**; this exact rule: not found |
| No bid means worth nothing (VAL 5) | None (also none in 528r) | — | **Not found**; do not present as new, argue it |
| Three competing valuation bodies (VAL 4–5) | None found | — | **Unsearched** beyond one query |
| A menu of routes: professional or declared, fungible or not; some carry basis to realisation (MECH 7) | Tradable and non-tradable split, with deferral and an interest charge [S3]; elective deferral without valuation, ULTRA [S10]; Dutch split between annual accrual and realisation [S11] | Four routes, partly elected | **Variant**; the elective four-route menu: not found |
| Public register and taxpayer-held encrypted records (MECH 3, VAL 6) | Zero-knowledge tax disclosure [S12] | Records held for assessment over a life | **No** for privacy-preserving disclosure; the record design: not found |
| Paying in shares (MECH 8) | [S9] p. 482; 0.2% tax on corporate stock payable in shares [S13]; non-voting shares to a sovereign fund [S14] | Individual's election, auctionable shares | **No** |
| Liens, deferral and a separate lending facility (MECH 8, CORP 7) | Government claim in place of valuation [S10]; deferral against security [S15] | A ring-fenced facility | **No** for liens and deferral; the facility: unsearched |
| Closure on exit: each side posts security for the expected sign, netted on settlement (MECH 10) | US exit tax may be deferred against a bond or letter of credit [S15] | The fund also posts security for an expected refund; same bond at death and bankruptcy | **Variant**; the two-sided bond: not found |
| Frozen or forfeited assets reclassified; return after exit (MECH 10) | None | — | **Unsearched** |

### 2.3 VAL: profession and administration

Professional valuation, a valuers' profession, fraud control and administration are ordinary tax practice. **No** priority; no search was run for them. "Accepted residuals" (VAL 7) are findings, not mechanisms.

### 2.4 CORP: companies and attribution

| Mechanism | Closest source found | What differs | Priority |
|---|---|---|---|
| Corporate levy on listed gains, credited to UK holders (CORP 2) | Mark-to-market tax on shareholders with an imputation credit for corporate tax [S16]; [S13] | The levy is on the company's market gain and is the credit | **Variant** |
| Institutional holders and derivatives (CORP 3) | [S3] covers some; not read for this | — | **Unsearched** |
| Attribution by control; bodies with no owner; unaccepted shares; spreading; liens (CORP 4–7) | [`528r-attribution-precedent.md`](528r-attribution-precedent.md): charges on unnamed holders (France, Australia), tax following a power (US grantor trusts) | See 528r | As 528r: charity wealth in a controller's own net worth not found |

### 2.5 FUND: the fund, units and today's taxes

| Mechanism | Closest source found | What differs | Priority |
|---|---|---|---|
| A sovereign or social wealth fund fed by the tax (FUND 1) | Meade's citizens' trust paying a social dividend (secondary source) [S17]; [S14] | Fed by a wealth-change tax and pays refunds | **No** |
| Two reserves and a start-up rule sized to refunds (FUND 2) | None opened (IMF cash-buffer notes: search only) | — | **Unsearched** in substance |
| Fund units: a fixed supply claiming on one reserve, usable to pay the tax, redeemable after vesting (FUND 3) | Transferable government certificates usable against taxes after two years [S18] | A claim on a fund's assets, not a deferred tax credit | **Variant**; this design: not found |
| Retiring existing taxes in a set order as fund earnings allow (FUND 4) | Missouri HJR 189 / Amendment 7 [S19], rejected 3 November 2026 [S20]; [S14] (corporate tax) | National tax on wealth changes feeds the fund; more taxes | **No** |
| "Can it pay for itself" (FUND 5, RES 2) | Share of a tax cut that finances itself [S21] | A different question: fund income replacing tax, not supply response | **No** |

**What FUND should meet.** Hammond [S22] calls the 1980 repeal of Alaska's income tax a serious mistake because it cut the link between what residents paid and what politicians spent; the same volume argues that dividends need broad taxation beside them. This cuts against retiring taxes. His own design reason for the dividend, a public with a stake in protecting the fund, supports the unit holders' constituency.

### 2.6 GOV: law and governance

| Mechanism | Closest source found | What differs | Priority |
|---|---|---|---|
| Council that sets rates and levers within bounds (GOV 2) | Proposals for an independent committee to set borrowing [S23]; fiscal councils (mostly advisory; recalled) | Delegates tax rates themselves | **Unsearched** in the delegation literature; not found |
| Three chambers derived from the levers, one filled by lottery from dividend recipients (GOV 2) | None found; general sortition writing: search only | — | **Not found**; one query |
| Executive bodies, and designing against capture (GOV 1, 3) | Bib `AyresBraithwaite1992`, `Ostrom1990` (recalled, not re-read) | — | **No** |

### 2.7 ADOPT: bringing it in

| Mechanism | Closest source found | What differs | Priority |
|---|---|---|---|
| Design answers to why wealth taxes are repealed (ADOPT 1–2) | OA-20261218-07's sources (not re-opened); bib `Pierson1994`, `Olson1965` (recalled) | — | **No** |
| Pilot and staged launch (ADOPT 3) | Ordinary practice | — | **No** |
| First-mover and modular-adoption arguments (ADOPT 4) | None searched | — | **Unsearched** |

## 3. The brief's six topics

| Topic | Closest work | Verdict |
|---|---|---|
| Dynamic tax-reform coalitions | Uncertainty about who gains can block reform that a majority would later like [S24]; political feasibility of income-tax reforms [S25] | Theory is established. **No** |
| Political-support microsimulation | [S25] uses a support test on reforms; no dynamic microsimulation of support over years found | The measure of share, size, persistence and reversal: not found. Call it "a way of reporting", not a method without precedent |
| Beneficiary incidence over time | Generational accounts: burdens and benefits by cohort [S26] | Over cohorts, not households' path through a transition. **Variant** |
| Self-financing tax cuts | [S21] | **No** |
| Transfer offsets | OA-20261218-07 cites Bastian and Jones (2021), [doi](https://doi.org/10.1016/j.jpubeco.2020.104355), and Michalopoulos and others (2005): **not read here**, only a catalogue record of the first was seen | R arm not new in isolation. **No** |
| Sovereign fund political sustainability | [S22]; off-budget funds and leaders' tenure in Africa [S27] (partly read) | Dividend constituency is Hammond's. **No** |

## 4. Suggested wording for the papers

- "The base is not new: Germany taxed increases in wealth in 1913, without refunds."
- "We combine [the listed mechanisms]. A structured search on 28 December 2026 found no proposal combining them; it was not a systematic review."
- Never "first", "novel" or "unprecedented" for a single mechanism.

## 5. Gaps

- `research/literature.md`, named in the brief's Read line, does not exist. `literature/references.bib` was used instead.
- No subscription databases, no citation chasing, little non-English search. A referee-grade claim of novelty needs all three.
- Unsearched or one query only: valuation bodies, institutional holders and derivatives, reserves, frozen assets, the facility, sortition chamber, rate delegation, modular adoption.
- Not read: Weyl and Zhang (fetch failed); OA-20261218-07's cited papers; `Shakow1986`; `DomarMusgrave1944`; Alaska legislature files.
- 528r found the precedent for attribution; it is relied on, not repeated.

## 6. Proposed bibliography entries (not added)

The research routine needs the author's confirmation before `references.bib` changes. Proposed: the Besitzsteuer account [S1]; Posner and Weyl (2017) if not the same work as `PosnerWeyl2018`; Galle, Gamage and Shanske (2023); Vickrey is already `Vickrey1939`; Trabandt and Uhlig (2011); Fernandez and Rodrik (1991); Bierbrauer, Boyer and Peichl (2021); Auerbach, Gokhale and Kotlikoff (1991); Saez and Zucman (2022, stock tax; check against `SaezZucman2022`); Missouri HJR 189 (2026); Hammond's chapter in *The Governor's Solution*; the Dutch Actual Returns Act (2026); US IRC 877A.

## Sources

- [S1] K. T. von Eheberg, account of the Reich tax laws of 3 July 1913, *Handbuch der Politik* vol. 2 (1914): [Wikisource](https://de.wikisource.org/wiki/Die_Reichssteuergesetze_von_1913). Read.
- [S2] "Taxes on Wealth Transfers", *Tax by Design* ch. 15 (Mirrlees Review, 2011): [IFS](https://ifs.org.uk/books/15-taxes-wealth-transfers). Read.
- [S3] US Senate Finance, [Billionaires Income Tax text](https://www.finance.senate.gov/imo/media/doc/Billionaires%20Income%20Tax.pdf). Read in part.
- [S4] HMRC, [BIM84001](https://www.gov.uk/hmrc-internal-manuals/business-income-manual/bim84001). Read.
- [S5] W. Vickrey, "Averaging of Income for Income-Tax Purposes" (1939): [copy](https://gwern.net/doc/economics/1939-vickrey.pdf). Read.
- [S6] A. Auerbach, "Retrospective Capital Gains Taxation", *AER* 81(1), 1991: [copy](https://gwern.net/doc/economics/1991-auerbach.pdf). Read.
- [S7] J. Nussim and A. Tabbach, "Tax-Loss Mechanisms", 81 *U. Chi. L. Rev.* 1509 (2014): [copy](https://lawreview.uchicago.edu/sites/default/files/02%20Nussim_Tabbach_ART.pdf). Read in part.
- [S8] E. Posner and E. G. Weyl, "Property Is Only Another Name for Monopoly", *J. Legal Analysis* 9(1), 2017: [OUP](https://academic.oup.com/jla/article/9/1/51/3572441). First two thirds read.
- [S9] E. Saez and G. Zucman, "Progressive Wealth Taxation", *Brookings Papers*, Fall 2019: [PDF](https://www.brookings.edu/wp-content/uploads/2020/10/Saez-Zuchman-final-draft.pdf). Read, including the discussants' comments.
- [S10] B. Galle, D. Gamage and D. Shanske, "Solving the Valuation Challenge: The ULTRA Method", 72 *Duke L.J.* 1257 (2023): [page](https://scholarship.law.duke.edu/dlj/vol72/iss6/2/). Read in part.
- [S11] PwC, [Senate passes Box 3 Actual Returns Act](https://www.pwc.nl/en/insights-and-publications/tax-news/income/senate-passes-wwr--new-box-3-system-from-2029.html) (15 December 2026; in force 1 January 2029). Read.
- [S12] A. Berke and others, "zkTax", [arXiv:2311.13008](https://arxiv.org/abs/2311.13008). Abstract page read.
- [S13] E. Saez and G. Zucman, "A wealth tax on corporations' stock", *Economic Policy* (2022): [copy](https://eml.berkeley.edu/~saez/SaezZucman2022EP.pdf). Read.
- [S14] J. Bankman and M. Gergen, [sovereign fund to replace the corporate income tax](https://taxprofblog.aals.org/2025/03/03/bankman-gergen-how-trumps-sovereign-wealth-fund-could-replace-the-corporate-income-tax/?nb=1) (excerpt of an op-ed). Read.
- [S15] IRS, [IRM 5.6.1](https://www.irs.gov/irm/part5/irm_05-006-001), on deferral under IRC 877A. Read.
- [S16] E. Toder and A. Viard, [Replacing Corporate Tax Revenues with a Mark to Market Tax on Shareholder Income](https://www.taxpolicycenter.org/sites/default/files/alfresco/publication-pdfs/2000949-Replacing-Corporate-Tax-Revenues-with-a-Mark-to-Market-Tax-on-Shareholder-Income.pdf) (2016). Read.
- [S17] P2P Foundation wiki, [James Meade on citizens' trust](https://wiki.p2pfoundation.net/James_Meade_on_Citizen%27s_Trust_for_a_Property-Owning_Democracy). Secondary. Read.
- [S18] B. Bossone and others, [Fiscal money](https://www.telos-eu.com/en/fiscal-money-as-a-solution-to-italian-eurowoes.html), Telos, 2018. Read.
- [S19] Missouri [HJR 189](https://documents.house.mo.gov/billtracking/bills261/hlrbillspdf/7127H.02I.pdf), introduced version; the ballot text may differ. Read.
- [S20] Missouri Independent, [voters reject the fund](https://missouriindependent.com/2026/11/03/missouri-voters-reject-proposal-to-create-sovereign-wealth-fund/), 3 November 2026. Read.
- [S21] M. Trabandt and H. Uhlig, [NBER WP 15343](https://www.nber.org/papers/w15343) (2009). Abstract page read.
- [S22] T. Moss (ed.), *The Governor's Solution*, Center for Global Development: [PDF](https://www.cgdev.org/sites/default/files/Moss-Governors-Solution_0.pdf). First third read (Hammond pp. 18, 24–25; Moss pp. 1, 3).
- [S23] B. Zaranko, [We should be wary of fiscal technocracy](https://ifs.org.uk/articles/we-should-be-wary-fiscal-technocracy), IFS, 2024. Read.
- [S24] R. Fernandez and D. Rodrik, "Resistance to Reform", *AER* 81(5), 1991: [copy](https://dash.harvard.edu/bitstream/handle/1/41426688/1037%2062512-Fernandez_Rodrik_AER%201991.pdf?sequence=1). Read.
- [S25] F. Bierbrauer, P. Boyer and A. Peichl, "Politically feasible reforms of non-linear tax systems", [working version, April 2020](https://cmr.uni-koeln.de/sites/cmr/pdf/Bierbrauer_Publication_List/TaxReformsRevisedApril142020.pdf); [AER](https://doi.org/10.1257/aer.20190021). Read in part.
- [S26] A. Auerbach, J. Gokhale and L. Kotlikoff, "Generational Accounts", *Tax Policy and the Economy* 5 (1991): [NBER](https://www.nber.org/chapters/c11269.pdf). Read in part.
- [S27] L. Nawo and others, [UNU-WIDER WP 2019/57](https://www3.wider.unu.edu/sites/default/files/Publications/Working-paper/PDF/wp-2019-57.pdf). Read in part.
