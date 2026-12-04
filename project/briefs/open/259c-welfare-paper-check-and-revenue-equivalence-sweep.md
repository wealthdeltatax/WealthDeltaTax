# 259: Check the welfare paper (WFR) and non-taxpayer savings; relax the revenue equivalence and sweep

- **Status:** ready
- **Agent:** none
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** none (analysis; reads the legacy papers and the model)
- **Read:** `papers/legacy/19_Taxpayer_Welfare.md` and `19a_Taxpayer_Welfare_Appendix.md` (WFR: six tax systems at revenue equivalence E[T] = 2% of W0); `papers/legacy/21_Labour_Dividend_Welfare.md` (LDW: the roughly 99% below the threshold); `model-specs/metrics.md` (M13 to M15, the welfare metrics); `archive/` and `research/model-audit/` for where the WFR numbers were computed; `results/headline-corrected/report.md`; the paper text only, not edited

## Goal
Papers wait until the numbers are trusted (author, 2026-12-04). Check what the WFR paper's numbers rest on and whether they hold in the corrected model and at higher revenue; do the same for the savings of people who never pay the WDT. Find any assumption that is too low, too neat or double counted. This brief changes no paper.

## Design
1. **What WFR rests on.** List every number the paper quotes (the 17.4 basis point baseline lead, the 141 to 143 basis point CGT lock-in cost, the 479 times concentration figure, the income tax concentration, the Domar-Musgrave corrections) with its source: the script or table that computes it, the seed, the parameters, and whether the code is still in the repo and runs. Mark each number reproduced, reproducible with a named fix, or not reproducible.
2. **The 2% bound.** The paper (and the model's screening) sets the mean tax at 2% of initial wealth, E[T] = 2% of W0, as the revenue equivalence. Find every place a bound of this kind sits in the model and the papers (the schedule axes in `levers.json`, the burden cap and saving floor of the feasibility rule, the mean wealth tax equivalent, the income tax equivalent), say where each came from, and whether it is a judgement or an arithmetic consequence. **Relax and sweep:** E[T] of 2, 3, 4, 5, 6 and 8% of W0 (and the schedule equivalents) and report where the ranking of the six systems and the welfare differences change, with the caveat that the model is stylised at higher revenue.
3. **Return paths.** Rerun the central comparison (flat WDT, progressive WDT, income tax, CGT, stock wealth tax, consumption tax) with return paths at the corrected growth (1.1% and 2.1% over GDP) and at the historical return distribution it used; say whether the ordering survives.
4. **Non-taxpayer savings (LDW and the household arm).** What saving and consumption behaviour do the roughly 99% below the threshold have in LDW and in the household arm: the saving rate, pension accrual, home ownership, the share of wealth, the wealth they accumulate by age. Compare with UK evidence (ONS saving ratio, Wealth and Assets Survey, the Resolution Foundation) and say whether non-payers' savings are too low or too high, and how they feed the welfare numbers and the fund's tax base. Check that their wealth growth is not double counted with the corrected reinvestment (254c).
5. A table at the end: each weak assumption, how much it moves the headline, and the brief that would fix it. Do not propose paper wording.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes unless the brief says so.

## Touches
`results/welfare-check/` (script, report, csv, workflows if needed). No paper, model or register changes.

## Acceptance criteria
- Every WFR and LDW headline number classified (reproduced, fix named, or not reproducible).
- The revenue equivalence sweep at 2 to 8% with the point where the ranking changes.
- The corrected-growth rerun and the non-payer saving comparison against UK data.
- The weak-assumptions table.

## Out of scope
Editing papers; new model features; the efficiency analysis (261c).

## Report back
Change report as in `AGENTS.md`.
