# 308c: the current tax system under the same shocks as the WDT

Study run **47897900858** (brief 308c, commit `731c6704`, 2026-12-07; an earlier run, 47820205594 at commit 35bd050, is superseded: its elasticity sweep ran where GDP never deviates and its six-tax WDT row was inconsistent, both fixed). Artifact `current-system-comparator-results` (id 16095096480, zip `sha256:11c9227175d8e8e73dad08ef65c9774daec2fbcca6e890c344bd568def067c8f`). Outputs copied to `run-47897900858/`; every table is in `tables.md`, every cell in `cells.csv`. Spec: `model-specs/comparator.md`; rows I-C1a to I-C1g, I-C2a, I-C2b of `model-specs/inputs.md` (all judgement, unsourced).

A comparator, not a verdict and not a forecast. Each system is held to one test: does the revenue of the nine taxes the WDT replaces (31.46% of GDP today) cover the spending those taxes provide for today, year by year, on the same 600 paths (three seeds of 200) and the same shocks? A "gap year" is one where spending exceeds revenue by more than 0.1% of GDP.

## What the run checks
Zero drift, no response: the current system's revenue equals the pack's shares in every year of every path (0 differences over 12 runs); WDT revenue minus current revenue equals M1 (1.1e-14); the sum of PHI x b equals M1d (0). The comparator reproduces today's shares exactly.

## What the draws contain, and so what the table can show
GDP growth is identical on every path (1.57% a year, no wage draw). A1 to A4 move household wealth and the fund, not GDP. So the current system's revenue moves only through the asset channel (case R2, D15 central eta) and through the explicit ten-year no-growth shocks ng5, ng10, ng20. A deep fall in output or wages is not in the draws, and that is where the current system is exposed. The table understates the current system's risk and cannot be read as its full risk.

## Where the WDT is worse
Response R2, zero drift, nine taxes. Cells are share of paths with any gap year / with a run over 10 years / median largest gap in % of GDP, current then WDT.

| situation, path | shock | current | WDT |
|---|---|---|---|
| b, fixed | A1 | 16% / 0% / 0.0 | 83% / 45% / 13.9 |
| b, fixed | A2 | 16% / 0% / 0.0 | 59% / 20% / 7.9 |
| b, fixed | A3 | 27% / 4% / 0.0 | 88% / 47% / 8.0 |
| b, fixed | A4 | 16% / 0% / 0.0 | 62% / 22% / 9.7 |
| a, 10m start | A1 | 70% / 37% / 0.6 | 86% / 40% / 2.0 |
| a, 10m start | A4 | 76% / 42% / 1.1 | 91% / 54% / 5.2 |
| a, 10m start | ng10 | 57% / 14% / 0.2 | 78% / 23% / 1.3 |
| b, 10m start | A3 | 14% / 0% / 0.0 | 98% / 19% / 1.6 |

- **Situation b, fixed threshold, under every asset shock.** The current system almost never has a gap (its receipts barely respond to wealth there); the WDT's base is wealth, so a fall in asset values opens a gap in most paths, lasting over ten years in 20 to 47% of them. Revenue volatility is 1.8 to 3.2 pp against 0.5 to 0.9 for the current system. This is the largest difference in the study.
- **Situation a, 10m start over 100 years.** The WDT has more gap years and larger gaps under all four asset shocks and all three no-growth shocks (median largest gap 1.2 to 5.2 against 0.1 to 1.1).
- **Tails.** In situation a, fixed, the median is about equal under every shock but the P90 largest gap is 7.9 to 16.7 against 2.3 to 5.3 for the current system. The WDT's bad paths are much worse.
- **The WDT's own transition.** At fixed shares (R0) the current system has no gap by construction; the WDT has one while the replacement is paid for: runs over 10 years in 16% (a, fixed), 26% (a, 10m), 6% (b, fixed), 11% (b, 10m) of paths. That is the cost of the transition, not of the shock.
- **Fund failure and political success** (the WDT's own marks, scenario none, R2): fund failure 33.8% (a, fixed), 59.0% (a, 10m), 9.0% (b, fixed), 10.0% (b, 10m); political success 73.2%, 41.5%, 75.3%, 40.0%. The current system has no counterpart to fund failure; its equivalent, a gap run over 10 years, is 44%, 24%, 0%, 0%. Beside it the WDT's is 45%, 34%, 4%, 0%.
- **Six-tax unit (phase 1 alone).** With the relief sized at constant shares the WDT is worse in situation b (gap in 25% of fixed-path and 60% of 10m-path draws at R2, against 0% for the current system) and in a, 10m (65% against 27%).

## Where the WDT is no worse, or better
- **Situation a, fixed threshold, under A1 to A4 and ng5 to ng20.** Both systems have a gap in 69 to 89% of paths and a run over 10 years in 23 to 71%; the shares differ by a few points either way. Under A3 (wealth growth 0.5% for forty years) the WDT is better: 63% of paths with a run over 10 years against 71%.
- **Situation b under the no-growth shocks.** Both systems are close to unaffected (WDT any gap 25 to 26%, current 15 to 16%, run over 10 years 0 to 1%); the WDT has the fatter tail (P90 5.4 to 7.3 against 0.2).
- **Erosion of the labour share.** The WDT's relief is not eroded, income tax and NI in the current system are. With no response (R0), a 5% a decade fall with no ageing leaves the current system a median largest gap of 6.9 and the WDT 3.4 (a) or 1.7 (b). At R2 in situation b the asset response offsets erosion for the current system (a run over 10 years in 0 to 2% of paths at d up to 5, a = 0), and the WDT is worse again.
- **Ageing drift dominates both.** At 1.5 pp of GDP a decade every path of both systems has a long gap at R0 (median largest gap 15.0 current, 13.1 WDT, situation a, fixed). Neither system is shown to be better at funding the ageing; the drift is a sensitivity, not a forecast.

## The elasticity and window sweeps
Each of the six elasticities and the window at its low and high (R2, under ng10) moves the shares by 0 to 2 points (e.g. situation a, fixed, run over 10 years: 29 to 31% for the current system in every variant). The tables are insensitive to these judgement rows because the only GDP deviation in the draws is the ten-year stall and its response is a few percent of a tax's receipts. The asset elasticities (D15) and the drift rows are the ones the results depend on.

## What this does not say
It does not say which system is better; it does not forecast; it does not model behaviour, and does not put a price on a gap year or on the spending outside the nine taxes. The current system has no fund and no refund guarantee to fail; the WDT's fund failure and political marks have no counterpart there. The WDT's relief is held at the council run's value in R2 while the retired taxes' receipts respond to wealth, as in 268c; a design that let relief follow wealth would not be this arm. The first run read the six-tax unit with the responding receipts subtracted from a non-responding relief, which was an artefact; the fix is in the spec.
