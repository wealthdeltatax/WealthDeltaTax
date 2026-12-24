# 290c: incremental market risk of swapping the six retired taxes for the WDT

Study run **47614383260** (workflow `welfare-risk-swap study (290c)`, conclusion success), brief 290c, commit **d9197b1** (the run's head; a later commit e270c0c adds only the read workflow, no effect on the run). Driver `swap.py` is arithmetic on 281c's committed `betas.csv` and `sweep.csv` (run 47549474117, 281c), model revenue level, no simulation. Files: `tables.md`, `swap.csv`, `swap.json`. Read through read run 47632497936 (artifact files decoded from its log; the artifact zip sha256 in the study log is 0990448d54d81a872b430982d17b1a430f387db4b8420b3f68ce2af3e4bd3453). Nothing under `model/`, `wfr.py`, `risk.py` or a paper changed.

**Every asset-price-linked share used here is a judgement of 289r, confidence low, and the CGT financial share (50 / 70 / 90%) is a further judgement. Nothing here is a measured slope.**

## Verdict

Of the three claims, **"the WDT adds market risk the current system does not carry"** is the one the range supports, at every end, both growth situations and both CGT readings. "It mostly moves the same risk" and "it reduces it" are not supported anywhere in the range.

- Early check passed: the weights sum to 4.74% of GDP for the six and **8.11%** with corporation tax.
- The basket's receipts beta is 0.07 to 0.25 (g11) and 0.09 to 0.34 (g21) with corporation tax, against the flat WDT's 1.39 [1.39, 1.40] and 1.57 [1.56, 1.58]. The basket is **5 to 16%** of the WDT's beta on the share reading and up to **22%** with the OBR CGT reading (28% for the six alone). Highest ratio in any reading: 0.28.
- So the swap adds 78 to 95% of the WDT's own exposure. Why: 4.74 of the 8.11 points are council tax, business rates and corporation tax, whose linked shares are 0 to 30%; CGT and the stamp duties are linked but weigh 1.43 points.
- The 281c interval is tiny (path sampling only); the range is driven by the judgement shares. Intervals on the judgement shares are not statistical.

| theta (281c price) | flat WDT's own charge, bp CEW (g11 / g21) | charge of the swap's extra risk, central end (g11 / g21) | range over low to high (g11) | verdict |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | exposure differs (adds), but at price 0 no charge is made; the pooled-fund case at 0 (281c section 3) is what has to carry it |
| 0.2 | -217 / -306 | -199 / -275 | -207 to -189 | adds |
| 0.5 | -727 / -1,052 | -666 / -945 | -691 to -633 | adds |
| 1 | -3,014 / -4,805 | -2,760 / -4,317 | -2,866 to -2,624 | adds |

Units are 281c's: CEW of the flat WDT at the price minus its CEW at 0, in bp against no tax (negative = worse for the taxpayer); the swap charge scales it by the beta difference over the WDT beta (a linear scaling, as 281c's per-system price is). The theta 0.9 end of the supported range is not on 281c's grid; 0.2 and 0.5 and 1 are shown. Other readings (CGT OBR, six only, untaxed-gains measure) are in `swap.csv`; at the central end and theta 0.5 they move the g11 charge between -604 and -668 bp (about 9% at most).

## How the numbers are built

- Unit: a tax whose receipts move one for one with the asset price has the beta of 281c's stock wealth tax at the model revenue level (g11 0.50, g21 0.68). A tax with a linked share s has s times that. Basket = receipts-weighted mean over the weights (CGT 0.77, IHT 0.27, property stamp duty 0.50, share stamp duty 0.16, business rates 1.29, council tax 1.75, corporation tax 3.37, % of GDP, I-T3h to I-T3n, I-D7b).
- CGT second reading: OBR elasticity 2.7 on the financial part (OBR EFO March 2026, Box 3.1, via 289r), with the financial share as a judgement; it raises the basket by 0.03 to 0.10 only, because CGT is 0.77 of 8.11.
- The index is 281c's single market return, not a separate housing index; the one-asset model has no housing leg, so housing-linked taxes are loaded on the same asset at their linked share.

## Downturn check (plausibility only, nominal)

| window | implied basket fall, low / central / high | actual weighted change of the same taxes | weights used (% GDP) |
|---|---|---|---|
| 2008-10 | -3.3 / -5.9 / -9.1% | -16.8% | 8.11 |
| 2020-21 | -2.0 / -3.6 / -5.6% | -11.7% | 4.30 (housing-linked left out) |
| 2022-24 | -0.5 / -0.9 / -1.4% | +4.7% | 4.30 |

The implied falls are about 2 to 6 times smaller than what the six and corporation tax did in 2008-10 and 2020-21 (those falls also come from transactions, profits and reliefs, which a price-linked share leaves out; 2020 business rates is relief). So the beta of the basket here is more likely too low than too high. A cautious reading: scale the high end by 2; the ratio rises to at most about 0.55 (g21, six only, OBR reading, 0.28 x 2), which still reads "adds" but not by an order of magnitude. In 2022-24 the actual receipts rose while equities fell slightly, so that window does not test the sign. The driver does not fit anything to these.

## Paper 19: the sentence this bears on

Paper 19 (`papers/legacy/19_Taxpayer_Welfare.md`) does not state the WDT's market exposure in the state's receipts in terms of the replaced taxes. The two sentences the range bears on:

1. "The government does not merely collect less in a bad year; it actively transfers purchasing power to the taxpayer when the taxpayer's position has deteriorated" (symmetric refund passage, line 350): holds as a description of the refund; the range adds that the state's net receipts swing with the market several times as much as the current basket's, so the transfer is the market risk the state takes on, not a free feature.
2. "The lifetime contribution envelope bounds taxpayer-level lifetime refund exposure ... It does not eliminate aggregate liquidity risk at the SRR level" (line 468): holds, and the range gives its size relative to today's system: about 80 to 95% of the WDT's receipts exposure is new.

**Range for the author's ruling:** the WDT's receipts beta is 1.39 to 1.57; the six and corporation tax carry 0.07 to 0.34 (central 0.12 to 0.23); the incremental exposure is 1.2 to 1.5 (central 1.3 to 1.4). The paper wording on downturn exposure should not say the swap leaves the state's market risk unchanged or lower; "adds market risk, order of the WDT's own" is what the range supports. No theta is chosen.

## Limits

- The shares are 289r's judgements. A regression panel of receipts on asset prices (289r's next step) would replace them; it is out of scope here and is a research brief if wanted.
- The beta unit assumes a linked share moves one for one with the price; 289r's downturn table says the basket moves more than that, so the swap's added share is if anything overstated by the ratio of at most 2.
- The comparison is of exposure per unit of expected revenue, as in 281c; it does not net the WDT's refund and reserve mechanics (281c section 3).
- One asset, one life (281c's limits apply).

## Sources
- OA-20261205-08 (289r) for the shares, downturn table and OBR 2.7; `model-specs/inputs.md` I-T3h to I-T3n, I-D7b; 281c `results/281c-welfare-extension/` (run 47549474117).
