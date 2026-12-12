# 378c: the same instrument on the current income tax (S2, paired run at the real ranges)

Study run **48979981730** (workflow `current-system-comparator`, commit `29055b34`, 2026-12-12, `--ranges real`); files in `run-48979981730/` (`tables.md`, `cells.csv`, `reach.csv`, `checks.jsonl`, `marks.jsonl`, `meta.json`; decoded from the run log, sha256 verified). Inputs: `inputs-real.csv` (S1). An earlier run of this commit family (48978219136) printed everything except the drift tables, which `tables.py` had hard-coded to the old ranges; this run is the one read. Same instrument as 308c (`report.md`, run 47897900858): the council run of the 268c base cell, three seeds of 200 paths, the WDT and the current system on the same draws and shocks. A comparison at one behavioural response; not a verdict, not a forecast, and neither system is chosen.

## What this run does differently
- **Ranges.** Ageing 0 / 1.62 / 3 pp of GDP a decade (centre: OBR Fiscal risks, July 2026); labour-share erosion 0 / 1.48 / 3.65 % a decade (ONS FZLN, two windows of one series, no window preferred; the 323r note's central is zero). Elasticities to GDP, the response window and the wealth response eta stay the old judgement rows as labelled sensitivities (the evidence does not support a central value for them: `inputs-real.csv`, status column).
- **Vintage (guru ruling, option b).** The pair runs on the pack's old vintage (31.46% of GDP for the nine, as run 8). The real series (OBR October 2026 outturn, National Accounts basis) is a computed sensitivity, never mixed into a run line.
- **Measured erosion** (new, `reach.csv`): receipts per unit of household wealth.

## Identities
The current system at zero drift and no response reproduces the pack's shares (difference 0.0 over 12 runs); WDT revenue minus current revenue equals M1 (1.1e-14); the sum of PHI x b equals M1d (0.0).

## The erosion of the base when wealth outgrows income (measured)
Index = (receipts % of GDP in year t over year 1) / (household wealth over GDP in year t over year 1). It is 1 if receipts keep pace with wealth. At R0 (shares of GDP fixed) it is the inverse of the wealth multiple by construction, for both systems, so the R0 column measures how far wealth runs ahead of income in each situation, not a behaviour. Medians:

| situation, path | year | wealth multiple | current R0 | current R2 | WDT R0 | WDT R2 |
|---|---|---|---|---|---|---|
| a, fixed | 50 | 1.42 | 0.70 | 0.78 | 0.72 | 0.80 |
| a, fixed | 100 | 2.63 | 0.38 | 0.52 | 0.40 | 0.43 |
| a, 10m start | 100 | 3.34 | 0.30 | 0.45 | 0.30 | 0.39 |
| b, fixed | 100 | 7.30 | 0.14 | 0.28 | 0.15 | 0.15 |
| b, 10m start | 100 | 10.91 | 0.09 | 0.22 | 0.11 | 0.11 |

Read: on the paths of situation a the nine taxes' receipts cover 38% as much wealth per pound at year 100 as at year 1 if they follow income (R0); in b, 14%. This is the income-tax base eroding relative to wealth: income tax and NICs reach earnings and taxable investment income, not the unrealised rise in asset values (377r). The R2 columns carry the judgement eta of 0.5 on income tax and NICs, which the evidence does not support: it makes current-system receipts reach 43% to 47% of GDP in a and 64% to 75% in b by year 100 (`current receipts % GDP, R2`). That is an artefact of the response row, not a finding; R0 is the measure. The WDT's R2 index is below the current system's at year 100 because its relief is held at the council run's value while the retired taxes' receipts respond to wealth (as in 268c). The size of the erosion is the table; no share of wealth growth that income tax reaches is estimated, because no official UK statistic gives one (377r) and the draws carry no realisation or wage response.

## The paired comparison at the real ranges (run longer than 10 years: current / WDT; median largest gap, % of GDP: current / WDT)
Situation a, fixed threshold. No ageing, no erosion: R0 0% / 16% and 0.0 / 0.0 (the WDT's own transition); R2 44% / 45%, 1.0 / 1.2. Erosion only (a 0), R0: at 1.48 a decade the current system has a long gap on every path (median largest gap 2.4) against 82% and 0.6 for the WDT; at 3.65, 100% / 100% and 5.3 / 2.3. At R2 the asset response offsets part of it: 57% / 53% and 71% / 67%, median largest gaps 1.8 / 1.7 and 3.1 / 2.6. Ageing at 1.62 pp a decade dominates both: R0 100% / 100%, median largest gap 16.2 / 14.2 (a 1.62, d 0), 21.5 / 15.7 (d 3.65). Situation b, fixed, R2: both systems are close to unaffected without drift (0% / 4%); with ageing 1.62 and no erosion the current system has a long gap on 22% of paths (0.5 median) against the WDT's 98% (12.8): the WDT's base is wealth, and in b, with the wealth multiple at 7, its relief stays at the council value while the retired taxes' receipts follow it.

- **Where the current system erodes faster:** erosion of the labour share with no asset response (R0), fixed-threshold paths: its median largest gap is 4 and 2.3 times the WDT's in a (2.4 against 0.6 at 1.48; 5.3 against 2.3 at 3.65) and 12 and 4.8 times in b (2.4 against 0.2; 5.3 against 1.1). The WDT's relief is not eroded. On the 10m-start paths the order reverses (a: 2.4 / 5.3 against 6.0 / 8.6) because the WDT's own transition gap is larger than the erosion there.
- **Where the WDT is worse:** situation b at R2 with ageing, and the asset shocks of the 308c report (unchanged here, zero drift): see `run-48979981730/tables.md` sections Shocks and Drift.
- **Neither funds ageing at the OBR centre:** at 1.62 pp a decade every path has a long gap at R0 in both.

## The real vintage as a sensitivity (computed, not run)
Nine taxes 31.460 against 30.958% of GDP (shift -0.502); the six of phase 1 8.110 against 7.701; income tax and NICs 17.130 against 17.384; erodable share of the nine 54.5% against 56.2%. The loss to erosion at d 3.65 after 100 years is 5.32 pp of GDP on the pack vintage and 5.40 on the real: the vintage moves the erosion by under 0.1 pp. The cash-basis pack and the National Accounts series are not one series.

## Limits
- GDP growth is identical on every path and there is no wage draw (comparator.md): the current system's risk from a wage or output fall is not in the draws. The ten-year stalls ng5, ng10, ng20 are the only GDP shocks.
- eta, the elasticities to GDP and the window are judgements; the OBR own-base elasticities are recorded in `inputs-real.csv` but not wired (the equation applies eps to GDP deviations).
- The reach index uses ratios only; levels of wealth come from no pack series here. Gains unrealised are not separated from wealth growth.
- 200 paths a seed, three seeds; the six-tax unit and the shock tables are those of 308c.
