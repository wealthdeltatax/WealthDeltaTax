# 428c S3: what a misdeclaring population does to revenue and the nine taxes

Run 50033796981 (commit f698162d), 999 paths a cell (333 a seed, three seeds), headline household arm, unreactive council, `pension_gain_lien` **off** (the base at that commit; `main` has since turned it on, 433c). Everything is compared with all-honest on the same paths. Nobody responds to anyone's declaration. Data: `population.csv`; full tables: below and `tables.md`.

## Result
On the UK route mix, misdeclaration by any share of adults, at any ratio from 0.1 to 2, moves the outcomes little:

| | situation a (growth 1.1% over GDP) | situation b (2.1%) |
|---|---|---|
| PV of WDT receipts, 300 years, safe rate | 0.999 to 1.002 | 0.985 to 1.010 |
| PV of WDT receipts, first 30 years | 0.96 to 1.10 | 0.95 to 1.07 |
| Breach share of paths, change | -2.1 to +0.8 points | -1.9 to +2.2 points |
| Nine never retired by year 300, change | -3.2 to +1.4 points | -1.4 to +2.0 points |
| Unpaid refunds | none in any cell | none in any cell |

- **Over the long run the state collects almost the same.** WDT receipts do not depend on the council's pace x, so these present values are the same at every x.
- **The effect is timing.** Understating brings receipts forward (more in the first 30 years, taxed later as the true price shows), overstating puts them back.
- **The one larger effect is borrowing at fast paces in situation a.** With everyone at 0.1, the share of paths that borrow rises from 19.6% to 24.2% at x = 40 and from 21.2% to 27.6% at x = 70; with deciles overstating it falls to 16.6% and 18.1%.
- **A spread of values around the truth does almost nothing** (sd 0.1 to 0.4; seven nodes match fifteen).
- **One band alone:** the deciles move the first 30 years more than the Rich List does.

## With everything self-declared (the outer sweep)
The first 30 years range from 0.68 to 1.38 of honest; 300 years 0.98 to 1.02. Breach moves by up to 4.8 points and the share never retired by up to 7.4 points. Where few paths finish (x = 40 and 70, situation a: 14 to 23%), the median completion year among finishers swings widely (x = 70: 52 with everyone at 0.1, 98 honest, 134 with everyone at 2) and should not be read on its own. The route mix itself matters more than misdeclaration within it: honest breach at x = 10, situation a, is 17.1% on the UK mix and 22.2% all self-declared.

## Claim (iii) over the population
Over 232 understating cells the best-off line gains at most 0.27% of final wealth on the UK mix and 0.86% all self-declared. Averaged over all paying deciles, final wealth is at most 1.0001 of honest. The S2 wording stands: understating does not pay taxpayers as a whole; a household type just above the threshold can gain, by less than 1%.

## What this does not show
No behavioural response, no detection, no penalty, no reaction by the council to declarations. A band is all paying deciles or all Rich List lines. The lien, schedule, route shares, threshold index, consumption and verification arms are S4.

## A share of adults at one alpha (x 10)

