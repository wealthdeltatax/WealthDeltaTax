# 337r: income and liquid assets of the lowest wealth lines (D1 to D3)

Brief 337r, research note. Run `python3 -I research/scripts/337r_d1_d3.py` from the repo root (it reads `data/rates/totalwealthtables.xlsx` only and writes `research/tables/337r-d1-d3/d1_d3.json`). Workbook read 2026-12-08, WAS Round 8 (April 2020 to March 2022). Commit of the script: this branch. Nothing here changes a model file or a generated register file.

## Answer

Six rows are proposed for the register (below). Income is the 012r method carried down from D4 to D1 to D3 and gives **£25,500, £31,000 and £37,500 a household a year** (central); it is **not low**: D1 to D3 sit near the middle of the D4 to D10 range (£46,300 to £73,300) rather than far under it. The liquid-asset rows are net financial wealth from Table 2.2, which for D1 is **negative** (net debt, -£5,400 a household), for D2 £1,200 and for D3 £4,200. The pack's 0% net financial share for the D1-3 band is the sum of a large negative D1 and two small positive deciles; it hides the D1 debt.

One source disagrees with the income method by a wide margin (Resolution Foundation: about 70% of the bottom wealth decile come from families in the bottom five income deciles; the method gives 94%). The high bound of each income row is set from that disagreement, so it is far above the usual 20%.

## Proposed rows (register format, twelve cells)

The rows are **not** entered in `model-specs/inputs.md` as `I-` rows: a new row changes the generated `data/input-register/inputs.json`, the page cards, the fixture and the tripwire hash (`session-rules.md`, generated-file checklists). That ripple is stage 1 of 319c with the `base.py` change (brief 337r, Touches). `inputs.md` carries a pointer to this note.

| ID | Input | Unit | Low | Central | High | How the range was set | Source | Licence and access | Coverage | In repo | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| I-D9i | Mean gross household income, wealth D1 (lowest decile, below about £17,100) | £ per year, FYE 2024 level | 20,400 | 25,500 | 41,600 | **(J)** Low: central less 20%, as I-D9a. High: the central pulled toward independence (all-household mean £55,000) until 70% of D1 lie in the bottom five income deciles, the share the Resolution Foundation reports; the second source and the method disagree by 24 points, and this is the income that agrees with it. Central is the 012r method, so it ties to I-D9a to d | Derived from ONS WAS Round 8 Table 2.6 by the 012r method, extended (`research/scripts/337r_d1_d3.py`); income decile means as 012r (anchored to ONS FYE 2024) | OGL v3, redistributable | GB wealth 2020-22, UK income FYE 2024. Outside UK: none | Table 2.6 in `data/rates/totalwealthtables.xlsx` | low: derived, shape interpolated, and the second source says higher |
| I-D9j | Same, wealth D2 (about £17,100 to £45,800) | £ per year | 24,800 | 31,000 | 44,100 | **(J)** As I-D9i (the same shrink, 42% above central) | As I-D9i | As I-D9i | As I-D9i | As I-D9i | low: as I-D9i |
| I-D9k | Same, wealth D3 (about £45,800 to £104,300) | £ per year | 30,000 | 37,500 | 47,100 | **(J)** As I-D9i (25% above central) | As I-D9i | As I-D9i | As I-D9i | As I-D9i | low: as I-D9i |
| I-D9l | Net financial wealth as share of total wealth, wealth D1 (net debt; liquid assets cannot be read from it) | % of total wealth | -132.0 | -104.9 | -93.4 | Rounds 6, 7, 8 (2016-18, 2018-20, 2020-22): -132.0, -93.4, -104.9; central is Round 8. About -£5,400 per household (Round 8: -£14,581m over 2.703m households). Total wealth of the decile is £13,897m, so the share is below -100%: a line's net financial wealth is the share times its wealth, which is the same pound figure | ONS 2025, Table 2.2 | OGL v3, redistributable | GB, three waves. Outside UK: none | `data/rates/totalwealthtables.xlsx` Table 2.2 | low: observed, but net financial wealth is not liquid wealth, and a negative value is not a liquid balance |
| I-D9m | Same, wealth D2 | % of total wealth | 0.5 | 4.2 | 4.2 | Rounds 6, 7, 8: 0.5, 1.5, 4.2. About £1,200 per household in Round 8 (£127 in Round 6): a steep rise that the pension valuation break and the pandemic may share | As I-D9l | As I-D9l | As I-D9l | As I-D9l | low: as I-D9l, and unstable across rounds |
| I-D9n | Same, wealth D3 | % of total wealth | 4.1 | 5.8 | 5.8 | Rounds 6, 7, 8: 4.1, 4.9, 5.8. About £4,200 per household in Round 8 | As I-D9l | As I-D9l | As I-D9l | As I-D9l | medium: as I-D9e |

