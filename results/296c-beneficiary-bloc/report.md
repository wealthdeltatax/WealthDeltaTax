# 296c: the beneficiary bloc, the share of households better off, by year

Runs: 200 paths **47673125255** (commit `8979892`, read, green) and 1,000 paths by seeds 20261118 to 20261120 **47679270079** (commit `6070b50`, green, read; 3,000 paths pooled). The 268c council, both situations, scenario none and A1 to A4. Definition and its incidence limits: `model-specs/metrics.md` M16. Tables: `tables.md` (every scenario, the bloc by income decile and the share within 0.1% of income of zero).

## What the output is, and the premise that did not hold
A household is in the bloc when its net position is above zero (zero is not in the bloc; the share within 0.1% of income of zero is 0.05 to 2.5%, below). Position = the saving of its income decile (the pounds of each retired tax its decile paid x the share of that tax's receipts replaced, M4a) minus the WDT it paid, net of loss refunds; the fund's retained transfer is left out (the model does not attribute it per household). A second measure, "half", counts households saving at least half their old tax bill.

**The brief's early check failed and was reported: the base's payer share is 50% of households, not about 1%** (every line from D6 up is over the 150,000 pound threshold). The pack has one mean saving per income decile and no joint income-by-wealth table, so the author chose independence (2026-12-06): every decile holds 50% payers and every non-payer in a decile has that decile's saving. The first run (47671173519), which put the payers in decile 10, is invalid and was not used. The reading below is therefore a bloc of "the non-payer half plus the payers who gain".

## Result (1,000 paths by three seeds, pooled; P10 / mean / P90 over paths)
| | (a) 1.1% growth | (b) 2.1% growth |
|---|---|---|
| bloc passes 50% (first year, paths that pass) | 14 / 17.3 / 23 | 12 / 16.8 / 22 |
| share at year 30 (six and nine retired) | 69.1% mean (six), 69.1 (nine) | 68.2 (six), 74.8 (nine) |
| share at year 100 (six / nine) | 78.4 / 93.0% | 69.8 / 84.2% |
| passes and falls back later (six / nine) | 96.4 / 93.8% | 100 / 99.2% |
| holds to year 100 (six / nine) | 3.6 / 6.2% | 0.0 / 0.8% |
| the replacement timeline of the same paths: half the six replaced (year) | 37.8 | 22.7 |
| half the nine replaced (year) | 62.2 (4.6% never) | 34.0 |
| "half" (half the households save at least half their bill), nine: first year | 58.5 (2.4% never) | 35.0 (0% never) |

- **The bloc forms long before the replacement does**: year about 17 against replacement of half the six at 38 (a) and 23 (b). It forms at the start of retirement because the 50% of households that pay nothing gain the moment any tax is retired.
- **It does not stay**: 93 to 100% of paths that pass 50% later fall back below it at least once (refund years in bad markets, and the WDT paid by the payer half growing). Only 0 to 6% hold to the horizon. Over the 100 years the mean share ends at 70 to 93%, so the bloc is large on average and unstable around the line: the line sits at the non-payer share, so small swings in the payers' positions cross it.
- **The six alone never reach "half"** (100% of paths never do): the six's saving is smaller than half of a household's old bill. The nine reach it in year 58.5 (a) and 35 (b), the replacement timeline's 62 and 34.
- **By income decile (b, none, year 100)**: nine retired, D1 82.7% to D10 99.6%; six, D1 70.9% to D10 89.4%. Higher deciles are more often in the bloc because their saving per household is larger (the pack's decile mean).
- **Scenarios**: A1 and A2 delay the bloc and the nine in (a) (nine half-replaced at 77.7 and 64.5 against 62.2; 16 and 12% never), A3 is the worst (90.8; 31.6% never; in (b) 47.7% never), A4 is close to none. (b) holds the bloc earlier throughout.

## Early check and tests
- The weighted non-payer saving equals the M4a saving: largest gap 0.000000 pounds a household a year in every run (`tables.md`, first table).
- No existing output changes: `support.bloc` and `support.first_pass` are append-only, the study computes the bloc from `raw` and is not a `GROUPS` member (that would change `test_groups` and the legacy digest). Four unit tests in `test_support.py` (all taxes retired and no WDT is positive; a top payer with nothing retired is negative; weighted positions equal the fund identity; zero is outside) run on `standard-checks`.
- `outputs.yml` is unchanged: no manifest id is produced.

## For the author
**Asks:** none open. Two limits to keep in view when reading the curve: (1) with 50% payers and independence, the bloc is mostly the non-payer half; a pack with a joint income-by-wealth table would change the shape in the payer half. (2) the 50% line is the non-payer share, which makes "falls back" frequent; a different threshold (say 60%) would be a different map, not run here.

**Not in the repo:** the csv files are in the run's artifact (`beneficiary-bloc-results`), not printed; `tables.md` has every number reported here.