| arm | sit | x | safe 30y | safe 300y | fund 300y | social 300y | breach | breach change | nine median year | nine never |
|---|---|---|---|---|---|---|---|---|---|---|
| share a0.1 s0.1 sd0 all alpha business | a | 10 | 1.010 | 1.000 | 1.004 | 1.000 | 16.9% | -0.2 pt | 222 | 16.1% |
| share a0.1 s0.1 sd0 all honest business | a | 10 | 1.008 | 1.000 | 1.003 | 1.000 | 17.0% | -0.1 pt | 222 | 16.2% |
| share a0.1 s0.25 sd0 all alpha business | a | 10 | 1.024 | 1.000 | 1.010 | 1.000 | 16.7% | -0.4 pt | 222 | 16.1% |
| share a0.1 s0.25 sd0 all honest business | a | 10 | 1.021 | 1.000 | 1.008 | 1.000 | 16.7% | -0.4 pt | 223 | 15.8% |
| share a0.1 s0.5 sd0 all alpha business | a | 10 | 1.048 | 0.999 | 1.020 | 1.001 | 16.7% | -0.4 pt | 222 | 15.9% |
| share a0.1 s0.5 sd0 all honest business | a | 10 | 1.042 | 0.999 | 1.016 | 1.000 | 16.5% | -0.6 pt | 223 | 15.8% |
| share a0.1 s1 sd0 all alpha business | a | 10 | 1.096 | 0.999 | 1.040 | 1.001 | 16.3% | -0.8 pt | 222 | 15.7% |
| share a0.1 s1 sd0 all alpha full_self | a | 10 | 1.378 | 1.000 | 1.127 | 1.008 | 20.0% | -2.2 pt | 221 | 19.1% |
| share a0.1 s1 sd0 all honest business | a | 10 | 1.084 | 0.999 | 1.031 | 1.001 | 15.8% | -1.3 pt | 223 | 15.6% |
| share a0.5 s0.1 sd0 all alpha business | a | 10 | 1.005 | 1.000 | 1.002 | 1.000 | 17.1% | +0.0 pt | 222 | 16.2% |
| share a0.5 s0.1 sd0 all honest business | a | 10 | 1.004 | 1.000 | 1.001 | 1.000 | 17.1% | +0.0 pt | 222 | 16.1% |
| share a0.5 s0.25 sd0 all alpha business | a | 10 | 1.014 | 1.000 | 1.006 | 1.000 | 16.8% | -0.3 pt | 222 | 16.2% |
| share a0.5 s0.25 sd0 all honest business | a | 10 | 1.011 | 1.000 | 1.003 | 1.000 | 16.7% | -0.4 pt | 223 | 15.8% |
| share a0.5 s0.5 sd0 all alpha business | a | 10 | 1.027 | 1.000 | 1.011 | 1.000 | 16.8% | -0.3 pt | 222 | 16.1% |
| share a0.5 s0.5 sd0 all honest business | a | 10 | 1.021 | 1.000 | 1.007 | 1.000 | 16.7% | -0.4 pt | 223 | 15.7% |
| share a0.5 s1 sd0 all alpha business | a | 10 | 1.054 | 0.999 | 1.023 | 1.001 | 16.3% | -0.8 pt | 222 | 15.9% |
| share a0.5 s1 sd0 all alpha full_self | a | 10 | 1.248 | 1.000 | 1.085 | 1.005 | 20.9% | -1.3 pt | 220 | 19.7% |
| share a0.5 s1 sd0 all honest business | a | 10 | 1.043 | 0.999 | 1.014 | 1.000 | 15.9% | -1.2 pt | 223 | 15.7% |
| share a0.8 s0.1 sd0 all alpha business | a | 10 | 1.002 | 1.000 | 1.001 | 1.000 | 17.2% | +0.1 pt | 222 | 16.3% |
| share a0.8 s0.1 sd0 all honest business | a | 10 | 1.001 | 1.000 | 1.000 | 1.000 | 17.2% | +0.1 pt | 223 | 16.2% |
| share a0.8 s0.25 sd0 all alpha business | a | 10 | 1.006 | 1.000 | 1.002 | 1.000 | 17.1% | +0.0 pt | 222 | 16.3% |
| share a0.8 s0.25 sd0 all honest business | a | 10 | 1.003 | 1.000 | 1.001 | 1.000 | 17.1% | +0.0 pt | 223 | 16.1% |
| share a0.8 s0.5 sd0 all alpha business | a | 10 | 1.012 | 1.000 | 1.005 | 1.000 | 16.7% | -0.4 pt | 222 | 15.9% |
| share a0.8 s0.5 sd0 all honest business | a | 10 | 1.007 | 1.000 | 1.001 | 1.000 | 17.0% | -0.1 pt | 223 | 15.9% |
| share a0.8 s1 sd0 all alpha business | a | 10 | 1.023 | 1.000 | 1.009 | 1.000 | 16.7% | -0.4 pt | 222 | 16.0% |
| share a0.8 s1 sd0 all alpha full_self | a | 10 | 1.111 | 1.000 | 1.038 | 1.002 | 21.7% | -0.5 pt | 220 | 20.4% |
| share a0.8 s1 sd0 all honest business | a | 10 | 1.014 | 1.000 | 1.002 | 1.000 | 16.5% | -0.6 pt | 223 | 15.7% |
| share a1.25 s0.1 sd0 all alpha business | a | 10 | 0.998 | 1.000 | 0.999 | 1.000 | 17.3% | +0.2 pt | 222 | 16.2% |
| share a1.25 s0.1 sd0 all honest business | a | 10 | 1.001 | 1.000 | 1.000 | 1.000 | 17.3% | +0.2 pt | 222 | 16.3% |
| share a1.25 s0.25 sd0 all alpha business | a | 10 | 0.995 | 1.000 | 0.998 | 1.000 | 17.3% | +0.2 pt | 222 | 16.3% |
| share a1.25 s0.25 sd0 all honest business | a | 10 | 1.001 | 1.000 | 1.001 | 1.000 | 17.3% | +0.2 pt | 222 | 16.5% |
| share a1.25 s0.5 sd0 all alpha business | a | 10 | 0.990 | 1.000 | 0.997 | 1.000 | 17.3% | +0.2 pt | 222 | 16.4% |
| share a1.25 s0.5 sd0 all honest business | a | 10 | 1.003 | 1.000 | 1.002 | 1.000 | 17.3% | +0.2 pt | 222 | 16.4% |
| share a1.25 s1 sd0 all alpha business | a | 10 | 0.980 | 1.001 | 0.993 | 1.000 | 17.4% | +0.3 pt | 222 | 16.4% |
| share a1.25 s1 sd0 all alpha full_self | a | 10 | 0.876 | 1.000 | 0.961 | 0.998 | 23.4% | +1.2 pt | 220 | 21.7% |
| share a1.25 s1 sd0 all honest business | a | 10 | 1.006 | 1.000 | 1.004 | 1.001 | 17.4% | +0.3 pt | 222 | 16.7% |
| share a2 s0.1 sd0 all alpha business | a | 10 | 0.996 | 1.000 | 0.999 | 1.000 | 17.2% | +0.1 pt | 222 | 16.3% |
| share a2 s0.1 sd0 all honest business | a | 10 | 1.003 | 1.000 | 1.002 | 1.000 | 17.1% | +0.0 pt | 222 | 16.3% |
| share a2 s0.25 sd0 all alpha business | a | 10 | 0.991 | 1.000 | 0.998 | 1.000 | 17.3% | +0.2 pt | 222 | 16.4% |
| share a2 s0.25 sd0 all honest business | a | 10 | 1.009 | 1.000 | 1.005 | 1.001 | 17.1% | +0.0 pt | 222 | 16.4% |
| share a2 s0.5 sd0 all alpha business | a | 10 | 0.982 | 1.001 | 0.995 | 1.001 | 17.4% | +0.3 pt | 222 | 16.6% |
| share a2 s0.5 sd0 all honest business | a | 10 | 1.017 | 1.001 | 1.010 | 1.001 | 17.0% | -0.1 pt | 222 | 16.4% |
| share a2 s1 sd0 all alpha business | a | 10 | 0.963 | 1.002 | 0.990 | 1.001 | 17.4% | +0.3 pt | 222 | 16.8% |
| share a2 s1 sd0 all alpha full_self | a | 10 | 0.682 | 1.001 | 0.909 | 0.996 | 25.4% | +3.2 pt | 219 | 23.5% |
| share a2 s1 sd0 all honest business | a | 10 | 1.035 | 1.001 | 1.021 | 1.003 | 17.0% | -0.1 pt | 221 | 16.2% |
| share a0.1 s0.1 sd0 all alpha business | b | 10 | 1.007 | 0.998 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.1 s0.1 sd0 all honest business | b | 10 | 1.006 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.1 s0.25 sd0 all alpha business | b | 10 | 1.017 | 0.996 | 1.003 | 0.996 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.1 s0.25 sd0 all honest business | b | 10 | 1.015 | 0.997 | 1.003 | 0.997 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.1 s0.5 sd0 all alpha business | b | 10 | 1.034 | 0.992 | 1.007 | 0.993 | 0.6% | +0.1 pt | 194 | 0.0% |
| share a0.1 s0.5 sd0 all honest business | b | 10 | 1.030 | 0.994 | 1.005 | 0.994 | 0.7% | +0.2 pt | 194 | 0.0% |
| share a0.1 s1 sd0 all alpha business | b | 10 | 1.068 | 0.985 | 1.014 | 0.985 | 0.6% | +0.1 pt | 194 | 0.0% |
| share a0.1 s1 sd0 all alpha full_self | b | 10 | 1.244 | 0.980 | 1.038 | 0.983 | 0.3% | +0.1 pt | 191 | 0.0% |
| share a0.1 s1 sd0 all honest business | b | 10 | 1.060 | 0.987 | 1.010 | 0.987 | 0.7% | +0.2 pt | 194 | 0.0% |
| share a0.5 s0.1 sd0 all alpha business | b | 10 | 1.004 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.5 s0.1 sd0 all honest business | b | 10 | 1.003 | 0.999 | 1.000 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.5 s0.25 sd0 all alpha business | b | 10 | 1.009 | 0.998 | 1.002 | 0.998 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.5 s0.25 sd0 all honest business | b | 10 | 1.007 | 0.998 | 1.001 | 0.998 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.5 s0.5 sd0 all alpha business | b | 10 | 1.019 | 0.996 | 1.004 | 0.996 | 0.6% | +0.1 pt | 194 | 0.0% |
| share a0.5 s0.5 sd0 all honest business | b | 10 | 1.015 | 0.997 | 1.002 | 0.997 | 0.6% | +0.1 pt | 194 | 0.0% |
| share a0.5 s1 sd0 all alpha business | b | 10 | 1.038 | 0.991 | 1.008 | 0.992 | 0.6% | +0.1 pt | 194 | 0.0% |
| share a0.5 s1 sd0 all alpha full_self | b | 10 | 1.159 | 0.986 | 1.026 | 0.988 | 0.3% | +0.1 pt | 190 | 0.0% |
| share a0.5 s1 sd0 all honest business | b | 10 | 1.030 | 0.994 | 1.004 | 0.994 | 0.7% | +0.2 pt | 194 | 0.0% |
| share a0.8 s0.1 sd0 all alpha business | b | 10 | 1.002 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s0.1 sd0 all honest business | b | 10 | 1.001 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s0.25 sd0 all alpha business | b | 10 | 1.004 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s0.25 sd0 all honest business | b | 10 | 1.002 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s0.5 sd0 all alpha business | b | 10 | 1.008 | 0.998 | 1.002 | 0.998 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s0.5 sd0 all honest business | b | 10 | 1.005 | 0.999 | 1.000 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s1 sd0 all alpha business | b | 10 | 1.017 | 0.996 | 1.003 | 0.996 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a0.8 s1 sd0 all alpha full_self | b | 10 | 1.072 | 0.994 | 1.012 | 0.995 | 0.2% | +0.0 pt | 191 | 0.0% |
| share a0.8 s1 sd0 all honest business | b | 10 | 1.010 | 0.998 | 1.000 | 0.998 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.1 sd0 all alpha business | b | 10 | 0.998 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.1 sd0 all honest business | b | 10 | 1.001 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.25 sd0 all alpha business | b | 10 | 0.995 | 1.001 | 0.999 | 1.001 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.25 sd0 all honest business | b | 10 | 1.002 | 1.000 | 1.001 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.5 sd0 all alpha business | b | 10 | 0.991 | 1.002 | 0.998 | 1.002 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s0.5 sd0 all honest business | b | 10 | 1.003 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s1 sd0 all alpha business | b | 10 | 0.982 | 1.003 | 0.997 | 1.003 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a1.25 s1 sd0 all alpha full_self | b | 10 | 0.907 | 1.007 | 0.986 | 1.006 | 0.2% | +0.0 pt | 191 | 0.0% |
| share a1.25 s1 sd0 all honest business | b | 10 | 1.006 | 0.998 | 1.002 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s0.1 sd0 all alpha business | b | 10 | 0.995 | 1.001 | 0.999 | 1.001 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s0.1 sd0 all honest business | b | 10 | 1.003 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s0.25 sd0 all alpha business | b | 10 | 0.987 | 1.003 | 0.998 | 1.002 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s0.25 sd0 all honest business | b | 10 | 1.006 | 0.998 | 1.002 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s0.5 sd0 all alpha business | b | 10 | 0.974 | 1.005 | 0.996 | 1.005 | 0.5% | +0.0 pt | 193 | 0.0% |
| share a2 s0.5 sd0 all honest business | b | 10 | 1.013 | 0.997 | 1.004 | 0.997 | 0.5% | +0.0 pt | 194 | 0.0% |
| share a2 s1 sd0 all alpha business | b | 10 | 0.949 | 1.010 | 0.992 | 1.010 | 0.5% | +0.0 pt | 193 | 0.0% |
| share a2 s1 sd0 all alpha full_self | b | 10 | 0.699 | 1.021 | 0.959 | 1.018 | 0.2% | +0.0 pt | 191 | 0.0% |
| share a2 s1 sd0 all honest business | b | 10 | 1.025 | 0.994 | 1.008 | 0.995 | 0.5% | +0.0 pt | 193 | 0.0% |

