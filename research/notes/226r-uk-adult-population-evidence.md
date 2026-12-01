<!-- Ingested by the guru on 2026-12-02 from branch inbox/openai (commit 26c08c0, note OA-20261202-01); the text below is the note as written. -->
---
id: OA-20261202-01
type: web-research
question: What do the latest UK population projections and available wealth evidence imply for the model's fixed-adult-population assumption?
in-reply-to: 226r
supersedes: none
repo-commit: 95c3aef
sources: ONS National population projections: 2024-based (2026-04-28, read 2026-12-02, https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/bulletins/nationalpopulationprojections/2024based); ONS variant projections methodology (2026-04-28, read 2026-12-02, https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/methodologies/nationalpopulationprojectionsvariantprojections2024based); ONS migration assumptions (2026-04-28, read 2026-12-02, https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/methodologies/nationalpopulationprojectionsmigrationassumptions2024based); ONS 2024-based long-format dataset (2026-05-21, read 2026-12-02, https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/adhocs/34362024basednationalpopulationprojectionslongformatdataset); ONS individual wealth by characteristic, GB April 2018 to March 2020 (2022-01-07, read 2026-12-02, https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/distributionofindividualtotalwealthbycharacteristicingreatbritain/april2018tomarch2020); Migration Observatory, Migrants and Housing in the UK (2026-11-27, read 2026-12-02, https://migrationobservatory.ox.ac.uk/resources/briefings/migrants-and-housing-in-the-uk/); repo paths listed in Sources below
verified: read-only
confidence: medium
status: new
---

## Answer

The fixed-population assumption is a material simplification for a long-horizon aggregate fiscal model, but its effect on WDT's per-adult ratios is not automatically material. The latest ONS principal projection has UK total population rising from 69.281m in mid-2024 to 72.410m in mid-2049 (+4.5%), peaking at 72.5m in mid-2054 and declining thereafter. Migration variants are wider: by mid-2049, 68.8m under low migration and 78.9m under high migration. These are total-population projections, not adult-only counts. The more important issue is composition: the pensionable-age population grows much faster than the total, while net migration is the only source of projected population growth because deaths exceed births. Whether this changes the 217c boundary depends on how the model handles age, death flows and entrants' initial wealth, not on population growth alone.

The evidence does not justify assuming new migrants enter with zero wealth. It does support testing a low-wealth entrant bound: recent migrants have much lower home-ownership rates than the UK-born, but ONS's individual-wealth analysis found the UK-born/non-UK-born mean-wealth difference was not statistically significant after controlling for other factors. Housing tenure is not total net wealth.

## 1. Population projections: latest ONS vintage

The current official release is the 2024-based National Population Projections, published 28 April 2026. ONS says projections are conditional illustrations, not forecasts; migration, fertility and mortality assumptions can change, and the 100-year horizon is particularly uncertain. The long-format dataset provides single-year age, sex, country and year, with births, deaths and migration components. It covers the 2024-based projections to 2124.

### Total population (UK)

All figures below are reported by ONS, in millions of people.

| Date | Principal | Low migration | High migration | Zero net migration |
|---|---:|---:|---:|---:|
| Mid-2024 | 69.281 | base | base | base |
| Mid-2034 | 71.014 | not read | not read | not read |
| Mid-2049 | 72.410 | 68.8 | 78.9 | 65.5 |
| Mid-2054 | 72.5 peak | not read | not read | not read |
| Mid-2074 / mid-2124 | not extracted | not extracted | not extracted | not extracted |

The principal projection is +3.1m (+4.5%) from mid-2024 to mid-2049. The low-migration variant is -0.5m (-0.7%) over the same period; high migration is +9.6m (+13.9%); zero net migration is -3.8m (-5.5%). These are reported ONS Table 2 values. The ONS bulletin says the principal population reaches 71.0m in 2034 and peaks at 72.5m in 2054. It does not publish an equivalent headline table to 2074 or 2124 in the bulletin; those values require extraction from the machine-readable files.

The long-term net international migration assumptions from mid-2027 are reported as 105,000 (low), 230,000 (principal), and 455,000 (high) a year. The principal completed-family-size assumption is 1.42 children per woman by mid-2049; the low/high fertility variants are 1.22 and 1.62. The principal long-term mortality improvement assumption is 1.1% a year for ages 0 to 90 from 2049; the low and high life-expectancy variants use 0.5% and 1.9%. These are scenario assumptions, not confidence intervals or hard bounds.

Between mid-2024 and mid-2034, ONS projects 6.396m births and 6.846m deaths (natural change -0.450m), 7.278m long-term immigrants and 5.096m emigrants (net international migration +2.182m). Deaths are projected to exceed births from mid-2026. Over the first 25 years, deaths are expected to exceed births by 2.5m and net migration contributes 5.6m. The demographic growth story is therefore not a larger natural-born population: it is net migration offsetting natural decrease.

### Adult population and age structure

The brief asks for 16+ and 18+ adults, plus the 65+ and 80+ shares. The ONS long-format file contains single-year ages and can supply all four directly. I did not extract the 192.5 MB long-format file in this read-only session, so I do not report a fabricated 18+ or 80+ series.

There is already useful repository-derived Great Britain evidence. research/tables/102r-parameter-map-stocks-and-cells/demography_age_bands.csv gives 2024 age bands from the ONS principal population data:

| Age | GB population, 2024 |
|---|---:|
| 16-24 | 7,253,358 |
| 25-34 | 9,106,377 |
| 35-44 | 9,045,962 |
| 45-54 | 8,270,516 |
| 55-64 | 8,653,455 |
| 65-74 | 6,483,911 |
| 75-84 | 4,621,411 |
| 85-100 | 1,697,387 |

Summing the bands gives 55,132,377 people aged 16 to 100 in Great Britain in 2024 (derived). It excludes ages 101+ and is not an exact all-adult 16+ total. The 65-100 bands sum to 12,802,709 (derived), likewise excluding ages 101+. The 75-84 band cannot be split into 75-79 and 80-84 from this grouped output, so an 80+ total cannot be calculated from this table. The ONS national bulletin separately reports 1.75m people aged 85+ in the UK in mid-2024 (2.5% of the total), projected to 3.6m (4.9%) by mid-2049. That is a useful old-age marker but is not an 80+ count.

ONS's statutory pensionable-age series is not the same as a fixed 65+ group: State Pension age is being phased up to 67. ONS reports the pensionable-age population rising from 12.4m in mid-2024 to 14.2m in mid-2034 (+14.6%), then 15.3m by mid-2049 (+23.7%). The old-age dependency ratio (pensionable-age people per 1,000 working-age people) rises from 280 in 2024 to 310 in 2034 and 329 in 2049. These are reported ONS values. Do not label them 65+.

The repository's 2024-based GB age bands are more directly relevant to the wealth survey's GB scope. The 098r extraction note records that the underlying ONS population workbook has single-year age and sex projections from 2024 to 2074 (the workbook itself runs to 2124). It also records qx by single year of age for 16-100. Thus the raw material for a proper 16+, 18+, 65+ and 80+ series is already held in the repository; the remaining task is a targeted extraction, not a new data request.

## 2. Migrants' wealth: what can and cannot be said

### Total wealth

ONS's individual wealth bulletin for Great Britain, April 2018 to March 2020, states that average wealth was higher among UK-born respondents than among respondents born outside the UK, but this association was not statistically significant when controlling for other factors. This is the closest direct official comparison of total individual wealth by birthplace found in this search. It is not a study of the wealth of people in their first years after arrival, and it predates the 2022-2025 migration surge.

This result rules out a confident claim that all foreign-born adults are poorer once other characteristics are controlled. It does not prove equal wealth at arrival, nor does it rule out differences by duration, origin, age, visa type or wealth percentile. The ONS survey cannot fully capture respondents' socioeconomic background.

### Housing and duration since arrival

The Migration Observatory's 27 November 2026 briefing, primarily using Census 2021, reports:
- 43% of non-UK-born residents in England and Wales owned their home, against 67% of UK-born residents (reported).
- Only 17% of foreign-born people who had arrived in the previous five years owned their home, against 68% of those who had arrived at least 20 years earlier (reported).
- In its 2024-25 UK Household Longitudinal Study analysis, foreign-born adults spent a broadly similar share of net income on rent as UK-born adults (reported, broad comparison).

This is evidence of a tenure and duration gradient, not a total-wealth distribution. It suggests that a recent-arrival cohort may have less UK property wealth, but does not measure financial assets, overseas property, business ownership, pension rights or debts. The Observatory also notes that wealthy foreign citizens own a considerable share of London's high-end property market, while evidence about the top end is limited. The recent-arrival group is not homogeneous.

### What the existing WAS work already provides

The repository's 098r work extracted ONS WAS Round 8 Tables 2.11 and 2.13. For April 2020 to March 2022, Table 2.13 gives persons' economic activity by seven household wealth bands; Table 2.11 gives persons' age by those bands. The derived stage table in research/notes/098r-was-tables-and-population.md gives working, unemployed, inactive-not-retired and retired shares for five grouped wealth bands. For example, the retired share rises from 13.3% in D1-3 to 35.2% in D10; the inactive-not-retired share is 29.9% in D1-3. These are derived from rounded published percentages and weighted totals, not exact decile cells or household-level weights. The note warns that the GBP wealth-band groups do not match the model's decile bands exactly.

This matters because an ageing population is not simply a larger retired population uniformly distributed over wealth. The observed retirement share varies materially across wealth bands. But this table is a cross-sectional stock, not a transition hazard: it does not tell us how fast people retire, the wealth they bring when they enter a band, or how their assets change after arrival.

## 3. What this means for the model

### (a) Aggregate level versus per-adult level

The model's country pack holds real GDP per head (gdp_pc), and the kernel wiring spec says the model's growth is real GDP per head (1.57% a year arithmetic in the current context). The model reports money and flows per adult. Aggregate real GDP growth is not the same as per-adult growth: in multiplicative terms,

aggregate GDP growth = (1 + real GDP-per-head growth) × (1 + adult-population growth) - 1.

With adult population held fixed, the model's aggregate GDP path inherits only per-head growth. If every adult were identical and population changed uniformly, aggregate wealth, tax receipts, GDP and fund size in pounds would scale together; ratios such as tax/GDP and fund/GDP could be largely invariant. This is a conditional accounting argument, not a demonstrated result for the model. The exact cancellation may fail if the model's population weight, base wealth, household conversion, or fund mechanics do not scale consistently.

### (b) Age structure and death flows

The current kernel-wiring design explicitly says age and stage are not carried on a line; its cohort is a generation clock (G = 30), not an individual's age. The death step is stylised. Later decisions set the household arm to 10 death phases over the generation clock, while the legacy arm keeps six. This is not a cohort-component demographic model. ONS evidence of a rising older-age share therefore cannot simply be loaded into a current age variable: the present design does not have one.

The existing 102r demography tables provide age-specific population and period qx, and 098r provides the population projection and qx source files. They can support a later age-structured model or a diagnostic mapping, but a change in the age distribution of deaths is not a pure scalar population input. A test that claims to vary the model's death-age structure without changing how death is represented should explain its proxy carefully.

### (c) Migrants entering with little wealth

The model has no explicit migrant-entry flow or entrant wealth distribution in the design text reviewed. Uniformly adding adults while preserving the existing per-adult wealth distribution is not the same experiment as adding entrants with a different wealth distribution. The latter can alter average wealth per adult, the share above W_min, payer composition, saving, refunds and the fund's per-adult balance. The ONS evidence does not justify a single entrant-wealth value. At minimum, separate:
1. a zero-wealth entrant bound (explicitly a stress bound, not an evidence-based central assumption);
2. a low-but-positive entrant distribution informed by recent-migrant housing tenure, clearly labelled as a proxy because it omits financial and overseas wealth;
3. a no-differential-wealth case, consistent with the ONS adjusted mean result as a null comparator, not proof of equivalence.

### (d) Fund size in pounds per adult

If the fund is modelled in pounds per adult, uniform population growth does not change that per-adult quantity if the fund grows proportionally with aggregate GDP and the adult denominator. But a change in average wealth, payer share, refunds or tax receipts per adult can change it. The model's fixed population therefore does not mechanically invalidate the fund/GDP ratios; the composition and entry assumptions are the more material channels.

## 4. Implications for 227c

1. Uniform population growth: a useful invariance test. State the expected identity explicitly: if all adult-level stocks and flows scale by the same population factor, per-adult values and GDP shares should not move. The test should compare the maximum change in the 217c metrics and use a stated tolerance. A result above rounding would expose a population scaling dependency.
2. Ageing: the ONS principal projection shows pensionable-age population rising faster than total population, and the existing WAS data show stage shares differ by wealth band. But the current model has no actual age on its payer lines and uses stylised death phases. If the test cannot change age/death timing through existing inputs, mark it as needing a model change; do not relabel a death-phase count as an age structure.
3. Migrant dilution: test a no-differential-wealth null and a zero-wealth stress bound. An evidence-informed positive-wealth case needs a defensible translation from home-ownership differences to the full balance sheet; current public evidence does not supply that. Avoid describing zero wealth as the principal projection.
4. Report aggregate and per-adult results separately. A constant per-adult result can coexist with a changed aggregate tax yield or fund size. The brief's question concerns the 217c boundary, which is a ratio/outcome; show any aggregate changes alongside it rather than treating them as the same question.

## 5. What I could not check

- I did not extract the 192.5 MB ONS long-format dataset or the full single-year-age population workbook. Therefore no 18+, 80+, 50-year or 100-year adult series, nor age-specific migration entrant series, is reported here.
- I did not read the ONS 2024-based high- and low-migration variant machine-readable files beyond the published mid-2049 summary values.
- The direct wealth-by-birthplace ONS result is from April 2018 to March 2020. I did not find a recent official table of total net wealth by years since arrival or a wealth distribution for the 2022-2025 migrant cohorts.
- I did not verify the raw ONS workbook cells underlying the 102r derived age bands; I relied on the committed repository derivation and its note. I did not run the repository checker or any scripts.
- The current inbox/openai branch head is 3ed765b (1 December 2026 13:57 UTC), while the main commit read is 95c3aef (1 December 2026 22:09 UTC). Main has advanced since the branch snapshot; the note deliberately records the main commit read and is not a merge or a main-branch change.

## Suggested next step

Agent 4 should finish the exact 16+, 18+, 65+ and 80+ population series from the already-held single-year-age ONS workbook/CSV at mid-2024, mid-2049, mid-2074 and mid-2124 for principal and migration variants. For 227c, keep the uniform-growth case as a clean invariance check; treat ageing and migrant dilution as separate composition experiments, and explicitly stop any case that needs new age or migrant-entry mechanics rather than approximating it silently.

## Sources and evidence references

### Repository sources (main commit 95c3aef, read 2026-12-02)

- project/briefs/open/226r-uk-adult-population-evidence.md, Goal and Design: the adult-population question, required age bands and horizons.
- model-specs/country-pack.md, section 3.1: gdp_pc is real GDP per head.
- model-specs/kernel-wiring-design.md, section 1.1: line fields; says age, stage and cohort are not carried and the cohort is a generation clock; section 3.6: real GDP per head as model growth.
- model-specs/household-arm-paths.md, section "Per-path GDP growth": GDP path scales GDP index, W_min and household income; other items remain fixed.
- research/notes/098r-was-tables-and-population.md, section 9: WAS tables, age population and qx extraction, limitations, and stage-by-wealth-band results.
- research/notes/102r-parameter-map-stocks-and-cells.md, sections 2, 3 and 5: demographic sources, age-band tables, and stage weights by wealth band.
- research/tables/102r-parameter-map-stocks-and-cells/demography_age_bands.csv: 2024 GB age-band counts used above.
- project/decisions.md, 2026-12-02 population entry: current assumption and purpose of 226r/227c.

### External sources (all read 2026-12-02)

- ONS, National population projections: 2024-based, released 28 April 2026. Main tables 1-3, sections 2-6. https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/bulletins/nationalpopulationprojections/2024based
- ONS, National population projections, variant projections: 2024-based, released 28 April 2026. Table 2: mid-2049 principal and variants. https://www.ons.gov.uk/peoplepopulationandcommunity/populationprojections/methodologies/nationalpopulationprojectionsvariantprojections2024based
- ONS, National population projections, migration assumptions: 2024-based, released 28 April 2026. Table 2: long-term migration assumptions. https://www.ons.gov.uk/peoplepopulationandcommunity/populationprojections/methodologies/nationalpopulationprojectionsmigrationassumptions2024based
- ONS, 2024-based national population projections long-format dataset, released 21 May 2026: age, sex, country, year, migration, births, deaths and population fields. https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationprojections/adhocs/34362024basednationalpopulationprojectionslongformatdataset
- ONS, Distribution of individual total wealth by characteristic in Great Britain, April 2018 to March 2020, released 7 January 2022, section "Where we come from". https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/distributionofindividualtotalwealthbycharacteristicingreatbritain/april2018tomarch2020
- Migration Observatory, Migrants and Housing in the UK, 27 November 2026. https://migrationobservatory.ox.ac.uk/resources/briefings/migrants-and-housing-in-the-uk/
