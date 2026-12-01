# 214c: household arm refunds

**Result: nothing nets refunds into the tax line, so no model code changed.** The finding behind the brief (207c, repeated in 213c) is wrong as stated. NEEDS THE AUTHOR: the rule in section 4.

Driver `diagnostic.py` (200 paths, seed 20261118, one fixed schedule: k_ln 1.0, tau_0 0.04, tau_m 0.9, ratio 0.5; `core_run`, not a run). Numbers: `diagnostic.json`, `refunds_by_year.csv`.

## 1. What the code does
- One walk serves both arms. `core/revenue.py` books each line's yearly assessment by sign: the positive part to `run['tax']`, the negative part to `run['refund']`.
- Checked against the walk's own line assessments on 5 grid points x 4 settings: `tax`, `refund` and their sum agree to 2.3e-13 billion; `tax >= 0` and `refund <= 0` everywhere. Pinned by `tests/model/model_v3/test_household_refunds.py`.

## 2. Does the household arm have refunds?
| Setting | Grid points | Refunds as % of gross tax (all years, all paths) | A3 reserve |
|---|---|---|---|
| Run default: fixed class gains | all 5 | 0 (no line is ever refunded) | refused |
| `fund_return` market | all 5 | 0 | refused |
| `gdp_paths` indep | all 5 | 0 | refused |
| `paths`: per-path market returns | all 5 | 25.3 to 37.3; every path has a refund in some year | accepted |

- Under the run default, which `run.py --arm household` uses, there are no refunds at any grid point: the class gains are constant, so no year brings a market loss.
- That is why 207c saw A3 refused. The guard fires on a series with no refund in it; its message ("booked inside the tax line") is wrong. `s_b` has the same guard (read in the code, not run here).
- `gdp_paths` `hist`, `pension_withdrawal` and `heir_floor` were not run.

## 3. `median_mid`, `paths` on: refunds by year
Share is the sum of refunds over paths divided by the sum of gross tax over paths. Bn are means over paths. All 100 years: `refunds_by_year.csv`.

| Year | Gross tax, bn | Refunds, bn | Share, % | Paths with a refund, % | Paths with refunds above gross tax, % |
|---|---|---|---|---|---|
| 1 | 48.1 | 0.0 | 0.0 | 0 | 0 |
| 2 | 53.5 | 4.6 | 8.6 | 23 | 20 |
| 3 | 47.7 | 6.9 | 14.5 | 28 | 25 |
| 5 | 49.8 | 12.2 | 24.5 | 36 | 32 |
| 10 | 46.9 | 15.0 | 31.9 | 38 | 34 |
| 25 | 52.7 | 10.2 | 19.3 | 33 | 29 |
| 50 | 88.1 | 15.5 | 17.6 | 31 | 28 |
| 75 | 96.9 | 56.5 | 58.3 | 44 | 42 |
| 100 | 182.0 | 56.5 | 31.1 | 34 | 30 |

Years 1 to 10: 19.4%. Years 11 to 50: 30.3%. Years 51 to 100: 38.7%. All years: 35.4%.

The `paths` setting carries market-return risk only (net financial and pension move with the market, loading 1; not central). The shares depend on that.

One thing outside the series: at `min_mid` with `paths`, `death_D` is negative in 2 path-years (67.1 and 8.5 billion, both year 96). A gross refund series made of `run['refund']` alone leaves them netted inside receipts.

## 4. What still blocks the waterfall on this arm (for the guru and the author)
`core/waterfall.py` refuses every household run, with or without refunds, because the run carries the public ledger (`led is not None`). The ledger holds the state's stake by asset class and its class receipts are net of refunds. The refusal message blames the tax line.

Two rules are needed before 216c can wire the household arm:

1. **The ledger.** Proposed: the waterfall reads the cash lines (`run['tax']`, `run['refund']`) and the household run does not hand it the ledger, labelled. Specification section 3 already has refunds paid in cash and no fund units. Cost: the state's class returns are replaced by the fund's asset return (207c's check did this and called it approximate). The other route, a waterfall that holds classes and gross class receipts, is a design change.
2. **Which setting.** Under the run default the fund never pays a refund, so S is never drawn for one, no refund can go unpaid, and A3 and `s_b` are refused. Proposed: report the waterfall on this arm with `paths` on, and label any fixed-gains result as having no refunds.

Proposal 1 is a change at the waterfall call in `core/revenue.py`, which 216c may make. Correcting the three messages needs `core/waterfall.py` and `core/fund_design.py`, which are not in its Touches.
