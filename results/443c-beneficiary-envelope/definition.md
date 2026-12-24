# 443c S1: the beneficiary envelope, definition and inventory

Stage S1 (read only). Nothing under `model/` changed and nothing was run for a result; three small probes (20 paths, one seed) were run to see the shape of the yearly bill and the block series, and none of their numbers is a finding. Base: `main` at `df62c96f`. Branch `code/443c-beneficiary-envelope`.

Read: the brief; `project/brief-suggestions.md` (the beneficiary envelope); `results/434c-ldw-household/` (`definition.md`, `report.md`, `run.py`); `model-specs/household-arm-outputs.md`; `model-specs/effects.md` (required-tax sweep) and `results/410c-required-tax-sweep/run.py` (the R wrapper); in `model/model_v3`: `core/support.py` (`bloc`, `burden`, `first_pass`), `core/burden.py` (`incidence`, `pack_deciles`), `core/replacement.py`, `levers.json`, and the budget block of `architecture.md`. `results/415c-run10/report.md` and `results/435c-carries-the-nine/definitions.md` are **not on main**: they are on `code/415c-run10-design` and `code/435-nine-reverse`; I read them there. Not read: `model-specs/inputs.md` rows I-H and I-W beyond the decile rows (I-H1k to I-H3t), the 435c driver, and the HMRC and ONS tables a threshold raise would need (none is in the repo; section 6).

## 0. What the guru is asked to approve

