# 210r: source verification for the notes the papers will cite

Brief `project/briefs/open/210r-verify-the-sources-we-will-cite.md`. Started 2026-11-29. Status: **done; for the author.** Nothing here edits the `.bib`, `internal.json` or any existing note. A note is citable only when its row says `holds`.

## Summary line per note
Read = fetched, or the page text returned by a search, on 2026-11-29. `holds` rows are citable; every row marked `not read`, `not found` or `differs` is not. "Citable with corrections" means the listed rows hold and the listed ones must be fixed or left out.

| Note | Verdict | Rows that hold | Fix or leave out |
|---|---|---|---|
| OA-20261129-01 tax-cut schedules (204r) | **citable with corrections** | 1.1, 1.2, 1.4, 1.5, 1.7 to 1.13, 1.15, 1.16; all rate-step percentages (6.1) | 1.14 (Kansas USD 771m not found; URL truncated), 1.19 (episode count undefined); not read: 1.3 and 1.6 (costings), 1.17 (Sweden 2005), 1.18 (Australia) |
| OA-20261129-02 funding triggers and stakeholders (204r) | **citable with corrections** | 2.1 (NC trigger amounts), 2.7 (Japan), Sweden linkage (2.4, 2.5 in part) | 2.2 as row 1.14; not read: 2.6 (OECD Estonia, VAT figures), 2.8, 2.9, 2.10 |
| OA-20261129-07 annual volatility (205r) | **not yet** (Norway lines only) | 3.1, 3.2 and the recomputed SDs for the inputs it displays | France, Spain, Switzerland, OECD buoyancy, Norges Bank GDP: not read (data requests A, B, C, D); state sample SD; Norway wealth-tax SD is 0.025 on the printed shares |
| OA-20261129-09 wealth-receipts link (205r) | **not yet** for the receipts and base tables; citable for the rules | 4.6 to 4.13, 4.15, 4.17 | 4.16 (7.2% not found), 4.18 (not read); Spain, France, Norway levels not read (4.1 to 4.4) |
| 206r nine taxes and wealth | **citable with corrections** | 4.19 to 4.24 (repo statistics reproduced; June 1979 Budget; NI; VAT rates) | 4.25 (OBR VAT-gap pair 10.3% and 7.9% not found); income tax change is -0.335 unrounded; 4.26, 4.27 not read |
| 174r-retired-tax-trends | **citable with corrections** | section 3.1 table agrees with `retired-tax-stats.csv` (88 comparisons, 0 differences, section 4d) | the CSV's agreement with the primary HMRC and OBR workbooks was not rechecked; OBR forecast values not read |
| 174r-wealth-saving-evidence | **citable with corrections** | 4.28, 4.30, 4.31, 4.33, 4.34, 4.37 | 4.29 (Europe 18th and 19th centuries, not UK 1870-1910); 4.32, 4.35, 4.36 not read; 4.38 multiplier 1.65 is 1.64 (section 6.2) |
| OA-20261127-01 to 03 fund rules (185r) | **citable with corrections** | 5.1, 5.3, 5.4, 5.5, 5.7, 5.8, 5.9, 5.10 (benchmark) | 5.8 edition; 5.2 (1.30% not found); Chile, CPP, OASDI, UI, Alberta, NZ, IMF rows not read. **The novelty wording must change** (section 7) |


## 1. OA-20261129-01 (204r tax-cut schedules) verdicts
Verdicts compare the note's figure with the page. Read = fetched or returned in a search result on 2026-11-29. A search snippet is marked (snippet).

| # | Figure or claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 1.1 | UK corporation tax main rate 30, 28 (2008), 26 (2011), 24 (2012), 23 (2013), 21 (2014), 20 (2015), 19 (2017), 25 (2023) | HMRC CT statistics 2025 background page (cited); HMRC CTM01750 | Same dates and rates: 30, 28, 26, 24, 23, 21, 20, 19, 25; 2015 "single unified rate introduced"; 2023 25% above GBP 250,000 with a 19% small profits rate | holds (30, 28, 26, 24, 23, 21, 20, 19 and 25 all match) |
| 1.2 | UK NIC employee 12 to 10 (6 Jan 2024), 10 to 8 (6 Apr 2024); Class 4 9 to 8 then 9 to 6 | gov.uk policy papers (6 Jan and 6 Apr 2024); NIC (Reduction in Rates) Act 2023 s1, s2 | 12% to 10% from 6 Jan 2024; 10% to 8% from 6 Apr 2024; Class 4 9% to 8%, and "from 9% to 6%" in total from 6 Apr 2024 | holds (rates and dates) |
| 1.3 | NIC costings GBP 8,715m, 9,325m, 9,360m, 9,990m, 345m, 710m | cited tax information notes not opened | costing tables not seen | not read (costing table pages not fetched) |
| 1.4 | Ireland 32 (1998), 28, 24, 20, 16, 12.5 (2003), Finance Act 1999 | Finance Act 1999 s71 (irishstatutebook); Dail debate 23 Mar 1999; Revenue TDM 02-02-02 (2015 version) | 28 (1999), 24 (2000), 20 (2001), 16 (2002), 12.5 (2003 on); 32 for 1998 per the note for guidance to the 1997 Act | holds. Non-trading income at 25% from 2000 also holds (Legal500 summary of Budget 1998). The cited TDM (2021 version) was returned by search but its text was not read; the 2015 version was |
| 1.5 | Canada GST 7 to 6 (1 Jul 2006), 6 to 5 (1 Jan 2008) | Revenu Quebec rate table; CRA Notice 226; Finance Canada 2018 tax-expenditure report | 7% to 30 Jun 2006; 6% 1 Jul 2006 to 31 Dec 2007; 5% from 1 Jan 2008 | holds (rates and dates) |
| 1.6 | Canada costings 3,520m and 5,170m (Budget 2006 Table A3.1); 5,895m, 5,820m, 6,165m (Budget 2009 Table A1.4) | budget pages not opened | | not read |
| 1.7 | Estonia flat rate 26 to 2004, 24 (2005), 23, 22, 21 (2008); 20% eventually reached in 2015 | Estonian Ministry of Finance slides (via slideshare copies); OECD 2010 review not opened | 26 to 2004; 24, 23, 22 for 2005 to 2007; 21 since 2008; "since income of the year 2015 - 20%" | holds (secondary copy of the Ministry slides, not the OECD page the note cites) |
| 1.8 | Estonia: the 2009 step to 20% "was suspended" (OECD p.65) | Baltic Times; Eurofound; Orbitax | the plan to cut from 21 to 20 in 2009 was suspended; Eurofound says the income tax reduction was "delayed for one year"; Orbitax: parliament abolished the reform on 20 Nov 2008, and on 26 Nov 2009 abolished the further cut to 18% by 2012 | holds in substance; OECD p.65 not read. Wording to use: delayed in 2008, the further cut to 18% abolished in 2009, 20% reached in 2015 |
| 1.9 | Japan combined rate 34.62 (FY2014), 32.11 (FY2015), 29.97 (FY2016-17), 29.74 (FY2018) | MOF "The Reduction of Statutory Corporate Tax Rates", FY2016 reform | 34.62%, 32.11%, 29.97%, 29.74%; "reduced while securing revenue by expanding the tax base" | holds. The note's URL path is /english/policy/tax_policy/...; the page the search returned is /english/tax_policy/tax_system/corporate/04_4.pdf. Use the returned URL |
| 1.10 | North Carolina 4.99 (2022), 4.75, 4.50, 4.25, 3.99 after 2025 | NC General Statutes 105-153.7 (house.ncleg.gov, PDF) | In 2022 4.99%; 2023 4.75%; 2024 4.5%; 2025 4.25%; after 2025 3.99% | holds |
| 1.11 | NC trigger: if General Fund revenue exceeds the listed amount the rate falls 0.50 pp, floor 2.49% | same statute, subsection (a1) | "greater of" prior-year rate minus 0.50 pp and 2.49%; first trigger amount FY2025-26 USD 33.042bn for taxable year 2027; amounts rise to USD 39.0bn (FY2032-33) | holds. Add for a paper: the 2025 bill H459 would change the trigger (status not checked); OSBM (May 2026) says triggers are projected to be met, taking the rate to 3.49% in 2027 and 2.99% in 2028 (snippet) |
| 1.12 | Kansas 2012: three brackets (3.5, 6.25, 6.45) to two (3.0, 4.9) | KLRD memo "Kansas Income Tax Reform 2012-2017" | before 3.5%, 6.25%, 6.45%; after 3.0% and 4.9% | holds |
| 1.13 | Kansas top rate 4.6% by 2015; 2017 restored three brackets, top 5.7% from 2018; receipts-growth trigger repealed; pass-through exemption repealed | KLRD memo | 2013 law scheduled 2.3 and 3.9 by 2018; the 2015 law changed it to 2.6 and 4.6; 2017: 2.9, 4.9, 5.2 for 2017 and 3.1, 5.25, 5.7 from 2018; formula repealed 2017; the 2017 law "eliminated the addition and subtraction modifications" | holds. Differs in wording: KLRD does not use "pass-through exemption"; the nearest provision is the 2012 nonwage business income subtraction |
| 1.14 | Kansas: CBPP, 2013 law recouped only USD 771m of USD 4.5bn lost to the 2012 law over FY2013-18 | CBPP page (search snippet); KLRD 2012 summary (snippet) | CBPP snippet: legislation "scored as losing $4.5 billion in revenue through the 2018 fiscal year"; KLRD six-year total (4,887.1) + 348.0 = (4,539.1) USD m | USD 4.5bn holds. **USD 771m not found**: the CBPP page could not be fetched whole (client error) and the fetched end-notes view does not contain it. The note's CBPP URL is truncated ("...failure-of-supply-side-tax"); the page title is "...Supply-Side Tax Cuts" |
| 1.15 | Sweden: a 2007 proposal to halve the 1.5% rate to 0.75%, then full abolition for 2007 | Prop. 2007/08:26 (data.riksdagen.se file); regeringen.se page | a February 2007 promemoria proposed halving from 1.5 to 0.75 percent; tax "avskaffas helt fran och med den 1 januari 2007"; the Riksdag agreed on 17 Dec 2007 | holds. The proposal-halving was withdrawn when abolition was chosen |
| 1.16 | Sweden: opposition from LO in the consultation | same proposition, section 4 | "Landsorganisationen (LO) avstyrker emellertid forslaget" (LO opposes the proposal) | holds |
| 1.17 | Sweden inheritance and gift tax abolished 1 Jan 2005 (SkU18) | not read | | not read |
| 1.18 | Australia carbon price AUD 23 from 1 Jul 2012; repealed with effect 1 Jul 2014 | not read (legislation.gov.au and IEA page) | | not read |
| 1.19 | Kansas and NC characterisation, "eleven episodes across eight jurisdictions" (guru correction) | count of the note's table | table has 12 rows incl. UK CT, UK employee NIC and UK Class 4 as separate rows from one jurisdiction | differs: rows are 12, episodes by jurisdiction are UK, Ireland, Canada, Estonia, Japan, NC, Kansas, Sweden (x2), Australia; "eleven episodes, eight countries/jurisdictions" depends on how the UK and Sweden rows are counted, which the note does not define |


