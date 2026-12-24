# 354c: non-payer saving incidence for the nine taxes

Study run 48625130642 on `035b92a6` (2,000 paths, seed 20261118, council case 268c in situations (a) and (b), scenario none), tables in `tables.md`, inputs in `meta.json`. The model change is the lever `incidence_scope` (`six` default, `nine`); with `nine`, M4a to M4c and DH1c cover the six retired taxes and income tax, NICs and VAT, each from the year the replacement rule has replaced it all. Checks pass: the six's columns of the nine run, divided by the factor, equal a default (`six`) run; each tax's pounds over the deciles are the same under both methods.

## The one rescale factor (N1)

The nine's national receipts come to 24,924 pounds per household a year against the pack's household `total_tax` of 23,106 (108%). Under `nine`, one factor, **0.927** (bill over receipts), scales the nine's pounds so that they equal the bill. It is the same under both methods and in both situations, the shares by decile are unchanged, `six` has no factor (the default run is byte for byte as before), and the factor is stated in the run label under `incidence` (scope, method, scale, rule). Ledger row N1 in `model-specs/assumptions-ledger.md`. A convenience, not evidence: nothing in the data says the gap is spread evenly over the taxes or the deciles.

## Median worker (decile 5): saving as a share of the nine's tax bill

| | (a) proportional | (a) etb | (b) proportional | (b) etb |
|---|---|---|---|---|
| all nine retired (M4a, with the factor) | 111.5% | 99.1% | 111.5% | 99.1% |
| M4b, % of income | 34.1 | 30.3 | 34.1 | 30.3 |
| M4c, pounds a month | 1,508 | 1,342 | 1,508 | 1,342 |
| the six alone (as before) | 29.3% | 29.3% | 29.3% | 29.3% |

Range across the two incidence methods: **99.1% to 111.5%** of the recorded bill (107 to 120% before the factor). Nine retired by year 100 on 55% of paths in (a) and 96% in (b) (75% by year 50 in (b), none by year 50 in (a)); before the three retire the saving is the six's, scaled (27.2% at best).

## Data status

Income tax, NICs and VAT: `etb` uses the ONS published decile shares (rows I-H9a to I-H11j); `proportional` is a **fallback** (gross income, no published split). Council tax and business rates use the pack's top-decile and bottom-five rows; stamp duties and corporation tax are the gross-income fallback in both methods; CGT and IHT fall on payers (nothing for non-payers).

## What the factor does not fix

It makes the mean equal the bill, not each decile. Under `etb` the deciles read 95 to 104% of their own bill (D2 102%, D4 104%, D8 96%); under `proportional` 84% (D10) to 124% (D2): gross income shares do not follow the published tax shares, which is the reason `etb` is the better reading and `proportional` stays a fallback. A decile above 100% means the nine's pounds for that decile exceed its recorded bill; read those cells as the data's disagreement, not a saving above the tax paid. The median worker under `etb` reads 99.1%: all nine taxes retired removes the whole recorded bill, as it should.

## Not done

New incidence data (out of scope); the headline run.
