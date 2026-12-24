# 456c S1: the gate steered by the break-even fund, and a late cap (design)

Status: S1, no code, nothing run. Stops for the guru. Sources read: `core/architecture.py` (`setting`, `Waterfall.open_gate`), `core/replacement.py` (`demand`, `judge`, `_reinstate`, `after`, `time`, `full_demand`), `core/waterfall.py` (the year's order), `core/fund_gap.py`, `results/450c-fund-gap-cap/{design,report,verdict}.md`, `results/436c-fund-rules/run.py` (F*), `model-specs/refund-architecture.md`. The 450c `tables.md` is a run artifact, not in the repo: the numbers below are those `report.md` quotes (run 50543448779).

## (a) Is G1 the gate written another way? Same form, not the same inequality: S2 is needed

**The gate today** (431c). Year t, before the council reads its demand: `open_gate(t, hook, net, S + L)` with `net = rec - ref - (cost - grant)`; the window keeps the last 5 years of `net`.

    E_t = max( mean_5(net) + (1 - m) * s_g * (S + L), 0 ),   s_g = (gate_return_pct - o - g_run)
    shut_t   iff   D_t + Delta_t  >  tol * E_t           (`judge`; 'completion': full_demand in place of D + Delta)
    over_t   = over_{t-1} + 1 if D_t > E_t else 0;       one council step a year returns once over >= gate_years

Defaults m = 0.25, tol = 1, years = 5, g_run = the median GDP growth of the whole run (all years, all paths), o = 0.002.

**G1** (brief): a step opens iff the fund after it covers F*: with D' = D + Delta, T_k = the causal k-year mean of the gross flow `rec - ref`, p_t the causal rate (year-window mean of median r less median g, less o, floor 0.01),

    F* = max(D' - T_k, 0) / p_t ;     open iff  F >= (1 - tau) * F*      (tau the "tolerance"; F = S + L, see below)
    <=>  D'  <=  T_k + p_t * F / (1 - tau)                  (when D' > T_k; when D' <= T_k F* = 0 and it opens)

**The algebra.** Both are "D' at most (flow) + (rate) x (fund)", the combined-funding condition T + pF >= D. They are the same condition only if every term below agrees. They do not:

| Term | Gate (E) | G1 (E') | Direction |
|---|---|---|---|
| flow | `net`: gross T **less the operating cost** actually paid, 5-year mean | gross T (450c: cost goes in p, not in T), k-year mean (k 3 first; 1, 5) | gate smaller by about o x (S + L) |
| rate | s_g = ret - o - g_run: the *stated* return (4.74 at the reference cell) and the run's own median growth, one number for the whole run (foresight) | p_t: the realised cross-path median r less the year's median g, window-averaged, less o: causal, moves with the years | no fixed sign; G1 follows the draws |
| cost counted | twice: once in `net` (cost - grant), once in s_g (- o) | once (in p) | gate stricter by about o per pound of fund |
| retention | the fund keeps m = 0.25 of the spread: only (1 - m) s_g is counted | the whole p_t, divided by (1 - tau) | gate stricter by 1 / (1 - m) = 1.33 on the fund term |
| fund | S + L | S + L (the brief writes "L"; 450c's ceiling is `(1+m)F* - S`, so F* is S + L: I take S + L) | none, if the guru agrees |
| commitment | D + Delta, unsmoothed (also `completion`) | D + Delta, unsmoothed | none |
| shortfall rule | `over`: D > E for `gate_years` years brings a step back | the same rule on E' (one place, `judge`) | none |

So with m = 0, o taken out of `net`, a fixed rate and the same window, G1 at tau = 0 *is* the gate; each of the five rows is a separate departure. Illustration only (S3 prints the real p): at a spread s = 0.03 the fund's coefficient is 0.75 x 0.03 - 0.002 = 0.0205 in the gate against 0.03 in G1 at tau = 0, so G1 admits a given D' at about 68% of the fund the gate needs (and it admits it with no fund at all while D' <= T_k).

**Conclusion.** The gate already tests the break-even inequality, with a haircut (m), a double-counted cost and a fixed rate; G1 is the same test without the first two and with a causal rate. It is a different, looser envelope; the brief does not end at S1. What G1 can add over G0 is therefore **speed at a risk of breach, or nothing**: S3 measures it and S4 says which.

## (b) Where F* enters for G1

One place: `Waterfall.open_gate` (core/architecture.py). It already hands `(E, setting)` to the hook (`hook.gate`); `judge` and `_reinstate` read E only through it. For `gate_basis = break_even` `open_gate` computes E' = `T_k + p_t * (S + L) / (1 - tau)` instead of E (the equivalent form of `F >= (1 - tau) F*` with F* floored at 0: no division by p). `shut` and `over` then run unchanged. Inputs, all in hand at that point: `rec[t] - ref[t]` (gross; `net` adds the cost today), `S + L`, `r`, `gdp` (the waterfall already has both: `Waterfall.__init__(a, r, ref, gdp, o)`), `fund_gap.rates` for the causal r - g. Off (`gate_basis` = `runway`, the default) is today's code path byte for byte; no record changes (`gate_envelope` then holds E', and `gate_basis` is in the run record).

Choices to confirm: tolerance. `gate_tolerance` (tol, multiplies E) stays as it is and is 1; the new `gate_slack` tau in [0, 1) is the (1 - tau) of the brief, default 0. S3 runs tau = 0 only (the brief names no grid).

## (c) "The nine are done" for G2

The year a path's whole planned schedule is replaced: `phi_group(None) >= retired-cap share` for all nine, i.e. the event `hk.time(1.0, names)` finds after the fact (`replacement.py:326`). Live it needs one per-path flag, set in `after` (end of year t, `self.phi` updated) when the nine are at their cap, kept sticky (a later reinstatement does not switch the cap off: it is "from the year they were done"; S3 prints how often a reinstatement follows). G2 reads it in the release hook of the same year, and the cap acts from year t + 1 (the year after the last step is paid, so that year's release cannot fund the step it follows). A path where it never happens: `ceil = inf`, no cap (the never-nine share, which at the reference cell is 39.4% uncapped by year 300, 436c, stays uncapped and counts in the results). F* at the completed plan: `max(full_demand(t) - T_k, 0) / p_t` with `full_demand` (`replacement.py:154`) and the same T_k and p_t as G1; ceiling `max((1 + margin) F*_c - S, Lt)` as 450c. Release through `cap_release`, as 450c: after the nine nothing is left to retire, so the release does not raise D (450c's self-loosening loop is absent) and goes to the rebate record.

The new switch `fund_cap_gap_from` `nine` (today a whole number from 0; the value `nine` is added, the whole numbers unchanged).

## (d) Checks (for S2)

1. Off is a no-op to the digit: `gate_basis` runway and `fund_cap_gap_from` a number, the 436c base cell (162 fields, 0 differ, the 443c check) and unit tests with the new code path unused.
2. **G1 reduces to the gate**: a test that sets the five rows to the gate's values (m 0, cost out of `net`, fixed rate, 5-year window) and gets `E' == E` to 1e-12 on the toy path; the reverse (G1's own definition) matches a hand computation of `T_k + p F / (1 - tau)`.
3. tau 0 with D' <= T_k opens (F* = 0); the floor of p (0.01) holds; the causal p uses no year after t (a test that perturbing the draw of year t + 1 leaves E'_t unchanged).
4. G2: the flag is set exactly in the first year the nine are at cap (against `hk.time(1.0, names)` on the toy path, all P paths); a path never done keeps `ceil = inf`; the cap acts from t + 1; the ceiling never below Lt, S never cut.
5. Settings validate (`gate_basis`, `gate_slack`, `nine`) and a bad value raises; `gate_basis` and `fund_cap_gap_from nine` need `sustain_gate` and `fund_cap_gap` on (their existing rules).
6. Smoke entry `lever_smoke/456c-gate-break-even.json`; a ledger row for any new number (tau is a switch, not a rescale: none expected; the guru confirms).

## (e) Predictions (hedged; 450c's numbers)

Reference context: proactive council lag 1, N1, a and b apart, 3 seeds, 1,000 paths. 450c: uncapped fund at year 100 about 225% GDP, F* (k 3, causal) 206 (ratio about 1.09 in the median); the gate arm 0.0% breach, a Treasury draw on 0.2% of paths, 52.0 years saved on the nine against uncapped, passes all 18 cells.

1. **G1 opens steps sooner than G0.** It drops the gate's cost double-count and haircut (above), so for the same D', T_k and fund its envelope is larger. Expect years saved on the nine above 52.0 at the reference cell, between the gate and the failed gap caps (89 to 100); no more than that, because the fund still has to cover each step as it opens. Prediction: G1 is faster than G0, not "match or slightly improve".
2. **Its breach is the open question and the main risk.** G0's margin is the haircut; G1 removes it. If G1's breach by 100 is above 1% at tau 0 the verdict is "the haircut is the safety, keep the gate": tau cannot add it back (it is the same lever as m). A breach near 0% with 15 to 40 years saved is the other outcome. S3 reads both; I would not call either one.
3. **G2 is nearly inert and does not touch the early years.** The nine are done late: median year 224 at the reference cell uncapped (436c), 39.4% never by 300. So by year 100 G2 has released nothing on most paths at x 34 and the breach, the nine and the 100-year figures equal G0's. The fund is only about 9% above F* in the median at year 100, so at margin 0.25 (ceiling 1.25 F*) the release in the median path is zero and only the upper tail (paths above 1.25 F*, 1.5 F*, 2 F*) releases. The 95th percentile of the release is the figure to read. Margins 0.5 and 1.0 release less; at margin 1.0 almost nothing.
4. **G2 matters in the fast cells** (x 70, the nine done in the first century on more paths): that is where it has something to release and where a late cap is only a rebate of a fund that has done its job. The 18 cells will show it; I expect G2 to change the 300-year figures and not the 100-year ones.
5. **G3** (the band) behaves as G1 in years 1 to 100 and as G2 after the nine: it adds nothing beyond G1 and G2 taken one at a time unless they interact in the reinstatement years; one margin only (the best G2 margin), as the brief says.
6. The Treasury draw: gate 0.2%; G1 equal or higher (more steps earlier into a thinner fund); G2 equal to its gate arm (the cap acts after the nine).

Likely S4 answer: G2 "nothing to release, drop" in the base cells, possibly a labelled arm for the fast cells; G1 a labelled arm if breach stays at most 1% and it saves years, else "keep the gate". Not asserted before the run.

## What S1 asks of the guru

1. G1 is not the gate renamed (table above): go on to S2 and S3? (Proposed: yes.)
2. Fund in G1: S + L (proposed) or L alone as the brief writes.
3. tau (`gate_slack`): 0 only in S3 (proposed), or a small grid.
4. G2 starts the year after the nine are done, flag sticky (proposed), not the same year and not reset by a reinstatement.
5. An isolation arm (proposed: no): G1 with the gate's own retention only, to separate which of the five departures buys the speed. Cheap (one more setting at the reference cell) if the guru wants to know which difference matters.

## Rulings (guru, 2026-12-20) and what S2 builds

1. Go on. 2. **L alone**, not S + L: the test is `L >= c F*`, i.e. `D' <= T_k + p L / c`; the S + L version is recorded beside it (`gate_envelope_sl`) so S3 can show what the choice cost. 3. **A cover multiplier c, not slack**: `gate_cover` (a number above 0, default 1; S3 runs 1, 1.15, 1.33; 1.33 puts back the gate's 25% haircut on the fund term, 1 / (1 - 0.25)). The slack `gate_slack` of the table above is dropped (a slack only loosens). 4. G2 starts the year after the nine are done, sticky. 5. The haircut arm is conditional: S3 runs it only if G1's breach is above 1% or its speed-up is a surprise; c = 1.33 is that arm.

Levers added (all `off` = today): `gate_basis` (`runway` is today, `break_even`), `gate_cover` (c, from above 0; 1), `gate_k` (the window of T_k and p, a whole number from 1; 3), and the value `nine` of `fund_cap_gap_from`.
