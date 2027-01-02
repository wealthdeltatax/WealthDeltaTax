# Economic effect scenarios, stage one: the author's predicted effects as levers

Brief 311c; plan `archive/model-specs/coarse-effects-plan.md`. Written before the code (S1). **Nothing here estimates an effect.** Every lever is an assumption the author may sweep: the model measures the fiscal consequence of a stated effect and the size at which it would change a result (the break-even). A lever at its default 0 changes nothing: the run, its outputs and its bytes are today's (a test, E1). The module is `core/effects.py` (layer 1, numpy only); `runner.core_run` calls it, so `run.py --lever` and the 268c council driver (`replace(ctx, eff=...)`) take the same code.

## What a lever can touch (four channels, nothing else)
| Channel | What moves | Who sees it |
|---|---|---|
| GDP | real GDP growth `gdp_g` (T, P): the GDP index, the replaced taxes' receipts (a fixed share of GDP), the corporate levy (a share of GDP) | the replacement rule, the fund's receipts, the walk's income growth |
| Market | the real asset return paths `g`: asset values and the fund's return | the households' holdings, the wealth tax base, the fund |
| Household only | `g` for the households alone, the fund's own return unchanged | the payers' wealth accrual (taxable wealth), not the fund |
| Fund line | the replaced revenue the fund must pay (S1) and an extra inflow (debt service) | the waterfall |

A rise in output is **not** revenue one for one. Replaced taxes and the levy follow GDP; the wealth tax follows payers' wealth, which follows asset returns; only the share `effect_asset_pass` of an output gain shows in asset values (default 0.5, a judgement, swept 0 to 1). With pass 0 a GDP boost raises what must be replaced as fast as the levy and leaves the wealth tax where it was.

## Constants (levers.json, labelled judgement until a brief gives a register row)
`effect_asset_pass` 0.5 (share of an output gain in asset values); `effect_capital_share` 0.4 (E3: the part of a productivity gain that is profit; the rest is wages); `effect_ramp_years` 20 (E3, E4 and the debt line phase in linearly over this many years); `effect_inflow_years` 10 (M1 runs this many years).

