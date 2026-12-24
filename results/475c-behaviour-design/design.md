# 475c: run 13, behavioural responses and growth feedback (design)

A design only: no run, no change under `model/`. Every range is **proposed** for the author to rule on. None is a forecast or a UK estimate, and every switch is off by default. Evidence: `project/inbox/from-openai/OA-20261212-02-*.md` (a research note marked unverified; its studies were not re-read here), `project/negative-impact-register.md`, register rows I-D5a and I-D5b (`model-specs/inputs.md`).

## 1. Before 488c dispatches: what it must also save

488c's engine (`results/484c-pilot/engine.py:36-56`) saves the fund, levy, block share and shortfall by year, and wealth-tax and levy receipts only as years 91 to 100 means (`:222`). Run 13 differences against these, so add to the series (P10, P50, P90 by report year):

| # | baseline | source in the run | status now |
|---|---|---|---|
| 1 | receipts M1a, M1b, M1c, M1d, and GDP | the run's result | M1b by year only |
| 2 | wealth of each of the 14 lines, and over GDP | `raw.fl['w0']` with `fl['wt']` (`core/burden.py:130`) | not saved |
| 3 | top 10% and top 1% wealth shares | from 2: top 10% is lines D10a, D10b, RL3 to RL1; top 1% is the same without D10a (`core/base.py:44-48`) | not saved |
| 4 | effective rate by line (net cash over start wealth), by year | `raw.fl['net']` and `w0` | run 11 has it for windows of years, base cells only |
| 5 | burden pair | as run 11 (`results/442c-run11/measures.py`) | in 488c's text; not in the engine |

- "Wealth percentile" means wealth line here. The model has 14 lines and no spread within a line.
- Realised over legislated receipts needs no extra column: in an unreacted run it is 1. Run 13 divides its M1 by row 1.
- Sales for the price response are not saved by year. They can be approximated from M1a and the route shares (B by sale, D by auction).
- If 488c does not save these, run 13 reruns the unreacted twin of each of its cells with the same seeds. The estimate in section 5 already includes that, so 488c need not be held. Saving them is still worth it: it gives baselines for all 36 scenarios, not only the reference cells.

## 2. Something to settle first: part of the response is already in the base

The model already removes 12% of payer lines' wealth at launch for "loss of taxable base to all behavioural responses at a 1% annual wealth tax" (I-D5a, range 7 to 17; applied at `runner/runner.py:261`). I-D5b says 3.5 to 8.5 points of it are avoidance or under-reporting.

So adding avoidance or migration on top would count them twice. `model-specs/limitations.md:11` says all behavioural effects are zero, but this one is not (its row N10, line 34, does list it).

**Proposed:** the base keeps 12. Run 13's level response is I-D5a itself at 0, 7, 12, 17 (0 shows what the haircut is doing). Anything new in run 13 is only what a one-off haircut cannot do: a response that grows with time or moves with the tax rate.

## 3. The responses

| response | switch | proposed range (middle) | evidence and its limit | needs new code | order |
|---|---|---|---|---|---|
| Base erosion, level | I-D5a, set by the study | 0, 7, **12**, 17 % of payer base | Advani and Tarrant synthesis of foreign studies; central is a midpoint judgement | no | 1 |
| Under-declaration | `declaration` (428c), alpha on routes C and D | alpha 1, 0.85, 0.7 | judgement. Only C and D can misdeclare (25% of wealth), so it cannot carry the whole base loss. Not with a raised I-D5a | no | 1 |
| Migration and exit that follows the rate | `behaviour.exit`: share of a line's wealth gone per point of its effective rate, lagged one year | 0, **2**, 4 % per point | AER 2026: about 2% fewer top-wealth taxpayers per point of top rate (Scandinavian stock taxes). 4 is a judgement stress. Counts people, not wealth. Overlaps the migration part of I-D5a: run with I-D5a at 7 | yes | 1 |
| Saving and risk-taking | `behaviour.saving`: elasticity of a line's long-run wealth to its net-of-tax return, phased in over 30 years, top 10% only | 0, **0.35**, 0.7 | 0: Sweden, response mostly avoidance. 0.7: Denmark, model-implied at the top. 0.35 is a midpoint judgement. The mechanical tax wedge is already in the model and is not counted again | yes | 2 |
| Asset prices | `behaviour.price`: discount on units sold to pay | no range: report the discount at which a headline result changes | no UK or household estimate; US fire-sale figures (0.1 to 64 basis points per $1bn by asset and market) need a portfolio and market depth the model lacks. `return_size_effect` already covers the fund's own size | yes | 3 |
| Sovereign yield | none in the first pass | none | about 1.9 basis points per point of GDP of public net worth (3.7 alternative). The fund runs to hundreds or thousands of % of GDP, where a straight line would give nonsense. Only retired debt is mechanical: `debt_paydown_share`, built | no | not proposed |
| Growth feedback | `effect_growth_pts` (E2) as an outside path | break-even only: the growth loss that changes a headline result, searched over 0 to -1 point a year | no estimate. A rule inside the model (GDP responding to responses 1 to 3) would need a production side the model does not have | no | after 1 and 2 |
| Timing (deferral, lien use, timing of deaths) | `window_*`, route shares | the built scenario ranges | no evidence on the size | no for the built ones | later |
| Council reaction | none | none | needs the other responses first | yes | later |

`effect_inflow_pct` (M1) and `effect_base_pts` (B1) are existing uniform versions of exit and lower saving. They fall on every line alike and ignore the rate, so they cannot show a change in concentration or a reaction to the council. They stay as cross-checks.

## 4. Switches

**Proposed:** one lever `behaviour`, `off` by default, a dictionary like `declaration`, with keys `exit`, `saving`, `price`. Named combinations (`low`, `middle`, `high`) live in the study driver, not in the model. I-D5a and `declaration` stay where they are. No key adds to another's share of the base.

The rate-following form is proposed over a fixed haircut because the council moves rates, and a fixed haircut cannot answer that.

## 5. Cells, outputs and cost

- **Cells:** 488c's three policies, situations a and b, 3 seeds, 1,000 paths, 300 years. No other scenarios in the first pass.
- **Settings (11):** the unreacted twin; I-D5a 0, 7, 17; alpha 0.85, 0.7; exit 2, 4; saving 0.35, 0.7; all middle values together.
- **Outputs:** each against its twin, the items of section 1, then time to retire the taxes, fund and political failure, block share, and shortfall. Exit and saving also report realised over legislated receipts.
- **Cost:** 198 cell-seeds. At 600 s each (the planning figure of 479c's design.md) about 33 runner-hours; on the recommended policy alone about 11. The 600 s predates stepping (491c), so a `--plan` and dry run come first. The price and growth break-even searches are extra: about 6 settings each per policy, sized after the first pass.

## 6. Order

1. Code and run the level and declaration arms (no model change).
2. `behaviour.exit`, then `behaviour.saving`.
3. Growth break-even (existing lever).
4. `behaviour.price` break-even.
5. Yield, timing, council reaction: only if the first results call for them.

This keeps the author's order (avoidance and migration, then saving, then asset prices).

## 7. For the author to rule

1. **The 12% already in the base:** keep it and treat it as run 13's level response (proposed), or remove it from the model of record. The second changes every headline.
2. **The ranges** in section 3.
3. **Rate-following** exit and saving (proposed), or fixed haircuts.
4. **Scope of the first pass:** three policies (33 h) or one (11 h).
5. **Growth and prices as break-evens** rather than ranges (proposed).

The code brief follows the ruling.
