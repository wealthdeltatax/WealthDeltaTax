# The pace of replacement: what decides the time, and when replacement completes at all

Brief 306c. A reading of the rule in `core/replacement.py` and the waterfall (213c, 215c, 256c, 268c), not a new rule. Every claim below is either an identity of the code or a statement the study of 306c (`results/pace-of-replacement/`) measures; the measured ones carry the run in the report.

## Symbols
- `b_k`: receipts of tax k as a share of GDP (the replaced taxes move with GDP: `Replacement._base(t) = b_k x GDP_t`); `R_Θ = Σ_{k in Θ} b_k` for the target set Θ (the six, then all nine).
- `φ_k(t)`: the share of tax k replaced; `D_t = Σ φ_k b_k GDP_t` (M1d, the revenue replaced); `Δ_t` the cost of the next planned step.
- `x`: the pace, the share of a tax's original receipts a planned step replaces in a year (`I-D8o`, in percent; the planned step is `min(1 - φ_k, m_k x)`).
- `M1a, M1b, M1c`: the individual wealth tax net of refunds, the corporate levy, and the fund's income net of retention; the relief `R_t = M1a + M1b + M1c` (P2). The fund holds a short reserve `S` and a long reserve `L`; `L* = max(3 A, n (D + Δ + X))` (n = 3), pause threshold `p L*` (p = 0.75).
- `c`: the fund's running cost, `o` (20 bp) of `S + L` a year.

## What decides the time
1. **The order sets a floor.** With the council's ascending order the six are replaced one at a time (phase one, "share" pace), so at pace `x` percent a year they need at least `6 ceil(100 / x)` years from the first step, if no year is paused or held: x 23.7 gives 30, x 49.4 gives 18, x 10 gives 60. The floor is a lower bound; the study measures how far the median sits above it (pause years, the stall hold of 256c, and the first-step lag).
2. **Funding decides whether the floor is reached.** A year's planned step is made only if `L >= p L*` after step 6 (a pause otherwise: no cut). `L*` grows with every cut (`n (D + Δ)`, three years of replaced revenue), so the fund must hold about `p n = 2.25` years of the revenue already replaced, and it is filled from the surplus `R_t - D_t - c (S + L)`. A path therefore needs, at each step, a stock of `2.25 D_t` as well as a flow `R_t >= D_t + c (S + L)`.
3. **The flow condition for completing at all.** Replacement of Θ completes only if the relief reaches the revenue replaced and the running cost: `R_t >= R_Θ + c (S + L)` in some year with `L >= p n R_Θ` (the stock). Because `R_Θ` is a constant share of GDP (the replaced taxes grow with GDP, 1.5704% a year real in the model, both situations), the condition is on the take as a share of GDP: `R_t / GDP_t` must rise to `R_Θ`. For the wealth tax part, `M1a / GDP = (take rate) x (payers' wealth / GDP)`: the take grows faster than the replaced tax if payers' wealth grows faster than GDP net of the tax (wealth growth a year, 1.1% in situation a and 2.1% in b by the model's setting, against GDP 1.5704%). Replacement is a matter of time only where this holds.
4. **What the stock needs is drawn down by returns.** A bad run of returns lowers `L`, pauses the cuts, and in a deep one leaves a cost or refund unpaid (a fund failure) or the replaced revenue unmet (a political failure: M1d counts an unmet replacement as replaced, so a "finished" path can be a path that failed).

## What 306c tests (against the 268c council, 300 years, three seeds of 200 paths)
- Item 3 against the draws: for every path, whether the best decade mean of `R_t` reaches `R_Θ` (target six, target nine), and whether the path finishes. The condition is necessary if no path under it finishes; the exceptions are counted and explained (an unmet replacement counts as replaced).
- Item 1: the share of finishing paths at the floor and the median excess, by `x`.
- The split of the never-finishing paths: A the relief never reaches `R_Θ` (the fundamental fails); B the fund is drawn down (a political failure or an unpaid refund or cost); C the pace rule is paused or the hold is on in half the years or more; D other (still climbing).
- The levers, one at a time: pace, levy (tranche net N, constant 2.82%), the schedule's ceiling (294c), the end and the start threshold (299c), the asset return, the running cost `o`. 304c's running-cost rule is not on main and is not built.
