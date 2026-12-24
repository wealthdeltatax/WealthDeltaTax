# 448c S1: the nine taxes one by one and the corporation-tax incidence range (the plan)

Stage S1 (read only). Nothing under `model/` changed and no result was run. One probe, no walk: the per-tax decile table of section 1, read from `burden.incidence` on the headline pack (situation a, seed 1, 20 paths of capture only). Base: `main` at `f205860d`. Branch `code/448c-nine-taxes` (agent 6, 2026-12-19, manual mode: nothing is dispatched).

Read: the brief; the two OpenAI notes (OA-20261219-11 and -22); `results/443c-beneficiary-envelope/{definition.md, report.md, run.py, sweep.py, solve.json}`; `model/model_v3/core/{burden.py (incidence, incidence_status, pack_deciles), support.py (bill_series, relief, year_block, time_measures)}`; `data/country-packs/GBR/household_incidence.csv`; `results/354c-incidence-nine/report.md`. Not read: the 444c `block.csv` (an artifact, not in the repo); `model-specs/` rows for the nine's receipts.

## 0. What the guru is asked to approve

| # | Point | Proposal | Section |
|---|---|---|---|
| Q1 | Shapley | **Exact**, not sampled: the block is a function of which taxes are retired, and only seven of the nine have a household incidence (IHT and CGT are payer taxes: zero for non-payers), so all 2^7 = 128 coalitions are evaluated and the Shapley value has **no sampling error**. Departure from the brief's "sample of orderings", cheaper and exact | 2 |
| Q2 | The unit of a tax's value | The mean over paths of the yearly adults' block share at year t, at cut m (the value function v(S)). Shapley shares sum to v(all) - v(none); leave-one-out is reported beside with its **interaction residual**, which is not zero | 2 |
| Q3 | The capital leg's distribution | **Wealth lines, not income deciles**: a household of wealth line l gets the capital leg's pounds in proportion to the line's equity-like wealth (a proxy: non-pension net financial wealth plus pension wealth from `decile_composition.csv`; D10a, D10b and the Rich List take the D10 mix, as 445c). Needs a per-line relief; `support.relief` is per decile, so S2 adds a study-driver function (no model change). The TUC 39% (richest 1% hold 39% of direct share wealth) is printed beside as a check, not used | 3 |
| Q4 | The labour and consumer legs | Labour follows **employee NICs decile shares** (the published ONS rows; the nearest thing to earnings in the pack), consumers follow **VAT decile shares** (expenditure). Both labelled proxies | 3 |
| Q5 | The pool is held | Every case holds the corporation-tax pool in pounds (the 444c headline, rescaled by the pack's single factor 0.938, fixed at case A's value in every case) and moves only its distribution; **case E reduces the pool** by the foreign share of the capital leg | 3 |
| Q6 | The D grid | The legs' shares are a labelled grid, not a parameter: workers L in {0.3, 0.5, 0.7} (OECD 2017 robust range, **not a UK estimate**), the remainder split between capital and consumers by judgement (all K, half and half, all C); plus the named source points (63.7% short run and 49.3% long run, a direct channel only; 45 to 75% for multinationals). No point is "the" case | 3 |
| Q7 | What is read beside year 30 and 100 | At year 30 the three (income tax, NICs, VAT) have hardly retired (the six lead; 444c's median completion is year 67), so their contribution is small by construction. I propose to add the **retired-part steady state** (PHI = 1 for the six, rho for the three, the 30-year mean bill as 434c) as a third read, labelled | 4 |
| Q8 | Cells | 444c's reference cells: council shape, level 8%, pace x 34, rho 0.4 and 1, situations a and b, years 30 and 100, cuts 0, 1,000, 2,500; the level-8% scale is 444c's (`solve.json`, solved in a and held in b); three seeds, 200 paths | 4 |

## 1. The per-tax table (current incidence; the plan is to print this table first)

Pounds a household a year, mean of the ten income deciles, headline pack, `etb` method (as 444c). "Before" is `burden.incidence`; "after" is the pack's single rescale factor **0.938** (the pack's household total tax 23,106 over the nine's receipts 24,631 per household), under which the nine sum to 23,106. IHT and CGT are payer taxes (zero for non-payers). The status label is `burden.incidence_status`.

| tax | before | after | share of the nine | method and evidence label | decile shares used (D1 to D10, per cent of the tax) |
|---|---|---|---|---|---|
| iht | 0 | 0 | 0 | payers | none |
| stamp duties | 569 | 533 | 2.3% | fallback: gross income (a top-decile row, 55.9%, exists but the code needs top and bottom-five) | 2.6 4.2 5.3 6.4 7.7 9.0 10.6 12.6 14.8 26.9 (gross income) |
| cgt | 0 | 0 | 0 | payers | none |
| business rates | 896 | 841 | 3.6% | published top decile (15.7%) and bottom five (42.7%) | 8.5 each of D1 to D5; 10.4 each D6 to D9; 15.7 |
| council tax | 1,345 | 1,262 | 5.5% | published top decile (13.5%) and bottom five (45.8%) | 9.2 each D1 to D5; 10.2 each D6 to D9; 13.5 |
| **corporation tax** | **2,624** | **2,461** | **10.7%** | **fallback: gross income, in both methods: an assumption, not data** | 2.6 4.2 5.3 6.4 7.7 9.0 10.6 12.6 14.8 26.9 |
| income tax | 8,930 | 8,377 | 36.3% | published decile shares (etb) | 1.7 1.5 2.5 3.6 4.8 5.8 7.8 10.2 14.2 47.9 (approximate, read from the after-rescale pounds) |
| NICs | 5,455 | 5,117 | 22.1% | published decile shares (etb) | 1.5 2.6 4.4 5.6 7.8 9.2 11.1 14.6 16.7 26.5 |
| VAT | 4,812 | 4,514 | 19.5% | published decile shares (etb) | 6.5 6.5 9.1 7.7 8.3 9.4 9.5 12.2 13.1 17.7 |

(The shares here are rounded from the pounds of the probe; the report prints the pounds by decile, which the pack holds at decile means only: **no within-decile distribution, so no p10 to p90 of a household's burden** can be given for any tax.) The six are 22% of the nine's pounds and corporation tax is **48% of the six** (the six after rescale: 5,097). The per-household figures are the receipt pool divided by households, not the burden of a typical household.

## 2. The decomposition

Let S be a set of retired taxes and v(S) the mean over paths, at year t and materiality cut m, of the adults' block share when the relief is the sum over k in S of PHI_k(t) times tax k's incidence, the bill and everything else as 444c. v(all nine) is 444c's block; v(none) is the block with no relief (not zero: refunds put some households in it, 444c's G12).
- **Leave-one-tax-out:** v(all) - v(all but k), per tax, in points of the block. Labelled; it measures the loss when tax k is not retired.
- **Shapley:** the average over orderings of the marginal change in v when k joins; **exact over the 2^7 = 128 coalitions** (IHT and CGT have no incidence: their value is 0 by construction and they are listed with 0, not dropped). The nine contributions sum to v(all) - v(none) exactly (a test). The brief's "sample of orderings with its sampling error stated" is replaced by the exact value; Q1.
- Contributions do not add under leave-one-out (the block is a threshold comparison): the table prints the sum of the leave-one-out values and the **interaction residual** v(all) - v(none) - sum.
- The coalition's relief uses the **same PHI paths** (the council's walk; the six along it, the three capped at rho), so a tax's contribution at year 30 is its retirement by year 30 times its pounds and distribution. 

