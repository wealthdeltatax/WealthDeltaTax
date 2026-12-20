# Proposed bibliography corrections for the author (455r part 2)

Date 2026-12-20. For the author's rulings in 454r item 2 and 7. **`references.bib` is not edited and nothing here is a decision.** Each block gives the entry as held, a proposed entry, the evidence, and whether the claim the papers make with the entry still fits the real work. Sources: the reader's B08 note (OA-20261219-33, -34) and agent 5's own read on 2026-12-20 (WebFetch summaries, not stored or hashed). Where my read could not open the page, the block says so. "Fit" is a check of the title and subject against the papers' sentence; I read none of the works themselves, so no fit below is "confirmed by the text".

## Summary

| Key | What the record shows | Fields that would change | Claim fit |
|---|---|---|---|
| ICMIF2020 | other title; no printed date | title, url, year (2020 only from the file path) | likely fits (kind of source); chapter not read |
| Zelenak2021 | title, volume, pages differ | title, volume 171 to 172, pages 1459-1472 to 1965-1972 | topic fits; the recommendation and its grounds not checked (paywall) |
| Gangl2015b | the only matching real work is already `Gangl2015a` | the entry itself (merge into 2015a, or the author supplies the JoBS record) | not confirmed ("corporate taxpayers") |
| Harberger1965 | chapter exists; container details and pages unsettled | add container details; pages 110-144 unverified | fits (origin of the self-assessment mechanism) |
| Hasen2017 | year 2016 in the catalogue | year | **doubtful**: a campaign-finance book, no wealth-tax proposal found |
| ResolutionFoundation2020 | three named authors; page dated 3 Jan 2021 | author, year (2021; the PDF sits under /2020/12/) | no in-text citation in `papers/legacy/` |
| Weisbach2000 | title ends "System"; 1999 | title, year (key becomes Weisbach1999) | fits |
| EuropeanCommission2026 | the record is Volume 2; 7 corporate and 21 named authors | title, author, add ISBN and DOI | topic fits (wealth taxation); the H4 comparison not checked |
| Shaviro2021 | no Shaviro article with this title; "Taxing Gains at Death" is Zelenak (1993) | author, year, venue, or drop | **does not fit** as written |

## 1. ICMIF2020
- **Held:** International Cooperative and Mutual Insurance Federation (2020). *The ICMIF Practical Guide to Mutual Insurance Governance*. ICMIF. URL publications page. `@misc`.
- **Proposed:** International Cooperative and Mutual Insurance Federation (ICMIF). (2020?). *A practical guide to understanding mutual insurance* (Edition 1). ICMIF. https://www.icmif.org/wp-content/uploads/2020/07/Guide_Mutual-insurance_Icmif.pdf. Identifier: none. **Year:** the PDF prints no date; "2020" comes only from the upload path `/2020/07/`. The author decides whether to keep 2020 or write n.d.
- **Evidence:** the PDF (agent 5, 2026-12-20): cover title "A practical guide to understanding mutual insurance", "Edition 1", chapter 6 "Governance", no publication date. The reader (OA-20261219-33) found the same file and could not open the held publication page.
- **Claim:** `3b_Intellectual_Background.md` line 299 (LR.B §13): "The @ICMIF2020 provides operational evidence that policyholder governance of large pooled institutions is standard practice globally rather than experimental."
- **Fit:** plausible. A general guide with a Governance chapter is the right kind of source. The chapter was not read, so "standard practice globally" is not checked against it.

