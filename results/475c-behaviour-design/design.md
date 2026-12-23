# 475c: run 13, behavioural responses. The design

Brief 475c, design only: nothing under `model/` changes and nothing was run. Every range below is a **proposal for the author to rule on**. None is a forecast or a UK estimate.

## 1. What is already in the baseline

The "unreactive" runs (10, 11, 488c) already carry one behavioural figure. `runner.shaped` scales the wealth of every line at or above the threshold by `1 - I-D5a` at launch (`model/model_v3/runner/runner.py:261`): 12% of base, "loss of taxable base to all behavioural responses at a 1% annual wealth tax" (`model-specs/inputs.md`, row I-D5a). Switched off, political failure at x 10 falls by 6.1 points in situation a (`model-specs/assumptions-ledger.md`, N10).

It is static: the same at any rate, on any path, under any council. So:

- response 1 must **replace** this factor, never add to it;
- the control arm of run 13 is today's 12%, and "no erosion" is a new arm;
- `model-specs/limitations.md` section 1 says the model does not model avoidance or emigration. That needs a line about this factor (guru).

## 2. Baselines 488c should add (report before its full run)

`results/488c-confirmation/measures.py` (branch `code/488-confirmation`, commit 462ea82) already takes the top 1% and 10% shares (taxed and untaxed), net WDT over wealth by band, cash over assessed, the funding mix, the burden pair, the fund and lien balance. The model has 14 wealth lines in bands, not percentiles.

| | add | for |
|---|---|---|
| A1 | wealth by band and in total over GDP, taxed and untaxed, by year | saving (2), migration (1) |
| A2 | per band: net WDT over wealth **in life** (death part out), by year and as means over years 1-30, 31-100, 101-300. Today's figure mixes in death and heir settlements | the rate that erosion responds to (1) |
| A3 | gross payments and gross refunds, % of GDP (p50, p90, p99), and the fund's net purchases, % of GDP, by year. Today: medians in billions, no GDP series | price impact (3) |

All three are sums of arrays `measures.py` already holds. **Do not hold 488c for them:** run 13 reruns the control arm on the same seeds, so it can recompute them.

## 3. The responses

### 3.1 First: avoidance and migration

One base-erosion lever with the exit share inside it, since I-D5a already counts migration (OA-20261208-07: do not count it twice).

**Form (proposed).** Per line, path and year: `loss = 1 - exp(-s * tau)`. `tau` is the line's net WDT in life over its wealth, % a year, mean of the last 5 years, floored at 0, read with the council's rate multiplier in it. `s` is set so that the loss at `tau` = 1 is the published figure. Phased in over 5 years (I-D5a is "after 4 to 8 years").

| arm | loss at 1% | s | loss at 2% | evidence |
|---|---|---|---|---|
| none | 0 | 0 | 0 | the mechanical reading |
| low | 7% | 0.073 | 14% | I-D5a low |
| central | 12% | 0.128 | 23% | I-D5a central (a midpoint, not published) |
| high | 17% | 0.186 | 31% | I-D5a high |
| stress | 30% | 0.358 | 51% | Swiss reported wealth, +43% for a 1 point cut (OA-20261212-02); no third-party reporting there, so a stress only |

