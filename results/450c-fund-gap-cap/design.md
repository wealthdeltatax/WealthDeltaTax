# 450c S1: the fund cap that follows the residual replacement gap (design)

Status: S1, no code. Stops for the guru. Probe: smoke cell (50 paths, 120 years, a x 34, uncapped, seed 20261118), read-only, nothing committed.

## 1. Definition

F*_t = max(D_t - T_t, 0) / p_t, the 436c break-even fund. The cap ceiling for the residual fund L is

    ceil_t = max((1 + margin) * F*_t - S_t, Lt_t)

so the refund reserve S and the council's own target Lt (n(D + Delta), 213c) are never cut. The release is `max(L - ceil, 0)`, sent through `cap_release` exactly as the other cap forms.

| Symbol | In the code | Unit | Choice |
|---|---|---|---|
| T | `rec[t] - ref[t]` (waterfall inputs) | pounds | **Gross.** Equals M1a + M1b: probe max abs diff 2.3e-13 % GDP. |
| D | `y.D`, the council's `rsum(phi * base)` at `demand(t)` | pounds | The walk's own D, the revenue already replaced. |
| p | r - g, less the running-cost rate o (0.002); floor `fz.RG_MIN` (0.01) | per year | **Net of cost**, as 436c's identity. |
| k | causal window t-k+1..t, mean of T and of D | years | 1, 3, 5; k = 3 first. |

Why gross T with p net of o: cost paid is proportional to the fund (`o/10000 x (S0 + L0)`), so T net of cost shrinks as the fund grows, which makes F* grow with the fund (a feedback). Subtracting o from p carries the same cost with no feedback. This is the 436c choice (`results/436c-fund-rules/run.py`, lines 88 to 99).

