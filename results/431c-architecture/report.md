# 431c: the refund and replacement architecture (S4)

Code agent, 2026-12-16. Study run 49880592996 (commit `419ecd0`): 2,034 runs, 500 paths, 300 years, seeds 20261118, 20261125, 20261201. The crash scenarios change no refund figure: unpaid paths, draws and claims equal the no-shock cell of the same seed. Data: `runs.csv`, `tables.md`, `meta.json`; switches: `model-specs/refund-architecture.md`; predictions: `predictions.md`. Every setting is a scenario; none is chosen. Figures are years 1 to 100 unless said.

## Answer
- **The three architectures give nearly the same results.** After year 3 no path in A, B or C has a refund the fund cannot pay, so the Treasury backstop and the ring-fence have almost nothing to do. What differs is the gate, not where the refund risk sits.
- **All three keep both promises, by waiting.** Replaced revenue goes unpaid on at most 0.27% of paths in the worst cell. The price is time: at x 34 the six take a median 46 years, and the nine are never fully replaced on 13% of paths.
- **The fund stays large.** At year 100 the median is about 4 to 16 x GDP in A, B and C (mean over cells), 2.0 to 32 x cell by cell.
- **The implausibility is not moved to the public balance sheet.** The largest backstop claim in the cells recomputed is 0.19% of GDP.
- **The council without a gate already keeps both promises here**, with a smaller fund at x 34 and 70, more reversals and more paths that never finish the nine.

## The arms, mean over the 14 cells
`current`: the council as it is (unlimited backstop, no gate). `426c`: its fund-size rule as on `main`. A, B, B0, C at tolerance 1.00; B and B0 equal A to the figures shown.

| Setting | x | Paths with unpaid replaced revenue | Median year, six | Never nine | Median fund at year 100, x GDP | Reversal years | Paused years |
|---|---|---|---|---|---|---|---|
| current | 10 | 0.00% | 96 | 11.1% | 15.7 | 0.0 | 0.2 |
| current | 34 | 0.00% | 41 | 23.8% | 2.5 | 6.0 | 0.1 |
| current | 70 | 0.00% | 24 | 18.0% | 2.6 | 7.8 | 0.1 |
| A | 10 | 0.00% | 97 | 10.3% | 15.7 | 0.0 | 0.4 |
| A | 34 | 0.01% | 46 | 13.1% | 4.4 | 3.0 | 19.7 |
| A | 70 | 0.03% | 29 | 10.6% | 3.8 | 3.6 | 27.4 |
| C | 10 | 0.00% | 97 | 10.3% | 15.7 | 0.0 | 0.4 |
| C | 34 | 0.00% | 46 | 13.1% | 4.4 | 3.0 | 19.7 |
| C | 70 | 0.01% | 29 | 10.6% | 3.8 | 3.6 | 27.4 |
| 426c | 10 | 99.98% | 11 | 20.6% | 0.45 | 52.0 | 70.5 |
| 426c | 34 | 99.96% | 11 | 14.8% | 0.49 | 41.2 | 56.5 |
| 426c | 70 | 99.91% | 11 | 10.0% | 0.51 | 34.7 | 48.5 |

## 1. Refund payment
| Setting | Refunds the fund could not pay | Treasury draw | Peak claim | Unrepaid |
|---|---|---|---|---|
| A, C | at most 0.4% of paths (2 of 500), situation b, years 2 and 3; largest 0.19% of GDP | none exists | none | the refund stays unpaid until cash arrives |
| B (repaid) | same paths | 0.4% of paths | 0.19% of GDP | 0 at year 300 |
| B0 (never repaid) | same paths | 0.4% of paths | 0.19% of GDP | up to 0.002% of GDP at year 300 |
| current | same paths | 0.4% of paths | p99 0 | 0 |
| 426c | 0 | up to 15.8% of paths in a (27% by year 300) | p99 up to 10% of GDP in a single cell and seed | 0 at year 300 (p99) |

