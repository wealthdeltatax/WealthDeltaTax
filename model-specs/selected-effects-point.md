# The selected-effects point (342c): the author's judgement, not a forecast

288c is the grounded, effects-zero reference with the sweeps around it. This sheet is where the author, having read the sweeps, selects the effects to run together **once**, against the reference. It never replaces the reference; the combined point is always shown beside it and labelled "the author's judgement, not a forecast". The model measures the fiscal consequence of a stated effect; it does not estimate that the effect is real (`model-specs/effects.md`).

How to use it: fill the **selected value** column (a number in the lever's own unit; `0` means no effect, and for `e` the value `1` means today's spending growth). For every non-zero value fill the mechanism, the evidence and note, and the confidence (`high`, `medium`, `low`). Then check it: `python3 project/tools/check_selected_effects.py model-specs/selected-effects-point.md --emit selected.json`. The check fails if a non-zero row lacks its text, or if two selected effects that count the same gain have no ruling in the rulings table. The run (`results/292c-headline/run.py --selected selected.json --grounded results/181c-final-run/<run>/headline.json`) is stage S2, after the author's selection.

## The selection sheet
| lever | key | channel | range swept in 288c | selected value | mechanism | evidence and note | confidence | overlaps with |
|---|---|---|---|---|---|---|---|---|
| E1 output level, % | effect_level_pct | GDP level once, asset prices once (pass 0.5) | -10 to 10 | 0 | | | | E3, E4, capital allocation (A) |
| E2 extra growth, points a year | effect_growth_pts | GDP growth and asset returns together, every year | -1 to 1 | 0 | | | | E1 (level against growth: the same gain counted once as a level and again as a rate) |
| E3 productivity, % | effect_productivity_pct | output per hour, level gain over 20 years (pass 0.5 x capital share 0.4) | -10 to 10 | 0 | | | | E1, E4, capital allocation (A) |
| E4 efficiency, % | effect_efficiency_pct | less friction in tax decisions, the end of NI on both sides; level gain over 20 years | -10 to 10 | 0 | | | | E1, E3, capital allocation (A) |
| B1 base growth, points a year | effect_base_pts | taxable wealth accrual only (households' real return) | -2 to 2 | 0 | | | | M1 (the same channel), capital deepening (K) |
| M1 inbound investment, % a year | effect_inflow_pct | taxable wealth only, for the first 10 years | -2 to 2 | 0 | | | | B1 (the same channel) |
| T1 shock dampening, share | effect_shock_absorb | the fall in payers' wealth in a bad year | -1 to 1 | 0 | | | | none |
| S1 spending share | effect_spend_share | the replaced revenue the fund must pay | -0.5 to 0.5 | 0 | | | | e (spending-growth scalar), S1d |
| S1d debt-service inflow, % of GDP | effect_debt_pct | an extra inflow into the fund, phased in over 20 years | -1 to 1 | 0 | | | | S1 (both count a fiscal saving from a smaller burden) |
| spending-growth scalar e | effect_spend_elast | the growth of the replaced spending against GDP | 0.5 to 1.5 | 1 | | | | S1 |
| R1 erosion, % of base at a 1% rate | effect_erosion_pct | tax, refunds and death receipts, rising with the rate (496c) | -50 to 50 | 0 | | | | B1 (both change what is taxed) |
| R2 top-band migration, % a point of rate | effect_migration_pct | the same receipts, top band only (496c) | -5 to 5 | 0 | | | | R1 |
| R3 departures at launch, % of launch payers | effect_exit_pct | holders gone from year 1 (564c); needs `effect_erosion_household` on, and a non-zero value is selected with it | 0 to 100 | 0 | | | | R1, R2 |

Constants (`model/model_v3/levers.json`, judgement; they act only when an effect is non-zero): `effect_asset_pass` 0.5, `effect_capital_share` 0.4, `effect_ramp_years` 20, `effect_inflow_years` 10. Changing one is a separate decision, not part of this sheet.

## Overlap groups (the check reads these)
Two selected effects in the same group count the same gain unless the author rules otherwise:
- **level:** E1, E3, E4 (each a one-off output level gain; the same gain from allocation, productivity or friction must be counted once). Capital allocation (A) is not a lever: its mechanism is read through E3 or E4 (`model-specs/capital-allocation-note.md`), so a selection for it is made on one of them.
- **growth against level:** E1 or E3 or E4 with E2.
- **taxable base:** B1, M1.
- **fiscal saving:** S1, S1d, e.

## Overlap rulings (the author fills; the check needs one row per overlapping pair of non-zero selections)
| pair | ruling | by | date |
|---|---|---|---|
| (none yet) | | | |

A ruling is `keep <lever>` (the other is then set to 0), `split` (the two values together equal one gain, stated in the note) or `distinct` (with the reason the gains differ). The check accepts any of the three words at the start of the ruling.