`fund_cap_p = r` uses p = r - o instead of r - g - o (the brief's second option; lower F*, so a tighter cap).

p is the cross-path median r - g from `fz.stress`, as 436c, per year, from year t's own return and growth. One difference from 436c: its identity reads year t+1's GDP growth (a one-year peek). The live cap must be causal, so it uses year t's r and g (and the k-window mean for p as for T and D). On the 436c cells this moves F* by a small amount; S2 reports the difference on the reference cell.

## 2. Open point found by the probe: D against M1d

The council's `y.D` (pounds, /GDP x 100) equals the revenue record M1d only until about year 8 to 14. After that they differ on half the cells (max 1.09 % GDP on the smoke, mean 0.25). M1d (`revenue.retire`) retires taxes on the *fill* and *cover test* with b(t); the council's D is phi x `_base(t)`, with reinstatement and the gate. They are two counts of one thing.

Decision proposed: the cap reads `y.D` (the walk's own count, what the fund actually backs). 436c's identity reads M1d, so "margin 0 equals the identity" holds on the toy path (where the two coincide by construction), and on real cells the cap and 436c's diagnostic differ by this gap. S2 adds a unit test that bounds the gap and S3 prints both F* (from y.D and from M1d) on the reference cell, so the guru sees the difference.

Guru to confirm: y.D (proposed) or M1d.

## 3. Accounting and timing in the year walk

`waterfall_fund` order: refunds (S, then L), costs, restore S, `demand(t)` (D, Delta), Lt = max(lA[t], n(D + Delta)), replace (cash, then L), refill, planned draw, then `vars(y).update(...)` and `run_hooks('release')`. The new hook runs in the release step, after `fz.hook` (which sets `y.ceil`) and in the place of `rp.cap_hook`'s ceiling, never together with it.

- D_t: `y.D`, set before the hook, from `demand(t)`. T_t: `rec[t] - ref[t]`, both full arrays. S, L, Lt, Snt: set by `vars(y).update`.
- The release X_c uses `cap_hook`'s own limits unchanged: `(A > 0) & (Lt > 0) & (S >= Snt - TOL)`, limited by `S + L - floor - U - Uo - Dq`, and by `safe_room` for `replace_safe`. So the refund and reserve protections are the existing ones.
- Feedback to disclose: a release into replacement raises D (next year), which raises F*, which raises the next ceiling. The cap is self-loosening. The 336c cost tables show how much of the release is spent, so S3 prints release in % GDP and D's path beside it.
- Records: the existing `cap_cut`, `rebate`, `cap_bound_year`, `cap_skipped`; plus one new, `gap_F` (F* in % GDP), to print F* beside the fund. No new record changes any existing array.

## 4. How it differs

- `fund_cap` (multiple of Lt): a ceiling that follows the council's own target. It cannot see the stock needed.
- `fund_cap_gdp`: a ceiling in % of GDP, constant. Blind to D and T.
- 426c (`fund_size_rule`): ceiling = T + keep - S, committing to D/rg from the take; failed the replacement promise (breach 99.9 to 100%). The new cap differs in three ways: it nets T against D (426c counts D minus the take only in its commitment term), p is net of cost, and the ceiling has a margin that scales F* itself, not a fixed keep.
- Form check: a fourth form in `cap_setting`; setting more than one of the four raises "forms of one cap: set one of them". `check(cfg)` pops `fund_cap_gap` and its three companions, and the runner validates "needs --fund waterfall".

## 5. Council and gate

- Reversal year (`cap_skipped`): the release is skipped, as for the other forms. A reversal means the council is *giving back* revenue; the fund is needed then. Proposed: same rule.
- Gate (`ax.judge`, `ax.open_gate`): the gate reads the fund and may hold a step. The cap releases only L above the ceiling and never changes S, so the gate's input (the fund) moves when the cap bites; the cap does not read the gate. The gate arm is a comparator, not a combination (decision 5).
- The council sees F* as a runway signal only if S1's predictions below show it is needed (decision 3). They show a likely need (the early drain): see 7. Proposed: keep the cap alone in the first version and print the early-drain years in S3; the guru decides in S1's ruling whether S2 adds a runway signal.

## 6. Checks (S2 tests)

1. **Off is a no-op to the digit.** 436c base cell: 162 fields, 0 differ (the 443c check); and the unit test of no hook.
2. **Margin 0 holds the fund at F* on the toy path** with p = r - g - o, T gross, D = y.D, k = 1: constant r and g, D constant, T constant; fund starts above F*, ends at F*, to 1e-9. And never below max(F*, Lt + ...) (floor).
3. Margin m: ceiling = (1 + m) F* - S, on the same path.
4. Forms are exclusive; invalid margin (< 0 or > 1.0), invalid p or k raise.
5. D against M1d bound (section 2).

## 7. Predictions (to be tested, hedged)

Reference cell a x 34, return 4.74, 1,000 paths (436c: uncapped fund 225 % GDP at year 100; identity 289; breach 0.0%; six median year 37; nine median 224; never-nine 39.4%). The smoke gave 201 for the fund and 369 for the identity on 50 paths, so the smoke is only a rough guide.

1. **The cap does not bind at year 100 on the median path at margin 0 to 0.5.** The fund (225) sits below the identity (289): a ceiling of F* or more is above it. So the cap's visible effect is not at year 100. It binds early and on the high-fund paths.
2. **It binds early, where it can hurt.** F* = max(D - T, 0) / p is near 0 while D < T: D is 0 at start and M1d reaches 11.5 % GDP only by year 100. A ceiling that follows F* releases almost the whole fund in the first years, down to the floor Lt (the next step's cost). Expected: large release in years 1 to 20, a faster nine (years saved against uncapped much larger than cap 5's 89 at a, and than cap 3's 154 as the margin falls), but a fund that does not grow: breach and never-finishing share rise, like 426c. This is the main risk and the design cannot rule it out in S1.
3. **Margin 1.0 and k = 5 are the least aggressive.** Even then, expect the fund early below the uncapped path, and at year 100 near the uncapped 225 (the cap does not bind late).
4. **Failure rates.** Unpaid refund: 0.0% as in all 1,248 436c runs (S and the refund order protect it); a Treasury backstop claim on up to a few % of paths at x 10. Share not finishing the nine: between uncapped (39.4% at a x 34) and the 426c outcome (all paths); the cap is "defensible" only if it stays near cap 5's 26.1%.
5. **Pace x 10 binds most, x 70 least** (the 436c gaps: cap 10 nearly inert at x 34 and 70). Return 3.5 raises F* (p smaller, floor 0.01 binding) and so loosens the cap; return 5.5 tightens it.
6. If prediction 2 holds, the verdict on run 11 is: not in the base; a labelled arm only; with a minimum-year or a lookahead on D as the follow-up the guru would have to brief (out of scope here).

## 8. What S1 asks of the guru

1. D from `y.D` (proposed) or M1d (section 2).
2. Reversal year skips the release (proposed) or not.
3. A causal p (year t, window k) instead of 436c's year t+1 peek (proposed).
4. Whether the early-drain risk (prediction 2) justifies adding the runway signal or a minimum year in S2 (proposed: no; measure first, S3 prints the early years).
5. Ceiling floor Lt and S (proposed).
