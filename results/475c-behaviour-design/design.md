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
- **Arms (25):** flat net base change (9, with the control); rate-dependent losses low, central, high, stress, and central with no concealment (5); central with +7 and +17 arriving (2); migration plus and minus (2); saving (3); fund price (3); all central together (1).
- **Cost:** 900 cell-seeds. **55 runner-hours** at 488c's 220 s a cell, which is a guess not yet measured; **152** at 486c's measured 608 s (run 51052707731, before stepping). Without the Fast T2 band policy: 600 cell-seeds, 37 to 101.
- **Read-outs, paired with the control by seed and path:** receipts against control (realised over legislated), paths short, retired year, fund, wealth over GDP, top shares. For each response, the size at which a recommended policy stops holding, where the arms bracket it.

## 6. Order

1. Flat base arms and the saving and fund-price arms: existing levers and a driver only: with the control, 15 of the 25 arms.
2. The rate-dependent erosion lever (model code), then the other 10 arms.
3. Sovereign yield and growth, if the author wants them.

The driver has to set `ctx.eff` and the return-size setting on the context, as 495c did for the short reserve; `results/484c-pilot/engine.py` passes neither. Whether both behave under stepping is not checked.

## 7. For the author

**Ruled 2026-12-23:** positive directions for avoidance and migration; a full concealment sweep from 0% (3.1).

Still open:
1. **The values** in 3.1, 3.2 and 3.3.
2. **Rate-dependent losses** (proposed), or flat levels only (no model code, but no self-limiting loop).
3. **Positive directions for saving and asset prices too?** Not proposed: the ruling was read as covering 3.1.
4. **Three policies, or two** (without the band variant).