- Size of `tau`: run 11's line RL1 (Rich List) pays 1.6% of wealth in year 1, 1.1% in year 10, 0.7% in year 30 (arm C, x 30, situation a; `results/442c-run11/report.md`, 473c). Near the 1% the evidence is measured at. A council that raises the rate takes it further, which is extrapolation.
- **Concealed share (proposed: half; I-D5b is 3.5 to 8.5 of 7 to 17).** Hidden wealth pays nothing **and claims nothing**: tax and refund both fall. The line still owns it. Claiming refunds on hidden assets while hiding gains is the declaration question (478c) and stays out.
- **Exit share (the other half).** The wealth leaves the model: no tax, no refund. Retired taxes are not reduced for it, which is generous to the fund.
- **Migration sensitivity, separate:** 2% of top-band taxpayers per point of `tau` (the register's figure from Jakobsen and others on Scandinavian taxes; I did not read the paper), against 0. At `tau` 1.6 that is about 3%, inside the central loss.
- Do not reuse `effect_inflow_pct` (M1, -2 to +2% a year): OA-20261208-07 calls it a wide stress, not evidence, and it moves only household returns.
- Not in: valuation understatement (I-D5d), which belongs with 478c.

**Build.** Static arms (0, 7, 12, 17, 30% flat): a driver override of I-D5a, no model change. Rate-dependent arms: model code. The stepped walk (491c) makes last year's rate available; the factor belongs on each line's declared base, not on the summed receipts that `design.md` 6.3 points at (`core/revenue.py:540`), because the rate differs by line. Size: medium, with a neutrality test and a smoke file.

This is where the self-limiting loop appears: erosion lowers receipts, the council raises the rate, `tau` rises, erosion rises. No new council rule is needed.

### 3.2 Second: saving and risk-taking

The tax's own drag on wealth is already in the walk; the lever adds only the change in decisions.

**Lever that exists:** `effect_base_pts` (311c), points a year on households' real return; the fund and GDP do not move. It applies to every line, not only payers.

| arm | points a year | evidence |
|---|---|---|
| none (control) | 0 | |
| low | -0.25 | judgement: the Swedish response (0.09 to 0.27) is mostly avoidance, already in 3.1 |
| central | -0.5 | judgement |
| stress | -0.9 | upper bound: Denmark's modelled 30% more wealth after 30 years without the tax, all of it read as behaviour (part is mechanical; Jakobsen and others 2020) |

No study measures this for a tax on changes in wealth, so the arms are judgement anchored on an upper bound. I did not turn the Danish elasticity (about 0.7) into a WDT figure: at marginal rates of 40 to 90% of a gain that is far outside what it was fitted on.

### 3.3 Third: asset prices

- **The fund's purchases:** lever exists (`return_size_effect: share`, 413c). Proposed: base 81 x GDP (equity and bonds), base growth 2.5%, elasticity `z` 5 (mild), 1, 0.2 (strong end, from short-horizon US evidence; `model-specs/returns-method.md` 12). Off in the control. 413c found the answer turns on `z` more than on size.
- **Payers' sales:** no lever, and no UK coefficient (OA-20261212-02). Proposed: report A3's flows against market value first; build a price response only if they are large. No range is offered.

### 3.4 Later or not at all

| response | proposal |
|---|---|
| 4 sovereign yield | later. Central 0; 1.9 to 3.7 basis points per point of GDP of public net worth (OA-20261212-02, not UK, not causal for a fund). `debt_real_rate_pct` and `debt_stock_gdp_pct` are live but read only with `debt_paydown_share` above 0 (`core/effects.py:147-156`) |
| 5 growth feedback | later, as exogenous paths only: `effect_growth_pts` -0.25 and +0.25. No evidence gives a rule from 2 to 4 to growth |
| 6 timing | no arm: no evidence for a size. Report the lien balance |
| 7 council reaction | no new mechanism (3.1) |

## 4. Switches

Separate levers, each off by default with its own neutrality test and smoke file. The named arms are a table in the run's driver. No single "behaviour" dial: the responses have different evidence.

## 5. Run 13: cells and cost

- **Cells:** 488c's three policies on four of its scenarios: `W0-a-r4.74-l1`, `W0-b-r4.74-l1`, `W0-a-r3.5-l3`, `X1-1929-y30-a`; 3 seeds; 1,000 paths; 300 years. 36 cell-seeds an arm.
- **Arms (17):** control; flat none, low, high, stress (4); rate-dependent low, central, high, stress (4); migration on central (1); saving (3); fund price (3); all central together (1).
- **Cost:** 612 cell-seeds. **37 runner-hours** at 488c's 220 s a cell, which is a guess not yet measured; **104** at 486c's measured 608 s (run 51052707731, before stepping). Without the Fast T2 band policy: 408 cell-seeds, 25 to 69.
- **Read-outs, paired with the control by seed and path:** receipts against control (realised over legislated), paths short, retired year, fund, wealth over GDP, top shares. For each response, the size at which a recommended policy stops holding, where the arms bracket it.

## 6. Order

1. Flat erosion arms and the saving and fund-price arms: existing levers and a driver only: with the control, 11 of the 17 arms.
2. The rate-dependent erosion lever (model code), then its 4 arms, the migration arm and the combined arm.
3. Sovereign yield and growth, if the author wants them.

The driver has to set `ctx.eff` and the return-size setting on the context, as 495c did for the short reserve; `results/484c-pilot/engine.py` passes neither. Whether both behave under stepping is not checked.

## 7. For the author to rule

1. **The ranges** in 3.1, 3.2 and 3.3.
2. **Rate-dependent erosion** (proposed), or flat levels only (no model code, but no self-limiting loop).
3. **Concealed share a half**, symmetric on refunds.
4. **Three policies, or two** (without the band variant).