## A spread of alpha (x 10)

| arm | sit | x | safe 30y | safe 300y | fund 300y | social 300y | breach | breach change | nine median year | nine never |
|---|---|---|---|---|---|---|---|---|---|---|
| spread a1 s1 sd0.1 all alpha business | a | 10 | 1.001 | 1.000 | 1.001 | 1.000 | 17.3% | +0.2 pt | 222 | 16.4% |
| spread a1 s1 sd0.1 all honest business | a | 10 | 1.003 | 1.000 | 1.001 | 1.000 | 17.3% | +0.2 pt | 222 | 16.3% |
| spread a1 s1 sd0.2 all alpha business | a | 10 | 1.002 | 1.000 | 1.001 | 1.000 | 17.3% | +0.2 pt | 222 | 16.4% |
| spread a1 s1 sd0.2 all honest business | a | 10 | 1.007 | 1.000 | 1.002 | 1.000 | 17.2% | +0.1 pt | 223 | 16.2% |
| spread a1 s1 sd0.4 all alpha business | a | 10 | 1.007 | 1.000 | 1.004 | 1.000 | 16.8% | -0.3 pt | 222 | 16.3% |
| spread a1 s1 sd0.4 all honest business | a | 10 | 1.016 | 1.000 | 1.007 | 1.000 | 16.8% | -0.3 pt | 222 | 16.1% |
| spread a1 s1 sd0.1 all alpha business | b | 10 | 1.000 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| spread a1 s1 sd0.1 all honest business | b | 10 | 1.002 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| spread a1 s1 sd0.2 all alpha business | b | 10 | 1.001 | 1.000 | 1.000 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| spread a1 s1 sd0.2 all honest business | b | 10 | 1.005 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| spread a1 s1 sd0.4 all alpha business | b | 10 | 1.002 | 0.999 | 1.001 | 0.999 | 0.5% | +0.0 pt | 194 | 0.0% |
| spread a1 s1 sd0.4 all honest business | b | 10 | 1.012 | 0.997 | 1.002 | 0.998 | 0.5% | +0.0 pt | 194 | 0.0% |

