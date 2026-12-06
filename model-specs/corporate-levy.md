# Corporate levy (brief 284c; paper 6)

Status: specification written at stage 0 of 284c, before any code. Default stays today's rule (`constant`) until the author has read 285c.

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
`returns.py` supplies one real return series per path (the pack's `capital_tr`, deflated), not a separate listed-equity series; the net financial class is not separate in it either. The levy therefore reads that series, **labelled: a capital total return, not an equity price return**. It includes dividends and housing, so it overstates the price gain of listed companies; the size report says by how much where JST's `eq_capgain` can be set beside it (UK 1950 to 2020, `results/corporate-levy/note-284c.md`).

## Why the credit nets in aggregate
Household WDT on inside holders' gain is already in M1a. The credit is the aggregate form of a per-shareholder credit: C_t is not subtracted from M1a again, and the net `M1b` is what the fund receives. Timing (a credit claimed in the year the company pays) is ignored. Not modelled, named as unknown: buybacks, share issuance, private companies, domicile (foreign-domiciled London listings are outside the base; base is UK-incorporated LSE-listed).

## Register rows and lever (stage 1)
`corporate_levy: constant | credited` in `levers.json`, default `constant`: outputs identical to today (M1b = I-D7a every year). Rows `MC_0/GDP_0` (84%, low 63.6, high 175.3) and `s_in` (low 11.6%, central 30%, high 41.2%; judgement, flagged, confidence low). The UK household base share is a judgement, not a measurement; 283r gives overseas owners 58.8% and UK individuals' direct holdings 11.6%, the rest (institutions, pensions, insurers) is where the judgement lies.

## Outputs
O1b stays the net M1b. Memo series (not manifest ids): gross levy, credit, gross levy as a share of the corporate profit base (gross operating surplus 20.4% of GDP; corporation tax liabilities £87.9bn 2024-25 = 19.3% of trading profits, a proxy and not an effective rate). The company cost is the gross `G_t` and is reported. The fund receives net; the gross is a memo.

## Code (stage 2, written)
`core/levy.py` (48 lines; budget row 80 and 70 in `architecture.md`; layer 1): `setting(levers)` (None for `constant`), `lines(cfg, theta, g, gdp_g)` (net, gross, credit), `net(...)` (the scalar I-D7a when `constant`). `revenue.revenue` takes `levy` as a number (as before) or as that dict: M1b and the fund take the net, the memo keys `levy_gross` and `levy_credit` are added only when credited. `runner.Ctx.levy` carries the setting; I-D7e and I-D7f are in `runner.RUN`. The share of the corporate profit base (20.4% of GDP gross operating surplus) is computed in the size report, not in the model: it is not a register row.
