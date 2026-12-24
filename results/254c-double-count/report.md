# 254c: does reinvesting the yield (247c) double count what saving already retains?

Analysis only; nothing under `model/` changes. Scripts `trace.py` (the household account, no model run beyond reading the hook's state), `corrected.py` (the 247c sweep with the overlap taken out), `tables.py`. Files: `terms.csv`, `trace.csv`, `overlap.csv`, `split.csv`, `ons.csv`, `mapping.csv`, `uniform_check.json`, `corrected_{low,high,uniform}.json`. Same point as 247c: household arm, `median_mid`, 217c schedule, seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0. One seed: directional only.

## Answer
- **Yes, it double counts, and by a lot on pension.** The arm's saving rule is `sav × income` to net financial and `acc × income` to pension (`household_step`, convention A: saving carries the retained yield once). `acc` is D.8 over B.6g (4.83%), and in the national accounts D.8 (£86.9bn, 2024) is almost the whole of the investment income on pension entitlements (£93.9bn): the accrual *is* the retained pension yield, plus net contributions of about zero. In the arm the pension accrual (£100.5bn) is already 64% of the yield on the pension stock (£158.0bn at 4.26115%). 247c then credits s × y on top as a gain.
- **The overlap is 34 to 39% of s × y at s 100 in year 1, 38 to 45% at s 85, 52 to 61% at s 50** (low and high reading of non-pension saving, below). It is mostly pension (51 to 78% of the pension part), almost none of net financial in the low reading (3 to 6%). It falls with time as the reinvested wealth compounds faster than income: 11 to 13% at s 100 in year 30.
- **The growth rates and boundaries quoted for s of 50 and 85 are too high.** With the overlap taken out (a rerun of the arm, not an interpolation), s 50 gives 0.40 to 0.53% a year (247c: 1.07), s 85 gives 1.54 to 1.60% (247c: about 2.1, between its s 80 and 90), s 100 gives 2.11 to 2.14% (247c: 2.62).
- **The corrected s for the 236r targets: 1.1% a year needs s of about 70 to 72% (247c said 51%); 2.1% needs s of about 99 to 100% (247c said 85%).** Read s as the total share of the yield the household reinvests; 247c's s is the share *added to* what saving already retains.
- **So the author's lean to 100% or nearly is the 2.1% high case, not a stretch beyond it.** s 100 now lands at 2.1% a year, at the top of the 236r range, not 0.5 points above it.

## 1. Where the yield enters (term table, year 1, billions; `terms.csv`)
| Term | £bn | % GDP | Where | Yield? |
|---|---|---|---|---|
| Holding gain, property | 91.6 | 4.14 | `gain['property']` (I-D1o); property yield (imputed rent) is not a term | none: housing yield is an unset cross-check |
| Holding gain, net financial | 19.4 | 0.88 | `r − y` = 0.94% on the balance | yield removed (consumed) |
| Holding gain, physical | 0 | 0 | I-D1j = 0 | |
| Holding gain, pension | 34.8 | 1.57 | `r − y` = 0.94% on the SCAPE-basis stock | yield removed (consumed) |
| Saving from income, non-pension | 20.9 | 0.95 | `sav × income`, `sav` 1.0063% (median of the ONS non-pension ratio), to net financial | **retained yield is in here** (income holds interest and dividends) |
| Pension accrual | 100.5 | 4.55 | `acc × income`, I-D1k 4.83% (D.8 over B.6g), to pension | **retained fund income is in here** |
| Yield earned on net financial and pension | 245.4 | 11.10 | `y × balance`, y 4.26115% ('mid' regime) | at s 0 it is not a term: consumed |
| Yield reinvested (247c) | s × 245.4 | s × 11.10 | `household_inputs` adds s × y to the two gains | in CG at s > 0 |
| Change in net wealth (pre-tax) | 267.3 | 12.09 | S + CG | |

The arm credits the class with the return less the yield (`r − y`), so the yield is out of the gain by construction and is "consumed" unless the saving ratio retains it. That is convention A. 247c's s × y puts a part of it back through the gain, without taking out what saving already holds. Nothing in the code adds the same pound twice by mistake (the account closes to 1e-9); the double count is in what the two inputs stand for.

## 2. A median payer over 30 years (`trace.csv`; pre-tax, mean returns; D8 is the middle of the top half of the deciles, taken as the median payer)
Line D8 (millions of pounds per adult), s 0 and s 100:

| | y1 | y10 | y30 | y1 | y10 | y30 |
|---|---|---|---|---|---|---|
| | s 0 | s 0 | s 0 | s 100 | s 100 | s 100 |
| Opening wealth | 0.305 | 0.368 | 0.552 | 0.305 | 0.442 | 1.078 |
| Holding gain (ex reinvested) | 0.0035 | 0.0043 | 0.0064 | 0.0035 | 0.0050 | 0.0114 |
| Reinvested yield | 0 | 0 | 0 | 0.0059 | 0.0108 | 0.0354 |
| Saving, non-pension | 0.0005 | 0.0006 | 0.0008 | 0.0005 | 0.0006 | 0.0008 |
| Pension accrual | 0.0025 | 0.0028 | 0.0039 | 0.0025 | 0.0028 | 0.0039 |
| Change in wealth | 0.0065 | 0.0077 | 0.0111 | 0.0124 | 0.0192 | 0.0514 |
| (saving + accrual) / yield earned | 0.50 | 0.44 | 0.36 | 0.50 | 0.32 | 0.13 |

For the median payer the saving and accrual flows retain half the line's yield in year 1 while the reinvested-yield term credits all of it again: **at s 100 the line's year-1 yield (0.0059) is retained twice, once inside the 0.0030 of saving and accrual and once as the reinvested term.** By year 30 the ratio is 13% because the reinvested term has grown with wealth and the saving term with income only. The all-lines trace (rich lines included) is in the file; its ratio is 0.50 in year 1 and 0.13 in year 30 at s 100.

## 3. The overlap as a share of s × y (`overlap.csv`)
Each line cannot retain more yield than it earns, so the overlap is `Σ min(R, s·y·W) / Σ s·y·W`, class by class, with R = `acc × income` (pension) and R = `share × sav × income` (net financial). The share of non-pension saving that is yield is not observed: **low** takes it in proportion to interest and dividends in B.6g (13.3%, ONS 2024); **high** takes all of it.

| s % | Year | Overlap, low | Overlap, high | Pension part | Net financial part (low / high) | Net new reinvestment, low (£bn of s·y) |
|---|---|---|---|---|---|---|
| 0 | 1 | share of the whole yield retained: 34% | 39% | | | |
| 50 | 1 | 52% | 61% | 78% | 6% / 31% | 59 of 123 |
| 85 | 1 | 38% | 45% | 58% | 3% / 21% | 129 of 209 |
| 100 | 1 | 34% | 39% | 51% | 3% / 18% | 163 of 246 |
| 100 | 10 | 25% | 29% | 36% | 2% / 14% | |
| 100 | 30 | 11% | 13% | 16% | 1% / 7% | |

At s 0 there is no reinvested term, so the overlap is not defined; the row shows the share of the whole yield the saving rule retains (the 34 to 39% that the 247c s ignores). The overlap is not zero under any reading: the pension part alone is 51 to 78% of the pension yield reinvested in year 1.

**National-account cross-check (`ons.csv`, 2024):** B.6g £1,801bn; D.8 £86.9bn; investment income payable on pension entitlements (KZK9) £93.9bn, so D.8 is 93% of it; interest £98.2bn and dividends £142.0bn (13.3% of B.6g). The arm's pension yield on the SCAPE stock is £158.0bn (KZK9 is 59% of it), so the arm's accrual of £100.5bn is 64% of the arm's pension yield. The low and high readings bracket what saving can be; neither can be tested against a line-level observation (the sector flows are aggregates, 104r).

## 4. Passive gain against saving, against the UK evidence (`split.csv`)
UK evidence (Resolution Foundation, in OA-20261202-03): about three quarters of the rise in wealth over GDP is passive gain and one quarter active saving. It is a share of the *change in the ratio* over four decades, not of a year's flow, so this is an order of magnitude comparison. Share of the change in net wealth, all lines, years 1 to 10:

| s % | Passive, as run in 247c (reinvested yield counted as gain) | Passive, yield booked as saving (convention A) | Saving, yield booked as saving |
|---|---|---|---|
| 0 | 55% | 55% | 45% |
| 50 | 71% | 37% | 63% |
| 85 | about 78% | about 29% | about 71% |
| 100 | 80% | 27% | 73% |

(s 85: between s 80 and 90 in `split.csv`.) **As run, s of about 70 to 100 gives the UK 75/25 split; but the reinvested yield is saving under convention A, so booked as the national accounts book it the arm's passive share falls the more of the yield is reinvested (27% at s 100).** The UK split is therefore evidence for holding gain, not for yield reinvestment: the 237c central case (1.82 points of extra holding gain on every class) gives about 76% passive in year 1 (145.8 + 0.0182 × 12,697 = 377 of 498; arithmetic on the year-1 flows), the 2.1% case about 83%. That is a finding for the guru: the 75/25 evidence agrees with 237c's holding-gain route and disagrees with the yield route.

## 5. The corrected s (`mapping.csv`, `corrected_*.json`)
A rerun of the arm: per line and year the extra credited is `max(s·y·W − R, 0)` instead of `s·y·W`; the wrapper with R = 0 (case `uniform`) reproduces 247c (failure shares at x 1 to 10 equal at s 50, within 0.005 at s 100; growth 1.070 and 2.619 against 1.07 and 2.617).

| | s (total share reinvested) | Growth %/yr | Boundary x | Success x 5% | 247c s for the same growth | Interpolated from 247c: boundary x, success x 5% |
|---|---|---|---|---|---|---|
| **1.1% target, low** | **70.2** | 1.10 | 3.21 | 56% | 51.3 | 3.25, 53% |
| **1.1% target, high** | **72.3** | 1.11 | 3.11 | 54% | 51.8 | 3.26, 53% |
| **2.1% target, low** | **98.8** | 2.10 | 5.06 | 75.5% | 85.3 | 5.37, 77% |
| **2.1% target, high** | **99.7** | 2.10 | 4.69 | 72.5% | 85.4 | 5.38, 77% |
| s 50, low / high | 50 | 0.53 / 0.40 | 2.57 / 2.44 | 43.5 / 41% | 25.9 / 19.7 | 2.5 / 2.4, 40 / 36% |
| s 85, low / high | 85 | 1.60 / 1.54 | 3.95 / 3.67 | 64.5 / 58.5% | 69.5 / 67.7 | 4.07 / 3.96, 65 / 64% |
| s 100, low / high | 100 | 2.14 / 2.11 | 5.08 / 4.71 | 75.5 / 72.5% | 86.7 / 85.7 | 5.51 / 5.41, 78 / 78% |

The "interpolated" columns read the 247c table at the labelled s that gives the same growth (linear, so approximate) and are **interpolated**; the first four columns are runs. Equal growth does not give equal boundary: at the 2.1% target the interpolation reads 5.4 where the rerun gives 4.7 to 5.1, because the extra gain in the rerun falls on the lines with least saving (the rich), where the overlap is least and the base is largest, and in the 247c route it falls on all lines. Use the rerun. Fund failure at x 5% is 1 to 2% in every case (as in 247c); the share of paths with L at zero in year 100 is 21 to 23% at the 1.1% target and 5.5 to 7.5% at the 2.1% target (247c at s 50: 22%; at s 85: about 5%, between s 80 and 90), so "does L run dry" keeps its answer from 247c at equal growth: sometimes at 1.1%, rarely at 2.1%.

**Effect on 247c's headline.** At the 247c labels the corrected s 85 reads 1.6% a year and 3.7 to 3.95 for the boundary, against about 2.1% and about 5.3 in 247c (between its s 80 and 90); the author's s 100 reads 2.1% and a boundary of 4.7 to 5.1, against 2.6% and 6.7. The 247c boundary of 6.7 at s 100 was an overstatement of 1.6 to 2.0 points of x.

## What this does not settle
- The share of non-pension saving that is yield is bracketed (low, high), not observed. The pension part is the larger and the better supported (D.8 against KZK9).
- Reading R as the year's saving flow assumes the saving rule's retained yield stays the same as wealth grows; with saving tied to income and the yield tied to wealth, the overlap shrinks over time (the rerun does this line by line, year by year).
- Pre-tax trace and overlap; the rerun is taxed. The ledger's class returns and the fund's safe return stay at their 217c values in the rerun (the safe return changes no measure, 247c).
- Saving scenarios 'min' and 'max' (−2.6% and 13.5% of income) are not run; at 'max' the non-pension saving alone exceeds the yield on net financial and the overlap there is larger.
- **Proposal, not a fix (nothing under `model/` changed):** if the author wants "share of the yield reinvested" to mean the total, the gain credit in `household_inputs` should be replaced by the flow `max(s·y·W − R, 0)` per line and year, which is what `corrected.py` does by wrapping `HouseholdHook._year`. The exact lines are in `corrected.py` (`_year`, lines marked `ex_nf`, `ex_pe`, `g2`); folding them into `arm.py` is a model change for a brief, with a register row for s and for the non-pension share.

## Reproduce
`NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/254c-double-count/trace.py` (about 1 min), `... corrected.py` (about 6 min for the three cases; `--cases low` for one), `python -I results/254c-double-count/tables.py`.
