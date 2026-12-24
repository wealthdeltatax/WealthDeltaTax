# 378c: the same instrument on the current income tax (S2, paired run on the real series)

Headline run **49003525254** (workflow `current-system-comparator`, commit `e2af05c4`, 2026-12-12, `--ranges real --vintage real`); files in `run-49003525254/` (`tables.md`, `cells.csv`, `reach.csv`, `checks.jsonl`, `marks.jsonl`, `meta.json`; decoded from the run log, sha256 verified). Inputs: `inputs-real.csv`. Same instrument as 308c (`report.md`, run 47897900858): the council run of the 268c base cell, three seeds of 200 paths, the WDT and the current system on the same draws and shocks. A comparison at one behavioural response; not a verdict, not a forecast, and neither system is chosen. **Superseded:** runs 48978219136 and 48979981730 (the pack's old 31.46%) were the first headline; run 48979981730 is now the sensitivity (`run-48979981730/`).

## What this run does
- **Starting receipts: the real series.** The nine taxes sum to 30.958% of GDP (OBR October 2026 outturn, National Accounts basis; six of phase 1: 7.701%; income tax and NICs 17.384%), against 31.46% in the pack. The WDT's relief is re-sized to them: relief = M1 + sum of PHI x B0 (the identity of spec section 2), so the WDT's net take stays and the retired receipts it pays for are the real shares. **The retirement pace is not re-solved** (that needs the pack and the register rebased, which the model files hold at the old vintage): a stated approximation.
- **Ranges.** Ageing 0 / 1.62 / 3 pp of GDP a decade (centre: OBR Fiscal risks, July 2026); labour-share erosion 0 / 1.48 / 3.65 % a decade (ONS FZLN, two windows of one series, no window preferred; the 323r note's central is zero). The elasticities to GDP, the response window and the wealth response eta stay the old judgement rows as labelled sensitivities (`inputs-real.csv`, status column).
- **Measured erosion** (`reach.csv`): receipts per unit of household wealth.

## Identities
The current system at zero drift and no response reproduces the real shares (difference 0.0 over 12 runs); WDT revenue minus current revenue equals M1 (1.4e-14); the sum of PHI x b at the pack's shares equals M1d (0.0).

## The erosion of the base when wealth outgrows income (measured)
Index = (receipts % of GDP in year t over year 1) / (household wealth over GDP in year t over year 1); 1 if receipts keep pace with wealth. At R0 (shares of GDP fixed) it is the inverse of the wealth multiple by construction, for both systems, so the R0 column measures how far wealth runs ahead of income in each situation, not a behaviour. Medians (`reach.csv`):

| situation, path | year | wealth multiple | current R0 | current R2 | WDT R0 | WDT R2 |
|---|---|---|---|---|---|---|
| a, fixed | 50 | 1.42 | 0.70 | 0.78 | 0.72 | 0.79 |
| a, fixed | 100 | 2.63 | 0.37 | 0.52 | 0.39 | 0.42 |
| a, 10m start | 100 | 3.34 | 0.29 | 0.45 | 0.29 | 0.38 |
| b, fixed | 100 | 7.30 | 0.13 | 0.28 | 0.15 | 0.15 |
| b, 10m start | 100 | 10.90 | 0.09 | 0.22 | 0.11 | 0.11 |

Read: on the paths of situation a the nine taxes cover 37% as much wealth per pound at year 100 as at year 1 if they follow income (R0); in b, 13%. This is the income-tax base eroding relative to wealth: income tax and NICs reach earnings and taxable investment income, not the unrealised rise in asset values (377r). The R2 columns carry the judgement eta of 0.5 on income tax and NICs, which the evidence does not support: it makes current-system receipts reach 43% to 47% of GDP in a and 64% to 75% in b by year 100 (`receipts_pct_gdp_median` in `reach.csv`). That is an artefact of the response row, not a finding; R0 is the measure. The WDT's R2 index is lower than the current system's at year 100 because its relief is held at the council run's value while the retired taxes' receipts respond to wealth. The size of the erosion is the table; no share of wealth growth that income tax reaches is estimated, because no official UK statistic gives one (377r) and the draws carry no realisation or wage response.

## The paired comparison (run longer than 10 years: current / WDT; median largest gap, % of GDP: current / WDT)
Situation a, fixed threshold. No ageing, no erosion: R0 0% / 16% and 0.0 / 0.0 (the WDT's own transition); R2 44% / 45%, 1.1 / 1.2. Erosion only (a 0), R0: at 1.48 a decade the current system has a long gap on every path (median largest gap 2.4) against 83% and 0.7 for the WDT; at 3.65, 100% / 100% and 5.4 / 2.4. At R2 the asset response offsets part of it: 57% / 54% and 71% / 67%, median largest gaps 1.8 / 1.8 and 3.1 / 2.7. Ageing at 1.62 pp a decade dominates both: R0 100% / 100%, median largest gap 16.2 / 14.2 (d 0), 21.6 / 15.7 (d 3.65). Situation b, fixed, R2: both systems are close to unaffected without drift (0% / 4%); with ageing 1.62 and no erosion the current system has a long gap on 21% of paths (0.5 median) against the WDT's 98% (12.8): the WDT's base is wealth, and in b, with the wealth multiple at 7, its relief stays at the council value while the retired taxes' receipts follow it.

- **Where the current system erodes faster:** erosion of the labour share with no asset response (R0), fixed-threshold paths: its median largest gap is 3.4 and 2.3 times the WDT's in a (2.4 against 0.7 at 1.48; 5.4 against 2.4 at 3.65) and 12 and 4.9 times in b (2.4 against 0.2; 5.4 against 1.1). The WDT's relief is not eroded. On the 10m-start paths the order reverses (a: 2.4 / 5.4 against 6.0 / 8.6) because the WDT's own transition gap is larger than the erosion there.
- **Where the WDT is worse:** situation b at R2 with ageing, and the asset shocks of the 308c report (see `run-49003525254/tables.md`, Shocks and Drift).
- **Neither funds ageing at the OBR centre:** at 1.62 pp a decade every path has a long gap at R0 in both.

## The old 31.46% vintage as the sensitivity (run 48979981730, same ranges, same draws)
Across the 216 nine-tax, no-shock cells the two runs differ by at most 0.39 pp in the median largest gap (situation b, 10m start, current, R2, ageing 3, erosion 3.65) and by at most 2.5 points in the share of paths with a run above 10 years. The reach index at year 100 moves by at most 0.01. Receipts in % of GDP at year 100 under R2: 42.87 against 43.18 in a (fixed) and 63.54 against 63.51 in b (fixed). The vintage moves no comparison in this report; the erodable base is 56.2% of the nine on the real series and 54.5% on the pack's, and the loss to erosion after 100 years at 3.65 a decade is 5.40 against 5.32 pp of GDP (`tables.md`, section on the two vintages).

## Limits
- GDP growth is identical on every path and there is no wage draw (comparator.md): the current system's risk from a wage or output fall is not in the draws. The ten-year stalls ng5, ng10, ng20 are the only GDP shocks.
- eta, the elasticities to GDP and the window are judgements; the OBR own-base elasticities are recorded in `inputs-real.csv` but not wired (the equation applies eps to GDP deviations).
- The WDT side keeps the pack's retirement pace on the real shares (above): its transition years and gaps are those of a council tuned to the old vintage.
- The reach index uses ratios only. Gains unrealised are not separated from wealth growth.
- 200 paths a seed, three seeds; the six-tax unit and the shock tables are those of 308c.