## 2. OA-20261129-02 (204r funding triggers and stakeholders) verdicts
Figures that repeat note 1 are not re-listed; see rows 1.1 to 1.19. New claims:

| # | Claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 2.1 | NC trigger amounts USD 33.042bn (FY2025-26, tax year 2027), 34.100bn (FY2026-27, 2028), 39.000bn (FY2032-33, 2034) | NC G.S. 105-153.7 (house.ncleg.gov) | FY2025-26 33,042,000,000 (2027); FY2026-27 34,100,000,000 (2028); FY2032-33 39,000,000,000 (2034) | holds |
| 2.2 | Kansas 2013 law recouped USD 771m of USD 4.5bn (CBPP) | CBPP (snippet), KLRD (snippet) | USD 4.5bn through FY2018 holds; no 771 found (see 1.14) | USD 4.5bn holds; USD 771m not found |
| 2.3 | Kansas: revenue shortfalls, mid-year cuts, bond-rating downgrade, then 2015 freeze of the top rate at 4.6% | KLRD memo | the 2015 law changed the scheduled rates to 2.6% and 4.6%; shortfalls and the downgrade are not in the pages read | rate holds; shortfalls and downgrade not read |
| 2.4 | Sweden: the pension-saving deduction restriction was part of the financing | Skatteutskottet report 2007/08:SkU15 (title and summary) | the committee handled "Slopad formogenhetsskatt och begransad avdragsratt for privat pensionssparande"; the Riksdag approved prop. 2007/08:26 on 17 Dec 2007 | linkage holds; "as partial financing" not read in the proposition text |
| 2.5 | Sweden: most consultation bodies positive, LO opposed and argued to keep the tax | Prop. 2007/08:26 section 4 | LO opposes; LO argues the tax matters for redistribution | LO holds; "most consultation bodies positive" not read |
| 2.6 | Estonia: 2011 OECD survey says PIT and CIT decreases suspended from 1 Jan 2010; VAT 18 to 20% | OECD 2010 and 2011 PDFs not opened; Orbitax 26 Nov 2009 | parliament abolished the planned cut from 21% to 18% by 2012 (26 Nov 2009) | direction holds; OECD pages and the VAT figures not read |
| 2.7 | Japan: reform "securing revenue by expanding the tax base" | MOF 04_4.pdf | the page states that tax rates are reduced "while securing revenue by expanding the tax base through system reforms" | holds |
| 2.8 | UK NIC reversal 2022 costs GBP 6,070m, 14,335m, 15,250m; HSC Levy cancellation | HMRC policy costing page not opened | | not read |
| 2.9 | Alaska Permanent Fund (1976 amendment; PFD formula; AS 43.23.025) | not read | | not read |
| 2.10 | Australia repeal (2014 Act, A$23 in 2012) | not read | | not read |


## 3. OA-20261129-07 (annual volatility) verdicts
Note file: `research/notes/OA-20261129-07-annual-volatility-revised.md`. 174r and 206r figures are in section 4.

