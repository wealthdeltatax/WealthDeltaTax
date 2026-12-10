# 354c: non-payer saving incidence for the nine taxes

Study run 48528690878 on `154d8bce` (2,000 paths, seed 20261118, council case 268c in situations (a) and (b), scenario none), tables in `tables.md`, inputs in `meta.json`. The model change is the lever `incidence_scope` (`six` default, `nine`); with `nine`, M4a to M4c and DH1c cover the six retired taxes and income tax, NICs and VAT, each from the year the replacement rule has replaced it all. Checks pass: the six's columns of the nine run equal a default (`six`) run; each tax's pounds over the deciles are the same under both methods.

## Median worker (decile 5): saving as a share of the nine's tax bill

| | (a) proportional | (a) etb | (b) proportional | (b) etb |
|---|---|---|---|---|
| all nine retired (M4a) | 120.2% | 106.9% | 120.2% | 106.9% |
| M4b, % of income | 36.7 | 32.7 | 36.7 | 32.7 |
| M4c, pounds a month | 1,627 | 1,447 | 1,627 | 1,447 |
| the six alone (as before) | 29.3% | 29.3% | 29.3% | 29.3% |

Range across the two incidence methods: **106.9% to 120.2%** of the recorded bill. Reading by year: nine retired by year 100 on 55% of paths in (a) and 96% in (b) (75% by year 50 in (b), none by year 50 in (a)); before the three retire the saving equals the six's (29.3% at best).

## Data status

Income tax, NICs and VAT: `etb` uses the ONS published decile shares (rows I-H9a to I-H11j); `proportional` is a **fallback** (gross income, no published split). Council tax and business rates use the pack's top-decile and bottom-five rows; stamp duties and corporation tax are the gross-income fallback in both methods; CGT and IHT fall on payers (nothing for non-payers).

## Finding: the nine's saving passes 100% of the recorded bill

The nine's national receipts come to about 24,900 pounds per household a year (six 5,800, the three 19,100) against the pack's household `total_tax` of 23,100: 108%. So M4a for the nine reaches 104 to 133% by decile (D1 95 to 133%, D5 107 to 120%, D10 90 to 109%), more than the worker's whole recorded tax. The six alone (25% of the bill) did not show this. The cause is the denominator, not the incidence: the bill is the household-borne total of the published allocation, the numerator is national receipts per household. No "average person" headline for the nine can read M4a as a share of the bill until the author rules on one of: rescale the nine's incidence so its total equals the recorded bill (then D5 would read about 99% under `etb`: arithmetic on the numbers above, not a model output), or read the saving as pounds and as a share of income (M4b, M4c), which do not use the bill. Not decided here.

## Not done

New incidence data (out of scope); the headline run.
