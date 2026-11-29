# 101r: parameter map, evidence side A (income, saving, consumption, returns and pension flows)

Accessed 2026-11-21. Brief `docs/briefs/101r-parameter-map-flows-and-returns.md`; hypothesis `docs/hypotheses/empirical-household-flow-parameter-map.md`. Nothing here edits the register, the pack, the code or a manifest. Companions: 102r (stocks, bands, stages, transitions, debt), 103r (assembly and rulings). Tables: `docs/research/data/101r/flows_crosswalk.csv` (12 sources) and `flows_register.csv` (36 rows).

## Answer in brief
- **The household flows are well measured in aggregate and not at all by wealth band.** Every income, transfer, tax, consumption, saving, pension and property-income row has an ONS or HMRC aggregate. None has a wealth-band or life-stage cut in the held files. Nothing is chosen for a cell; band-level saving, consumption and retained yield are unset or a labelled scenario.
- **The 097r saving identity holds to the pound in all 28 years (1998 to 2025).** B.6g + D.8 - P.31 = B.8g exactly; the published ratio is reproduced to 0.05pp. In 2024 the ratio is 9.5%: 4.6pp pension accrual (D.8) and 4.9pp non-pension, about 48% pension.
- **Pension is a named-basis problem, not a rate problem.** The only pension flow with a clean series is D.8 on the ONS national-accounts net-equity basis. Contributions are mixed with National Insurance, benefits with other insurance, and the pension asset stock (AF.6) is not held, so no pension return can be derived. The held B.103 for pensions and insurance swings by a few hundred billion pounds a year with discount rates (a valuation change, not a return). Pension return stays unset.
- **The JST split is reproduced and its limits are plain.** Real cash yield 4.034%, holding gain 0.708%, total 4.742% (arithmetic, 1896 to 2019, matches 100r to 0.0004pp). The yield is stable (sd 1.0pp) and the gain is not (sd 8.0pp). The gain averages -1.2% in 1947 to 1979 and 3.1% in 1980 to 2019, so a gain range must come from the period spread, not one mean.
- **Aggregate saving is small against wealth.** Gross of depreciation, B.8g is 0.7% to 2.3% of opening net worth (median 1.3%; 1.7% in 2024). Non-pension saving is -0.5% to 1.9% (median 0.2%). This is a constraint on any band saving rule, not a parameter.
- **The existing saving rows are foreign or composition-based.** I-W3a and I-W3b are Norwegian; I-W3b includes unrealised gains and is not a saving rate in the household-account sense. I-W3c and I-W3d agree with the Resolution Foundation passive shares (BF-02, AB-01) and are validation moments. I-W1c is a composition-implied gap.

## 1. Source crosswalk (flows)
Full table in `flows_crosswalk.csv`. Summary:

| Id | Source | Used for | Held file checked? |
|---|---|---|---|
| X-01 | ONS UKEA household S.14, 1997 to 2025 | income, taxes, consumption, saving, D.8, revaluations | identities pass (392 checks), not re-fetched |
| X-02 | ONS quarterly sector accounts HH_1 to HH_3, HH_Alt | ratio split JS8S/JS97, cash-basis CSJ8 | CSV from the held workbook; split check passes |
| X-03, X-04 | ONS national balance sheet (net worth, dwellings, land, net financial assets) | opening net worth, net-worth constraint | E45V = AN.1 + AN.2 + BF.90 passes |
| X-05 | ONS P.31 file | consumption | equals X-01 |
| X-06 | HMRC Table 3.7, 2023-24 | property, interest, dividends by total income | column sums reproduce totals within 1.5% |
| X-07 | HMRC rental, CGT, IHT ODS and HTML extracts | context only | ODS not parsed |
| X-08 | NMG variable inventory | variable names for cash saving and debt service | names and labels only |
| X-09 | 100r JST decomposition | cash yield and holding gain | reproduced |
| X-10 to X-12 | Bozio 2013 note, 099r moments, inputs.md rows | saving by income, validation moments, row audit | source PDFs not held here |

Two checks are not done: the ONS and HMRC sites were not re-fetched (the workspace blocks them), and whether the published saving ratio covers households only or households with NPISH was not verified (the held files label it S.14; balance-sheet B.102 and B.103 carry S.14+S.15).