| # | Figure or claim | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 3.1 | Norway net wealth tax NOK 17.004bn (2019) and 16.150bn (2020) | SSB table 10722 (ssb.no table copy, 2016-2020 columns) | net wealth tax 14,364 (2016), 15,747 (2017), 15,997 (2018), 17,004 (2019), 16,150 (2020) NOK m | holds. The 2018 value is vintage-dependent: older SSB releases show 16,191, 16,169 and 16,320 for 2018, so the SD below depends on the vintage used |
| 3.2 | Norway social security contributions NOK 382.782bn (2019), 386.489bn (2020) | same table | 382,782 and 386,489 | holds |
| 3.3 | Norway corporate and national personal income tax 388.278bn to 383.283bn; VAT 307 to 306; real-estate tax 14.748 to 14.769 | SSB table (other lines not returned) | not seen | not read |
| 3.4 | Mainland GDP NOK 3,067bn in 2019 and 2020 (Norges Bank Paper 1/2024 Table 1) | not opened | | not read. Cross-check: 17,004/3,067,000 = 0.554% and 16,150/3,067,000 = 0.527%, the shares the note shows, so the denominator is internally consistent |
| 3.5 | France ISF receipts 2006 to 2017 and the -14.3% in 2009 (France Stratégie 2019, pp.265-266) | report located (vie-publique PDF, strategie.gouv.fr) but the PDF could not be read through the fetch tool ("requires JS"); FRED GDP not opened | | not read (data request DR-A: the PDF pp.265-266) |
| 3.6 | Spain quota payable 2014-20 and GDP (Ministry of Finance Tables V.81-82; Eurostat) | not opened | | not read (data request DR-B) |
| 3.7 | Swiss cantonal wealth tax CHF 2.844bn to 3.263bn; commune -2.6%; other Swiss lines (FFA 2010 pp.63-69) | not opened | | not read |
| 3.8 | Netherlands Box 3 EUR 4.4bn to 5.0bn; Sweden, Argentina, Colombia lines | not opened | | not read |
| 3.9 | OECD Revenue Statistics 2023 buoyancy: PIT 1.024, CIT 2.096, SSC 0.892, property 0.986, VAT 1.119, excises 0.963 (MG means) | OECD chapter 2 landing page and abstract; table pages not returned by the fetch tool (361k characters, tables not in the text returned) | qualitative conclusion confirmed: CIT and VAT more buoyant than other taxes; SSC and excises more stable in short-term fluctuations; buoyancy is a volatility indicator, not a standard deviation | qualitative claim holds; **numbers not read** (data request DR-C: Annex Tables 2.A.8 and 2.A.9 or Tables 2.1 and 2.2) |

### Re-derivation of the note's SDs from its own inputs (sample standard deviation of annual changes)
| Series | Recomputed | Note | Verdict |
|---|---|---|---|
| Norway wealth tax / mainland GDP (shares 0.534, 0.563, 0.546, 0.554, 0.527) | changes +0.029, -0.017, +0.008, -0.027; SD 0.0252 | 0.026 | differs in the last digit: from the displayed 3-decimal shares the SD is 0.025. The note's 0.026 may use unrounded shares (not checkable without the GDP table); report as 0.025 to 0.026 |
| Norway corporate and national income tax | 0.360 | 0.360 | holds |
| Norway VAT | 0.1045 | 0.105 | holds |
| Norway social contributions | 0.1074 | 0.107 | holds |
| Norway real-estate tax | 0.0158 | 0.016 | holds |
| France ISF/GDP 2006-17 (11 changes) | shares recompute to the note's table; SD 0.0222; lowest change -0.0467 (2012-13) | 0.022; -0.047 | holds |
| France 2009 | receipts 3.810 to 3.266 = -14.3%; share 0.191 to 0.169 = -0.0227 | -14.3%; -0.022 | holds; -0.023 at the unrounded value |
| Spain quota/GDP 2014-20 (6 changes) | SD 0.0040; 2019-20 quota -1.3%, GDP -9.9%, ratio +0.0094 | 0.0040; -1.3; -9.9; +0.0094 | holds |
| Norway 2019-20 | wealth tax -5.0%, corp and PIT -1.3%, VAT -0.3%, social +1.0%, real estate +0.1%; wealth-tax share change -0.0278 | -5.0, -1.3, -0.3, +1.0, +0.1; about -0.027 | holds; share change is -0.028 at full precision (state as 0.03pp, not 0.027) |
| Norway and the SD of 4 changes (n) | 4 annual changes, 5 years | "four annual changes" | holds; with n = 4 the SD is a descriptive figure only, as the note says |

Population versus sample SD: the note does not say which it uses; the values above match the **sample** SD (n-1) (population SD would be 0.0219 for Norway wealth tax, 0.0212 for France). The paper must state it.


## 4. OA-20261129-09 (205r wealth-receipts link), 206r, 174r-wealth-saving-evidence and 174r-retired-tax-trends verdicts

### 4a. OA-20261129-09

Re-derived (all hold to the stated precision): Spain total non-exempt assets +66.9% (263.1 to 439.0), base +67.4% (250.3 to 419.1), quota +62.8% (739.5 to 1,203.7); France 2008-09 base -4.1% and receipts -14.3% (987 to 947; 3.810 to 3.266), 2009-10 base +9.9% and receipts +10.7%; Norway 2015-20 average taxable wealth +42.5%, 2015-21 +57.2%, receipts 2016-20 +12.4%. Reported levels were not read from the primary tables (see rows 4.1 to 4.3), so the re-derivations check the arithmetic only.

| # | Claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 4.1 | Spain: assets, base, quota 2011 and 2020; 2018 base -0.3% and quota +1.0%; 2020 base +2.8% and quota -1.3% | Spanish Ministry of Finance Tables V.81-82 | PDF not reachable | not read (DR-B) |
| 4.2 | France: net taxable wealth 987/947/1,041bn and post-cap receipts 3.810/3.266/3.617bn for 2008-10; caps 85% and 75% | National Assembly report; France Stratégie pp.265-266 | PDF not readable | not read (DR-A) |
| 4.3 | Norway: average taxable net wealth NOK 887,497 (2015), 1,168,126 (2019), 1,264,503 (2020), 1,394,753 (2021); positive-wealth sample (WID WP 2023/30 App. B Table 13 p.41) | WID WP 2023/30 (abstract pages only) | Paper exists with that title and authors, December 2023; abstract does not give Table 13 values. Full PDF URL was refused by the fetch tool | not read |
| 4.4 | SSB table 10722 receipts NOK 14.364bn (2016), 16.150bn (2020) | SSB | not reached | not read |
| 4.5 | OECD 2016 receipts range 0.2% GDP (Spain) to 1.0% (Switzerland); stability in AT, NL, NO, ES, SE; decline in DK, FI, DE; rise in FR, LU, CH | OECD ch.1 (component-4) | page found by search; Figure 1.3 text not extracted | not read |
| 4.6 | OECD Ch.4: France may use last quoted price or 30-day average | OECD ch.4 (component-7) | taxpayers can choose between the last quoted price and the average trading price over the last 30 trading days | holds |
| 4.7 | OECD Ch.4: Spain average trading price in last quarter | same | page gives "last quarter" as the averaging period within general practice; no separate Spanish rule stated | holds (weaker than the note: no Spain-specific sentence found) |
| 4.8 | Valuation date: France 1 January; Spain, Sweden, Switzerland year-end | same | "France generally 1 January"; "others ... year end (e.g. Spain, Sweden, Switzerland)" | holds |
| 4.9 | France furniture value valid three years; option to treat net wealth as fixed for a few years | same | "estimated value is valid for three years"; total net wealth "could be treated as fixed for a few years before being re-assessed" | holds |
| 4.10 | OECD recommends instalments for liquidity-constrained taxpayers | same | Box 4.2 recommends instalment payments for taxpayers facing liquidity constraints; instalments called a better option than deferral; specific provisions rare in practice | holds |
| 4.11 | Norway 2026 housing: primary 25% of value up to NOK 14m, 70% of excess; secondary 100%; downward adjustment to documented market value | Skatteetaten tax-value-of-housing (2026) | exactly as stated; tax value must not exceed 25%/70% of documented market value | holds |
| 4.12 | Norway 2025 discounts: primary 75%, shares 20%, other real estate 20-30% | Skatteetaten valuation-discount pages | primary 75%, shares 20% confirmed (also for 2026); farms 30%, commercial property taxable at 80% of proven value; "other real estate 20-30%" not seen as stated | primary and shares hold; 20-30% range not found |
| 4.13 | Netherlands Box 3: actual return if lower than notional; gains and losses netted; negative return set to zero; no carry-forward | Belastingdienst "What is my actual return?"; Meijburg and PwC summaries | confirmed, including "no carry-back or carry-forward" | holds |
| 4.14 | Dutch parliamentary answer (Q45) excludes redress payments from Box 3 revenue 2015-23 | officielebekendmakingen kst-36915-3 | not reached | not read |
| 4.15 | PBO: carrybacks reduced CIT by average $2.7bn a year over 2000-20 | PBO "Corporate loss utilization" summary | $2.7bn average carryback refunds; $8bn with carryforwards (21.6% of CIT) | $2.7bn holds |
| 4.16 | PBO: that is 7.2% of CIT revenue | same | the page gives 21.6% for refunds plus carryforwards combined; no 7.2% for carrybacks alone found in the summary | not found in what was read |
| 4.17 | PBO: 2008 carryback refund $6.8bn | same | "in 2008 the loss carryback refund increased to $6.8 billion"; also in the key findings | holds |
| 4.18 | PBO: 2008 was $4.4bn more than 2007 and 14.2% of 2008 CIT revenue; carry back three years; pp.6-7 | same | not stated in the summary; the PDF body was not reachable. 6.8 - 4.4 = 2.4 would be the 2007 refund (derived, unchecked) | not read |