## One band misdeclaring (x 10)

| arm | sit | x | safe 30y | safe 300y | fund 300y | social 300y | breach | breach change | nine median year | nine never |
|---|---|---|---|---|---|---|---|---|---|---|
| band a0.5 s1 sd0 deciles alpha business | a | 10 | 1.032 | 0.999 | 1.014 | 0.999 | 16.6% | -0.5 pt | 222 | 15.9% |
| band a0.5 s1 sd0 rich alpha business | a | 10 | 1.022 | 1.001 | 1.008 | 1.001 | 16.9% | -0.2 pt | 223 | 16.3% |
| band a2 s1 sd0 deciles alpha business | a | 10 | 0.979 | 1.002 | 0.996 | 1.002 | 17.4% | +0.3 pt | 222 | 16.7% |
| band a2 s1 sd0 rich alpha business | a | 10 | 0.984 | 1.000 | 0.994 | 0.999 | 17.3% | +0.2 pt | 223 | 16.2% |
| band a0.5 s1 sd0 deciles alpha business | b | 10 | 1.022 | 0.992 | 1.005 | 0.992 | 0.6% | +0.1 pt | 194 | 0.0% |
| band a0.5 s1 sd0 rich alpha business | b | 10 | 1.016 | 0.999 | 1.003 | 1.000 | 0.5% | +0.0 pt | 194 | 0.0% |
| band a2 s1 sd0 deciles alpha business | b | 10 | 0.967 | 1.009 | 0.995 | 1.009 | 0.5% | +0.0 pt | 193 | 0.0% |
| band a2 s1 sd0 rich alpha business | b | 10 | 0.982 | 1.001 | 0.997 | 1.001 | 0.5% | +0.0 pt | 194 | 0.0% |

