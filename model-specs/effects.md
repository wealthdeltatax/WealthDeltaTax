# Economic effect scenarios, stage one: the author's predicted effects as levers

Brief 311c; plan `coarse-effects-plan.md`. Written before the code (S1). **Nothing here estimates an effect.** Every lever is an assumption the author may sweep: the model measures the fiscal consequence of a stated effect and the size at which it would change a result (the break-even). A lever at its default 0 changes nothing: the run, its outputs and its bytes are today's (a test, E1). The module is `core/effects.py` (layer 1, numpy only); `runner.core_run` calls it, so `run.py --lever` and the 268c council driver (`replace(ctx, eff=...)`) take the same code.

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
- **T1 `effect_shock_absorb`** (0 to 1): the refund commitment dampens a share of the outflow shock: a household's negative real return in a year is reduced by this share, `g_h = g_h - T1 min(g_h, 0)` (after B1 and M1); the fund's own loss is not. Transmission: the fall in payers' wealth in a bad year (and so the refund it triggers), not its upside. On the council's adverse years A1 and A2 the driver applies the same rule to the scenario's class gains (`dampen`); A3 and A4 only as the draws' own losses.
- **S1 `effect_spend_share`** (0 to 0.5) **and `effect_debt_pct`** (percent of GDP a year, 0 to 1): government spending falls as the burden on average households falls (the replaced revenue the fund must pay is smaller by this share, from the first step: `b_k` is scaled by `1 - S1` in the rule, so the pounds of every step and `M1d` scale and the share replaced `phi` does not), and the fund lowers borrowing and interest (an extra inflow into the fund, `debt` percent of GDP phased in over `effect_ramp_years`, added to the levy line). Transmission: the cost the fund meets and its inflow; no change in wealth or GDP.

## Zero equals today
`setting(levers)` returns None when every size is 0 (the constants are not read); `core_run` then runs no line of this module. A lever at 0 with another on changes only the other's effect (a test, E2). Household-side levers (B1, M1, T1) need the household arm with market paths or the legacy arm; with fixed class gains they would do nothing and are refused.

## Output and break-even (S3, S4)
Per lever and both situations: the six's and the nine's median time to replace and never-share, fund failure and political failure, the bloc (M16) at year 30. The 310c severity marks are not in (310c is not merged). The **break-even** of a lever is the size at which the median time to replace the six (from the start year, and by calendar year) reaches 50 years and reaches 25 years, found on a grid of sizes by linear interpolation; if no size in the range reaches it the report says "not reached in range", never an extrapolation. Combinations: E4 with B1, and E4 with T1, at their break-evens.

## Not in
Behaviour simulated, political durability, institutional stress, a coupled retirement rule, and any claim that an effect is real.