## 2. Zelenak2021
- **Held:** Zelenak, Lawrence (2021). Deductibility of Capital Losses under a Mark-to-Market Regime. *Tax Notes Federal* 171, 1459-1472. taxnotes.com URL (paywalled).
- **Proposed:** Zelenak, Lawrence (2021). The Deductibility of Capital Losses in a Mark-to-Market Regime. *Tax Notes Federal* 172, 1965-1972. Identifier: none (trade publication); keep the URL.
- **Evidence:** Duke Law faculty CV, https://law.duke.edu/sites/default/files/cv/zelenak_cv_0.pdf (read 2026-12-20): "The Deductibility of Capital Losses in a Mark-to-Market Regime, 172 Tax Notes 1965-1972 (2021)". The CV says "Tax Notes", not "Tax Notes Federal". The reader found the same CV entry. The Tax Notes page did not open for either of us. The CV is a secondary record.
- **Claim:** `3b` line 135: "@Zelenak2021 addressed specifically whether mark-to-market losses should generate cash refunds and recommended against them, primarily on political grounds."
- **Fit:** the topic fits (loss deductibility under mark-to-market). That he recommended against cash refunds, on political grounds, is not checked: the article is paywalled.

## 3. Gangl2015b
- **Held:** Gangl, Hofmann, Kirchler (2015). Tax Authorities' Interaction Styles with Corporations: Two Studies on Civil Servants' Reactions to Power and Procedural Justice. *Journal of Business Ethics* 131(3), 707-720. No DOI; the bib note says the metadata could not be verified.
- **Proposed:** no separate work can be confirmed. The real 2015 article by these three authors that matches "power and trust" is Gangl, K., Hofmann, E., Kirchler, E. (2015). Tax authorities' interaction with taxpayers: A conception of compliance in social dilemmas by power and trust. *New Ideas in Psychology* 37, 13-23, doi:10.1016/j.newideapsych.2014.12.001. **That is the entry already held as `Gangl2015a`.** Two options for the author: (a) delete `Gangl2015b` and point its citing sentence at 2015a (flag 10 closes); (b) keep it only if the author can supply the real JoBS record.
- **Evidence:** ScienceDirect, https://www.sciencedirect.com/science/article/pii/S0732118X14000592 (agent 5, 2026-12-20): title as above, *New Ideas in Psychology*, vol. 37, pp. 13-23, DOI 10.1016/j.newideapsych.2014.12.001. The reader (OA-20261219-33) also found that JoBS 131(3) does not contain the held article and that pages 699-749 are another article (I did not re-read the JoBS contents).
- **Claim:** `3b` line 253: "@Gangl2015b extended the framework to examine how tax authority interaction styles affect corporate compliance, finding that power-based and trust-based approaches produce different compliance dynamics among corporate taxpayers." (`internal.json`: cited in POL §2. The legacy papers 10 and 12 write "Gangl et al., 2015" with no suffix.)
- **Fit:** not confirmed. The one real paper is about authorities and taxpayers in general; "corporate taxpayers" is not in its title.

## 4. Harberger1965
- **Held:** Harberger, Arnold C. (1965). Issues of Tax Reform for Latin America. In *Fiscal Policy for Economic Growth in Latin America*, ed. Joint Tax Program. Johns Hopkins University Press, pp. 110-144.
- **Proposed:** keep authors, year, chapter title and book title. Add the container details (conference, publisher imprint) only after the volume's catalogue record is read. **Do not adopt a page range yet:** the reader found 110-121, 116-121 and 119-134 in secondary references; the held 110-144 matches none.
- **Evidence:** the reader's Google Books record (OA-20261219-34 supplies the URL), https://books.google.com/books/about/Fiscal_Policy_for_Economic_Growth_in_Lat.html?id=Vgs-AAAAIAAJ. My fetch of that page failed (client error), so the volume is the reader's read only. Agent 5's earlier search (416r) found an econbiz record of the chapter.
- **Claim:** `1_Wealth_Delta_Tax_Whitepaper.md` line 162 and others (WP §2.6, §4.3; VAL §11; GOV §5.2; LR.B): the property tax proposal that introduced the self-assessment mechanism.
- **Fit:** fits. No page is cited in the papers.