Per adult (the brief's unit), dividing by the register's 1.93 adults a household (I-D4h) as `base.py` does: income £13,200, £16,000, £19,400 (low £10,600, £12,800, £15,600; high £21,500, £22,800, £24,400); net financial wealth -£2,800, £600, £2,200. The 1.93 is too high for D1 to D3, which have more single-adult households (below), so per-adult income is understated there.

## Method

1. **Decile bounds.** The Table 2.5 national CDF of 012r (`wmin_share.py`, copied into the script): D1 below £17,124, D2 to £45,796, D3 to £104,307. The ONS bulletin's "least wealthy 10% had £16,500 or less" (as OpenAI note 16 reports it; I did not re-read the bulletin) is 4% below the interpolated bound.
2. **Income by wealth decile.** Table 2.6 round 8 gives the wealth quartiles of each net equivalised income decile. 012r fitted a lognormal to each, took the share of each wealth decile's households that fall in each income decile, and weighted the income decile means (central £16,000 to £155,000, anchored to ONS FYE 2024). The script reads the quartiles from the workbook, **reproduces 012r's D4 to D10 central to the pound** (46,255; 54,256; 60,568; 65,508; 69,652; 73,345; 71,413) and applies the same steps to D1 to D3. The 012r steep and flat income-shape variants move D1 to D3 by under 1.2%, so they set no range.
3. **Share of each wealth decile in each income decile** (income deciles 1 to 10): D1 26%, 26%, 20%, 13%, 9%, 5%, 1%, 0, 0, 0; D2 16%, 18%, 19%, 17%, 13%, 11%, 4%, 1%, 0.5%, 0.1%; D3 12%, 14%, 15%, 15%, 13%, 13%, 9%, 5%, 3%, 1%. D1 holds 94% in income deciles 1 to 5, D2 83%, D3 69%.
4. **Liquid assets.** Net financial wealth by total-wealth decile from Table 2.2 (aggregate net financial wealth over the weighted households), Rounds 6, 7, 8. Round 8 components (£m, total, property, net financial, physical, pension): D1 13,897; -656; -14,581; 23,550; 5,584. D2 78,424; 687; 3,305; 52,963; 21,469. D3 195,622; 23,424; 11,285; 77,760; 83,155.

## Cross-checks

| check | this method | other | result |
|---|---|---|---|
| Add-up: the ten deciles' mean income against the all-household anchor | £53,494 central, £51,615 low, £57,370 high | £55,000 (012r's decile set; ONS FYE 2024 all-household £55,200) | central 2.7% under, high 4.3% over: the anchor sits between central and high |
| Rank correlation of wealth decile and income decile | 0.45 implied | 0.39, Resolution Foundation, age-adjusted, individuals (below) | agree, but the universes differ |
| Share of the bottom wealth decile in income deciles 1 to 5 | 94% (D1) | about 70% (Resolution Foundation, "Before the fall", Oct 2025, p.44 fn 51: RF analysis of WAS 2020-22, bottom wealth decile before age adjustment, families in the bottom five income deciles; individuals aged 25 to 54, benefit-unit wealth) | **disagree by 24 points.** The method over-concentrates D1 in the lowest income deciles, so its D1 income is probably low. At 70% the D1 income is £41,600 (+63%); the same shrink gives £44,100 (+42%) and £47,100 (+25%) for D2 and D3, and an implied rank correlation of 0.20, now below RF's 0.39. The universes differ (25 to 54, benefit units, income definition not stated in the footnote), so the second source cannot replace the central; it sets the high bound |
| Composition of the lowest two wealth bands, persons, Table 2.13 and 2.11 (under £20,000 and £20,000 to £85,000, together about 27% of households, the nearest bands to D1 to D3) | | | In employment 55.7% of these persons against 63.0% of all; unemployed 5.9% against 2.8%; sick or disabled 16.4% against 6.0%; looking after family 7.6% against 3.9%; retired 14.4% against 24.4%. Ages: under 16 24.1% against 18.6%; 25 to 34 19.1% against 13.6%; 65 and over 10.5% against 18.4%. Most are in work, so low wealth is not low income |
| Context only (OpenAI note 16, not re-read): IFS 31.8%, 30.1%, 31.8% of the lowest three income deciles could not manage a month without their main income | | | income-decile statistics, not wealth-decile: no comparison made |

## What D1 to D3 are

