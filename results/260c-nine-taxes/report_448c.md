# 448c: the nine taxes one by one, and the corporation-tax incidence range

Agent 6, 2026-12-19. Full run 50489102601 (workflow `448c nine taxes`, tip 834723bd, `workflow_dispatch`; green, read; the artifact cannot be downloaded from the workspace, so the tables were decoded from the job log: `tables_448c.md` here is that decode, sha256 prefix d6db97cabea6a1de). Dry run 50487498884 green. Every number below is in `tables_448c.md` (section numbers in brackets). Files renamed after the run (see Deviations); the code is unchanged.

## The plain answer

1. **Corporation-tax incidence barely moves the nine-tax block.** Over the 18 cases besides A (a labelled range, none chosen), the block differs from case A (the 444c convention, gross income, a fallback) by -0.7 to +0.2 points at year 30 and 0.0 to +1.1 at year 100 (situation a, rho 1, cut 0). In b: -1.8 to +0.2 and -0.4 to +2.1. The largest gaps are the retired-part steady state (up to +3.0 a, +3.7 b, the capital-heavy case B) and the cut at 2,500 pounds (year 30: down to -3.2 a, -5.2 b, with foreign leakage f 0.4). [3]
2. **Who leads depends on the year.** At year 30 (only the six retired) the block gain is mostly stamp duties (Shapley 22.6 of 43.5 points, 52%), then business rates (10.1) and council tax (6.0); corporation tax is 4.0 (9%) and the three (income tax, NICs, VAT) 0.3 each. At year 100 the order is income tax 15.4, VAT 15.3, NICs 14.3, corporation tax 12.5 (14% of 86.6), council tax 10.9, business rates 9.7, stamp duties 8.5 (a, rho 1, cut 0). [4]
3. **The contributions do not add.** Leave-one-out values sum to 19.3 of 43.5 points at year 30 and 8.5 of 86.6 at year 100: most of the gain is interaction (the block is a threshold comparison). No single tax is decisive at year 100 (each leave-one-out at most 2.2 points at cut 0). When corporation tax's relief alone counts (the other eight taxes give none), the block is 12.2% at year 30 and 65.2% at year 100 (case A, a), far above corporation tax's Shapley share: a threshold comparison, so a tax's solo effect and its average marginal effect differ. [3]
4. **What this does not show.** The study measures the receipt pool, how a case allocates it, and the block. It does not establish who bears corporation tax, and it does not establish that corporation tax, or any tax, is the largest household burden. A Shapley value is a share of the block gain, not a burden.

## 1. The per-tax table [1]

Pounds a household a year by income decile, after the pack's one rescale factor 0.938. Taxes 1 to 8 and 10 (the pack's `household_incidence.csv` rows, an ONS-based incidence): published decile shares. **Corporation tax is the model's gross-income allocation, an existing convention labelled "fallback"; it is not an estimate and it is not the official method** (the ONS does not apportion corporation tax). IHT and CGT are payer taxes: zero for non-payers, so decile means show 0 and they get no incidence case.

| tax | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 | mean | share of the nine |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| iht | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0% |
| stamp_duties | 139 | 225 | 283 | 341 | 412 | 479 | 564 | 671 | 788 | 1,433 | 533 | 2.3% |
| cgt | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.0% |
| business_rates | 718 | 718 | 718 | 718 | 718 | 874 | 874 | 874 | 874 | 1,320 | 841 | 3.6% |
| council_tax | 1,156 | 1,156 | 1,156 | 1,156 | 1,156 | 1,284 | 1,284 | 1,284 | 1,284 | 1,704 | 1,262 | 5.5% |
| corporation_tax | 641 | 1,038 | 1,308 | 1,572 | 1,899 | 2,208 | 2,602 | 3,097 | 3,635 | 6,611 | 2,461 | 10.7% |
| income_tax | 1,449 | 1,248 | 2,128 | 2,982 | 4,046 | 4,875 | 6,509 | 8,503 | 11,879 | 40,151 | 8,377 | 36.3% |
| nics | 778 | 1,315 | 2,262 | 2,886 | 3,987 | 4,693 | 5,665 | 7,493 | 8,547 | 13,547 | 5,117 | 22.1% |
| vat | 2,948 | 2,952 | 4,095 | 3,476 | 3,756 | 4,230 | 4,302 | 5,494 | 5,896 | 7,991 | 4,514 | 19.5% |

