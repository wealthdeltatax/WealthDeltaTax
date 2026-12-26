# 515c: inheritance and capital gains against today, across the wealth distribution

`run.py` (510c's kernel rules and top-holder case, unchanged), `tables.md`, `rows.csv`.

## Answer

The author's expectation holds in part.

- **D1 to D4: no difference.** Neither system takes anything at the decile's mean wealth (£5,100 to £145,400).
- **D5 to D7: WDT is higher, by a modest amount.** £9,100 to £47,300 on a single person's estate, 4 to 10 points of the amount passed.
- **The gap does not simply grow with wealth.** For a single person with a home it turns round at D9 and D10, where today takes 1 to 2 points more, and turns back at the top: WDT higher by 8 points (top 1% average), 27 (top 0.1%) and 49 (510c's top holder).
- **The sign depends on who passes it, and to how many.** A couple leaving to the spouse first pays more under the WDT at every level from D5. Two heirs hand D8 to the top 1% back to today for a single person.

## Single person, one heir

Holding doubled from half, then passed on. Tax over holding and passing.

| level | held at death | WDT area | WDT end-point | today (with home) | higher, and by how much |
|---|---|---|---|---|---|
| D1 to D4 | £5,100 to £145,400 | £0 | £0 | £0 | same |
| D5 | £241,500 | £9,100 (4%) | £21,800 (9%) | £0 | WDT, £9,100 |
| D6 | £353,900 | £24,300 (7%) | £44,600 (13%) | £0 | WDT, £24,300 |
| D7 | £490,200 | £47,300 (10%) | £81,000 (17%) | £0 | WDT, £47,300 |
| D8 | £669,000 | £86,200 (13%) | £141,000 (21%) | £67,600 (10%) | WDT, £18,600 |
| D9 | £973,900 | £171,700 (18%) | £268,800 (28%) | £189,500 (19%) | today, £17,800 |
| D10 | £2.05m | £608,800 (30%) | £879,900 (43%) | £627,800 (31%) | today, £19,000 |
| top 1% average | £4.43m | £1.98m (45%) | £2.64m (60%) | £1.64m (37%) | WDT, £339,700 |
| top 0.1% average | £14.4m | £9.47m (66%) | £11.3m (79%) | £5.63m (39%) | WDT, £3.85m |
| 510c top holder | £200m | £178.4m (89%) | £186.0m (93%) | £79.9m (40%) | WDT, £98.6m |

The last row is 510c's: 21.6 passes under the area rule, 14 under the end-point, 120 today (161 with business relief). The script asserts the first three.

## Couple and two heirs

WDT area minus today, as points of the amount passed (positive: WDT takes more; today with a home).

| level | single, 1 heir | single, 2 heirs | couple direct, 1 | couple direct, 2 | spouse first, 1 | spouse first, 2 |
|---|---|---|---|---|---|---|
| D5 | +4 | +2 | +2 | 0 | +4 | +2 |
| D6 | +7 | +4 | +4 | +1 | +7 | +5 |
| D7 | +10 | +6 | +7 | +4 | +11 | +8 |
| D8 | +3 | -1 | +11 | +6 | +15 | +12 |
| D9 | -2 | -7 | +15 | +10 | +21 | +16 |
| D10 | -1 | -8 | +5 | -3 | +13 | +7 |
| top 1% | +8 | -1 | +7 | -3 | +16 | +9 |
| top 0.1% | +27 | +18 | +26 | +16 | +33 | +27 |

- **Threshold.** The WDT's £150,000 is per adult, so a couple has two. There is no home band: a home counts like any other wealth.
- **Spouse.** Nothing in the current rules exempts a gift between spouses: what the survivor receives is a rise and is taxed, and taxed again when it passes on. Today it is exempt and both bands carry over, so a couple passes £1m with a home free of tax. This is intended (below). It is the largest new charge in the middle deciles (D9: £202,300 against nothing).
- **Heirs.** The WDT taxes the receipt, so two heirs use two thresholds and lower rates. Today taxes the estate, so the number of heirs changes nothing.

## What the result rests on

- **Pensions.** The decile means include pension wealth (27 to 43%). "Today" above counts it in the estate, as the law does from 6 April 2027. Until then unused pension funds are mostly outside, and WDT is then higher for a single person at every decile from D5: D8 +13 points, D9 +13, D10 +14 (`tables.md`).
- **Home.** Without a home to pass to children, today takes more and WDT's sign turns at D7 for a single person (D7: WDT 10%, today 13%).
- **The rise.** A holding that never rose pays less under the WDT: single, one heir, today is then higher from D8 to the top 1% (`tables.md`, "flat").
- **Levels.** D1 to D10 are household means (ONS Wealth and Assets Survey round 8, 2020 to 2022, `data/country-packs/GBR/`). Top 1% and 0.1% are averages per adult (World Inequality Database, GB 2024, `data/wid/wid_long.csv`), so the two sets are not on one basis. A level is read as all that one person or one couple holds. No mean stands for the spread inside a decile.
- **Not modelled.** Lifetime gifts, business relief below the top row, income tax on an inherited pension, how pensions are collected under the WDT.

## Total tax by decile

The household arm holds it: 434c, `report_tables.md` section 7 (**provisional**). It is a yearly figure per household, net of the nine retired taxes, by wealth line per adult and income decile, so it is not comparable with the tables above. At an 8% receipts target, situation a, middle income (D5), saving (+) or extra tax (-): wealth lines D1 to D4 +£15,956 to +£15,974; D5 +£15,646; D6 +£14,304; D7 +£12,765; D8 +£10,190; D9 +£5,488; D10a +£630; D10b -£205,850. Not rerun.

## Today's rules used

[Inheritance Tax](https://www.gov.uk/inheritance-tax) (40%, spouse exemption, unused band passes to the spouse); [thresholds](https://www.gov.uk/government/publications/inheritance-tax-thresholds/inheritance-tax-thresholds) (£325,000; residence band £175,000, reduced £1 for £2 above £2m; fixed to 2030-31); [residence band](https://www.gov.uk/guidance/inheritance-tax-residence-nil-rate-band) (direct descendants); [pensions from 6 April 2027](https://www.gov.uk/government/publications/reforming-inheritance-tax-unused-pension-funds-and-death-benefits/inheritance-tax-on-unused-pension-funds-and-death-benefits). No capital gains tax is due at death, as in 510c.

## Spouse transfers: ruled

**A transfer between spouses is taxed, and this is intended (author, 2026-12-26).** The author expects planning to split an estate among recipients when it is received, since smaller rises carry less tax, and wants that: it spreads assets, and with them house ownership, between partners, extended family and children. The couple columns stand as written. In them, leaving to the child directly takes less than leaving to the spouse first (D9: £142,800 against £202,300); two heirs take less again (£93,400 and £159,200).
