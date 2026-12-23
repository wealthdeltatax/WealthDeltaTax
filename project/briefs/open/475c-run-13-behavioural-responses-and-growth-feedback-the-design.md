# 475c: Run 13, behavioural responses and growth feedback: the design

- **Status:** ready; agent 5 (author, 2026-12-23); design only; start now, before 488c dispatches; mode as the session prompt names it
- **Agent:** 5
- **Needs:** ~488c
- **Length:** 1
- **Asks:** the author, for which responses to explore and the ranges
- **Author/date:** K. Ogata with the guru, 2026-12-21
- **Depends on:** 479c (the council design: where the responses plug in); 488c (the council-design confirmation run, at 30 phases; run 12, 461c, was retired unrun on 2026-12-22); `project/negative-impact-register.md`; OA-20261212-02 (376r)
- **Read:** `project/negative-impact-register.md`; `project/decisions.md` (376r entry); the run 11 report; `model-specs/limitations.md`

## Author's order of responses (2026-12-22)
First tax avoidance and migration, then saving, then asset prices. The ranges are still to be given.

## Released 2026-12-23 (author)
- Run 12 (461c) below now means 488c. Report early which baselines 488c must extract, before it dispatches.
- The author has given the order of responses but not the ranges: propose a range for each from the register and the notes, with its evidence, for the author to rule on.

## Goal
Run 11 and run 12 are unreactive: the economy does not respond to the WDT (the "controlled zero-effects" baseline). Run 13 explores hypothetical responses and behaviours as labelled switches, never a default and never a forecast, each with a range where the evidence gives no single value. This brief designs it; no code.

## Candidate responses (from the register and 376r; the author chooses)
1. **Tax-base erosion:** avoidance, reporting, shifting, restructuring; migration (register mechanism 4; the AER study gives a range of top-wealth taxpayers lost per point of tax). Metric: realised over legislated receipts.
2. **Accumulation response:** the after-tax return changes saving and risk-taking (mechanism 3). Metric: wealth over GDP against the unreactive base.
3. **Asset-market price impact** of the fund's purchases and of payers' sales, relative to market depth (mechanism 1, 376r).
4. **Sovereign yield and debt supply:** consolidated public net worth, not the fund's gross size (376r). Needs the debt levers (418c's orphan list names `debt_real_rate_pct`, `debt_stock_gdp_pct`: check whether they are live).
5. **Growth feedback:** GDP growth responds to 2 to 4. Needs a growth channel the model does not have today; say whether it enters as an exogenous path or an endogenous rule.
6. **Timing responses:** deferral, lien use, and the timing of deaths or transfers in the windows arm.
7. **The council's reaction functions** (rates, interest): the mitigation the author names for bad window variants.

## What run 12 must hold for run 13
The unreactive baselines the responses are differenced against: the wealth concentration (top 1 and 10 percent), the effective rate by wealth percentile, realised over legislated receipts, the funding mix (R6), and the burden pair (473c). Check that 461c extracts all of them before it dispatches; add what is missing.

## Design questions for the author
Which of 1 to 7 first; for each, the range and the evidence (the guru fills these from the register and the OpenAI notes); whether responses are separate switches or one scenario file; the cost (a response arm on the reference cells only, as the windows arm was).

## Done when
A design note with the switches, ranges, the baselines needed and a cost estimate, and a recommended order; the author approves; the code brief follows. Nothing under `model/` changes in this brief.