## 2. The cases and their evidence status

No case is chosen. Each is one switch on the pool's distribution; the pool (2,461 pounds a household, 10.7% of the nine) is held, and only E reduces it. Ranges are kept apart and not added into one split. [2]

| case | what it is | evidence status |
|---|---|---|
| A | gross income | the model's convention, **fallback**; not data |
| B | capital-heavy, by wealth line (equity-like wealth proxy) | corner; 100% capital is the Harberger benchmark; the proxy is mine (A5) |
| B_f0.7, B_f0.4 (E) | B with the UK-household share f of the capital leg; the leaked part reaches no UK household | reference only: ONS, 58.8% of UK quoted shares held overseas (2024); unquoted unknown |
| C | labour-heavy, employee-NICs shape | corner; workers 30 to 70% (OECD 2017, international, not UK); proxy shape (A6) |
| C' | consumer-heavy, VAT shape | corner; consumers about half (US evidence), 64% German gas stations; proxy (A7) |
| D grid | workers L 0.3, 0.5, 0.7 with the remainder all K, half, all C | L from the OECD range; the split of the remainder is judgement |
| D_ADMshort, D_ADMlong | L 0.637 and 0.493, remainder half and half | direct wage channel, nine-country firm panel incl. the UK (standard errors 16 to 23 points); excludes price and capital effects |
| D_L0.5_half_f0.7, _f0.4 | D_L0.5_half with leakage | as E |

The capital proxy puts 24% of equity-like wealth on D10b and the Rich List (TUC: the richest 1% of households hold 39% of direct share wealth; printed beside, not used). Under the independent arm the capital leg is the same in every income decile, so B and E cannot show a high-wealth, low-income concentration (A14). The ONS-paired arm was not run.

## 3. The matrix (points of the adults' block; council level 8%, x 34, rho 1, cut 0 unless said) [3]

Case A block: situation a 46.8 (year 30), 90.4 (year 100), 93.0 (ss); situation b 42.9, 79.2, 88.3. Seed ranges for those are in `tables_448c.md`.

| case | a: change vs A, year 30 | year 100 | ss | year 30 cut 2,500 | b: year 30 | year 100 | ss | year 30 cut 2,500 |
|---|---|---|---|---|---|---|---|---|
| B | +0.2 | +1.1 | +3.0 | -2.6 | -0.3 | +2.1 | +3.7 | -4.9 |
| B_f0.7 | -0.2 | +0.6 | +2.0 | -2.9 | -1.1 | +0.9 | +2.0 | -5.1 |
| B_f0.4 | -0.7 | -0.0 | +0.7 | -3.2 | -1.8 | -0.4 | +0.2 | -5.2 |
| C | -0.0 | -0.1 | -0.2 | +0.1 | -0.1 | -0.3 | -0.2 | +0.1 |
| C' | +0.1 | +0.3 | +0.5 | -0.0 | +0.2 | +0.7 | +0.5 | -0.1 |
| D grid (9 cells) | -0.2 to +0.2 | 0.0 to +0.8 | 0.0 to +2.2 | -1.9 to 0.0 | -0.2 to +0.1 | +0.1 to +1.5 | +0.1 to +2.4 | -3.5 to -0.1 |
| D_ADMshort / long | +0.0 / +0.1 | +0.2 / +0.4 | +0.6 / +0.9 | -0.3 / -0.8 | -0.0 / -0.0 | +0.5 / +0.7 | +0.6 / +0.9 | -0.7 / -1.4 |

The block when corporation tax alone is retired (every case, situation a): year 30 10.5 to 12.3 (A 12.2), year 100 58.1 to 66.4 (A 65.2), ss 47.6 to 61.6 (A 60.5); situation b: 14.5 to 16.8, 28.1 to 36.0, 41.7 to 52.9. The cases that move it most are the capital-heavy ones with leakage; I did not test why.

Case A reproduces 444c to 8.9e-16 (series) and the year-30 and year-100 means (46.8, 90.4) sit inside 444c's 47% and 90%.

## 4. The decomposition [4, 5]

