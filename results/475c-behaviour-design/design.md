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

**Ruled (author, 2026-12-23):** sweep positive directions too (hypothesis: the WDT attracts international wealth); sweep concealment fully, including 0% (the WDT has other incentives for attribution).

So two separate components, each a share of base at a 1% effective rate. The values are proposals.

| component | sweep | evidence |
|---|---|---|
| concealment, `c` | **0**, 3.5, 6, 8.5, 17% | 3.5 / 6 / 8.5 is I-D5b; 17 reads all of I-D5a's high as concealment (stress) |
| movement, `m` (+ arrives, - leaves) | -30, -17, -6, 0, **+6, +17, +30%** | the loss side is I-D5a less I-D5b; -30 from Swiss reported wealth (+43% for a 1 point cut, OA-20261212-02; no third-party reporting there) |

**The positive side has no UK size.** Italy, Switzerland and Portugal show that favourable regimes attract residents, but not how much of it tax causes; OA-20261208-07 puts central inflow at 0. The positive arms test the author's hypothesis; they do not estimate it.

**In the model, `c` and a loss of `m` are the same money.** Both cut the line's tax and its refunds by the same share; they differ only in who still owns the wealth (concentration, wealth over GDP). So flat arms run on the **net** base change and the `c` by `m` table is read from them: -30, -17, -12 (control, today), -7, 0, +7, +12, +17, +30%. The model cannot tell the two apart fiscally unless a later rule lets an exit take other revenue with it.

**Arriving wealth is not a gain.** An arrival must not be assessed on arrival: only its later gains are taxed and its later losses refunded. The existing `effect_inflow_pct` (M1) does not do this: it adds the inflow to households' return (`core/effects.py:82-89`), so the arriving stock is taxed as a gain and a departure is refunded as a loss. Do not use it for run 13.

