# Corporate levy (brief 284c; paper 6)

Status: specification written at stage 0 of 284c, before any code; the `tranche` rule added by 293c (section below, written before its code). Default stays today's rule (`constant`); the author decides whether `credited` or `tranche` replaces it after reading 285c and 293c.

## What it is
Paper 6: the levy is a collection device on the gain of listed companies' market capitalisation. A company pays tau on the positive part of its yearly gain; the part of the market cap held inside the UK household base is credited against those households' own WDT (so it adds no revenue); only the part held outside is a net receipt. A loss year pays nothing and refunds nothing.

## Rule (`corporate_levy: credited`)
Per path and year t, real terms, `m` = market cap over GDP:
- Gain: `dMC_t = MC_{t-1} * max(g_t, 0)`, where `g_t` is the path's real return.
- Gross levy, % of GDP: `G_t = 100 * tau * dMC_t / GDP_t = 100 * tau * m_{t-1} * max(g_t, 0) / (1 + gdp_g_t)`.
- Credit: `C_t = s_in * G_t` (listed equity held inside the UK household base). Net levy `M1b_t = (1 - s_in) * G_t`. Loss year (g_t <= 0): G = C = M1b = 0 exactly. `s_in = 1` gives net 0; `s_in = 0` gives `M1b = G`.
- `m_0 = MC_0 / GDP_0` (283r: 84.1%; register row, low 63.6%, high 175.3%: observations, not bounds). **Default: anchored**, `m_t = m_0` every year, the market cap re-anchored to GDP so the ratio cannot drift. Variant (size study only, a function argument, not a lever): **compounding**, `m_t = m_{t-1} (1 + g_t) / (1 + gdp_g_t)`. Real capital return averages 4.3% a year against 1.57% GDP growth, so compounding multiplies `m` by about 3 in 100 years; the size report shows both and says so where a decade mean changes by more than a fifth.
- tau is the model's `tau_0` read from the schedule (v3: 4%, `levers.json`), not a new row. tau_h is out of scope. It is one tau on every tranche (tranches two and three are not modelled).