Two measures, never mixed. **Shapley** (exact over the 2^7 = 128 coalitions of the seven taxes with a household incidence; IHT and CGT are 0 by construction) is each tax's average marginal gain to the block over every order of retirement; the nine sum to v(all) - v(none) exactly. **Leave-one-out** is v(all) - v(all but k): what the block loses if only tax k keeps its relief out. The **interaction residual** is the total minus the sum of the leave-one-out values. Full 128 coalitions were run for A, B, C and C'; other cases have the four reads (none, all, corporation tax alone, all but corporation tax).

Case A, situation a, rho 1, cut 0 (Shapley | leave-one-out), points:

| year | stamp duties | business rates | council tax | corporation tax | income tax | NICs | VAT | total | sum LOO | residual |
|---|---|---|---|---|---|---|---|---|---|---|
| 30 | 22.6 | 10.1 | 6.0 | 4.0 | 0.3 | 0.3 | 0.3 | 43.5 | 19.3 | 24.2 |
| 30 LOO | 14.5 | 1.9 | 1.6 | 1.2 | 0.0 | 0.0 | 0.0 | | | |
| 100 | 8.5 | 9.7 | 10.9 | 12.5 | 15.4 | 14.3 | 15.3 | 86.6 | 8.5 | 78.2 |
| 100 LOO | 0.2 | 0.5 | 0.8 | 1.0 | 2.1 | 1.6 | 2.2 | | | |

Corporation tax's Shapley share of the block gain (cut 0, rho 1; a | b): year 30 9% | 14%, year 100 14% | 13%, ss 13% | 13%. At rho 0.4: year 100 17% | 18%. Cases B and C change these by at most 3 points of share. At cut 2,500 (a, rho 1) the corporation-tax Shapley is 1.8 of 4.0 at year 30 (45%), 11.1 of 82.4 at year 100 (13.5%) and 8.8 of 86.8 at ss (10%); its leave-one-out rises to 4.9 at year 100 (VAT 9.5, income tax 5.4).

Stamp duties' year-30 lead is a statement about which relief tips households into the block when only the six have retired. It is not a burden ranking.

## 5. The interpretation limit

The block measures whether relief outweighs the bill. A tax's Shapley value says how much of the move into the block its relief accounts for, given a case's allocation of the pool. It says nothing about who bears the tax. Corporation tax's economic incidence is unsettled (workers 30 to 70% on the OECD range, capital 100% in the Harberger benchmark, 25 to 55% for multinationals, consumers about half in US studies, a large foreign owner share); these are ranges from different geographies, horizons and denominators and are not added into one split. Official practice (ONS ETB, Treasury) does not apportion corporation tax or excludes what it cannot robustly pass through. The gross-income allocation is the model's convention, kept so that 444c is reproduced.

## 6. Predictions scored (`predictions.md`, written before any run)

Disclosure: a 20-path smoke was looked at once after the file was written (A24); it showed stamp duties leading year 30, which contradicts prediction 4, and no prediction was changed. Wrong calls are findings.

| # | Verdict | Read |
|---|---|---|
| 1 | right | 8.9e-16; 46.8 and 90.4 |
| 2 | right (by construction) | totals equal v(all) - v(none); IHT, CGT 0 |
| 3 | partly | income tax first, corporation tax fourth, the three the top three; VAT (15.3) edges NICs (14.3); corporation tax 14% of the total against 10.7% of the pounds |
| 4 | wrong | 9%, not 20 to 40%: stamp duties and business rates carry the year-30 gain |
| 5 | partly | year 30 a: 1.2 (predicted 8 to 20, wrong); year 100 a: 1.0 (0 to 4, right); year 100 b: 2.3 (0 to 8, right) |
| 6 | partly | year 100: 8.5 of 86.6 = 10% (under 40%, right); year 30: 19.3 of 43.5 = 44% (60 to 110%, wrong) |
| 7 | partly | share higher at cut 2,500 at year 30 (45% against 9%); lower at year 100 (13.5% against 14.4%) and ss |
| 8 | partly | the three's Shapley at year 100 fall 15% (45.0 to 38.2), not 25 to 60%; corporation tax's share rises (14% to 17%) |
| 9 | right | -0.0, -0.1 at years 30 and 100 (-0.6 at cut 2,500, year 100) |
| 10 | right | at most +0.5 at cut 0; +1.9 at cut 2,500, year 100 |
| 11 | wrong | year 30 a: +0.2 (predicted -2 to -10); year 100: +1.1 (-2 to +1, just outside) |
| 12 | not read | no block-by-wealth-line table was printed; B's pool per D10b household is 45,063 pounds against a bill above 115,000, which supports it but is not the block |
| 13 | partly | year 30: -0.7 (predicted -5 to -18, wrong); year 100: -0.0 (up to 5 below, right) |
| 14 | right | D grid year 100 0.0 to +0.8; year 30 -0.2 to +0.2 |
| 15 | wrong | B's year-100 effect in b is 1.9 times a's (+2.1 against +1.1); a sign differs at year 30 (B +0.2 a, -0.3 b) |
| 16 | wrong | seed ranges of the block level: a 45.9 to 48.4 (year 30), 88.8 to 92.6 (year 100); b year 100 77.5 to 81.0; 444c's under 1 point does not hold here. The case-minus-A differences are paired; their seed ranges are in the tables |
| 17 | right | test (conservation and exact loss of (1 - f) K) |