## 5. Hasen2017
- **Held:** Hasen, Richard L. (2017). *Plutocrats United: Campaign Money, the Supreme Court, and the Distortion of American Elections*. Yale University Press.
- **Proposed:** year 2016. A paperback printing may carry another date: the author says which edition the papers cite.
- **Evidence:** the TAMU library catalogue (agent 5, 2026-12-20): "Published: New Haven, Connecticut : Yale University Press, [2016]" (the bracket means the cataloguer supplied the year). The reader (OA-20261219-33) read the Yale page and gives 2016. My fetch of the Yale page was refused (robots). Agent 5's earlier note recorded the year as unresolved (2016 hardback or 2017 paperback); I found no source for 2017.
- **Claim:** `2_Moral_and_Philosophical_Foundations.md` line 163 and `3b` lines 125 and 343: Hasen "proposes a progressive accretion wealth tax" and in "Part III.A.1" "anticipates and refutes the Shaviro-Bankman-Weisbach counter-argument".
- **Fit: doubtful, and the author should check.** The title and catalogue record describe a campaign-finance book. I found no source, by search on 2026-12-20, that attributes a progressive accretion wealth tax proposal or a "Part III.A.1" to it, and I did not read the book. The sentence may describe a different work. This is the entry where the papers' claim is most at risk.

## 6. ResolutionFoundation2020
- **Held:** Resolution Foundation (2020). The UK's Wealth Distribution and Characteristics of High-Wealth Households. Resolution Foundation. URL.
- **Proposed:** Advani, Arun, George Bangham and Jack Leslie (2021). The UK's wealth distribution and characteristics of high-wealth households. Resolution Foundation. Same URL. **Year:** the page is dated 3 January 2021; the PDF is filed under `/2020/12/` (agent 5's 416r note). 2021 follows the page; the author may prefer 2020 if the cited PDF is the December upload. The page gives no report type.
- **Evidence:** https://www.resolutionfoundation.org/publications/the-uks-wealth-distribution-and-characteristics-of-high-wealth-households/ (agent 5, 2026-12-20): "Authors: Arun Advani, George Bangham, Jack Leslie"; date "3 January 2021". The reader gives the same.
- **Claim:** none. The key appears in the JUR reference list only (flag 6); `papers/legacy/` has no in-text citation of it. `4_UK_Jurisdiction_and_Data_Reference_Paper.md` cites a different Resolution Foundation work (February 2026, on the OBR).
- **Fit:** nothing to fit. Flag 6 (retain or remove) stays the author's.

## 7. Weisbach2000
- **Held:** Weisbach, David A. (2000). A Partial Mark-to-Market Tax. *Tax Law Review* 53(4), 95-135.
- **Proposed:** Weisbach, David A. (1999). A partial mark-to-market tax system. *Tax Law Review* 53, 95. Issue and end page: unverified on the page; keep 4 and 135 only if the author has them. The key `Weisbach2000` would become `Weisbach1999` (two papers cite it: 3b line 133 and 6_Corporate_Architecture line 114; a paper edit, parked).
- **Evidence:** https://chicagounbound.uchicago.edu/journal_articles/18/ (agent 5, 2026-12-20): "David A. Weisbach, "A Partial Mark-to-Market Tax System," 53 Tax Law Review 95 (1999)"; "Published on 01/01/99". The held bib note already says the page gives 1999.
- **Claim:** `6_Corporate_Architecture.md` line 114: Weisbach "examined selective mark-to-market treatment of financial assets through existing infrastructure"; `3b` line 133 lists it among contemporary legal scholarship on mark-to-market reform.
- **Fit:** fits the title. "Contemporary" is a stretch for a 1999 article; that is wording, not the entry.