## Across the pace x: the largest change from honest in any arm

| sit | x | honest breach | honest nine never | largest breach change | in arm | largest nine-never change | safe 300y, lowest to highest |
|---|---|---|---|---|---|---|---|
| a | 10 | 17.1% | 16.2% | -1.3 pt | share a0.1 s1 sd0 all honest business | -0.6 pt | 0.999 to 1.002 |
| a | 20 | 67.0% | 51.2% | -2.1 pt | share a0.1 s1 sd0 all alpha business | -2.5 pt | 0.999 to 1.002 |
| a | 40 | 93.5% | 72.6% | -0.7 pt | share a0.1 s1 sd0 all honest business | -2.0 pt | 0.999 to 1.002 |
| a | 70 | 97.9% | 79.8% | -0.3 pt | share a0.1 s1 sd0 all alpha business | -3.2 pt | 0.999 to 1.002 |
| b | 10 | 0.5% | 0.0% | +0.2 pt | share a0.1 s0.5 sd0 all honest business | +0.0 pt | 0.985 to 1.010 |
| b | 20 | 42.9% | 2.4% | +2.2 pt | share a2 s1 sd0 all alpha business | +0.5 pt | 0.985 to 1.010 |
| b | 40 | 85.8% | 12.3% | -1.0 pt | share a0.1 s1 sd0 all honest business | -1.4 pt | 0.985 to 1.010 |
| b | 70 | 96.4% | 14.4% | +0.7 pt | share a2 s1 sd0 all alpha business | +2.0 pt | 0.985 to 1.010 |

## Claim (iii): the best-off line among understating arms

Largest gain of any line from understating, over 232 cells: 0.856% of final wealth (share a0.1 s1 sd0 all alpha full_self, situation b, x 10). Each line is read on its misdeclaring adults only.

## Seven nodes against fifteen (sd 0.4, situation a, x 10)

| arm | sit | x | safe 30y | safe 300y | fund 300y | social 300y | breach | breach change | nine median year | nine never |
|---|---|---|---|---|---|---|---|---|---|---|
| spread a1 s1 sd0.4 all alpha business | a | 10 | 1.007 | 1.000 | 1.004 | 1.000 | 16.8% | -0.3 pt | 222 | 16.3% |
| spread15 a1 s1 sd0.4 all alpha business | a | 10 | 1.007 | 1.000 | 1.004 | 1.000 | 16.8% | -0.3 pt | 222 | 16.2% |