## 3. The corporation-tax cases (labelled switches; none is chosen)

The corporation-tax relief of a household in year t is PHI_corp(t) x (the tax's pounds a household of its type), where the pool total is held (Q5) and the split across households is the case:
- **A, fallback** (gross income): the convention in 444c, the current incidence. Labelled "fallback: model convention, not the official method (the ONS makes no attempt to apportion corporation tax to households; HMRC reports company liabilities; the Treasury excludes taxes whose pass-through it cannot robustly determine)". **Case A reproduces 444c exactly** (a test).
- **B, capital-heavy:** the whole pool to owners of capital, by wealth line (Q3). Variants by the UK-household share f of the capital leg (see E).
- **C, labour-heavy:** the whole pool to workers: employee-NICs decile shares (Q4).
- **C', consumer-heavy** (a corner, not asked: it completes the three legs): VAT decile shares (Q4).
- **D, mixed:** legs K (capital), L (workers), C (consumers) with L + K + C = 1 so that **no burden is counted twice**; the grid of Q6; each leg has its own distribution. The ranges come from the OpenAI note with geography, horizon and denominator beside them (the table in the report, not summarised here): workers 30 to 70% in the more robust studies (OECD 2017, Table 4, not a UK estimate); 63.7% short run and 49.3% long run for the direct wage-bargaining channel in a nine-country panel including the UK (it excludes price and capital effects; an alternative sample gives 39%); about one half in Germany; capital 100% under the closed-economy Harberger benchmark (a theoretical benchmark); 25 to 55% in one multinational study (balance 45 to 75% labour); consumers about one half in a US retail-price study and 64% in a German gas-station study (sector-specific). **These are different denominators; they are not added up to one split.** A split with no source is labelled judgement.
- **E, foreign leakage:** the capital leg's UK-household share f is swept **0.4 to 1.0** (the reference is the ONS 58.8% overseas share of UK quoted shares, end-2024; unquoted shares unknown; UK-resident individuals hold 11.6% and the ONS pension-fund sector 1.6%). The leaked part (1 - f) of the capital leg gives **no relief to any UK household**; the report states how much of the corporation-tax relief is lost (the identity (1 - f) x K) and the block effect.
- Short run against long run: the two workers points of D (63.7% and 49.3%); the pool, PHI and the bill are the same, so this is a change of distribution only, labelled.

**What this does not establish (the interpretation limit, stated in the report):** the study measures the receipt pool, its allocation to households under a labelled case and the beneficiary block; it does not establish who bears corporation tax, nor that corporation tax is the largest household burden. Every wealth-weighted, wage and consumption distribution is a proxy for the leg it stands in for. The nine references of the note are not added to the bibliography (416r's process).

## 4. The matrix and the run (S3), and the machinery (S2)

**Machinery.** No walk is new: the incidence enters only the relief, the relief is not read by the funding side (443c), so every case is a **post-processing of the same council walks** (the bill by line, PHI by tax, per path). One walk per (situation, seed, rho): 2 x 3 x 2 = 12 walks at the level-8% scale of `solve.json`, 200 paths, 100 years (about 15 seconds each at 434c's cost). S2 writes `results/260c-nine-taxes/run_448c.py`: it imports 444c's `run.py` (`council_walk`, `inc_by_tax`) and `support` (`bill_series`, `time_measures`), adds a year-block function with a relief by (decile, line) for the capital leg (the model's `year_block` takes a decile relief; **no model change**, a study-driver function tested to equal `su.year_block` when the capital leg is off), the coalition evaluator (128 coalitions x the cases), and the incidence cases as inputs. Output: `rows.csv.gz`, `results.json`; tables in `tables.md`.

**The matrix (S3), per case and per reference cell:** (a) the decile distribution of the corporation-tax pool (pounds a household by income decile, and by wealth line for B); (b) the block share when corporation tax alone is retired (the other eight at PHI 0: v({corp}) - v(none)), with its seed range; (c) the change in the nine-tax block against case A. The per-tax contributions (leave-one-out and Shapley) at each reference cell under case A and, as a labelled sensitivity, under B and C, at years 30 and 100 and the steady state (Q7), cuts 0, 1,000, 2,500.

**Tests (S2).** (1) Case A: the block series equals 444c's `block_series` to 1e-12 on a council walk; the year-30 and year-100 means match 444c's reported 47% and 90% (a, L8, x 34, rho 1) within the seed range. (2) The coalition value v(all) equals the block, v(none) the no-relief block; Shapley sums to v(all) - v(none) to 1e-12; leave-one-out and Shapley agree on a two-tax toy with one decisive tax. (3) The capital leg off equals `su.year_block`. (4) The legs sum to one; a case never gives a household more than the pool's pounds (the pool is conserved except by E, which loses exactly (1 - f) K). (5) Wealth weights: the capital leg's pounds sum, over households, to K x pool.
**Checks.** `check_agent_docs.py`, `build_lane_plan.py --check`, the driver's tests. Cost: the post-processing is a few seconds a cell-seed; the whole run is minutes, so `[dry]` and `[run]` are both cheap.

## 5. Not done and limits
No incidence is chosen for corporation tax; no behavioural response by tax; no change to `burden.py`; the within-decile distribution is not held (no per-household p10 to p90); the capital leg's equity proxy is a stand-in for direct shares, pooled funds and pensions on one basis (the note says no source gives this); the labour and consumer legs have no UK decile incidence in the sources read (the proxies are the pack's NICs and VAT shares); situation b uses a's scales as 444c's main grid does.

## 6. The guru's answers to Q1 to Q8 (2026-12-19) and what S2 built
Q1 to Q8 approved as proposed; the author asks for **a note of every assumption to be checked later**: `assumptions.md` (A1 to A24), carried into the report. S2: `run_448c.py` (reuses 444c's `council_walk` and `inc_by_tax`; the steady state ss from 434c's walk; the cases of section 3 as `CASES`; the exact 2^7 coalitions for A, B, C and C', and none, all, corporation tax alone and all but corporation tax for the others), `tables.py`, `tests/project/test_nine_taxes.py` (7), workflow `448c nine taxes`. One walk per (situation, seed, rho): the cases are post-processing. Under the independent arm the capital leg is the same in every income decile (assumptions A14).