**Form (proposed).**
- Losses (concealment and exit) rise with the rate: `loss = 1 - exp(-s * tau)`, with `s` set so the loss at `tau` = 1 is the swept value. `tau` is the line's net WDT in life over its wealth, % a year, mean of the last 5 years, floored at 0, with the council's rate multiplier in it. Phased in over 5 years (I-D5a is "after 4 to 8 years").
- Arrivals are a level, not tied to the rate: the hypothesis is about the design as a whole, and no evidence says more rate brings more wealth.
- Migration sensitivity: plus and minus 2% of top-band taxpayers per point of `tau` (the register's figure from Jakobsen and others on Scandinavian taxes; I did not read the paper).
- Size of `tau`: run 11's line RL1 (Rich List) pays 1.6% of wealth in year 1, 1.1% in year 10, 0.7% in year 30 (arm C, x 30, situation a; `results/442c-run11/report.md`, 473c). Near the 1% the evidence is measured at. A council that raises the rate takes it further, which is extrapolation.
- Not in: claiming refunds on hidden assets while hiding gains (the declaration question, 478c) and valuation understatement (I-D5d).

**Build.** Flat arms: a driver override of I-D5a at launch, positive or negative, no model change (a factor set at launch is not assessed as a gain). Rate-dependent arms: model code. The factor multiplies **each line's tax, refunds and death receipts**, not its declared base: a factor that moves over time on the base would be assessed as a loss and refunded. The stepped walk (491c) makes last year's rate available. Size: medium, with a neutrality test and a smoke file.

This is where the self-limiting loop appears: erosion lowers receipts, the council raises the rate, `tau` rises, erosion rises. No new council rule is needed.

**Every response below is swept both ways (author, 2026-12-23: positive sweeps for all; the author expects the WDT to bring economic growth, at least in the long term).** The positive arms test that expectation. The repo holds no evidence that sizes any of them, and evidence-led central values stay at zero or negative.

### 3.2 Second: saving and risk-taking

The tax's own drag on wealth is already in the walk; the lever adds only the change in decisions.

**Lever that exists:** `effect_base_pts` (311c), points a year on households' real return; the fund and GDP do not move. It applies to every line, not only payers. Extra saving is a rise in net worth, so the WDT taxes it: that is right here (unlike an arrival, 3.1).

| points a year | evidence |
|---|---|
| -0.9 (stress) | upper bound: Denmark's modelled 30% more wealth after 30 years without the tax, all of it read as behaviour (part is mechanical; Jakobsen and others 2020) |
| -0.5, -0.25 | judgement: the Swedish response (0.09 to 0.27) is mostly avoidance, already in 3.1 |
| 0 | control |
| +0.25, +0.5, +0.9 | mirrors of the loss side; hypothesis (refunds share the downside, so households take more risk or save more) |

I did not turn the Danish elasticity (about 0.7) into a WDT figure: at marginal rates of 40 to 90% of a gain that is far outside what it was fitted on.

### 3.3 Third: asset prices

| side | arms | lever |
|---|---|---|
| the fund's size lowers the return it earns | base 81 x GDP (equity and bonds), base growth 2.5%, elasticity `z` 5 (mild), 1, 0.2 (strong end, short-horizon US evidence; `model-specs/returns-method.md` 12). 413c found the answer turns on `z` more than on size | `return_size_effect: share` (413c) |
| higher returns for the fund and households | +0.25 and +0.75 points on the cell's return (4.74 to about 5.0 and 5.5) | the fund's mean return plus `effect_base_pts`; a driver only |

- The second row is a plain return shift, not a price mechanism. The mechanism behind it would be that the fund's buying raises what holders already own (and the WDT taxes that gain); 413c does not count it and it would need model code.
- **Payers' sales:** no lever and no UK coefficient (OA-20261212-02). Report A3's flows against market value first. No range is offered.

### 3.4 Growth

**Lever that exists:** `effect_growth_pts` (311c): extra GDP growth, with a share of it (`effect_asset_pass`, default 0.5) showing in asset returns.

| arm | lever |
|---|---|
| -0.25, +0.1, +0.25, +0.5 points a year, from year 1 | exists |
| +0.25 with the pass at 1 | exists |
| +0.25 starting at year 20 (the long-term reading) | **needs a small change** in `core/effects.py`: the lever has no start year |

- **Growth is not a free gain in this model.** The replaced taxes are a fixed share of GDP, so faster growth raises the bill the fund must replace as fast as it raises the levy. The wealth tax gains only through the asset pass (`model-specs/effects.md`). The pass therefore matters as much as the growth rate.
- No rule makes growth follow from 3.1 to 3.3: there is no evidence for one. The paths are set, not derived.

### 3.5 Government borrowing cost

`effect_debt_pct` (311c): -0.5, -0.25, +0.25, +0.5% of GDP a year into the fund (a saving) or out of it (a cost), phased in over 20 years. It is a scenario size, not tied to the fund's net worth: OA-20261212-02 warns that such a flow is an assumption, not a closure. Its 1.9 to 3.7 basis points per point of GDP of net worth is not UK and not causal for a fund. The mechanical route (`debt_paydown_share`, 410c) is a separate choice.

### 3.6 Taxes as a share of GDP

**Ruled (author, 2026-12-23):** sweep how the tax share of GDP changes; the author expects it to fall as the WDT matures.

**Lever that exists:** `effect_spend_elast`, `e` (321c): the replaced revenue the fund must pay grows as GDP to the power `e`, building in over 20 years. `e` = 1 is today (the share is fixed); below 1 the share falls; above 1 it rises.

| `e` | 0.5 | 0.7 | 0.8 | 0.9 | 1 (control) | 1.1 | 1.25 |
|---|---|---|---|---|---|---|---|
| total spending at year 100, % of GDP | 18.2 | 24.1 | 27.8 | 32.0 | 36.8 | 42.4 | 52.4 |

- The row is `model-specs/effects.md`'s reading in familiar units (GDP growth 1.57% a year, today 36.82%). The model applies `e` to the receipts of the taxes being replaced, not to all spending.
- Below 1 is the author's hypothesis. Above 1 has its own case in the same spec (spending drifting up with ageing and automation, 308c).
- **This is what lets growth help (3.4):** at `e` = 1 the bill grows with the economy; below 1 it grows more slowly.
- Do not stack it with `effect_spend_share` (a level cut of the same revenue): that counts one saving twice.

### 3.7 No arm

- **Timing:** no evidence for a size. Report the lien balance.
- **Council reaction:** no new mechanism (3.1).

## 4. Switches

Separate levers, each off by default with its own neutrality test and smoke file. The named arms are a table in the run's driver. No single "behaviour" dial: the responses have different evidence.

## 5. Run 13: cells and cost

- **Policies:** 488c's three. **Scenarios, from its 36:** central `W0-a-r4.74-l1` and `W0-b-r4.74-l1`; adverse `W0-a-r3.5-l3` and `X1-1929-y30-a`. 3 seeds, 1,000 paths, 300 years.
- **Arms (47):** base change 18 (flat 9 with the control; rate-dependent 5; central with +7 and +17 arriving; migration plus and minus); saving 6; asset prices 5; growth 6; borrowing 4; tax share 6 (`e` 0.5, 0.7, 0.8, 0.9, 1.1, 1.25); combined 2 (all adverse central, all favourable).
- **Two stages.** Stage 1: all 47 arms on the two central scenarios (846 cell-seeds). Stage 2: about 10 arms that move a result, on the two adverse scenarios (180 cell-seeds).
- **Cost:** 1,026 cell-seeds. **63 runner-hours** at 488c's 220 s a cell, which is a guess not yet measured; **173** at 486c's measured 608 s (run 51052707731, before stepping). Without the Fast T2 band policy, two thirds of that.
- **Read-outs, paired with the control by seed and path:** receipts against control (realised over legislated), paths short, retired year, fund, wealth over GDP, top shares. For each response, the size at which a recommended policy stops holding, where the arms bracket it.

## 6. Order

1. Arms on existing levers with a driver only: 35 of the 47.
2. Model code: the rate-dependent losses and the growth start year; then the other 12 arms.

The driver has to set `ctx.eff` and the return-size setting on the context, as 495c did for the short reserve; `results/484c-pilot/engine.py` passes neither. Whether these behave under stepping, and `effect_debt_pct` beside the levy top-up, is not checked.

## 7. For the author

**Ruled 2026-12-23:** every response is swept both ways; concealment is swept fully from 0% (3.1).

Still open:
1. **The values** in 3.1 to 3.6.
2. **Rate-dependent losses** (proposed), or flat levels only (no model code, but no self-limiting loop).
3. **Three policies, or two** (without the band variant).