Young, working, renting or paying off debt, plus a sicker and more often unemployed minority: working-age adults and their children, few pensioners (above). D3 is not a debt group: £83bn of its £196bn is private pension wealth and £78bn physical wealth, with property £23bn and net financial £11bn. D1 has net debt in property and financial wealth (-£656m, -£14,581m) offset by £23,550m of physical wealth. The income of D1 to D3 is not assumed lower than D4: the method puts it 45% to 20% below D4's £46,300 at the central, and the second source says the gap is smaller.

## Breaks and limits

- **Round 8 against earlier rounds.** Collected April 2020 to March 2022, partly by telephone in the pandemic; a small number of income questions were removed (Table 2.6 note 5), and the income estimates do not include COVID support and reflect the value at interview, not usual pay. ONS says estimates carry increased uncertainty.
- **Pension valuation break** between Rounds 7 and 8 (Tables 2.2 and 2.6, dotted line, note 6). Total wealth includes private pension wealth, so which households fall in D2 and D3 depends on it (pensions are 27% of D2 and 43% of D3).
- **Reported, not verified by me:** ONS accreditation suspended from June 2025 for granular quality, and corrections to Rounds 7 and 8 in a 3 December 2026 dataset notice (OpenAI note 16; I did not read either).
- **Small samples.** Round 8 unweighted households in D1, D2, D3: 731, 770, 881 (of 15,130).
- **Lognormal on three quartiles** cannot show negative wealth, and D1 includes households with negative net wealth; the fit rests on the tail below the 25th percentile of each income decile (for income decile 1, £17,200).
- **Equivalised net to gross household.** Table 2.6 deciles are net equivalised, the income means are gross household; carried over from 012r.
- **Net financial wealth is not liquid assets** (OpenAI note 16): it nets student loans and other debt and includes ISAs, shares, bonds and informal savings. For D1 to D3 it is probably a good guide to the sign and rough size of cash less unsecured debt, since few of them hold ISAs or shares, but nothing here proves it.
- **Price year.** Income is at the FYE 2024 level; the net financial figures are Round 8 values (2020-22, not inflated), given as shares of that round's total wealth, the same basis as I-D9e to h.
- **Per adult.** One 1.93 adults a household for every line; D1 to D3 are smaller households.

## What could not be checked

- **Liquid assets as cash, current and savings accounts net of unsecured debt, by wealth decile.** The held tables give net financial wealth (Table 2.2) and, in `financialwealthtables.xlsx`, the incidence and amounts of financial assets for all households (Tables 5.1, 5.6, 5.9, 5.10, 5.12) and net financial wealth by income decile (Table 5.13), not by wealth decile and not by component. A component-level split needs the Round 8 microdata (UKDS 7215). The liquid rows are therefore the upper-side proxy of I-D9e to h, and for D1 not a liquid balance at all.
- **A joint distribution of income and wealth.** None is published (332r); the second source is one share and one rank correlation, in a different universe.
- **The ONS dataset "Household income, spending and wealth, Great Britain"** (April 2018 to March 2020; read only its page, 2026-12-08): the page lists no income by wealth decile, and I did not download its xlsx.
- **The Resolution Foundation PDF** was read through the fetch tool's summary of the first 100,000 of 136,760 characters, and footnote 51 only in part ("around 70 per cent of the bottom wealth decile (prior to adjusting for age)"); the PDF itself, its income definition and the age bands of the figure were not opened.
- Not re-read: the ONS bulletin, the FOI response, IFS and DWP pages (taken from OpenAI note 16).

## For 319c, stage 1 (the base change; not decided here)

The rows give the end below D3 an income and a liquid balance. The D1 net financial wealth is negative, so a payer line in D1 has negative "liquid assets" as the rows stand; whether the model floors it at zero, or reads a gross balance, is a design choice for the guru. The recommendation on the threshold is not research's.

## Sources

- ONS, Wealth and Assets Survey Round 8, Tables 2.2, 2.5, 2.6, 2.11, 2.13 (`data/rates/totalwealthtables.xlsx`), and Tables 5.1, 5.6, 5.9, 5.10, 5.12, 5.13 (`data/rates/financialwealthtables.xlsx`), read 2026-12-08.
- Resolution Foundation, [Before the fall: the distribution of household wealth in Britain](https://www.resolutionfoundation.org/app/uploads/2025/10/Before-the-fall.pdf), October 2025, p.44 fn 51 (read through a fetch summary, 2026-12-08).
- ONS, [Household income, spending and wealth, Great Britain](https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/datasets/householdincomespendingandwealthgreatbritain) (page only, 2026-12-08).
- Repo: `research/notes/012r-b1-derivations.md`, `research/notes/OA-20261208-16` (`archive/project/inbox/from-openai/OA-20261208-16-d1-d3-data-access-limit.md`), `model-specs/inputs.md` section D9.
