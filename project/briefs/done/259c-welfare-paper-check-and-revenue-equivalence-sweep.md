# 259: Rebuild the taxpayer welfare comparison (WFR) from first principles; check non-taxpayer savings

- **Status:** done; retired 2026-12-04 (PR 48; WFR rebuilt from first principles: ranking depends on whether the state's risk is priced; old paper's 2% E[T] out of reach; LDW 99% vs 52.4% needs the author)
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

## Implementation notes

```
Change report
- Task: 259c, rebuild the taxpayer welfare comparison (WFR) from first principles; check non-taxpayer savings
- Files changed: results/welfare-check/wfr.py (model, ten systems, limit tests, drivers); tables.py (tables from results.json); results.json, tables.md, headline.csv, sweep.csv (outputs); report.md (model, results, sweep, old-paper classification, non-payer comparison, weak-assumptions table); this brief; project/STATUS.md and project/lane-plan.html (regenerated for the Status change)
- What is different now: a small independent welfare model exists, with its limit tests passing, and the six systems are costed with intervals. At the model's own revenue level (0.476% of wealth a year) and a safe discount rate the flat WDT beats income tax, stock and consumption tax but loses to CGT with full deferral (g11, g21) and to the progressive WDT. That lead is not robust: it rests on equal expected revenue pricing the state's risk at nothing. At market-price valuation the ranking reverses (g11 flat WDT -2,800 bp against -900). A 2% a year revenue level is out of reach of the WDT over 30 years. The old paper's 17.4 and 133.1 bp gaps are 1.74 and 13.31 bp by its own table, and its input series is mislabelled.
- New or changed interfaces: none (a script run as python3 -I results/welfare-check/wfr.py --out results/welfare-check, then tables.py)
- Acceptance criteria:
  - model and limit tests, six systems with intervals at g0, g11, g21 and the historical distribution: met (report.md sections 1 and 2; intervals cover path sampling only)
  - revenue sweep and ranking-change point: met (section 3; crossings at 0.44 to 1.41% a year for g11, 0.94 to 1.01% for g0; stylised at high revenue)
  - old paper's numbers classified last, non-payer comparison with UK data: partly met. Classified, except the 141 to 143 bp lock-in, the 286 to 288 and 320 concentrations and the 17.4 base's own derivation, which are marked not reproducible; the old code was not run (removed in 11e22e0, recoverable). Non-payer comparison: the arm has no non-payer wealth or saving path, so "too low or too high" is judged only from UK evidence (low, probably); UK home ownership rate and pension participation by income were not found in what I read
  - weak-assumptions table: met (section 6)
- Deviations from the brief: CGT realisation decision replaced by a stated forced-realisation share (0, 3%, 10%) because terminal-wealth preferences always defer; revenue sweep uses multiples of the model's own M2 mean (0.5 to 6x), the 260c table not existing; three receipt valuations (safe rate, asset return, market price) were added because the ranking depends on them
- Risks / follow-ups: the headline depends on how the state's risk is priced (new brief proposed in brief-suggestions); the LDW "99%" against I-D4b 52.4% needs the author; UK figures read from ONS and Resolution Foundation pages (RF PDF read only to character 100,000)
- Instruction friction: one entry added to project/agents/friction-log.md (lane-plan files outside Touches, repeat of 240c)
- Verification: limit tests in wfr.py all pass (max difference 2.5e-10); the driver ran locally in about 135 s, under the 10-minute line, so no Actions run; no tests run locally; check_agent_docs.py and build_lane_plan.py --check run (see PR)
- Overview sections likely needing an update: welfare results and the WFR status in OVERVIEW; none beyond that
- Commit / branch: see PR; branch brief/259-welfare-check
```
