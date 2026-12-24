# 209c: retired taxes that follow household wealth

2026-11-30, rebased on `3ab46bf` (after 207c, 208c, 213c, 215c and 220c). Specification: `model-specs/swf-redesign.md` sections 8 and 10. Realism check is report only, not a gate.

## The switch
`arm={..., 'retired_tax_wealth': {tax: 'low' | 'central' | 'high'}}`, both arms; absent or empty is off. The points are eta 0, 0.5, 1 of the tax's register row (I-D15a to I-D15e; lever `wealth_eta` maps tax to row). A tax with an eta has receipts `b(t) = b(0) (w_t / w_0)^eta` percent of GDP.

- `w_t` is the wealth of all the base's lines (death phases weighted, pension included in the household arm) at the start of year t over the GDP of the year before; year 1 is the opening wealth over base-year GDP, so `b(1) = b(0)`. The brief asked which wealth series each arm exposes: both expose it (`w0` of the burden's line flows), so the switch is not household only. This timing is this brief's choice; the specification does not fix it.
- Retirement keeps the order of `b(0)`. The cover test, M1d, M1e, P3 and the OF1 margin sweep read `b(t)`.
- It acts on the retired taxes only: M1a, M1b, M1c, the fund and relief do not move.
- Income tax and National Insurance have rows but the model does not retire them before 208c: setting them raises. Corporation tax, business rates, council tax and VAT have no row and raise.
- M4a keeps its pounds per household from the base year; it moves only through retirement years.
- With the 207c capped fund or the 213c waterfall on, the code applies the switch after the fund and relief, so the fund never sees `b(t)`; neither combination is tested.
- With the 208c replacement rule (`repl=`), which holds b(t) at a fixed share of GDP, any tax at any point raises: the rule is not yet fed the wealth-following receipts (a later brief). Income tax and National Insurance cannot be retired without `repl` and the two cannot be combined, so both stay unusable here.

**Retirement years of other taxes move.** `b(t)` of a tax that is not named never changes, and while retired its M1e is `b(0)`. Because retirement is cumulative, the year it retires can move. Share of path-schedules (27 schedules, 50 paths, median saving, mid regime; eta 1) in which a tax not named retires in a different year:

| arm | capital gains tax only | all three linked retired taxes |
|---|---:|---:|
| household | 0.0% | 3.7% |
| household, market paths | 14.4% | 23.6% |
| legacy | 12.7% | 26.5% |

## Switch off
Measured on `03b2917`; the check on the final base (household `rough` against `3ab46bf`) is in the brief's change report.

Before (`main` at `03b2917`) and after (the rebased branch), same machine, `NPY_DISABLE_CPU_FEATURES=X86_V4`, run date fixed, `cmp` and `diff`:

| run | result |
|---|---|
| household `quick`, `rough`, `smoke` `outputs.json` | differ in exactly two lines, the recorded `inputs_sha256` and `levers_sha256` (five new register rows, one new lever entry) |
| `bench.py` `eval_hh_20`, `eval_leg_20`, `root_1_20` | identical result digests |
| legacy `smoke` | no output on either tree: "no feasible schedule point under the manifest rule" |

## Early check (eta = 1, the six together within 2.7 points on the median path)
Passes. Range of the median path over 100 years, largest of the 27 schedules (200 paths): household 0.48, household with market paths 0.54, legacy 1.43 points. Only three of the six (capital gains tax, inheritance tax, stamp duties; 1.70 of 8.11 points at the base) can follow wealth, so "eta = 1 for all five" moves the six through those three.

## Realism (section 10)
`python -I results/209c-retired-tax-switch/realism.py` writes `realism.csv`. Each cell is the lowest to highest value over the 27 schedules. History (174r, 206r; 43 outturn years): sd of the annual change 0.38 (six together) and 0.35 (income tax); the six's range 2.7 points. "Typical movement" is read here as that sd against the band 0.3 to 0.4. Shares are percent of paths. Income tax is computed for this report only. One walk of 81 (household with market paths, tau_m 0.9, k_ln 2, ratio 0.25) is refused by the model's I1 check with the switch off, also on `main` before this change (`44c6593`); it is left out. The rerun on `3ab46bf` gives the same `realism.csv` byte for byte.