- **Peak claim as a multiple of the fund** (B, B0): at most 0.03 x where the fund held anything; on some paths the fund was empty, so no multiple exists. For 426c the p90 is up to 1.6 x in a single cell and seed, years 1 to 100.
- The B and B0 peaks come from 18 no-shock rows recomputed locally (they match the run's mean draw exactly). The crash scenarios start at year 20 and give the same figures; the effects bracket was not recomputed. The run's own p99 claim is 0 in every cell.

## 2. Refund solvency
| Setting | Years after the fill with the fund below provisions plus stress capital | Median years to recover after a crash | Never recovers |
|---|---|---|---|
| A, B, B0, C (x 10, 34, 70) | 0.006% | 4, 7, 18 | at most 0.23% |
| current | 0.006% | 4, 10, 16 | at most 2.3% |
| 426c | 0.8 to 1.2% | 18, 13, 9 | 2.0% |

## 3. Replacement stability
| Setting, x 34 | Years the gate is shut | Cumulative unpaid, p99 | Worst cell, paths with a gap |
|---|---|---|---|
| A | 19.8% | 0 | 0.27% (b, A2, x 70) |
| C | 19.8% | 0 | 0.07% (b, A2, x 70) |
| current | no gate | 0 | 0.00% (0.87% by year 300) |
| 426c | 0 | 282% of GDP | 100% |

- Receipts volatility is the same in every setting (8.6 points): no switch touches the take.
- **Situation:** at x 34 under A the nine are never replaced on 25% of paths in a and 1.3% in b. The never-nine share is mostly a matter of the situation.

## 4. Fund scale
| A at tolerance 1.00, median fund at year 100, x GDP | x 10 | x 34 | x 70 |
|---|---|---|---|
| no shock, a / b | 16.5 / 28.4 | 5.1 / 6.7 | 4.4 / 5.2 |
| A3 (returns 0.5% for years 20 to 59), a / b | 5.5 / 7.5 | 2.0 / 2.1 | 2.1 / 2.3 |
| effects bracket up, a / b | 18.9 / 32.1 | 5.9 / 7.9 | 4.8 / 5.9 |

- **Why it is that large:** cumulative return income is 0.97 to 1.3 x the closing fund (median), so the fund is compounding, not being filled. At x 10 it draws 0.3% a year while earning 3.5% after costs in the median year.
- **Endowment identity** (D - receipts) / (r - g) at year 100: about 1.9 x GDP at x 10 and 3.1 to 3.4 x at x 34 and 70. The fund is above what the gap needs, by much at x 10.
- **Against the asset base** (413c's web readings, not register rows: listed equity 40 x UK GDP at 2025, held at that multiple): 4 x GDP is a tenth of it, 16 x two fifths.
- **By year 300** the median fund is 190 to 2,300 x GDP in every ungated or gated council setting. No asset base holds that: the year-300 sizes are not physical.

## Variants (no-shock cells)
| Variant | x 34: never nine | median year, six | gap paths | fund, x GDP | What it shows |
|---|---|---|---|---|---|
| A, tolerance 1.00, m 0.25 | 9.6% | 36 | 0.0% | 5.9 | |
| m 0 | 15.6% | 35 | 0.0% | 4.5 | less retention, more paths never finish |
| m 0.5 | 5.4% | 37 | 0.0% | 8.4 | and more retention, a larger fund |
| K 1-in-200, 5 years | 9.5% | 36 | 4.9% | 5.9 | a larger ring-fence refuses replacement draws |
| commitment at completion | 0.6% | 93 | 0.0% | 25.6 | very slow six, nearly every path finishes the nine |

Tolerance (14 cells): 0.75 delays the six to 51 years at x 34 and 41 at x 70, from 46 and 29.

## Falsifiers
- **Fund-only meets both promises across severe stresses at a plausible size.** It meets them, apart from the launch-year refunds in B's table. Its size is 2 to 8 x GDP at x 34 and 70 and 5 to 32 x at x 10. Whether that is plausible is the author's judgement; the study does not decide it. The hypothesis that the fund is implausible only because it carries both promises alone **is not supported by the backstop arm**: adding a backstop changes the fund by nothing visible.
- **The backstop claim is as implausible as the fund.** No: 0.19% of GDP at most, repaid.

## Predictions
| | Result |
|---|---|
| P1 the fund pays every refund itself | **Wrong:** 0.4% of paths in b, years 2 and 3 |
| P2 the gate does not add gap paths over `current` | Held: at most 0.07 points (C) |
| P3 the fund stays above 3 x GDP | Held on the mean over cells; single cells fall to 2.0 x |
| P4 a stricter tolerance slows replacement | **Half wrong:** the six are later, but never-nine is slightly lower at 0.75 |
| P5 the ring-fence changes little | Held |
| P6 retention matters more than architecture | Held: 6.0 points against 0.0 |
| P7 completion delays the six more than tolerance 0.75 | Held |

## Limits
- The return is 4.74% on average at any fund size. 413c's share effect is off; with it the large funds would earn less.
- The arms share their refund claims. If real claims were far larger or more bunched than the model's, the architectures could separate; this study cannot show it.
- The ring-fence's stress is read from the run's own paths (foresight). The gate is a test rule, not an actuarial valuation. Backstop credibility is not tested.
- The 426c reference is the rule as built (`commit_basis=as_built`); 426c's other two bases, merged after this run, fail the replacement promise too (its report).
- The `current` setting is not the arms minus the gate only: it has a backstop and no ring-fence. C differs from it by the gate and by having no backstop.