## 2. Register
36 rows in `flows_register.csv`: 14 observed (aggregate), 10 derived, 8 proxy, 2 scenario, 2 unset. Proposed rulings: 10 ready for implementation, 12 implement with a scenario range, 8 remain unset, 6 further data required. Unset rows carry no number. Groups: income, transfers and taxes (F-01 to F-05); consumption and saving (F-06 to F-09); pension (F-10 to F-13, F-35); property income and returns (F-14 to F-20); revaluation and constraints (F-21 to F-24); legacy I-D14c (F-25); existing-row audit (F-26 to F-32); saving by income and surveys (F-33, F-34, F-36).

## 3. Conventions applied
- **No double counting.** Saving S is B.8g (cash income less consumption, plus D.8). The holding gain is credited once: either `W(1+g_h) + S` with g_h the gain only, or total return with `S - yW`. The JST split (F-17, F-18) is built for the first form.
- **Pension.** D.8 counts as saving. Every pension row names its basis (F-35): ONS net equity (D.8, AF.6), WAS Round 8 SCAPE-method DB wealth (the pack base) and the Resolution Foundation basis (excludes DB pensions; validation only, never mixed). The conversion between the first two is not quantified here (DR-01).
- **Imputed rent** is in B.2g, not D.45 (F-02, F-16). D.45 is rent on land (GBP 45m in 2024).
- **Pension income attribution.** D.442 equals D.614 in every year (paid out and paid back), so it is excluded from retained property income (F-14).
- **Real versus nominal.** Loans are valued at par in B.103, so the inflation erosion of liabilities (F-21) is a derived real-terms term, not a recorded flow.
- **Gross of depreciation.** No household capital consumption series is held, so every saving over wealth ratio is an upper bound for net saving.

## 4. Flow-side constraints (2024 unless stated)
| Constraint | Result | Reading |
|---|---|---|
| B.6g + D.8 - P.31 = B.8g | 1,801,414 + 86,949 - 1,708,930 = 179,433 GBP m; zero difference in all 28 years | holds |
| Ratio B.8g / (B.6g + D.8) | 9.50% against 9.5 published; max difference 0.049pp | rounding |
| JS97 + JS8S = ratio | 4.6 + 4.8 = 9.4 against 9.5; up to 0.1pp in 12 years | rounding of three terms at 1dp |
| UKEA against QSA ratio and B.6g | identical ratios; B.6g up to GBP 1m apart | vintage; not spliced |
| D.1 + B.2g + B.3g + D.4 received - D.4 paid = B.5g | exact | holds |
| D.442 = D.614 | exact | holds |
| Net-worth constraint dNW = B.101g + B.102 + B.103 + O | dNW +137.1bn; B.101g +178.4bn, B.102 +29.4bn, B.103 -168.1bn; O +97.4bn (2023: -298.2bn; 2025: -59.4bn) | O holds capital consumption, non-financial (mostly housing) revaluation, the S.14 against S.14+S.15 mismatch and discrepancy; reported, not absorbed into S |
| Financial leg dNFA = B.9N + B.102 + B.103 + O_fin | dNFA -73.6bn; O_fin -10.8bn (0.3% of net financial assets; 2025: +15.4bn) | definitional (sector coverage) and measurement |
| Real erosion of liabilities | GBP 61bn, 0.6% of opening net worth (2023: GBP 139bn, 1.3%) | a real term, not in B.103 |
| Saving over opening net worth | B.8g 1.7%; non-pension 0.9%; D.8 0.8% | 093r used a different denominator (end-year S.14+S.15) and gives 1.6% |
| HMRC 3.7 against ONS | bank interest 0.19 and dividends 0.52 of ONS D.41 and D.42 | coverage: taxpayers, taxable income, tax year |
| Housing yield | ONS B.2g / opening dwellings plus land 4.66% against JST 3.00% (1998 to 2019) | definitions differ (gross against net; non-dwelling surplus); not spliced |

The cash-basis ratio (CSJ8, 7.4% in 2024) differs from the 9.5% ratio by definition: it leaves out the pension net-equity adjustment and uses cash contributions and benefits. It is reported beside the ratio and never averaged with it.