| arm | eta | series | median sd | sd below 0.3 | sd 0.3 to 0.4 | sd above 0.4 | median range, 100 y | range over 2.7, 100 y | median largest 43 y range | over 2.7, 43 y | median path range |
|---|---|---|---|---|---|---|---|---|---|---|---|
| household | 0.5 | six | 0.00 to 0.01 | 100 | 0 | 0 | 0.04 to 0.26 | 0 | 0.04 to 0.24 | 0 | 0.04 to 0.26 |
| household | 0.5 | income tax | 0.01 to 0.05 | 100 | 0 | 0 | 0.24 to 1.60 | 0 | 0.24 to 1.52 | 0 | 0.24 to 1.60 |
| household | 1 | six | 0.00 to 0.02 | 100 | 0 | 0 | 0.07 to 0.48 | 0 | 0.07 to 0.45 | 0 | 0.07 to 0.48 |
| household | 1 | income tax | 0.02 to 0.09 | 100 | 0 | 0 | 0.47 to 2.96 | 0 to 100 | 0.47 to 2.82 | 0 to 100 | 0.47 to 2.96 |
| household, market paths | 0.5 | six | 0.04 | 100 | 0 | 0 | 0.62 to 0.68 | 0 to 0.5 | 0.57 to 0.60 | 0 | 0.08 to 0.30 |
| household, market paths | 0.5 | income tax | 0.25 to 0.26 | 69 to 77.5 | 18.5 to 25 | 4 to 6 | 3.84 to 4.22 | 84.5 to 97.5 | 3.54 to 3.74 | 80 to 91 | 0.48 to 1.86 |
| household, market paths | 1 | six | 0.07 to 0.09 | 98.5 to 99 | 0 to 0.5 | 0.5 to 1 | 1.16 to 1.40 | 6.5 to 13 | 1.03 to 1.28 | 4 to 10.5 | 0.16 to 0.54 |
| household, market paths | 1 | income tax | 0.45 to 0.56 | 6 to 10.5 | 10.5 to 25 | 64.5 to 83 | 7.21 to 8.74 | 100 | 6.44 to 7.96 | 99.5 to 100 | 0.98 to 3.39 |
| legacy | 0.5 | six | 0.04 to 0.05 | 100 | 0 | 0 | 1.04 to 1.12 | 0 to 0.5 | 0.83 to 0.90 | 0 | 0.67 to 1.02 |
| legacy | 0.5 | income tax | 0.24 to 0.33 | 38 to 97.5 | 2.5 to 45 | 0 to 19 | 6.46 to 7.01 | 99.5 to 100 | 5.17 to 5.59 | 99 to 100 | 4.16 to 6.34 |
| legacy | 1 | six | 0.05 to 0.09 | 98.5 to 100 | 0 to 1 | 0 to 0.5 | 1.53 to 1.69 | 0 to 10.5 | 1.25 to 1.49 | 0 to 9 | 1.07 to 1.43 |
| legacy | 1 | income tax | 0.34 to 0.57 | 3 to 23 | 16.5 to 57.5 | 19.5 to 80.5 | 9.56 to 10.51 | 100 | 7.77 to 9.31 | 100 | 6.69 to 8.89 |

Reading, descriptive:
- The six move less year to year than history in every case (median sd at most 0.09 against 0.38), because only 1.70 of their 8.11 points follow wealth and the model has no policy changes. Their range exceeds 2.7 points on at most 13% of paths.
- Income tax at eta 1 on return paths leaves the history band: in every schedule all legacy and household-market-path paths range over more than 2.7 points in 100 years (median 7.2 to 10.5), and nearly all do within 43 years. At eta 0.5 most still do. This is the case 208c should read before it uses a non-zero eta for income tax. The 2.7-point figure is the six's, applied to income tax as a yardstick only; no income tax range band is set in the specification.

## Time
No speed claim; the cost of the change. All rows were measured on old bases, before the rebase on `3ab46bf`. 2 cores, X86_V4 disabled. Switch-off rows: `03b2917` against the branch, one session. Single readings of the same evaluation spread by up to 20% (`eval_leg_20` 1.79 to 2.17 s; two single pairs gave ratios of 1.08 and 1.11, three alternating rounds 1.03 and 1.04). The switch-on rows were measured on an earlier base, `44c6593`.

| case | before | after | ratio |
|---|---:|---:|---:|
| `quick`, five points, workers 1, switch off (wall, one run each) | 749 s | 756 s | 1.01 |
| `rough`, switch off (wall, second pair, one run each) | 15.4 s | 14.9 s | 0.97 |
| `eval_hh_20`, switch off (best of 7, three alternating rounds) | 3.07 s | 3.17 s | 1.03 |
| `eval_leg_20`, switch off (best of 7, three alternating rounds) | 1.79 s | 1.86 s | 1.04 |
| `root_1_20`, switch off (best of 5) | 6.60 s | 6.49 s | 0.98 |
| one evaluation, three taxes on / off, household 20 paths | 3.43 s | 3.55 s | 1.04 |
| one evaluation, on / off, legacy 20 paths | 2.06 s | 1.99 s | 0.97 |
| one evaluation, on / off, legacy 1,000 paths | 38.4 s | 38.8 s | 1.01 |

The `quick` budget (`QUICK_BUDGET_S` 1,589 s) is an Actions figure and was not measured there. Household 1,000 paths with the switch on was not timed.