## The levers (default 0; each names its transmission)
Let `L(t)` be the output level gain of a lever in year t (a fraction; year 1 is the first model year, `L(0) = 0`), and `A(t) = 1 + s L(t)` the asset-value index it implies, `s` the pass-through of that lever. Then `gdp_g(t)` becomes `(1 + gdp_g(t)) (1 + L(t)) / (1 + L(t-1)) - 1` and the market return `g(t)` becomes `(1 + g(t)) A(t) / A(t-1) - 1`; several levers multiply.
- **E1 `effect_level_pct`** (percent, -10 to 10): a one-off output level gain, in year 1: `L = b` for every t. Pass `s = effect_asset_pass`. Transmission: GDP level (wages and profits together) and, by the pass, asset prices once; receipts of the replaced taxes and the levy rise with GDP at once.
- **E2 `effect_growth_pts`** (points a year, -1 to 1): extra growth every year: `L(t) = (1 + e)^t - 1`. Pass `s = effect_asset_pass`: asset returns rise by about `s e` a year. Transmission: a lasting change in GDP growth and in asset returns together; this is the one that changes the condition for completing at all (pace.md: take growth against the replaced tax's growth).
- **E3 `effect_productivity_pct`** (percent, -10 to 10): output per hour: a level gain phased in over `effect_ramp_years`, `L(t) = p min(t / Y, 1)`. Pass `s = effect_asset_pass x effect_capital_share`: the wage part raises GDP and the replaced taxes (income tax, NI and VAT follow it) and reaches the wealth tax only through saving, which the model does not move.
- **E4 `effect_efficiency_pct`** (percent, -10 to 10): the efficiency dividend of less friction in tax decisions and the end of NI on both sides: a level gain phased in over `effect_ramp_years` on the calendar, not tied to the share replaced (a coupled rule is a later brief). Pass `s = effect_asset_pass`. Transmission as E1, slower. Its size is read as "output rises by this much once the system has run for the ramp".
- **B1 `effect_base_pts`** (points a year, -2 to 2): taxable base growth beyond GDP (automation and corporate wealth tolerated, the wealth share rising): the households' real return rises by this each year, `g_h = (1 + g)(1 + b) - 1`; the fund's return and GDP do not move. Transmission: taxable wealth accrual only.
- **M1 `effect_inflow_pct`** (percent of payers' wealth a year, -2 to 2, for `effect_inflow_years` years): a positive base inflow of investment and migration; the same size negative is flight and avoidance. Same channel as B1, for the first Y years only. Transmission: taxable wealth only; GDP, wages and the replaced taxes are not moved by it (a conservative reading, stated). The sign is the only difference between the case and its mirror.
- **T1 `effect_shock_absorb`** (-1 to 1): the refund commitment dampens a share of the outflow shock: a household's negative real return in a year is reduced by this share, `g_h = g_h - T1 min(g_h, 0)` (after B1 and M1); the fund's own loss is not. Transmission: the fall in payers' wealth in a bad year (and so the refund it triggers), not its upside. On the council's adverse years A1 and A2 the driver applies the same rule to the scenario's class gains (`dampen`); A3 and A4 only as the draws' own losses. **Below 0** (333c) the loss is amplified by that share (moral hazard: the refund raises risk-taking); an amplified return of -100% or less is refused, not clipped.
- **S1 `effect_spend_share`** (-0.5 to 0.5) **and `effect_debt_pct`** (percent of GDP a year, -1 to 1): government spending falls as the burden on average households falls (the replaced revenue the fund must pay is smaller by this share, from the first step: `b_k` is scaled by `1 - S1` in the rule, so the pounds of every step and `M1d` scale and the share replaced `phi` does not), and the fund lowers borrowing and interest (an extra inflow into the fund, `debt` percent of GDP phased in over `effect_ramp_years`, added to the levy line). Transmission: the cost the fund meets and its inflow; no change in wealth or GDP. **Below 0** (333c): S1 raises the replaced revenue the fund must pay by that share (demand for welfare and health does not fall, or rises); `effect_debt_pct` is a borrowing cost the fund carries, taken from the levy line, so M1b falls. Where the cost is larger than the year's taxes and levy (possible with the `credited` or `tranche` levy, nil in loss years), the waterfall, unchanged, carries the excess into the next year's refunds due: it is paid then from S, then L, and what they cannot meet counts as unpaid refunds. A known limitation: a borrowing cost recorded as a refund.

## Zero equals today
`setting(levers)` returns None when every size is 0 (the constants are not read); `core_run` then runs no line of this module. A lever at 0 with another on changes only the other's effect (a test, E2). Household-side levers (B1, M1, T1) reach the households through the market paths: every `--fund` run and the council's have them; under fixed class gains (the feasibility map, `--fixed-gains`) the household arm's gains are constants and these three change nothing there (stated, not refused: the map runs on fixed gains by design).

## Output and break-even (S3, S4)
Per lever and both situations: the six's and the nine's median time to replace and never-share, fund failure and political failure, the bloc (M16) at year 30. The 310c severity marks are merged and are not in the stage-one study. The **break-evens** of a lever (author, 2026-12-08, replacing the first targets of 50 and 25 years, which the base already met) are the size that saves 5 and 10 years on the six's median against the base (from the start year, and by calendar year), the size at which the nine's never-finish share falls to 10% and to 5% (situation a, base 19.5%), and the size at which the six are within 25 years in 90% of paths, found on a grid of sizes by linear interpolation; "at base" where the base meets it; if no size in the range reaches it the report says "not reached in range", never an extrapolation. Combinations: E4 with B1, and E4 with T1, at their break-evens.

## Not in
Behaviour simulated, political durability, institutional stress, a coupled retirement rule, and any claim that an effect is real.


## S1-spend-elasticity: the spending-growth scalar `effect_spend_elast` (brief 321c)
**Assumed, not estimated.** 311c's S1 cut the replaced revenue by a fixed share from the first step (a level). The author's hypothesis is different: government spending does not have to grow with GDP, so the replaced revenue `b_k(t)` grows more slowly than GDP. The scalar `e` (`effect_spend_elast`, default **1**, range 0.5 to 1.5) sets the growth of `b_k`: `b_k(t) = b_k(0) (G_t / G_0)^e` with G the GDP index; with e = 1, `b_k` follows GDP one for one (today, 0 differences, bytes unchanged). With constant GDP growth of 1.57%, `b_k` grows at e times that. e below 1 is the hypothesis (spending grows slower than GDP); e above 1 is the opposite sign (the ageing and automation drift of 308c: spending rising faster than GDP).

**Ramp.** The exponent builds in over `effect_ramp_years` (20): in year index t (1-based; year 1 has no growth step) the year's GDP growth ratio is raised to `1 + (e - 1) min(t / Y, 1)`, so the factor on the GDP-following base is `F(t) = prod_(s<=t) (G_s / G_(s-1))^((e - 1) min(s / Y, 1))`, `F(0) = 1`. The claimed health, welfare and pension effects take time; the ramp is a judgement (the same constant as E3, E4 and the debt line).

**Where it enters.** `core/replacement.py` `Replacement`: the base receipts of every replaced tax in year t are `pct_k / 100 x F(t) x GDP_t` (the same factor for every tax, so the shares replaced, the retirement order and the weights `phi_group` do not change); `m1d` and `m1e` (percent of GDP) carry the factor. `core/effects.py` hands `elast` and the ramp to the rule as it hands S1's `spend` (`fund_kw`); it needs the replacement rule on. With e = 1 the factor is not applied (the arrays are the ones of today). It multiplies S1's `(1 - spend)`: the two both lower the replaced revenue, so they overlap (a double count if read as separate sources: S1 is a level from year 1, e a growth path).

**Channels.** The author names three mechanisms. The scalar does not split them. The interest channel (lower borrowing, lower debt service) is carried by `effect_debt_pct`, a level inflow into the fund, not by e: interest is a flow the fund receives, not a part of the replaced revenue. A growth scalar is the right shape for the welfare, health and pension channels: each is a part of spending that grows with the population served and the cost per person, so its share of GDP drifts, and the effect of fewer hardships builds over years; a level cut does not describe a drift. Splitting e into the three needs data the pack does not hold (out of scope).

**Size in units the author can compare.** Today's total public expenditure is 36.82% of GDP (the pack's `public_expenditure` total row, fiscal year 2019, the share the context carries). If total spending took the factor F, with constant GDP growth of 1.57% a year and the 20-year ramp, its share of GDP at year 50 and year 100 would be:

| e | factor, year 50 | spending share, year 50 | factor, year 100 | spending share, year 100 |
|---|---|---|---|---|
| 0.5 | 0.729 | 26.9% | 0.494 | 18.2% |
| 0.6 | 0.777 | 28.6% | 0.569 | 20.9% |
| 0.7 | 0.828 | 30.5% | 0.655 | 24.1% |
| 0.8 | 0.881 | 32.5% | 0.754 | 27.8% |
| 0.9 | 0.939 | 34.6% | 0.869 | 32.0% |
| 1 | 1.000 | 36.8% | 1.000 | 36.8% |
| 1.1 | 1.065 | 39.2% | 1.151 | 42.4% |
| 1.25 | 1.171 | 43.1% | 1.423 | 52.4% |
| 1.5 | 1.371 | 50.5% | 2.024 | 74.5% |

(The model applies F to the six and the nine taxes' receipts, not to total spending; the table reads e as the drift of the whole of spending, to compare with evidence.)

**Zero equals today.** e = 1 is the default and `setting` returns None when every other lever is 0 as well; a run with e = 1 and another lever on changes only the other lever's effect. Break-evens, the gap (payers' wealth growth against the growth of the replaced revenue) and the package are the study's (`results/321c-effects-spending/`).


## Required-tax sweep (brief 410c): the channel rules
Written before the code (S1). **Every size is assumed; none is estimated.** D is the required tax: the replaced revenue the fund must pay, `D_t = sum_k phi_k b_k(t)` over the nine taxes. R is a share of the required-tax path (relative to D, not GDP points: the guru's reading; the author may rule otherwise). At today's receipts the nine are 30.96% of GDP, so R 1% of D is about 0.31% of GDP.

**Ramp.** `b_k(t)` is multiplied by `1 - c R min(t / N, 1)`, t the model year from 1, then held. R in 0, 1, 2, 5, 10%; N in 10, 20, 30. The factor is the same for all nine taxes, so shares replaced, order and weights do not change. It is applied by the study driver on the factor `replacement.factor` returns (no lever); S1 is 0 and e is 1 in every cell (321c: they are not stacked on a channel).

**The channels and their weight c.** The pack holds public spending as one total (no split by function), so R cannot be turned into each channel's own budget: under the relative-to-D reading a channel's R **is** R of D, and the channels differ only by the rules below.
| Channel | c | Rule |
|---|---|---|
| (a) interest, exogenous | 1 | plain |
| (b) health and social care | 1 | plain: **the same run as (a) exogenous**, reported once |
| (c) pensions and NI | 1 - w_NI = 0.785 | the net rule below |
| all three | 2.785 | the three savings added: at R 10% this is 27.85% of D |

**Net rule for pensions and NI (written before any code).** Compulsory NI is one of the nine: it is revenue the fund already replaces in full, so a smaller pension bill is not counted again against NI's own receipts. The saving is R of the required tax **excluding** NI: `R (D - b_NI)`, with w_NI = 6.658 / 30.958 = 21.5% of the nine's base (the pack's receipts), spread pro rata over the nine as one factor. NI is counted once, as revenue replaced.

**Endogenous interest (the new lever, off by default).** `debt_paydown_share` q (0, or up to 0.5): each year the fund's liquidity retires debt `P_t = min(q (S_t + L_t), B GDP_t)` (opening reserves; B, the debt stock, 85.2% of GDP, JST R6 GBR `debtgdp` 2019). The interest saved, `i P_t`, is cash into the fund's year with the receipts, i = 1.75% real (JST R6 GBR government bond total return less CPI, geometric mean 1871 to 2020). i and B are constants in `levers.json`, not swept. P is recomputed each year: there is no separate debt account. The saving enters the fund rather than lowering D (the 311c debt line's route), so it also counts in years before any tax is cut. `debt_paydown_fund` says what the retired money does in the fund:
- `moved` (default): the money has left the fund's earning assets. The share `P / (S + L)` of the reserves earns no return; its only income is `i P`. The fund gains only where i is above its own return.
- `held`: the reserves earn the fund's return as before **and** the interest saved arrives. The same pound is used twice: an upper bound, never a result on its own.
This lever is not stacked with the exogenous channel (a): they are two readings of one saving. `effect_debt_pct` is 0 in every cell.

**Other arms (each alone, on the reference cells).**
- Collection and administration: D lower by 0.5% or 1% in every year (assumed, bounded). Being proportional to D it follows the taxes replaced: one constant factor on `b_k`.
- `line_growth: cohort` (338c): the revenue side of the same hypothesis, with R 0 and 5%.
- Capital-share drift: `effect_capital_share` acts only through E3, so the arm is `effect_productivity_pct` 5 with the share 0.34, 0.40 and 0.45. Without E3 the constant changes nothing.
- Size-dependent fund return (401c): off and on (its smoke entry's base 2 x GDP, floor 1%, q 1) across the R grid at N 20.

**Cells.** The 321c base: the constant levy 2.82% of GDP, x 23.7 (a) and 49.4 (b), `fund_cost: government`, 200 paths x 3 seeds, 300 years; the unreactive 268c council and the proactive council (364c, `council_control`, 5 levels, lag 1). Breach share means political failure, fund failure, each reported, and either.

## Loss of base inside the walk and departures (briefs 496c, 564c)
**Assumed, not estimated.** All are 0 or off by default. `effect_erosion_pct` is the change of the base, as a percent of the launch base, at an effective rate of 1% a year (`-50` to `50`), compounding with the rate; `effect_migration_pct` is the percent of the top-band (Rich List) lines gone or arriving a point of effective rate (`-5` to `5`). Each line's rate is its legislated net tax over wealth, a mean of the last `effect_erosion_mean_years` years; the change phases in over `effect_erosion_ramp_years`. As 496c built them they scale tax, cash refunds, death receipts, the state's ledger and the lien; the households' records and the fund units are as if nothing had gone.

**`effect_erosion_household`** (564c; `off` or `on`) reads the lost share as holders who are no longer there. Each holder who stays is unchanged (same wealth, same rate). The year's share also applies to assessed tax, taxed wealth, payer and entry counts and units issued; redemptions, bills paid in units, dividends and units held take the share of the line's units that was ever there. `on` widens both losses to -100.

**`effect_exit_pct`** (564c; 0 to 100; needs the above) takes that share of every line paying at launch out from year 1, with no ramp and whatever the rate. Lines that cross the threshold later are not touched.

Per-holder figures (concentration, burden) do not show any of this. The corporate levy and the replaced revenue do not shrink with the base.
