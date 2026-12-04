# 259: Rebuild the taxpayer welfare comparison (WFR) from first principles; check non-taxpayer savings

- **Status:** ready
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** none (analysis; reads the legacy papers and the model)
- **Read:** `papers/legacy/19_Taxpayer_Welfare.md` and `19a_Taxpayer_Welfare_Appendix.md` (WFR: six tax systems at revenue equivalence; read the question it asks, then work it out afresh); `papers/legacy/21_Labour_Dividend_Welfare.md` (LDW: the roughly 99% below the threshold); `model-specs/metrics.md` (M13 to M15, the welfare metrics); `archive/` and `research/model-audit/` for where the WFR numbers were computed; `results/headline-corrected/report.md`; the paper text only, not edited

## Goal
Papers wait until the numbers are trusted (author, 2026-12-04). The author wants WFR **worked out again from first principles**, not checked against the old paper: the paper's numbers (E[T] of 2% of W0, the 17.4 and 141 to 143 basis point figures, the 479 times concentration) are a reference to compare with at the end, not a premise. Do the same for the savings of people who never pay the WDT. Find any assumption that is too low, too neat or double counted. This brief changes no paper.

## Design
1. **From first principles.** Write down the welfare question: a representative taxpayer's certainty-equivalent consumption under each of six tax bases (flat symmetric WDT, progressive symmetric WDT, income tax, CGT with a realisation decision, stock wealth tax, consumption tax) against a no-tax benchmark, at equal expected revenue. State the model before computing: preferences (CRRA with gamma of 1, 2 and 4), the return process (the corrected cases of 1.1% and 2.1% growth, the historical UK distribution, and a heterogeneous-return case), the horizon, the loss-offset rule and the lifetime envelope, how revenue equivalence is imposed. Implement it small and independent of the legacy code, in a script with its own tests of the limits (zero tax gives zero cost; a proportional tax with full loss offset leaves relative risk ranking unchanged, the Domar-Musgrave property; a stock tax equals an income tax at a stated return). Report each system's welfare cost with intervals.
2. **Revenue level is not fixed at 2% of W0 (the author did not mean that bound).** Sweep the revenue level the comparison is made at, using the levels the model actually produces and those the replacement needs: the realised M2 of the 217c schedule by decade (net WDT as a share of payer wealth per year) and the multiples of it that the nine-tax replacement would need (the receipts table of 260c when it exists; until then 1, 1.5, 2, 3 and 4 times the 217c M2). Report where the ranking of the systems and the welfare gaps change, with the caveat that the model is stylised at higher revenue.
3. **Compare with the old paper last.** Only now list the numbers the paper quotes (papers/legacy/19 and 19a) and mark each: matches the first-principles result within stated tolerance, differs and why, not reproducible. Where the old code exists in the repo or the archive, say whether it runs. Do not edit the paper.
4. **Non-taxpayer savings (LDW and the household arm).** What saving and consumption behaviour do the roughly 99% below the threshold have in LDW and in the household arm: the saving rate, pension accrual, home ownership, the share of wealth, the wealth they accumulate by age. Compare with UK evidence (ONS saving ratio, Wealth and Assets Survey, the Resolution Foundation) and say whether non-payers' savings are too low or too high, and how they feed the welfare numbers and the fund's tax base. Check that their wealth growth is not double counted with the corrected reinvestment (254c).
5. A table at the end: each weak assumption, how much it moves the headline, and the brief that would fix it. Do not propose paper wording.
**Running it:** a driver that takes more than about 10 minutes does not run in your session. Start it on GitHub Actions with a workflow modelled on `.github/workflows/council-corrected.yml` (and its `-read` workflow to print the artifact in a log), write the run id as "started, not read", and end your chat (`AGENTS.md` Tests rule 2). The author restarts you when it is green. Nothing under `model/` changes unless the brief says so.

## Touches
`results/welfare-check/` (script, report, csv, workflows if needed). No paper, model or register changes.

## Acceptance criteria
- The first-principles model written down, with its limit tests, and the six systems' welfare costs with intervals, at the corrected growth cases and the historical distribution.
- The revenue-level sweep and the point where the ranking changes.
- The old paper's numbers classified last, and the non-payer saving comparison against UK data.
- The weak-assumptions table.

## Out of scope
Editing papers; new model features; the efficiency analysis (261c).

## Report back
Change report as in `AGENTS.md`.