| # | Point | Proposal | Section |
|---|---|---|---|
| G1 | The unit | The individual adult: a household's net position is split equally over its adults, so the sign is the household's and the weight is adults. The household is a labelled sensitivity | 1.1 |
| G2 | The yearly bill | The line's cash to the state (yearly assessments, death assessments, lien settled), **smoothed over three years** (centred), the horizon year left out. In-life alone beside. The raw yearly cash flickers (probe in 1.3) | 1.3 |
| G3 | rho as a cap | The retired fraction is a per-tax **cap** on `phi` for the three, so the council's pace is unchanged and `PHI x incidence` is already the relief | 1.2 |
| G4 | The six and the path | The six retire along the council's `phi` path as in run 10; the three stop at rho. Relief in year t is `sum_k PHI_k(t) x incidence_k(decile)` | 1.2 |
| G5 | Wealth and income pairing | Independent as the primary arm (it gives the lowest block in 434c), the raked ONS 15140 table as the labelled alternative | 1.4 |
| G6 | The four time measures | Defined exactly in section 2, on the individual block, horizon H = 100 years, censored at H | 2 |
| G7 | The threshold raise | Only the income tax allowance and the NICs primary threshold can be raised for the three; VAT cannot. CGT exemption and IHT nil-rate are in the six (already fully retired). Data: the model holds decile means only; three options in 6.2, the author's choice | 6 |
| G8 | The R arm | Keep 410c's driver wrapper on `replacement.factor` (no lever), copied into the new driver, relief unscaled | 4 |
| G9 | "rho = 0" in S3 | With the six retired, rho = 0 still gives a relief (22% of the nine's pounds). The "nothing to measure" case is `PHI` = 0 for all nine. I will check that one and also rho = 0 | 8 |
| G10 | Budgets | `replacement.py` is at 369 of 370 lines: the cap needs about 12. A budget row (guru) or a new module | 7 |
| G11 | Materiality | `gain > m` pounds an adult a year, m swept over 0, 100, 250, 500, 1,000, 2,500 (base-year pounds, over the GDP-per-head index); no default | 3 |

## 1. The definition

### 1.1 The block, per individual
A household is **in the block** in year t if its position is above zero: **position = relief from the retired taxes less the household's WDT bill**. Exactly zero is not in the block (as `support.bloc` and 434c). The block of the individual is the share of **adults** whose household is in it. Because a household's position is split equally over its adults, an adult is in the block exactly when the household is; the individual and the household measures differ only in weights (`share_adults` and `share_hh` in 434c's `block`, both already computed there). Adults are those counted by the pack's adults per household (I-D4h); children are not counted. The household version is reported beside, labelled. The decile is the ONS equivalised-income decile of individuals, the incomes and saving per household (as 430c, 434c).

The complement (those who would pay more, or the same, if the WDT were abolished) is everyone else. This is "who pays less because the WDT exists".

### 1.2 The relief and rho
Today the saving of the income decile d is `sum_k phi_k x inc[k, d]`, where `inc` is `burden.incidence` (pounds a household a year by decile, `etb`, rescaled to the pack's household tax bill by 0.9381 as 430c and 434c). The nine are, in the model's order, **the six** `iht, stamp_duties, cgt, business_rates, council_tax, corporation_tax` and **the three** `income_tax, nics, vat` (`n_one` = 6; the three open only once the six reach theta, `phase` sequential). In the headline cell's pack (etb, before the rescale, mean of the ten deciles, pounds a household a year): stamp duties 569, business rates 896, council tax 1,345, corporation tax 2,624, income tax 8,930, NICs 5,455, VAT 4,812; IHT and CGT are payer taxes and have no incidence on non-payers. **The three are 78% of the nine's pounds, the six 22%.** So rho moves most of the relief.

**Proposal (G3).** rho is a **cap** on `phi_k` for k in the three: `PHI_k <= rho` and a tax stops when it reaches it. The step stays `m x` of the tax's original receipts, so the pace in pounds is the council's own and rho is reached in rho/(m x) years. The alternative, scaling the three's receipts by rho (as `spend` does for all nine), is one line, but it slows every step by 1/rho and the "share of the original receipts replaced" would then mean a share of the retained part. With a cap, **`PHI x inc` is the relief as it stands**, so `support.bloc`, `burden` and `first_pass` read it unchanged. rho is a scalar for the three, with a vector of three (one a tax) allowed and the default all 1.0.

Where a cap touches `replacement.py` (read, not changed): `_open` (`phi < 1.0 - TOL`), `_hand_over` and the ascending branch (`1.0 - self.phi`), the planned step (`np.minimum(1.0 - self.phi, m * x)`), the extra cut (`np.minimum(1.0 - self.phi, dphi)`), the reinstatement scope and the completion tests (`full = PHI >= 1.0 - TOL`). Each reads the value 1.0 as the limit; a per-tax array `top` (K, 1), ones by default, replaces it. `1.0 - phi` and `top - phi` are the same float when `top` is 1.0, so the default is bit-identical (the S2 equality). **Name:** the class already has a property `cap` (the waterfall flag), so the new array needs another name. "The nine complete" in run 10 (the share of paths that never complete) becomes "the retired part complete", reaching rho; S2 labels it.

The scenario sweeps rho. The retired fraction applies to the three only; the six stay at 1 (brief). The tax that is kept (u = 1 - rho) stays at its full incidence for everyone, so a household's tax on that part is unchanged.

### 1.3 The bill
434c's bill is the line's cash to the state, the same quantity as the ledger's `M1a` (yearly assessments, death assessments, the lien settled), a mean over 30 years. A yearly series needs a yearly bill, and the raw yearly cash does not behave.

**Probe (20 paths, one seed, not a result).** The household arm has ten death phases and the first deaths fall in years 3, 6, ..., 30, so a line's cash is large in every third year and small in the others. For line D10a in the headline cell the mean cash a year (pounds an adult, mean over the paths) in years 1 to 6 was about 9,600, 11,300, 38,000, 8,200, 5,600 and 32,100. In the council's path walk of 100 years (x 10, `tau_m` 0.9 shape at scale 2, cap 1.0) the same line shows the period-3 pattern to the end (for example about 13,900 in year 3, 13,300 in year 6, 52,600 and 50,300 in the spike years near the end, and a few hundred or below zero in between). The last year is a different thing: the horizon settles every lien (332,986 in year 100, against 53,912 at the previous spike; `levers.json` `horizon_note`). The block of one path flipped between 0.5 and 0.95 from year to year in the same way. A series like that has no clean "first reach", "stays above" or "spell": the measures would count the death calendar, not the policy.

**Proposal (G2).** The line bill in year t is the cash averaged over years t-1, t, t+1 (end years use the two available), computed on a run one year longer than H and with the horizon year dropped, so the settlement lump never enters. This equals the expected bill under a continuous death process; it is exact on any three-year block and so on the 30-year mean (the 434c bill). Beside it, the **in-life** bill (the yearly assessment only) is reported, which has no death spike but leaves out the estate charges and the lien. I did not test a longer window; a three-year window is the death-phase spacing. The remaining year-to-year movement is the market path and the schedule's own rate, which are the policy's.

The bill per line is the mean over the ten phases of its cash, per adult, over the GDP-per-head index, times the adults per household of the line (`aph`), as `block` does.

### 1.4 Pairing wealth and income, and the threshold
Unchanged from 434c: the 14 lines of wealth (D1 to D10b and three Rich List tiers) and the ten income deciles are paired by joint household weights `J` (independent, or a Gaussian copula, or the raked ONS 15140 table). **Primary (G5): independent**, because in 434c the block is lowest there (82.7% at 12%, a proportional; 90.5% under the ONS table); the **raked ONS 15140** table is the labelled alternative. The WDT threshold is every adult (ratio 0.005, £1,500 an adult), as 434c.

### 1.5 What 434c computes and what differs
| | `support.bloc` (319c, M16) | 434c `block` | 443c |
|---|---|---|---|
| Unit | household | household, adults second | individual (adults), household beside |
| Bill | in-life net WDT only | cash (in life, deaths, lien), mean of years 1 to 30 | smoothed yearly cash; in-life beside |
| Retired | `phi` path of the council, nine | `phi` = 1 for all nine (steady state) | `PHI` path, six along it, three capped at rho |
| Pairing | independent, payers by line | `J` arms (independent, copula, ONS) | `J` arms, independent primary |
| Time | `first_pass` (first year, held to the end or not) | none | four measures (section 2) |
| Benefit | `net_gbp` (mean position) | gain, pay more, % of income | gain by cell, materiality cut |

`first_pass`'s `held` is a yes or no from the first pass; "the time after which it stays at or above 50%" is a different quantity (a path can pass at year 30, dip at 40 and stay from year 50 on), so it is new.

## 2. The four time measures

Let `b_t` be the individual block share of a path in year t (t = 1 to H, H = 100, the run's horizon; a longer horizon changes nothing in the definitions), and call a year **high** if `b_t >= 0.5` (at or above, as the brief says; the membership test inside a year stays "above zero").
1. **Time to first reach** `T_first` = the first t with a high year. If none: not reached.
2. **Time after which it stays** `T_stay` = the first t such that every year from t to H is high. If `b_H` is below 0.5: no such time (it never stays within H).
3. **Share of years below 50%** `F_below` = (number of years t = 1 to H with `b_t < 0.5`) / H. A path that never reaches has `F_below` = 1 if none of its years is high. Reported over all H years; the share of years below **after** `T_first` is reported beside it.
4. **The longest spell below after first reaching** `S_max` = the longest run of consecutive years with `b_t < 0.5` among the years after `T_first`; 0 if there is none (every year after `T_first` is high). **Undefined (not 0) for a path that never reaches 50%**: it is reported as "not reached", with the count.

Across paths each measure is summarised by its median, p10 and p90 **among the paths for which it is defined**, always with the share of paths for which it is not (never reached, never stays). The distribution is censored at H and the table says so. The measures are labelled outcomes, not pass marks, and a 30% line (the brief's remark on current democracies) is a second threshold swept as a column (0.3, 0.4, 0.5), not a default.

Horizon: the household arm settles its liens at the last year and the council's replacement of the nine takes more than 100 years at slow paces, so for those cells `T_stay` is censored. Whether H should be 150 or 300 (as run 10's fund) is a question of cost (section 8) and of 295c's note that the last year of a run differs from the same year of a longer run.

## 3. Benefit size and the materiality cut
- **Benefit size** of an individual in the block: `position / aph` pounds a year, base-year pounds (over the GDP-per-head index), and as a share of the decile's gross income. 434c already reports the mean gain in the block (`gain_gbp`, `gain_pct_income`); the new output adds, per year, the mean and the p10, p50, p90 of the gain over the cells in the block.
- **The materiality cut** (second output): the share of individuals with `gain > m`, as a series with the same four time measures (a block of those who gain more than m). m is swept (G11: 0, 100, 250, 500, 1,000, 2,500 pounds an adult a year); **no default**. m = 0 is the block of section 1.1. A tiny rho gives a large block of trivial benefit, which this cut shows.

## 4. The R arm (costless, labelled)
R (410c, `effects.md` "Required-tax sweep"): the nine's receipts `b_k(t)` are multiplied by `G(t) = 1 - c R min(t / N, 1)` through the study driver's wrapper on `replacement.factor`, **no lever**; N 20 (435c proposed this; 410c ran 10, 20, 30). **Proposal (G8):** keep it that way, copy the wrapper into the new driver (it is in `results/410c-required-tax-sweep/run.py` on main), do not import the unmerged 435c driver. The relief is `PHI x inc` and `inc` is not scaled by `G`, so R lowers D (the funding) and **no household's measured position**. That is what "costless" means here and it is already true of the wrapper; S2 adds the test (the block series with R on equals R off, the funded series differs). The report states the assumptions as the brief lists them: lower demand for NHS services, fewer benefits claimed, public pay falling with the cost of living. R is a separate axis and never added to the block.

## 5. What the household arm and the driver lack (inventory)
| Need | On main | Gap |
|---|---|---|
| Retired-fraction input | `n_one`, `spend` (scales all nine), `phi` capped at 1 | per-tax cap for the three (1.2) |
| Per-year block per path | `support.bloc` (319c, M16): yearly, independent, in-life bill, households | on the 14 x 10 joint cells, individual, smoothed cash bill (`bloc` takes `wdt (T, N, P)`; 434c's `block` takes a mean bill (L, P)); 434c's `path_reading` already walks 100 years and calls `bloc` |
| Time measures | `first_pass` (first, held, falls back) | the four measures (section 2) |
| Benefit size | `net_gbp` (a mean), 434c `gain_gbp` | per-year distribution of the gain, materiality cut |
| Within-band income distribution | decile means (`income_deciles`: gross income, total tax per household) and `tax_share_decile` for income tax, NICs, VAT (ONS) | none held inside a decile (6.1) |
| Joint income-wealth | ONS 15140 (quintiles, raked), copulas | none new |
| R | wrapper in `results/410c-required-tax-sweep/run.py` | copy, relief unscaled (4) |
| Per-year phi per tax | `hk.PHI (T, K, P)` | read by 434c's `path_reading` |

Cost of the per-year block: the array `(10 deciles, 14 lines, T)` per path is small; at H = 100 and 1,000 paths it is about 1.4 x 10^7 booleans and is done in chunks of 50 paths as `path_reading` does.

## 6. The threshold raise

### 6.1 Mechanics by tax (G7)
A scalar on the incidence removes a share of every household's tax in a tax. A threshold raise removes, for each taxpayer, tax on the band between the old and the new threshold: a **flat pound gain** for everyone above the new threshold, a partial one for those between, and nothing for those below. It needs the **distribution of individual taxable income inside each decile**, which the model does not have (the pack holds the decile mean household gross income and tax). The pounds retired by a raise of D pounds are `rate x D x (number of taxpayers above, plus part for the band)`; to retire the same pounds as a scalar rho the raise must be solved for.

| Tax | Threshold | Raise possible | Note |
|---|---|---|---|
| Income tax (paye, self-assessment) | personal allowance £12,570 (I-T1a); basic rate 20% to £50,270 | yes | gain 20% of the raise above the new threshold; the 40% and 45% bands start higher and do not enter a raise of the allowance (the allowance taper above £100,000 is a second effect: not modelled, stated) |
| NICs | primary threshold (about £12,570, not in the register as a row: **to confirm**); 8% rate | yes | employee's NICs only on this reading; the employer's part has no threshold the household feels |
| VAT | none for consumers | **no** | a rate cut or a wider zero rating are scalars; the registration threshold is the business's |
| CGT exemption £3,000 (I-T7d), IHT nil-rate (£325,000 plus the residence band) | exist | **no effect on the block** | both are among the six, retired in full, and their incidence on non-payers is zero (payer taxes); a raise matters only if the six were partly retired, which is out of scope. The brief lists them; I read it as the full list of thresholds the model has |

So the mechanism reaches two of the three: **income tax and NICs, about 75% of the three's pounds** (14,385 of 19,197 in the headline cell). VAT stays a scalar.

### 6.2 The data options (the author's choice)
1. **HMRC Income Tax liabilities statistics, Table 2.1** (taxpayers, income and tax by range of total income, individuals): the right shape for a raise of the allowance (counts and pounds by band), public, Open Government Licence. **Not in the repo and not reachable from the agent's network**: the author would attach it (the ONS 15140 precedent). It is individuals by income range, not by the ONS household decile, so a decile has to be mapped to ranges by rank (an assumption).
2. **The ONS decile workbook** (held, FYE 2024): mean income tax, NICs and VAT per household by decile. It gives each decile's pounds but no distribution inside it; a raise could only be a decile-level scalar again.
3. **A labelled within-decile shape**, for example a lognormal around each decile's mean income with one stated dispersion: no data, so every result is labelled "shape".

**Proposed:** build the mechanism in S2 on option 3 with the dispersion an explicit argument, tested on a case solved by hand, and replace it by option 1 if the author attaches the table. Under option 3 a raise cannot reach the poorest two deciles' income tax by more than their payments; the model refuses a raise that retires more than the tax (a retired share above 1) rather than clipping silently.

## 7. The model changes (S2), each a labelled switch, default unchanged
| # | Change | Default | Equality that proves it | Files and budgets |
|---|---|---|---|---|
| M1 | `retired_share` rho (a scalar, or three), the cap `top` on `phi` for the three | 1.0 (all ones) | every number and the byte-wise output as before; `1.0 - phi` equals `top - phi` | `replacement.py` (369 of 370: **+~12**), `fund_switches.py` or `switches.py` (spec; 107 of 110, 223 of 225), `levers.json` |
| M2 | The yearly block, time measures, benefit size, materiality | n/a (new functions) | at phi = 1 for all nine and the 30-year mean bill it equals 434c's `block` (93.4 a, 95.3 b at the council-shape 7.68% cell) | `support.py` (339 of 520: room), the output wiring `out_support.py` (138 of 150) |
| M3 | The threshold raise for income tax and NICs | off | with the raise 0 the incidence equals `burden.incidence` exactly | `burden.py` (393 of 430: +~35, at the edge) or a new numpy-only module |
| M4 | Individual weights | `share_adults` already in 434c | none needed | in M2 |
| M5 | R arm | driver wrapper, no lever | block with R on equals R off; D differs | `results/443c-beneficiary-envelope/` |

Also: `test_lever_register` (the register row for `retired_share` is the guru's), `test_budget` (the rows above; replacement.py needs a new budget, `architecture.md`), the smoke entry `model/model_v3/lever_smoke/443c-retired-share-0-5.json`, provenance rows (the generators run after merge), and the ledger rows for rho and for the threshold dispersion, which the guru writes. `run.py` is at 240 of 240 and not touched. No default moves; `git diff origin/main -- results/292c-headline` stays empty. The tripwire baseline pins no lever hash.

## 8. S3: the early checks and the cost
Done by `results/443c-beneficiary-envelope/run.py --checks` (output `checks.md`, 20 paths for the capture, 6 for the council walk: shape evidence, not a result) and `--cost`.
- **rho = 1 reproduces 434c (pass).** The new block with `PHI` = 1 and the 30-year mean bill equals 434c's `share_adults` and `share_hh` (headline cell, independent arm: adults 79.93%, households 79.93%). `retired_share = 1.0` and `off` give identical cash and `PHI` on a real 6-path council walk. Per-tax pounds sum to 434c's `HH.sav`.
- **rho = 0 (G9, pass).** The council path keeps the three's `PHI` at 0.000 and retires the six (max 1.000). The relief is the six's 0.221 of the nine's pounds, so the block is not zero: mean over paths 0.0 / 77.4 / 85.9 % at years 1 / 50 / 99.
- **No relief at all (`PHI` = 0 for all nine): what the code returns.** The block is 0 only if no bill is negative. The smoothed yearly cash bill can be a refund (a loss or a lien turned back), and a household with relief 0 and a refund has a positive position, so it is in the block: 3.82% of adults on average, 59% in the largest year. This is a property of the definition, not a bug; I did not change it. With refunds floored at 0 (`np.maximum(bill, 0)`) the result is the empty block: 0 in every year, `first` = 0 (never), `stay` = 0, `f_below` = 1, `s_max` = nan, gain mean and quantiles nan. On the rho = 0.5 council path the floor changes nothing to one decimal (41.2, 86.3, 91.5 %). **Question G12 for the guru:** keep refunds in the bill (as now), or floor them at 0 in the study driver?
- **The time measures on a worked path (pass).** `b` = [0.2, 0.4, 0.5, 0.6, 0.3, 0.3, 0.55, 0.7, 0.8], line 0.5: first 3, stay 7, f_below 4/9, f_after 2/6, s_max 2.
- **rho = 0.5, 6 paths, x = 34 (pass).** The three never pass 0.5 (`PHI` at the horizon 0.435), the six reach 1. Block (adults) at years 1 / 30 / 60 / 99: 0.0 / 41.2 / 86.3 / 91.5 %. Line 0.5 reached on 6 of 6 paths, first year 13 to 59, stay 18 to 59. Materiality at year 99: 91.5, 91.5, 91.3, 90.6, 88.6, 76.2 % for cuts 0, 100, 250, 500, 1000, 2500. Threshold arm (lognormal sigma 0.6, a labelled shape): 92.5% at year 100 against 91.5% with the scalar.
- **The cost (measured here, a cloud container, one core).** Council walk, 101 years: 20 paths 0.5 s, 60 paths 0.9 s (about 0.01 s a path above a fixed 0.3 s). Block series with the four measures on a synthetic 1,000 paths x 100 years x 14 lines: 0.7 s. Extrapolated to one cell-seed at 1,000 paths: about 10 s for the walk and 1 s for the block at H = 100, about 11 s in all; at H = 300 about three times that (30 to 35 s), the same order as run 10's 52 to 55 s. These are extrapolations, not a timing at 1,000 paths; the first 444c step times one cell-seed on Actions.
- **Plan for 444c (the sweep is not this brief's).** Cells = rho (6) x schedule level (3) x shape (2) x pace (2) x growth (2) x fund return (2) x situation a/b (2) x pairing arm (2) = 1,152. Stage 1: 2 seeds, 500 paths, H = 100: about 6 s a cell-seed, about 2 hours in all, split over lanes. Stage 2: the 40 to 60 cells nearest each line (0.3, 0.4, 0.5) at 5 seeds, 1,000 paths, H = 100 (about 11 s), about 40 minutes; H = 300 only for the cells where `first` is not reached by year 100. The household arm's per-cell setup (the capture of death wealth) is outside these figures and is timed in the same first step.

## 9. Open questions for the author
1. The NICs primary threshold is not a register row; confirm £12,570 and that the employee's part is the one a raise acts on.
2. Option 1 for the threshold data (the HMRC table): will you attach it?
3. H: 100 as the brief's runs, or 300 as run 10's fund?