Six right, six partly, four wrong, one not read. The wrong ones share a cause: I expected corporation tax, half the six's pounds, to carry year 30; stamp duties and business rates carry it. I did not test why.

## 7. Assumptions to check later (`assumptions.md`, A1 to A24)

| # | Assumption | Enters | Evidence status | To check later by |
|---|---|---|---|---|
| A1 | Corporation tax falls on households **in proportion to gross income** (case A, the fallback) | the model's convention in both incidence methods | model convention, **not data** and not the official method (the ONS does not apportion corporation tax; the Treasury excludes it) | a UK corporation-tax incidence study by household group; HMRC-ONS linked data (the Advani, Hughson and Summers note says it is not yet possible) |
| A2 | The corporation-tax **pool is held in pounds** in every case (the 444c headline, after the pack's one rescale factor 0.938); a case moves only its distribution; only case E reduces it | cases B to D | judgement | a pool that varies with the case (a tax rise that changes profits) |
| A3 | The rescale factor 0.938 (the nine's receipts to the pack's household bill) is **held fixed** at case A's value in every case | all | inherited from 354c | the decile-level disagreement the note on the factor names (354c) |
| A4 | **Three legs** (workers L, capital K, consumers C), shares summing to one, so no burden counts twice; each leg has one distribution | D, and the corners B, C, C' | structure, judgement | a UK study with an economy-wide three-way split (none was found, OA-22) |
| A5 | **Capital leg by wealth line**, in proportion to each line's equity-like wealth: non-pension net financial wealth plus pension wealth, each floored at 0, times the line's wealth per adult and adults a household; D10a, D10b and the Rich List take the D10 mix | B, D, E | proxy. Property and business wealth are excluded; the survey misses business wealth (the pack's own note); the composition is a decile mean, not a household's; pensions are counted as equity although a pension fund holds bonds and overseas shares | the ONS direct-share and pension tables by wealth (the 39% of the richest 1% is printed beside as a check only); a look-through of pooled funds |
| A6 | **Workers' leg follows employee-NICs decile shares** (the published ONS rows) as the earnings profile | C, D | proxy. NICs include employers' NICs whose own incidence is an assumption; the shape is close to gross income (D10 26.5% against 26.9%), so C is almost A | an earnings-by-decile table; wage-loss profiles (German evidence: larger for low-skilled, young and female workers; not a UK distribution) |
| A7 | **Consumers' leg follows VAT decile shares** (expenditure) | C', D | proxy. VAT shares reflect zero-rating and the VAT basket, not the products whose prices carry a corporation-tax pass-through; the US evidence says pass-through is larger for products bought by high-income households | ONS expenditure by decile for the products affected; a UK pass-through study |
| A8 | **Workers' share grid** L = 0.3, 0.5, 0.7, remainder split all K, half and half, all C | D | L: the OECD 2017 robust range of 30 to 70% (international review, **not a UK estimate**); the split of the remainder is judgement | a UK incidence estimate |
| A9 | Two named points: L = 0.637 (short run) and 0.493 (long run), remainder half and half | D_ADM | L: direct wage-bargaining channel, nine-country firm panel including the UK, 1996 to 2003, standard errors 16 to 23 points; excludes price and capital effects; the remainder split is judgement | the alternative sample's 0.39; a UK-only estimate; indirect channels |
| A10 | **Foreign leakage**: the capital leg's UK-household share f is swept 0.4 to 1.0; the leaked part reaches **no** UK household | E | reference: the ONS 58.8% of UK quoted shares held overseas (end-2024); unquoted shares unknown; UK residents' holdings of foreign shares (whose profits are taxed abroad) are **not** credited; the look-through of pooled funds is unknown | the ONS ownership tables by sector; a look-through of pension funds |
| A11 | Short and long run differ only by the workers' share; the pool, PHI and the bill are the same | A9 | judgement | a dynamic incidence model |
| A12 | Incidence is **constant over the walk**: no change as the tax is retired (no price, wage or capital response to the retirement) | all | inherited convention (no behavioural response by tax is out of scope) | a behavioural model |
| A13 | Households are **decile means**; no within-decile distribution; so no p10 to p90 of a household's burden is given | tables | data limit | the within-decile distribution (HMRC income tax tables for taxes with thresholds) |
| A14 | **Independent pairing** of wealth line and income decile (the primary arm). Under it the capital leg is the same in every income decile and the wage leg the same on every wealth line; the raked ONS 15140 pairing is **not run** here | all | inherited (444c G5); 444c found the ONS pairing moves the block by -0.2 points at year 100 over its stage 2 cells | rerun with the ONS arm |
| A15 | The six retire along the council's PHI path, the three **capped at rho** (0.4 and 1); PHI is read from the council walk | all | inherited (444c G3, G4) | 444c's own checks |
| A16 | The bill is the line's cash to the state **smoothed over three years**, the horizon year dropped; refunds counted | all | inherited (444c G2, G12) | 444c's floored variant |
| A17 | Reference cells only: council shape, level **8%** (its scale solved in situation a, **held in b**), pace x 34, 200 paths, three seeds, years 30 and 100 | all | inherited (444c's main grid) | b's own scale (444c section 8); other cells (the block is not monotone in level, 444c) |
| A18 | The **retired-part steady state** ("ss") uses the six at 1, the three at rho, and 434c's 30-year mean bill at the same council scale | the third read | judgement (Q7) | 434c's share_adults at rho 1 (an identity) |
| A19 | **Materiality cuts** 0, 1,000 and 2,500 pounds a year an adult (base-year pounds) | the cuts | the brief's; assumptions, no default | 444c's cuts (0, 100, 250, 500, 1,000, 2,500) |
| A20 | The **value of a coalition** is the mean over paths of the adults' block share; the block is a threshold comparison, so contributions do not add (leave-one-out and Shapley are different things, with the interaction residual printed) | decomposition | method | a different value function (the time measures are 444c's) |
| A21 | **Shapley is exact** over the seven taxes with a household incidence (IHT and CGT are payer taxes: zero for non-payers, listed with 0) | decomposition | method (the guru's Q1) | none needed |
| A22 | The study measures the receipt pool, its allocation and the block; it **does not establish who bears the tax** and does not establish that corporation tax is the largest household burden | the report | the brief's limit | n/a |
| A23 | Case A is **the existing convention, labelled "fallback"**, not an estimate; no case is chosen | the report | the brief's rule | n/a |
| A24 | A 20-path, one-seed smoke was looked at once after `predictions.md` was written (it printed block figures for case A); no prediction was changed | predictions | disclosure | n/a |

## Deviations

1. **File names.** The brief names `results/260c-nine-taxes/`, which already holds 260c's `run.py`, `tables.py`, `report.md`, `tables.md` and csv files, used by the workflow `nine-taxes.yml`. My S2 commit (834723bd) overwrote 260c's `run.py` and `tables.py` by mistake (I did not list the folder first). Restored from `main`; mine are `run_448c.py`, `tables_448c.py`, `tables_448c.md`, `report_448c.md`. The run read above used the old names on the same code; the rename changes no line of logic (an import name and the output file name). A dry run on the final tip is started, not read. The old workflow did not fire on my push (its run list for the branch is empty).
2. Corporation-tax cases other than A, B, C, C' have four reads, not the 128 coalitions.
3. Prediction 12 not scored (see above).

## Risks and follow-ups

- The independent arm; the ONS-paired arm would show whether B concentrates on a few income deciles (A14).
- Cuts: only 0, 1,000, 2,500 were run; the cut-2,500 effects are the larger ones.
- Wealth-line block by case (prediction 12) needs a table the driver already has rows for (`rows.csv.gz`, not downloadable from here).