## 8. EuropeanCommission2026
- **Held:** European Commission (2026). Wealth Taxation, Including Net Wealth, Capital and Exit Taxes: A Study for the European Commission. Publications Office of the European Union. "2 volumes. DG TAXUD. 15 April 2026".
- **Proposed:** Directorate-General for Taxation and Customs Union (European Commission), CASE, WIFO, PwC, IEB, ifo Institute and VATT; with Robaszewski, Hagemejer, Skowronek and the 18 other individual authors listed on the record (2026). *Wealth taxation, including net wealth, capital and exit taxes: Final report. Volume 2, Case studies*. Publications Office of the European Union. ISBN 978-92-68-38939-3; DOI 10.2778/5750792. Volume 1 was not read: cite it separately or say both volumes.
- **Evidence:** https://op.europa.eu/en/publication-detail/-/publication/fd44e869-3870-11f1-be39-01aa75ed71a1/language-en (agent 5, 2026-12-20): title "Wealth taxation, including net wealth, capital and exit taxes", subtitle "Final report. Volume 2, Case studies"; 7 corporate authors, 21 individual authors; date 2026-04-15. The reader says 21; the 416r note had 17.
- **Claim:** `22_Falsification_Hypotheses.md` line 380: "@HebousEtAl2024 and @EuropeanCommission2026 represent the most recent policy-level assessments of this comparison [consumption tax against a delta base]".
- **Fit:** the study is a policy-level assessment of wealth taxation and fits that description in kind. That it assesses the consumption-versus-accumulation comparison is not checked.

## 9. Shaviro2021
- **Held:** Shaviro, Daniel N. (2021). Taxing Gains at Death. *Columbia Journal of Tax Law* 12(2), 149-192. URL: the journal homepage.
- **Proposed:** none can be confirmed. No Shaviro article with this title was found in the cited issue. The title "Taxing Gains at Death" is Lawrence Zelenak's: Zelenak, L. (1993). Taxing gains at death. *Tax Notes* 59, 287-289 (Duke record); the reader also gives *Vanderbilt Law Review* 46 (1993), 361-441. That is a different author, year and venue, so it is a replacement, not a correction. The author decides: drop the Shaviro 2021 citation, replace it, or name the Shaviro article meant.
- **Evidence:** https://scholars.duke.edu/publication/925809 (agent 5, 2026-12-20): "Zelenak, L. (1993). Taxing Gains at Death. Tax Notes, 59, 287-289." The reader (OA-20261219-33) found no Shaviro match in the cited issue.
- **Claim:** `3b` line 133: "Contemporary legal scholarship on mark-to-market reform [@Shaviro2000; @Shaviro2021]".
- **Fit: does not fit as written.** A 1993 Zelenak piece on gains at death is neither a 2021 Shaviro article nor contemporary mark-to-market scholarship. `Shaviro2000` is not in this round.

## Not among the nine (B09 and one candidate)

No B09 entry resolves. After OA-20261220-04 none is `record-found`.

| Key | B09 result | Agent 5 re-read, 2026-12-20 | Held in papers |
|---|---|---|---|
| OSullivan1998 | unreachable: the DOI resolver and publisher page returned an internal error; the project's own listing (wealthdeltatax.org/lr-b.html) repeats the DOI but is not an external record | not re-read | `3b` line 299 (LR.B §13): "@OSullivan1998 reviews comparative governance of mutual and proprietary insurance companies, including the conditions under which mutuals convert to stock ownership." Entry unchanged; unverified |
| HMTreasury2023 | unreachable: GOV.UK page and search | not re-read | RATES §A.3; unverified |
| AviYonahMazzoni2019 | no record found | agrees: a search on the exact title returned no matching record | `3b` line 133, `5_Valuing_Wealth.md` line 107; unverified |
| OECD2025 | no record found for the held title or URL | agrees for the held title. A record for a different title exists (below) | `3b` line 378 calls it a "working paper" confirming 14 of 38 OECD members levy an exit tax; 19_Taxpayer_Welfare cites it for CGT lock-in |

**Candidate, not a B09 resolution:** *Taxing capital gains: Country experiences and challenges*, OECD Taxation Working Papers No. 72, doi:10.1787/9e33bd2b-en, https://www.oecd.org/en/publications/taxing-capital-gains_9e33bd2b-en.html. The B08 reader (OA-20261219-33) gives authors Diana Hourani and Sarah Perret, 26 February 2025, 75 pp. My fetch of the OECD page shows the title and DOI, only Sarah Perret as author, and the date 2025/02/25, so the author list and date differ between the two reads. The held title ("Design Considerations and Country Practices", "OECD Tax Policy Studies") and URL (`5f4b6a8d`) match no record. "Working paper" in the papers fits this candidate. The 14-of-38 exit-tax count was not checked.
