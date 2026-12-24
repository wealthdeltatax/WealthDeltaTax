# 410c: required taxes that fall as a share of GDP

Run 49481573517, brief 410c, commit f9c3d5ce (artifact zip sha256 46d3868ac0d6ff530858bf791ec9a8c16f83e24b31b10c83b0c654b95bd1929c). Constant levy 2.82% of GDP, x 23.7 (a) and 49.4 (b), `fund_cost: government`, 200 paths x 3 seeds pooled (600 paths a cell), 300 years. Full tables: `tables.md`. **Every size is an assumed effect; none is estimated.** R is a percent of the required tax D (the guru's reading: relative to D, not GDP points; at today's receipts R 1% is about 0.31% of GDP). Rules: `model-specs/effects.md`. Predictions written first: `predictions.md`. "Breach" is a political or a fund failure in the path (in every cell here it equals the political failure, since fund failures are a subset of those paths or nil).

## Checks
R 0, adm 0 and paydown 0 give 0 differences against the base (every record field, both situations, 1,000 paths, horizon 100); every 311c lever at 0 gives 0; R 10 and paydown 0.25 change the run (live). **The base does not reproduce 268c's stored counts** (a political 212, fund 2 against 236 / 2; b 184 / 0 against 193 / 0): the same numbers come out on `main`, so changes between 321c and 407c moved the base, not 410c (`project/brief-suggestions.md`). The run used `--no-expect-reproduction`; the base cell here (a: six 40 / 54, nine never 17.7%) is 321c's (19.5%) after that drift.

## Findings
- **The six do not move**, in either situation, at any R, N or channel (a 40 / 54, b 21 / 23): they are set by the pace floor (321c). Nor does N: at R 10 the shares differ by at most 0.4 points between N 10, 20 and 30.
- **Situation a, the nine's tail and the breach respond, slowly.** Single channel (c 1), nine never / breach: base 17.7% / 48.8%; R 2 17.3 / 47.0; R 5 16.7 / 45.0; R 10 15.0 / 40.8. All three (c 2.785): R 2 16.5 / 44.3; R 5 13.2 / 38.3; R 10 6.5 / 26.3. About 22 points of breach per 28% of D.
- **Situation b: the nine never fail; the breach falls fast.** Breach 23.0% at base; single R 5 18.3, R 10 13.0; all three R 2 16.8, R 5 8.3, R 10 1.8.
- **The proactive council already removes the breach** (0.0% in every cell, both situations), so R has nothing to move there; it still lowers a's nine never (11.5% at R 0; 8.7% single, 4.3% all three at R 10). The nine's median year falls by 1 to 6.
- **Pensions and NI (c 0.785)** do about three quarters of the single channel on breach (the fall from base at R 10: 5.8 points against 8.0 in a, 7.7 against 10.0 in b).
- **Endogenous interest (the one new mechanism).** The saving is 0.8 to 1.2% of GDP a year in a and 1.2 to 1.4% in b (the debt cap, 85.2% of GDP at 1.75%, binds at about 1.5%). `moved` (the paydown leaves the earning reserves) **harms** and the harm rises with the share: a nine never 20.8 / 25.0 / 27.8% and breach 56.0 / 62.5 / 67.2% at 0.1 / 0.25 / 0.5, because the fund's return is above the 1.75% it saves. `held` (the same pound counted twice, an upper bound) helps: nine never 17.0 / 15.0 / 12.8%, breach 43.8 / 40.0 / 37.8%. **The sign depends on what the paydown does to the fund's return; the model does not decide it.**
- **Other arms.** Administration 0.5 to 1%: under 0.6 points. Capital share 0.34 to 0.45 under E3 5%: nine never 19.7 / 19.8 / 19.8% (no effect). `line_growth: cohort` raises a's breach to 51.5% (R 0) and b's to 32.7% (from 23.0), and R 5% takes 3 and 6.7 points off it. The size-dependent return (401c, M 2 x GDP, floor 1%) raises a's breach to 98.3% and b's to 83.2% at R 0; R 10 takes 1.6 and 18.9 points off, more than without it in b (the fund is large, so a lower D matters more).
- **Where a channel stops mattering.** None does inside R 0 to 10: breach and nine never fall monotonically with no flattening, in both situations. `tables.md` section 4 is misleading for b (nine never is already 0.0% there, so "from R 1" is trivially true): read the breach columns instead. The six never respond.
- **Payers at year 100** (the brief's measure) are constant across every cell (52,093 in the model's count, 2.00 times year 1; 41,674 and 1.60 under cohort lines, 46,883 and 1.80 in b): the payer walk is set by the wealth process, not by the replacement rule. Not informative here; reported as asked.

## Predictions scored (`predictions.md`)
| Id | Result |
|---|---|
| P1 | Right: the six's median and P90 are unchanged in every unreactive cell (39.5 in two endogenous `moved` cells). |
| P2 | Right: b's six unchanged even at R 10, N 10, all three. "No R shortens the six" holds. |
| P3 | Partly wrong: R 5 16.7% is in the guessed 14 to 17; R 1 17.5% is under the guessed 18 to 19.5 only because the base drifted to 17.7%; R 10 15.0% is above the guessed 9 to 13. The single channel is weaker than guessed. |
| P4 | Half right: breach 26.3% is 22.5 points under base (guess at least 20); nine never 6.5% is above the guessed 4%. |
| P5 | Right. |
| P6 | Right. |
| P7 | Mostly right: pensions are 0.72 (a) and 0.77 (b) of the single channel on breach; on nine never 0.56, inside the noise of 600 paths. |
| P8 | Mixed: breach has nothing to move (0.0%); nine never falls as much under the proactive council as the unreactive (single R 10: 2.8 against 2.7 points), the all-three case less (0.64). |
| P9 | Right. |
| P10 | Wrong: `held` at 0.5 (nine never 12.8%, breach 37.8%) does more than the single channel at R 10 (15.0%, 40.8%); the saving compounds inside the fund. |
| P11 | Right. |
| P12 | Right. |
| P13 | Right. |

## Reading
Not a forecast. The channels differ only by weight c, because the pack holds one expenditure total, so (a) interest and (b) health are the same run. The result is a sensitivity: in a, a fifth of D would have to go (all three at R 10) to cut the breach in half, and the nine's tail shrinks from 17.7% to 6.5%, never to zero; in b a few percent suffices. The endogenous-interest mechanism is only as good as its assumption about the fund's return; both readings are reported.

## Files, layer, budget, tripwire
`core/waterfall.py` 354 of 355 (the lever `paydown_setting`, 24 lines), `runner/runner.py` and `fund_switches.py` one field each; `model/model_v3/levers.json` gained five keys (`debt_paydown_*`, `debt_real_rate_pct`, `debt_stock_gdp_pct`); smoke file `410c-debt-paydown-25-percent.json`; test `test_debt_paydown.py` (50 of 70). Ledger row N34, lever-register row, `model-specs/effects.md` section. The tripwire baseline pins no `levers.json` hash (407c).