## Which return
`returns.py` supplies one real return series per path (the pack's `capital_tr`, deflated), not a separate listed-equity series; the net financial class is not separate in it either. The levy therefore reads that series, **labelled: a capital total return, not an equity price return**. It includes dividends and housing, so it overstates the price gain of listed companies; the size report says by how much where JST's `eq_capgain` can be set beside it (UK 1950 to 2020, `results/270c-corporate-levy/note-284c.md`).

## Why the credit nets in aggregate
Household WDT on inside holders' gain is already in M1a. The credit is the aggregate form of a per-shareholder credit: C_t is not subtracted from M1a again, and the net `M1b` is what the fund receives. Timing (a credit claimed in the year the company pays) is ignored. Not modelled, named as unknown: buybacks, share issuance, private companies, domicile (foreign-domiciled London listings are outside the base; base is UK-incorporated LSE-listed).

## Register rows and lever (stage 1)
`corporate_levy: constant | credited` in `levers.json`, default `constant`: outputs identical to today (M1b = I-D7a every year). Rows `MC_0/GDP_0` (84%, low 63.6, high 175.3) and `s_in` (low 11.6%, central 30%, high 41.2%; judgement, flagged, confidence low). The UK household base share is a judgement, not a measurement; 283r gives overseas owners 58.8% and UK individuals' direct holdings 11.6%, the rest (institutions, pensions, insurers) is where the judgement lies.

## Outputs
O1b stays the net M1b. Memo series (not manifest ids): gross levy, credit, gross levy as a share of the corporate profit base (gross operating surplus 20.4% of GDP; corporation tax liabilities £87.9bn 2024-25 = 19.3% of trading profits, a proxy and not an effective rate). The company cost is the gross `G_t` and is reported. The fund receives net; the gross is a memo.

## Code (stage 2, written)
`core/levy.py` (48 lines; budget row 80 and 70 in `architecture.md`; layer 1): `setting(levers)` (None for `constant`), `lines(cfg, theta, g, gdp_g)` (net, gross, credit), `net(...)` (the scalar I-D7a when `constant`). `revenue.revenue` takes `levy` as a number (as before) or as that dict: M1b and the fund take the net, the memo keys `levy_gross` and `levy_credit` are added only when credited. `runner.Ctx.levy` carries the setting; I-D7e and I-D7f are in `runner.RUN`. The share of the corporate profit base (20.4% of GDP gross operating surplus) is computed in the size report, not in the model: it is not a register row.

## Rule (`corporate_levy: tranche`, brief 293c)
284c's `credited` puts one rate (`tau_0`) on every holder and a judged `s_in` credit. 285c showed the pace it supports is nearly the no-levy pace (net about 0.14% of GDP), so `tranche` replaces the one rate with paper 6's holder structure. `constant` and `credited` are unchanged, bit for bit.

**Reading (the default; the report names where it departs from paper 6).** The company pays a provisional levy on its positive market-cap gain and the tranches reconcile it:
- Native holders (share `n`, ONS: 100% less the overseas share, 41.2% in 2024) are all attributed. The company pays `tau_0` on their share; each holder reclaims it against their own WDT, so the net to the fund is zero (the credit, as in `credited`: nets in aggregate inside M1a).
- Foreign holders (share `f = 1 - n`): a share `a` is attributed and pays `tau_f` as a final charge; the rest, `1 - a`, is unattributed and pays `tau_h` (paper 6a B.2). Both are net receipts.
- `tau_h = ratio * tau_f` with `ratio = tau_h / tau_f` swept, and `tau_h <= tau_m` (the schedule's ceiling, paper 6a B.2.3; the run refuses a `tau_h` above the largest `tau_m` of the lever grid, 0.9). `tau_m` is anchored to `tau_h` in the sense that no holder gains by moving assets into a company and owning them unattributed from abroad: the sweep marks the cells where `tau_h` reaches `tau_m`.
- Per path and year, with `u_t = 100 m_{t-1} max(g_t, 0) / (1 + gdp_g_t)` (percent of GDP per unit of rate; `m` as in `credited`, anchored by default):
  - net (the receipt, M1b): `N_t = f (a tau_f + (1 - a) tau_h) u_t`
  - credit (native, memo): `C_t = n tau_0 u_t`
  - gross cash the company pays: `G_t = C_t + N_t = tau_prov u_t`, `tau_prov = n tau_0 + f (a tau_f + (1 - a) tau_h)`.
  A loss year pays and refunds nothing, as before.
- **`tau_prov` is an output, not a parameter:** the blend of the credit rate and the foreign final charges that matches the expected liabilities of the register. If every holder were native (`n = 1`) it equals `tau_0` and the net is zero; the company could instead set `tau_prov` to zero only if no credit were needed, which this rule does not model (the credit is the native share's own WDT, already in M1a).
- **Consequence the sweep uses.** The council sees the levy only through `N_t` (gross and credit are memo lines that change no run). So `tau_f`, the ratio, `a`, `n` and `m` act on the pace, success, fund failure and completion times only through `K = f (a tau_f + (1 - a) tau_h) m`; the same five give the gross cash and the drain exactly through `tau_prov`. The study runs the boundary on a grid of `K` and maps each five-way cell to its `K` (an interpolation checked by pairs of different cells with equal `K`, which must give equal runs).
- Special cases (unit test and neutral check): `n = 0, a = 0, tau_h = tau_0` equals `credited` at `s_in = 0` (0 differences); `n = 1` gives net zero; `tau_f = tau_h = tau_0` with `n = s_in` equals `credited`.

**Where it departs from paper 6.** Paper 6 has three tranches: native holders with credits at the provisional rate; identified intermediaries paying `tau_0` at the company level with pass-through or a final charge by the attribution test; and unidentified owners at `tau_h`. A foreign identified owner bears `tau_c` as a final charge (`tau_f` is a bilateral modifier defaulting to `tau_h`). Here: no intermediary tranche (all native holders are attributed, the author's conservative default; unattributed native holders would pay the higher rate); `tau_f` stands for the foreign identified rate (`tau_c`); the credit rate on natives is `tau_0` (the paper's floor for the provisional levy). Not modelled and named: the ramp of `tau_h` over three to five years (B.2.8), the refund forfeiture, behavioural moves of holders between tranches, buybacks and issuance.

**Rows.** `I-D7g` `tau_f` (percent of the gain: 4 / 15 / 70, all judgement: v3's `tau_0`, RATES' Balanced `tau_0`, RATES' `tau_c = tau_m`), `I-D7h` ratio `tau_h / tau_f` (1 / 2 / 6, judgement; 283r gives no number), `I-D7i` `a` (0 / 50 / 100, judgement), `I-D7j` `n` (41.2 / 41.2 / 46.3: ONS 2024 and 2014, measured). `m` is `I-D7e`.


## Phase-in (`levy_phase`, brief 301c)
The levy is meant to be scaled and phased with corporation tax and business rates (author, 2026-12-06), so full revenue is not expected from day 1. Two levers, read by `levy.setting`; both leave a `constant` levy alone.
- `levy_phase: fixed` (default): no phase; every line is today's, bit for bit.
- `levy_phase: ramp` with `levy_phase_years` P (a whole number, 0 or more, default 0): every line of the levy (net, gross, credit) is multiplied by `min(t / P, 1)`, t the year of the run counted from 1 (the year after introduction), so year 1 is 1/P and year P and after are full. P = 0 is `fixed`: the scale is 1 and the lines are not touched. The phase scales the levy lines only, so gross cash and credit scale with the net receipt (`K x U_t` becomes `s_t K U_t`); the council still sees the levy only through the net receipt. `ramp` with `constant` is refused (the constant has no lines to scale).
- `levy_phase: with_retirement` (built by 411c, section below): the scale is the share retired of the corporation tax and business rates lines. 301c refused it because the levy was assembled as one (T, P) array before the run.
- No refund and no carry-forward in a loss year for the levy (author, 2026-12-06): the tranche rule's zero in a loss year stands, with or without a phase.

## Coupled to retirement (`levy_phase: with_retirement`, brief 411c)
Written before the code. Off by default: `fixed` and `ramp` take the same lines as before, bit for bit.

**Scale.** Per path and year t, with `phi_k` the share of tax k's original receipts that the replacement rule has already retired at the start of year t (cuts made in years 1 to t - 1) and `b_k` its base receipts (percent of GDP, the pack):
`s_t = (phi_CT b_CT + phi_BR b_BR) / (b_CT + b_BR)`, CT `corporation_tax`, BR `business_rates`. Both are fixed shares of GDP, so the weights do not move with the path. Net, gross and credit of year t are each multiplied by `s_t`, so `K x U_t` becomes `s_t K U_t`. Year 1 is 0.

**The new coupling.** The receipts of year t depend on cuts of earlier years, which depend on the fund, so on earlier levy. It is causal: no fixed point and no passes.
- `levy.py`: `setting` returns `couple`, the lever `levy_phase_lines` (the two taxes above), in place of refusing; `lines` are unscaled; `replacement.retired(names)` returns the scale of a year.
- `revenue.py`: hands the waterfall the full levy in pounds apart from the other receipts, and afterwards multiplies the levy lines (net, gross, credit) by the recorded scale, so M1b and the memo lines are what was collected.
- `waterfall.py`: at the top of each year reads `phi` from the replacement hook, adds `s_t x levy_t` to the year's gross receipts and, because the reserve unit A is a trailing function of net receipts, sets A_t, S*_t and the `l A` part of L* from the receipts up to year t. The capped promise (339c) reads the scaled levy.
- Read before the year's council reinstatement: a tax brought back in year t lowers the scale from year t + 1.

**Needs** the waterfall fund with the replacement rule, both lines in its base, and `corporate_levy` `credited` or `tranche`. Refused otherwise, and refused with `effect_debt_pct` (that inflow is carried in the levy line and would be scaled with it).

## Temporary top-up (`levy_top_up`, brief 412c)
Written before the code; off by default (bit for bit as before).

**Trigger.** The shortfall of year t - 1, percent of GDP: replaced revenue not raised, plus refunds unpaid, plus the government's draw (the backstop or loan). Above `trigger` in year t - 1, the level rises one step in year t; after more than `dwell` years without one it returns to 0 at once.
**Rate.** `tau_h(k) = max(tau_h, min(tau_h + k x step, ceiling))`, the same for `tau_f` when `tau_f` is true; `ceiling <= tau_m`. The extra receipt is `s_t f (a (tau_f(k) - tau_f) + (1 - a)(tau_h(k) - tau_h)) U_t`, through K alone; `s_t` is the coupling's or the ramp's scale. A loss year pays nothing. Gross and net rise by it; the native credit does not.
**Where.** Inside the waterfall's year loop (411c's mechanism): causal, no passes. The council's other instruments are unchanged.
**Not modelled, named as unknown:** domicile moves and holder behaviour.

## Known simplifications (author, 2026-12-06: incidental, kept as a note)
Not modelled, judged to change timing and not the size of the result: whether a loss year refunds or carries forward the levy (ruled by the author: no refund and no carry-forward, symmetry does not apply to the levy; it pays nothing in a loss year); the lag between a company's provisional payment and the holder's reclaim at WDT assessment; the company choosing `tau_prov` year by year (it is the fixed blend); unlisted companies and unattributed native holders (100% native attribution assumed). The money is in `tau_f` and `tau_h` on foreign and unidentified ownership, not in how a net-zero native holder settles.

The levy is scaled and phased with corporation tax and business rates (and other taxes and concessions the council agrees) during phase 1, so full revenue is not expected from day 1 (author, 2026-12-06): a phase-in lever is specified by 301c.
