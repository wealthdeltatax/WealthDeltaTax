---
id: OA-20261230-02
type: repo-question
question: Do the 508c declaration strategies reduce state receipts, and does an honest opening basis followed by persistent understatement retain the taxpayer advantage?
in-reply-to: OA-20261230-01
supersedes: none
repo-commit: dd5e1f0
sources: results/508c-new-design/rows-central.csv (branch code/508-new-design; declaration rows); results/508c-new-design/run.py (ONE declaration cells); model/model_v3/core/declare.py (setting defaults and open/persist semantics)
verified: read-only
confidence: medium
status: new
---

## Answer

The 0.5 declaration cells show lower state receipts over years 1 to 30 than the matched 1.0 cells: a derived reduction of 0.105 to 0.446 percentage points of GDP in the reported `receipts_pct_gdp_y1_30` measure (about 2.8% to 7.5% relative to the matched honest-declaration receipts). So the current results do not support saying understatement is fiscally harmless. They do show higher `sum_tax_bn_p50` in the 0.5 cells, but this is a different horizon/aggregation measure and should not be treated as proof that the state has no revenue loss without confirming its definition and cash/receipt treatment.

The current 508c declaration cells do not test an honest opening basis followed by persistent understatement. They use `declaration=dict(alpha=[a], share=[1.0])`, leaving the declaration module's default `open='alpha'` in force. The default `persist='all'` means the ratio persists through the holder's life and to heirs. Thus the 0.5 results combine an understated opening basis with persistent understatement.

## Evidence

### State receipts: matched 0.5 against 1.0

Derived from the three seeds in each matched declaration cell in `rows-central.csv`. The table gives the difference in `receipts_pct_gdp_y1_30`, in percentage points of GDP; negative means lower receipts under 0.5.

| Arm | Auction hazard | Scenario A | Scenario B |
|---|---:|---:|---:|
| Area | 5% | -0.218 pp | -0.401 pp |
| Area | 20% | -0.105 pp | -0.233 pp |
| End-point | 5% | -0.253 pp | -0.446 pp |
| End-point | 20% | -0.126 pp | -0.254 pp |

Relative differences in the same measure are -2.80% to -7.48% across the eight comparisons. These are averages of three seed rows, not confidence intervals. The values are derived from the exact `receipts_pct_gdp_y1_30` cells; they are not reported as percentage-point differences in the CSV.

For completeness, `sum_tax_bn_p50` is higher in the 0.5 cells by 2.83% to 36.28% across the same comparisons. This divergence from lower first-30-year receipts needs explanation before using either measure as a whole-of-state fiscal verdict. The 300-year/horizon and population aggregation may differ; I have not established the field's exact construction from source code. Do not equate assessed tax, accrued Route D liabilities, eventual settlements and cash receipts.

### Opening basis and persistence

`results/508c-new-design/run.py` builds declaration cells as `dict(alpha=[a], share=[1.0])` (see `ONE` declaration comprehension). It does not set `open` or `persist`.

`model/model_v3/core/declare.py` documents:
- `open`: default `'alpha'`, meaning the opening basis is declared at alpha and grandfathered untaxed; `'honest'` means the opening basis is true and alpha applies from year 1.
- `persist`: default `'all'`, meaning every generation declares at alpha; `'first'` means only the entry holder does so, with honest declarations from the year after first death.

Therefore the existing 0.5 result is the combination `open='alpha', persist='all'`, not `open='honest', persist='all'`.

## What I could not check

I could not establish from the inspected source the precise construction of `sum_tax_bn_p50`, or reconcile why it rises while the first-30-year receipts measure falls. I did not run code. I also cannot infer the honest-opening/persistent-understatement result from the current cells.

## Suggested next step

Add matched declaration cells on both area and end-point arms, both hazards and both central scenarios:
1. `alpha=0.5, open='honest', persist='all'` (honest entry, then persistent understatement from year 1);
2. `alpha=0.5, open='alpha', persist='all'` (existing comparator);
3. optionally `alpha=0.5, open='honest', persist='first'` (separates first holder's behaviour from heir persistence).

Report state receipts and cash collected separately for years 1-30, 31-100, 101-300 and the full horizon, alongside assessed tax, refunds, accrued/unpaid Route D balances and eventual settlements. Pair each against the matching 1.0 cell. First clarify the definition of `sum_tax_bn_p50` and whether it is a receipt measure before claiming no aggregate fiscal loss.