## 5. Audit of existing rows (no register edits)
| Row | What it is | Does the source support the definition and population? | Classification the evidence gives |
|---|---|---|---|
| I-W3a, net active saving 6 to 8% by wealth | Norway 2005 to 2015, read from a figure | Foreign; income concept and saving definition differ from the UK ratio (UK non-pension ratio 2024: 4.9pp of B.6g + D.8); PDF not held | Proxy (foreign), context only |
| I-W3b, top-1% gross saving 35% | Norway; includes unrealised gains | The rate mixes S and CG, so it is not comparable with a household saving ratio or with F-08 | Proxy (foreign, different definition); not usable as saving |
| I-W3c, net saving share of financial wealth change 7 to 24% | GB financial wealth, Bangham and Leslie 2020; consistent with AB-01 (passive 76 to 93%) | Supports the aggregate, not a band; financial wealth only | Proxy, validation only |
| I-W3d, active saving about 40% of total gain | GB two-year window; BF-02 gives 40% active in the same period | RF basis excludes DB pensions; pandemic saving | Proxy, validation only |
| I-W1c, return gap 1.8 to 2.0 pp | Composition-implied, financial wealth, 2016 to 2018 | Direction agrees with AB-05 (zero-return share 71% falling to 17% across deciles); gap is composition, not observed returns | Proxy for validation; judgement flag fits |
| I-D14c, 3.5% | v2 framing value | Not UK evidence (093r) | Scenario, legacy comparator only |
| I-D1a, I-D1a2 | JST arithmetic and geometric means | Arithmetic reproduced (4.742 against 4.74); geometric does not split | Supported; split rows are arithmetic only |

Disagreement to report: I-W3b is registered as a saving rate with other saving rows. Its definition includes holding gains, so it belongs with CG plus S, not S.

## 6. Data requests (flows side; append to the 103r unresolved list)
| Id | Request (exact table or series) | Informs | If absent |
|---|---|---|---|
| DR-01 | ONS pension entitlements AF.6 stock for S.14 by year, and WAS pension wealth totals reconciled to it | F-10, F-12, F-35 | pension return stays unset; D.8 accrual on a scenario range |
| DR-02 | Split of D.611 and D.613 into pension and National Insurance (UKEA supplementary or pension schemes tables) | F-11 | aggregate D.8 only |
| DR-03 | D.622 by scheme type; pension benefits by age group or retired status (FRS, PFR) | F-13 | decumulation unset by stage |
| DR-04 | Household capital consumption (K.1) and a split of B.2g into dwelling services and other | F-16, F-24, net saving | gross saving as an upper bound |
| DR-05 | Non-financial revaluation (B.103 non-financial, S.14) from the national balance sheet revaluation account | F-22, F-23 | O reported as a residual |
| DR-06 | NMG 2011 to 2026 workbook values and the wave coverage of be2afree_c, soa1, qbe02, be08free_c, be07free_c | F-36 | no survey saving moment |
| DR-07 | UK saving and consumption by wealth band: a WAS custom tabulation or WAS-LCF link | F-06, F-08, F-33 | cells on a labelled scenario or unset |
| DR-08 | Investment income (interest, dividends, rent) by wealth band; HMRC 3.7 is by total income only | F-14, F-15 | retained yield by band unset |
| DR-09 | The Fagereng et al. and Bangham and Leslie 2020 PDFs for page checks of I-W3a to I-W3d and I-W1c | section 5 | audit rests on the register text and 099r |
| DR-10 | A UK JST release past 2019 or a 2020 to 2025 split from another source (I-D1e) | F-17 to F-20 | the split ends 2019 |

## 7. Reproduction and checks
- `derive_ons_flows.py`: 392 identity and tolerance checks, 0 hard failures; outputs `derived_ons_flows.csv`, `derived_ons_checks.csv`.
- `derive_jst_split.py`: six headline means within 0.0006pp of 100r, additivity within 1e-7; output `jst_split_stats.csv`.
- `derive_hmrc_37.py`: column sums within 1.5% of the printed totals; outputs `hmrc_37_income_composition.csv`, `hmrc_37_coverage_vs_ons.csv`.
- `build_flows_tables.py`: builds the register and crosswalk from the outputs above; numeric cells are read, not typed.
- Run each from the repository root with `python -I docs/research/data/101r/<script>.py`.

## Open questions
1. Does the published ONS saving ratio include NPISH? The held files say S.14; the balance-sheet revaluation series are S.14+S.15.
2. Is the ONS net-equity pension basis close enough to the WAS SCAPE basis to carry D.8 as the pension accrual of the pack base? Not quantified (DR-01).
3. Should the holding-gain scenario range come from the period spread (-1.2% to 3.1% by period)? That is a 103r choice; this note only reports the spread.