Summary lines: the OECD valuation-rule rows, Norway housing rules, Box 3 rules and the PBO $2.7bn and $6.8bn figures hold. The country receipts and base tables behind section 1 of the note (Spain, France, Norway) were not read and are not citable.

### 4b. 206r-nine-taxes-and-wealth

Re-run: `python -I research/tables/174r-evidence/tax_wealth_links.py` reproduced the outputs with no change to tracked files (378 link rows, 14 of 81 common-window change regressions with a HAC interval excluding zero, GDP rows disagree by at most 0.0000 bn). Section 3 statistics re-derived from `retired-tax-gdp-annual-full.csv` (cash, outturn, 43 years; sample SD of annual changes): all nine rows match the note (first-3 and last-3 means, lowest and highest with year, trend per decade, SD). Income tax change is -0.335 unrounded (the note's -0.34 is the difference of rounded means); everything else matches at two decimals. Largest steps match: income tax -0.865 (1979-80), VAT +0.881 (1979-80) and -0.902 (2020-21), NI +0.542 (2007-08), CGT -0.336 (2009-10), business rates -0.437 (2020-21).

| # | Claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 4.19 | Sections 3, 4 (steps), 6 and 8 statistics from the repo CSVs | repo files, re-run | reproduced as above | holds (derived, reproduced) |
| 4.20 | Section 5 regression table values, intervals and counts | `tax-wealth-links.csv`, re-run | script reproduces 378 rows and the 14 of 81 count; individual cells not compared one by one | holds (count and rerun); cells not individually compared |
| 4.21 | June 1979 Budget: basic rate 33% to 30%; top rate on earned income 83% to 60%; higher-rate threshold 8,000 to 10,000 | Hansard HC Deb 12 June 1979 vol 968 cc258-63; 18 June 1979 resolution | top rate cut from 83% to 60% over 25,000; threshold from 8,000 to 10,000; basic rate 30% in the resolution. "33%" prior basic rate not in the text seen (secondary sources state it) | holds; 33% from secondary source only |
| 4.22 | June 1979 VAT: unified 15% from "next Monday" (18 June by inference) | Hansard HC Deb 12 June 1979 cc249-52 | "as from next Monday VAT should be charged at a new unified rate of 15 per cent" | holds (18 June is the note's inference; 12 June 1979 was a Tuesday, next Monday is 18 June) |
| 4.23 | NI: abolition of contracting-out raised receipts about 0.3 points of GDP in 2016-17 (OBR) | OBR box "The receipts-to-GDP ratio since 1986-87" | "boosted receipts by a further 0.3 per cent of GDP in 2016-17" | holds |
| 4.24 | VAT 17.5% in January 2010 and 20% in January 2011 | HMRC tax gap statements via Tax Journal; OBR VAT page | 17.5% from January 2010, 20% from January 2011 | holds |
| 4.25 | OBR: VAT gap 10.3% in 2010-11 to 7.9% in 2019-20 | OBR pages found | OBR gives a gap of 14.0% (2005-06) to 5.4% (2021-22); the 10.3% and 7.9% pair was not found | not found (differs in vintage) |
| 4.26 | OBR: income tax PAYE rose "more sharply as a share of GDP" in 2020-21 (furlough) | OBR income tax page | not read | not read |
| 4.27 | OBR: corporation tax fell 0.6 points in 2008-09 "partly following" the cut from 30% to 28% (via 174r) | not re-read | via-174r | not read |

### 4c. 174r-wealth-saving-evidence

| # | Claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 4.28 | Piketty and Zucman: about 200-300% (1970) to 400-600% (2010) | QJE abstract (LSE Research Online, TCD pdf) | exactly that | holds |
| 4.29 | UK private wealth/national income about 600-700% around 1870-1910 | same abstract | the abstract says today's ratios are returning to the high values observed in Europe in the eighteenth and nineteenth centuries (600-700%); it is not UK-specific nor dated 1870-1910 | differs (Europe, 18th-19th centuries; the UK 1870-1910 value needs the data appendix) |
| 4.30 | beta = s/g illustration: 10% saving gives about 300% at 3% growth and 600% at 1.5% | CEPR DP9588 abstract | "about 300% if g=3% and 600% if g=1.5%" | holds |
| 4.31 | ONS NBS 2025: household net worth GBP 10.8tn; produced assets 3.3% to 2.1tn; non-produced fell 0.9% to 4.5tn | ONS preliminary NBS 2026 main points | 10.8tn; produced +3.3% to 2.1tn (households); non-produced -0.9% to 4.5tn mainly land | holds |
| 4.32 | Household financial net worth GBP 4.3tn (+2.9%); net worth rose GBP 146.1bn | ONS NBS 2026 | not seen in the extract (the rise from 10.7tn to 10.8tn is consistent) | not read |
| 4.33 | WAS 2020-22 shares: property 40%, pensions 35%, financial 14%, physical 10% | ONS bulletin 24 Jan 2025 | exactly those percentages | holds |
| 4.34 | OSR suspended WAS accreditation in June 2025; applies from Round 8 | OSR news; ONS quality guide | suspended 13 June 2025; ONS says from Round 8 (2020-22) onwards | holds |
| 4.35 | Household wealth/GDP 319% (1995), 453% (2007), 392% (2008), 541% (2021) | Measuring the Economy ch.10 fig 10.6 | not read; the repo's own ONS series gives 4.28 in 2007 and 3.79 in 2008 on a different measure (206r section 2 flags 453% as a different measure) | not read |
| 4.36 | ONS DG5H saving ratio values (4.8% 1963 ... 9.6% 2025) | ONS Blue Book | not read | not read |
| 4.37 | Resolution Foundation: liquid savings +80 pounds (lowest income quintile), +4,200 (highest) | RF *Before the Fall*, `literature/Before-the-fall.pdf`, pp. 7 and 32 (read in this block) | p. 7: lowest quintile "just £80", highest "£4,200"; p. 32: second quintile "more than £300", top quintile £4,200 | holds (income quintiles, liquid savings, 2019-20 to 2021-22) |
| 4.38 | Scenario multipliers 0.78, 1.28 (+-0.5% a year over 50 years); 0.61, 1.65 (+-1%) | derived | see section 6.2: 0.995^50 = 0.778, 1.005^50 = 1.283, 0.99^50 = 0.605, 1.01^50 = 1.645 (1.6446) | 0.78, 1.28 and 0.61 hold; **1.65 differs in the last digit: 1.64 to two decimals** |

### 4d. 174r-retired-tax-trends
Re-run: `python -I research/tables/210r-evidence/check_174r_table.py` compares every cell of the section 3.1 table (first and last three years, lowest and highest with years, trend per decade, SD of annual changes; 11 rows) with `research/tables/174r-evidence/retired-tax-stats.csv` (cash basis), rounding the CSV value to the note's printed precision (half up): 88 comparisons, 0 differences. One tie: "The six together" trend +0.19 is the CSV's +0.185 rounded half up. Verdict: the table equals the repo CSV. Not rechecked: the CSV against the primary HMRC outturn and OBR workbooks (the note says the series script regenerates it from them byte for byte; not re-run against the sources), the OBR forecast values for 2027-28 and the house-price and equity correlations. Row 4.27 (OBR corporation-tax statement via 174r) stays not read.

## 5. OA-20261127-01 to 03 (185r fund rules) verdicts
Read: search-result pages for the FDIC 2025 DRR memo, APFC (apfc.org/the-fund, fund-structure, FAQ), Norway Meld. St. 7 (2025-26) executive summary and Meld. St. 1 (2025-26, 2026-27) chapter 3.1, Bank of Botswana Reserve Management Guidelines (mirror) and IFSWF Santiago assessments. Not read in this pass: Alberta, Chile Ministry FAQ, NZ Act 2001, IMF SDN/18/04, IMF CR 24/287, OSFI CPP32, SSA 2026 Trustees Report, GAO/HRD-88-55, Alberta 2000 fiscal plan.

| # | Claim in the note | Source read | What the page says | Verdict |
|---|---|---|---|---|
| 5.1 | FDIC DRR 2.0% for 2025; statutory minimum 1.35%; dividends possible above 1.5% (01, 02) | FDIC 2025 DRR memo (search page text) | DRR maintained at 2 percent for 2025; required minimum 1.35 percent; dividends when ratio exceeds 1.5 percent, Board has sole discretion to suspend | holds |
| 5.2 | Ratio fell to 1.30% in June 2020; restoration plan; above minimum by June 2025 (02) | FDIC restoration-plan pages | Fell below 1.35% as of 30 June 2020; 1.28% at end-2024; FDIC says reserve ratio exceeded the minimum as of 30 June 2025. The 1.30% figure not seen on the pages read | restoration and June 2025 hold; 1.30% not found |
| 5.3 | Restoration within eight years; assessments raised in 2022 (02) | FDIC assessment page | 2022 rule raised initial base rates by 2 basis points; deadline 30 Sept 2028 (eight years from the 2020 fall) | holds |
| 5.4 | Alaska draw capped at 5% of average market value; five-of-six-year window (01, 03) | APFC fund-structure and the-fund pages | POMV is a percentage of average market value for the first five of the preceding six fiscal years; APFC calls it the 5% POMV draw | holds (5% is the statutory rate; "ceiling" is the note's wording) |
| 5.5 | At least 25% of mineral royalties to principal (01, 03) | APFC the-fund page; Art. IX s.15 | At least 25 percent of mineral lease rentals, royalties and related receipts into the principal | holds |
| 5.6 | Alaska popular vote 75,588 to 38,518 in 1976 (03) | APFC History page not read | not seen in results | not read |
| 5.7 | Norway expected real return 3%; revised from 4% in National Budget 2018 (03) | Meld. St. 7 (2025-26) summary; Meld. St. 1 (2025-26) 3.1 | Expected real return estimated at 3 percent; projection was 4 per cent in 2001 and revised to 3 percent from National Budget 2018 | holds |
| 5.8 | Estimated 2.7% normal-times spending yields 3% over time (03) | Meld. St. 1 (2025-26) 3.1 | Ministry estimates that spending 2.7% in normal times results in fund spending equal to 3% expected real return over time. The note attributes this to Meld. St. 1 (2026-27); the wording was found in Meld. St. 1 (2025-26) | holds; citation edition wrong (see 10) |
| 5.9 | Norway 3% guideline in Meld. St. 7 (2025-26), as the cap/draw benchmark (01) | Meld. St. 7 executive summary | Guideline links spending over time to expected real return, estimated at 3 percent | holds |
| 5.10 | Botswana six months of import cover for the Liquidity Portfolio (01, 02, 03) | Bank of Botswana guidelines mirror (2016 copy); IFSWF; dailynews.gov.bw | Benchmark "currently set at six months of import cover" in a 2016 copy; IFSWF and Botswana press confirm six months. Press reports the portfolio was 5.5 months at Dec 2025 | holds (benchmark); current page text not read, 2016 copy only |
| 5.11 | "lines 23-26" locator (02, 03) | bankofbotswana.bw | line numbers cannot be checked | not read |
| 5.12 | IMF: Pula Fund not legally separated, no statutory deposit or drawdown rules (03) | IMF CR 24/287 | not read (an IMF FSAP note was in results but not CR 24/287) | not read |
| 5.13 | Chile PRF cap 0.5% of GDP; "900 UF"; Law 21.683 (01, 02, 03) | Chile Ministry FAQ | not read | not read |
| 5.14 | Chile rule: target 1% (2001), 0.5% (2008), 0% (2009), suspended 2010 (03) | IMF SDN/18/04, CR 10/299 | not read | not read |
| 5.15 | CPP 9.7x, 10.4x (2030), 14.1x (2050), 20.7x (2100); statutory rate 9.9% (02) | OSFI CPP32 | not read | not read |
| 5.16 | OASDI reserves 151% of 2026 cost at end-2025 (02) | SSA 2026 TR II.B | not read | not read |
| 5.17 | UI High Cost Multiple standard 1.5 (GAO/HRD-88-55 App. IV p.90) (02) | GAO | not read | not read |
| 5.18 | Alberta 30% to 1983, 15% from 1983, 0 from 1987; C$30bn transferred (03) | Alberta fiscal plan 2000 | not read | not read |
| 5.19 | NZSF 40-year formula, ss.43-44 (01, 02, 03) | Act 2001 | not read | not read |

Re-derivation: CPP "9.7-10.4 years" and OASDI "1.51 years" are the note's own restatements of ratios (ratio of 9.7 times expenditure equals 9.7 years of one-year expenditure; 151% equals 1.51). They hold arithmetically but rest on unread sources. FDIC dates: eight years from September 2020 gives September 2028, which matches the FDIC annual report.

Citable now from this block: 5.1, 5.3, 5.4, 5.5, 5.7, 5.8 (with the edition corrected), 5.9, 5.10 (benchmark only). Everything marked not read stays uncitable until read.

## 6. Re-derivations of `derived` figures
One script reproduces sections 6.1 to 6.3: `python -I research/tables/210r-evidence/rederive.py` (prints each recomputed value against the note's value; exits 1 on an unexpected difference). The sample SDs of section 3 are shown there with their arithmetic.
### 6.1 Note OA-20261129-01 (rate-step percentages: step as a share of the preceding rate)
Formula: (previous rate - new rate) / previous rate. Recomputed from the verified rates.

| Case | Recomputed | Note says | Verdict |
|---|---|---|---|
| UK CT 30>28>26>24>23>21>20>19 | 6.7, 7.1, 7.7, 4.2, 8.7, 4.8, 5.0 (e.g. 2/30 = 6.7; 2/23 = 8.7); total 11/30 = 36.7 | 6.7, 7.1, 7.7, 4.2, 8.7, 4.8, 5.0; 36.7 | holds. Note the note's "seven rate changes" holds |
| UK NIC 12>10>8 | 2/12 = 16.7; 2/10 = 20.0; 4/12 = 33.3 | 16.7, 20, 33.3 | holds |
| UK Class 4 9>8>6 | 1/9 = 11.1; 2/8 = 25.0; 3/9 = 33.3 | 11.1, 25, 33.3 | holds |
| Ireland 32>28>24>20>16>12.5 | 12.5, 14.3, 16.7, 20.0, 21.9 | same | holds |
| Canada GST 7>6>5 | 14.3, 16.7 | same | holds |
| Estonia 24>23>22>21>20 | 4.2, 4.3, 4.5, 4.8 (26>24 would be 7.7, not given) | 4.2, 4.3, 4.5, 4.8 | holds |
| Japan 34.62>32.11>29.97>29.74 | 7.25, 6.66, 0.77 (to 2 dp: 2.51/34.62 = 7.25; 2.14/32.11 = 6.66; 0.23/29.97 = 0.77) | 7.25, 6.66, 0.77 | holds |
| North Carolina 4.99>4.75>4.50>4.25>3.99 | 4.8, 5.3, 5.6, 6.1 | same | holds |
| Kansas top 6.45>4.6, then 4.6>5.7 | 1.85/6.45 = 28.7; 1.1/4.6 = 23.9 | 28.7, 23.9 | holds |
| Range "0.8% to 22%", "4% to 9%" | smallest 0.77 (Japan), largest 21.9 (Ireland); UK steps 4.2 to 8.7 | same | holds |


### 6.2 Note 174r-wealth-saving-evidence (scenario multipliers over 50 years)
Formula (1 +- x)^50. 0.995^50 = 0.7783 (note 0.78); 1.005^50 = 1.2832 (1.28); 0.99^50 = 0.6050 (0.61: 0.605 rounds to 0.61 at two decimals only by rounding half up; the exact value is 0.60500); 1.01^50 = 1.6446 (note **1.65**; two-decimal value 1.64). The script flags the last as a known difference.

### 6.3 Note OA-20261129-09 (wealth-receipts link), arithmetic only
The levels are the note's, not read from the primary tables (rows 4.1 to 4.4); only the percentages are re-derived.

| Quantity | Arithmetic | Result | Note |
|---|---|---|---|
| Spain non-exempt assets 2011 to 2020 | 439.0 / 263.1 - 1 | +66.9% | 66.9 |
| Spain base | 419.1 / 250.3 - 1 | +67.4% | 67.4 |
| Spain quota | 1,203.7 / 739.5 - 1 | +62.8% | 62.8 |
| France base 2008-09 | 947 / 987 - 1 | -4.05% (-4.1) | -4.1 |
| France receipts 2008-09 | 3.266 / 3.810 - 1 | -14.28% (-14.3) | -14.3 |
| France: ratio of the receipts fall to the base fall, 2008-09 | 14.28 / 4.05 | **3.52** (3.49 from the rounded -14.3 and -4.1) | the note's ratio, if stated, is within rounding of 3.5 |
| France base and receipts 2009-10 | 1,041 / 947 - 1; 3.617 / 3.266 - 1 | +9.93%; +10.75% | 9.9; 10.7 |
| Norway average taxable wealth 2015 to 2020, to 2021 | 1,264,503 / 887,497 - 1; 1,394,753 / 887,497 - 1 | +42.5%; +57.2% | 42.5; 57.2 |
| Norway wealth-tax receipts 2016 to 2020 | 16.150 / 14.364 - 1 | +12.4% | 12.4 |
| Norway 2015-20 wealth against 2016-20 receipts | the two windows differ by one year | 42.5% against 12.4% is not like for like: the 2016-20 wealth growth is not computable from the figures read | state the windows in a paper |

The France ratio holds only if the primary France Stratégie levels (data request A) match the note's 987, 947, 3.810 and 3.266.

## 7. Novelty claim: wording and survey list

**The claim.** "No fund in the set holds a stock cap with an automatic sweep of the excess" (`project/decisions.md`, 2026-11-27; `project/STATUS.md`; notes OA-20261127-01 lines 37 and 41, with "the repo's excess-above-both-reserves-to-tax-replacement rule is therefore a relatively unusual explicit allocation rule").

**The survey list (to reproduce the claim).** OA-20261127-01 table: Alberta Heritage Savings Trust Fund; Alaska Permanent Fund; US FDIC Deposit Insurance Fund; Chile ESSF and PRF; Norway GPFG; Botswana Pula Fund; New Zealand Superannuation Fund. OA-20261127-02 adds reserve-sizing comparators that are not cap-and-sweep comparators: Canada Pension Plan, US OASDI, US unemployment insurance trust funds. The notes give no search protocol, so the list is a convenience set, not a systematic survey.

**What I verified for the seven** (rows 5.1 to 5.19): FDIC dividends above 1.5% at the Board's discretion (5.1); Alaska 5% draw on a five-of-six-year average and 25% of mineral receipts to principal (5.4, 5.5); Norway's 3% expected-return guideline (5.7 to 5.9); Botswana's six-month benchmark (5.10); Chile PRF contribution ceiling 0.5% of the previous year's GDP, **deposits stop once the fund reaches "900 UF" (as printed; the unit and the law number were not seen)**, and the ESSF receives the remainder of the effective surplus (Ministry FAQ, read 2026-11-29). Not read: Alberta, New Zealand, the Botswana residual-transfer rule, the Chilean statute. The absence of an upper limit was not itself confirmed on any page; it is the notes' finding.

**Counter-evidence found in this pass** (search results then fetched, 2026-11-29; none was in the survey):

| Arrangement | What the page says | Kind of rule |
|---|---|---|
| Ghana Stabilisation Fund, Petroleum Revenue Management Act 2011 (Act 815) s. 23(3), (4) (petrocom.gov.gh copy; extracted text) | accumulated resources "shall not exceed an amount recommended by the Minister" (Parliament approves); once at the cap, subsequent transfers go to the Contingency Fund or to approved debt repayment. Regulations 2019 (L.I. 2381) reg. 8: the cap is not less than the three-year average of the annual budget funding amount. PIAC says the cap was held at USD 100m in 2021 to 2025 against USD 584.22m required (press report, not verified) | stock cap; **new inflows redirected** once reached |
| Texas Economic Stabilization Fund (LBB issue brief 3181, text without page numbers) | cap is 10 percent of certain General Revenue deposits (Tex. Const. art. III s. 49-g quoted); at the cap transfers are suspended and interest on the balance goes to General Revenue; the brief does not say an existing excess is moved. The brief analyses a proposed change: whether 10 percent and these mechanics describe current law was not established | stock cap; inflows suspended, **interest redirected** |
| Mexico FEIP, Ley Federal de Presupuesto y Responsabilidad Hacendaria art. 19 (mley.mx copy) | the limit is a factor (0.08 in one case) times amounts in art. 1 of the Ley de Ingresos; the excess "se podrán destinar" (may be used) to cover the deficit, amortise federal liabilities or the National Infrastructure Fund, in the proportion the Executive determines | stock limit; excess allocated **at the Executive's discretion** |
| US state rainy-day funds (Pew, Toze, "What Happens to Reserves When States Hit Rainy Day Fund Caps?"; URL dated 2025-05-06, the page text is undated) | about 40 states and D.C. have caps; 20 keep the excess required deposits in the general fund; 15 states and D.C. direct the excess to specific purposes: six to tax relief (Ohio sales-tax holidays; Iowa taxpayer relief fund for permanent tax cuts; Massachusetts tax reduction fund; Florida refunds; Michigan rebates; New York Tax Stabilization Reserve), nine and D.C. to nonrecurring spending (for example North Carolina: "any excess is transferred to the Unfunded Liability Solvency Reserve") | stock cap; **excess required deposits redirected**, by statute, to a named use, including tax relief |

None of these pages shows a rule that moves an **existing balance above the cap** out of the fund automatically; each redirects new deposits or interest, or leaves the allocation to discretion. The distinction matters: a paper cannot say that a cap with an automatic excess allocation is unusual, but it can say that the sources read show redirected inflows and discretionary release and no automatic sweep of an existing stock.

**Wording the evidence supports (proposed, for the author).** "Among the seven funds and reserves we surveyed (Alberta, Alaska, FDIC, Chile, Norway, Botswana, New Zealand) we found no rule that automatically moves the stock above a stated maximum out of the fund; the nearest are residual allocation above a liquidity floor (Botswana) and a reserve target with discretionary dividends (FDIC). Rules that redirect new deposits once a cap is reached exist in US state rainy-day funds, some of which direct the excess to tax relief, and in Ghana and Chile's Pension Reserve Fund; we did not systematically survey them." Not supported: "no fund holds", "unusual" or "novel", or a claim about the whole population. The note's sentence "relatively unusual explicit allocation rule" should be corrected; the destination (tax replacement) and the sweep of an existing stock are the features left unmatched in what was read, and a paper claiming either needs a systematic survey.

Searches run in this pass: Ghana Stabilisation Fund cap excess; Texas Economic Stabilization Fund cap; Mexico FEIP limit and destination of the excess; US state rainy-day fund caps and the excess (Pew, Tax Policy Center and the California Senate table of rainy-day funds were returned; only Pew was read).

## 8. Data requests (files for the author to attach)
WebFetch accepts only URLs a search returned, and some PDFs and workbooks cannot be fetched. These are requests, not findings.

| Id | File | Needed for (rows) |
|---|---|---|
| A | France Stratégie 2019 report, pp. 265-266 (vie-publique PDF "requires JS") | France ISF receipts and the 2008-09 ratio (3.5, 4.2, 6.3) |
| B | Spanish Ministry of Finance Tables V.81 and V.82; Eurostat GDP | Spain quota, base, assets (3.6, 4.1, 6.3) |
| C | OECD Revenue Statistics 2023, Annex Tables 2.A.8 and 2.A.9 (or Tables 2.1 and 2.2): buoyancy by tax | the buoyancy numbers (3.9) |
| D | Norges Bank Paper 1/2024 Table 1 (mainland GDP); SSB table 10722 other series | 3.3, 3.4, and the SD vintage (3.1) |
| E | WID WP 2023/30, App. B Table 13 (p. 41) | Norway average taxable wealth (4.3) |
| F | Swiss FFA 2010, pp. 63-69; Dutch kst-36915-3 (answer Q45) | 3.7, 3.8, 4.14 |
| G | PBO "Corporate loss utilization", full PDF pp. 6-7; CBPP page on Kansas (USD 771m) | 4.16, 4.18, 1.14 |
| H | NIC tax information notes; Budget 2006 Table A3.1 and Budget 2009 Table A1.4 (Canada); HMRC costing page for the 2022 NIC reversal | 1.3, 1.6, 2.8 |
| I | Skatteutskottet SkU18 (2004/05); legislation.gov.au (2014 repeal); APFC History (1976 vote); Alaska AS 43.23.025 | 1.17, 1.18, 5.6, 2.9 |
| J | IMF CR 24/287; IMF SDN/18/04; OSFI CPP32; SSA 2026 Trustees Report II.B; GAO/HRD-88-55 App. IV; Alberta fiscal plan 2000; NZ Act 2001 ss. 43-44; Chilean Law 21.683 and the unit of "900 UF" | 5.11 to 5.19 |
| K | OECD Estonia 2010 and 2011 pages (p. 65 and the VAT passage); OBR VAT-gap table with the vintage that gives 10.3% and 7.9% | 1.8, 2.6, 4.25 |
| L | ONS NBS 2026 table (financial net worth GBP 4.3tn); *Measuring the Economy* ch. 10 fig. 10.6; Blue Book DG5H | 4.32, 4.35, 4.36 |
| M | Texas LBB brief 3181 date and whether the 10 percent cap is current law; Act 815 consolidated text for s. 23(3), (4) | section 7 |


## 9. Proposed `.bib` entries (not added)
Nothing is written to `literature/references.bib` or `internal.json`. Per `bib-conventions.md`, statutes and bills (NC G.S. 105-153.7, the NIC Act 2023, Finance Act 1999, Act 815, LFPRH art. 19, Prop. 2007/08:26) are cited in paper text and not added, and websites without stable authorship (APFC, OBR, SSB table, HMRC pages) are not added. The entries below are for sources that hold and that a paper would plausibly cite. A field I did not read is marked `CONFIRM`; none is guessed.

```bibtex
@article{AdvaniEtAl2025,
  author  = {Advani, Arun and Summers, Andy and Tarrant, Hannah},
  title   = {Measuring Top Wealth Shares in the {UK}},
  journal = {European Economic Review},
  year    = {2025},
  volume  = {178},
  pages   = {105076},
  doi     = {10.1016/j.euroecorev.2025.105076},
  note    = {Read 2026-11-29 from the held PDF (journal header, abstract, pp. 1, 2, 12). Top 1\% share 14.4 to 16.5\% in 2016--18 (income capitalisation; survey against National Accounts aggregates). The preferred Pareto-adjusted series is in Appendix F.3, not held.}
}

@article{PikettyZucman2014,
  author  = {Piketty, Thomas and Zucman, Gabriel},
  title   = {Capital is Back: Wealth--Income Ratios in Rich Countries, 1700--2010},
  journal = {Quarterly Journal of Economics},
  year    = {2014},
  volume  = {129},
  number  = {3},
  pages   = {1255--1310},
  doi     = {10.1093/qje/qju018},
  note    = {CONFIRM volume, number, pages and DOI: only the abstract was read (2026-11-29). Ratios of about 200--300\% (1970) to 400--600\% (2010) hold; the 600--700\% is for Europe in the eighteenth and nineteenth centuries, not the UK in 1870--1910. The $\beta = s/g$ illustration (300\% at $g = 3\%$, 600\% at $1.5\%$) is in the CEPR DP9588 abstract.}
}

@misc{Toze2025,
  author       = {Toze, Sariah},
  title        = {What Happens to Reserves When States Hit Rainy Day Fund Caps?},
  year         = {2025},
  howpublished = {The Pew Charitable Trusts},
  url          = {https://www.pew.org/en/research-and-analysis/articles/2025/05/06/what-happens-to-reserves-when-states-hit-rainy-day-fund-caps},
  note         = {Read 2026-11-29. The page text carries no date; the URL path gives 6 May 2025 (CONFIRM). About 40 states and D.C. cap their rainy-day funds; six direct the excess to tax relief.}
}

@misc{FDIC2024,
  author       = {{Federal Deposit Insurance Corporation}},
  title        = {Designated Reserve Ratio for 2025},
  year         = {2024},
  howpublished = {Board of Directors memorandum and resolution, 17 October 2024},
  url          = {https://www.fdic.gov/board/memorandum-notice-designated-reserve-ratio-2025-october-17-2024},
  note         = {CONFIRM the exact title (taken from the URL). DRR 2.0\% for 2025; statutory minimum 1.35\%; dividends possible above 1.5\%, at the Board's discretion.}
}

@misc{TexasLBB3181,
  author       = {{Legislative Budget Board}},
  title        = {Economic Stabilization Fund Cap},
  howpublished = {Texas Legislative Budget Board, Issue Brief 3181},
  year         = {CONFIRM},
  url          = {https://www.lbb.texas.gov/Documents/Publications/Issue_Briefs/3181_Economic_Stabilization_Fund_Cap.pdf},
  note         = {Read 2026-11-29 (no page numbers). Analyses a proposed change; CONFIRM whether the 10 percent cap and the interest rule are current law.}
}

@misc{KLRD2017,
  author       = {{Kansas Legislative Research Department}},
  title        = {Kansas Income Tax Reform 2012--2017},
  howpublished = {Memorandum},
  year         = {CONFIRM},
  note         = {Read 2026-11-29. Rate paths for 2012, 2013, 2015 and 2017 hold (rows 1.12, 1.13). The USD 771m recoup figure is not in it (row 1.14).}
}

@misc{PBO2023,
  author       = {{Parliamentary Budget Officer (Canada)}},
  title        = {Corporate Loss Utilization},
  howpublished = {Report},
  year         = {CONFIRM},
  note         = {Summary page read 2026-11-29: carryback refunds averaged USD 2.7bn a year over 2000--20 and USD 6.8bn in 2008 (rows 4.15, 4.17). The 7.2\% and 14.2\% figures were not found; the full PDF was not reachable (data request G). Key year is a placeholder.}
}
```

Existing entries that already cover cited sources: `OECD2018` (*The Role and Design of Net Wealth Taxes in the OECD*; rows 4.6 to 4.10 come from its chapter 4). Not proposed: the Norwegian white papers Meld. St. 7 and Meld. St. 1 (2025-26) (titles not read; their wording belongs in the text with the correct edition, row 5.8) and the ONS bulletins (titles and dates not recorded in the verdict rows).


## 10. Corrections list
Current value is the note's; the verified value is from the page. Nothing in the existing notes was changed.

| # | Note | Current | Verified | Row |
|---|---|---|---|---|
| 1 | OA-20261129-01, -02 | Kansas: the 2013 law recouped only USD 771m of USD 4.5bn (CBPP) | USD 4.5bn through FY2018 holds; no 771 found in what was read. The CBPP URL in the note is truncated (the title is "...Supply-Side Tax Cuts") | 1.14, 2.2 |
| 2 | OA-20261129-01 | "eleven episodes across eight jurisdictions" | the table has 12 rows; the count depends on how the UK and Sweden rows are counted, which is not defined | 1.19 |
| 3 | OA-20261129-01 | Japan MOF URL under /english/policy/tax_policy/ | the page returned is /english/tax_policy/tax_system/corporate/04_4.pdf | 1.9 |
| 4 | OA-20261129-01 | Estonia: the 2009 step "was suspended" (OECD p. 65) | delayed in 2008; the further cut to 18% abolished on 26 Nov 2009; 20% reached in 2015. OECD page not read | 1.8 |
| 5 | OA-20261129-01 | Kansas "pass-through exemption repealed" | KLRD does not use the phrase; the nearest provision is the 2012 nonwage business income subtraction | 1.13 |
| 6 | OA-20261129-01 | NC trigger | add: the 2025 bill H459 would change it (status not checked); OSBM (May 2026, snippet) projects the triggers to be met | 1.11 |
| 7 | OA-20261129-07 | Norway wealth-tax/GDP SD 0.026 | 0.025 from the printed shares (0.0252); sample SD stated nowhere; population SD would be 0.0219 | section 3 |
| 8 | OA-20261129-07 | Norway 2018 wealth-tax receipts | 15,997 in the current SSB table; older releases show 16,191, 16,169, 16,320: the SD depends on the vintage | 3.1 |
| 9 | OA-20261129-07 | -0.027 for the 2019-20 wealth-tax share change | -0.0278 at full precision (0.03 pp) | section 3 |
| 10 | OA-20261129-09 | PBO: 7.2% of CIT revenue; 2008 refund USD 4.4bn above 2007 and 14.2% of 2008 CIT | not found in the summary; the PDF was not read. USD 2.7bn and USD 6.8bn hold | 4.16, 4.18 |
| 11 | OA-20261129-09 | Norway discounts: other real estate 20-30% | primary 75% and shares 20% hold; farms 30% and commercial 80% of value seen; the 20-30% range not found | 4.12 |
| 12 | OA-20261129-09 | Spain average trading price in the last quarter | the OECD page gives "last quarter" as an averaging period in general practice, no Spain-specific sentence | 4.7 |
| 13 | 206r | OBR VAT gap 10.3% (2010-11) to 7.9% (2019-20) | OBR pages read give 14.0% (2005-06) to 5.4% (2021-22); the pair was not found (vintage) | 4.25 |
| 14 | 206r | income tax change -0.34 | -0.335 unrounded (difference of rounded means) | 4b |
| 15 | 174r-wealth-saving-evidence | private wealth about 600-700% of national income around 1870-1910 (UK) | the abstract says 600-700% for Europe in the eighteenth and nineteenth centuries | 4.29 |
| 16 | 174r-wealth-saving-evidence | multiplier 1.65 (1% a year over 50 years) | 1.6446: 1.64 to two decimals | 4.38, 6.2 |
| 17 | OA-20261127-01 to 03 | Norway "2.7% yields 3%" attributed to Meld. St. 1 (2026-27) | the wording is in Meld. St. 1 (2025-26) 3.1 | 5.8 |
| 18 | OA-20261127-02 | FDIC ratio fell to 1.30% in June 2020 | fell below 1.35% as of 30 June 2020; 1.28% at end-2024; 1.30% not found | 5.2 |
| 19 | OA-20261127-01 | Chile: a PRF "size condition" shown as 900 UF, unit unchecked | the Ministry FAQ prints "900 UF (inflation adjusted currency units)": deposits stop once the fund reaches it; the PRF is a stock-triggered redirect of the surplus to the ESSF | 5.13, section 7 |
| 20 | OA-20261127-01, decisions.md, STATUS.md | "no fund in the set holds a stock cap with an automatic sweep"; "relatively unusual" | holds only for the seven surveyed funds and only for an existing stock; rules that redirect inflows or interest once a cap is reached exist (US states, Ghana, Texas, Chile PRF) and Mexico's FEIP allows discretionary release. See the wording in section 7 | 7 |

Figures not to quote until read: every row marked `not read` (sections 1 to 5 and the data requests in section 8).

## Sources read and not read
**Read** (fetched, or page text returned by a search, on 2026-11-29 unless stated): HMRC CT statistics 2025 background and CTM01750; gov.uk and the NIC (Reduction in Rates) Act 2023; Irish Finance Act 1999 s. 71, the Dail debate of 23 March 1999 and Revenue TDM 02-02-02 (2015 version); Revenu Quebec, CRA and Finance Canada GST pages; Estonian Ministry slides (secondary copies), Baltic Times, Eurofound and Orbitax; Japan MOF 04_4.pdf; NC G.S. 105-153.7; KLRD memo; CBPP snippets; Prop. 2007/08:26 and SkU15; SSB table 10722 (copy); OECD *Net Wealth Taxes* chapters 1 (landing) and 4; Skatteetaten housing and discount pages; Belastingdienst, Meijburg and PwC (Box 3); PBO summary; Hansard 12 and 18 June 1979; OBR pages; Piketty-Zucman and CEPR abstracts; ONS NBS 2026 main points and the WAS bulletin of 24 January 2025; OSR news; FDIC memorandum and restoration pages; APFC pages; Meld. St. 7 and Meld. St. 1 (2025-26) extracts; Bank of Botswana guidelines mirror (2016 copy); IFSWF; Chile Ministry FAQ (contribution rules), Texas LBB brief 3181, Mexico LFPRH art. 19 (mley.mx copy), Ghana Act 815 and L.I. 2381 (petrocom.gov.gh copies), Pew (Toze 2025) in this block; Advani, Summers and Tarrant (2025) and Resolution Foundation *Before the Fall* from the repo; repo CSVs and scripts for the 206r and 174r tables.

**Not read** (data requests A to M in section 8): the primary France, Spain, Swiss, Dutch and Norges Bank tables; OECD Revenue Statistics buoyancy tables; WID WP 2023/30 tables; PBO and CBPP full texts; costing tables (UK NIC, Canada budgets); Sweden SkU18; Australia; Alaska 1976 and AS 43.23.025; IMF, OSFI, SSA, GAO, Alberta and NZ sources; Ghana PIAC report (press only); ONS tables behind rows 4.32, 4.35 and 4.36. A fetch failure (Ghana newsghana page, the CBPP page) is a tool limit, not a finding.
