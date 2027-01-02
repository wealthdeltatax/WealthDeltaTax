# 565c: what giving does

Run 53297816045 (brief 565c, commit 2be13675; 56 jobs, all green; 1,044 cell-seeds). Rows: `rows.csv.gz`; full tables: `tables.md` (`tables.py`); hand cases: `hand.md`, `cases.md`; design: `design.md`. Model results under named scenarios, not forecasts: mean of three seeds, 1,000 paths each. Gift shares are assumed.

**Two gift forms; each figure is one of them.**

- **Death form:** 561c's. A share of the estate is given at the death step, every household, one recipient (the heir). The year between gift and death is omitted, and the death year is known, so the effect is an upper bound. "Taxed apart" taxes the recipients off the estate's line but keeps one line afterwards: a measurement, not a second household.
- **Life form:** `top_gift`, rich-list lines only, 50% once in year 1 or 2% a year, recipients on their own lines.

"Tier 1" is the share of paths with a tier 1 fund event: flagged, not a critical failure (the money is there, in the other reserve).

## Answer

- **The giver's refund drives the tier 1 rise (death form).** With the refund not paid, the change from share 0 is at most 1.4 points in every rule and scenario tried, at share 0.5 and 1.
- **The recipient's tax works the other way.** Taxed apart from the estate, less is paid, and in most cases tier 1 rises further.
- **About a third to two fifths of the refund returns as heirs' tax** (death form). The model cannot show the rest spent or given on.
- **Under the end-point rule, giving the whole estate refunds nothing** and tier 1 barely moves; half the estate does refund.
- **Giving spreads wealth (life form).** One gift of about GBP 350bn reaches 350 to 3.5 million people and cuts the rich list's share of household wealth at year 30 by about two fifths. The more recipients, the more of it they still hold later.
- **527g:** no giver gained from a high agreed figure in any hand case; the pressure is towards a low one (`design.md`).

## 1. Why tier 1 moves (death form)

Tier 1, change from share 0, points of paths. Share 1:

| rule | scenario | tier 1, share 0, % | full gift | refund not paid | taxed apart, 1 recipient | both | taxed apart, 10,000 |
|---|---|---|---|---|---|---|---|
| area | W0-a | 30.4 | 46.9 | 0.3 | 57.8 | 8.0 | 60.9 |
| area | W0-b | 0.1 | 15.2 | 0.0 | 31.4 | 0.4 | 42.4 |
| area | X5-y30-a | 69.9 | 28.2 | 0.7 | 21.4 | −12.1 | 29.6 |
| area | res10-a | 60.9 | 30.2 | 0.5 | 33.1 | 4.1 | 34.5 |
| end-point | W0-a | 16.5 | 0.5 | 0.5 | 6.0 | 6.0 | 17.2 |
| end-point | W0-b | 0.0 | 0.0 | 0.0 | 0.2 | 0.2 | 0.7 |
| end-point | X5-y30-a | 29.3 | 1.2 | 1.2 | −0.8 | −0.8 | −11.2 |
| end-point | res10-a | 39.0 | 0.8 | 0.8 | 3.3 | 3.3 | 13.5 |
| peak | W0-a | 18.2 | 68.9 | 0.6 | 74.6 | 5.3 | 77.5 |
| peak | W0-b | 0.0 | 28.5 | 0.0 | 38.9 | 0.3 | 52.8 |
| peak | X5-y30-a | 35.1 | 55.9 | 1.4 | 53.6 | −1.7 | 64.9 |
| peak | res10-a | 42.9 | 51.4 | 0.9 | 52.6 | 2.2 | 54.1 |

Share 0.5:

| rule | scenario | tier 1, share 0, % | full gift | refund not paid | taxed apart, 1 recipient | both | taxed apart, 10,000 |
|---|---|---|---|---|---|---|---|
| area | W0-a | 30.4 | 37.4 | 0.1 | 49.3 | 8.2 | 49.6 |
| area | W0-b | 0.1 | 6.4 | 0.0 | 18.8 | 0.2 | 20.3 |
| area | X5-y30-a | 69.9 | 25.8 | 0.3 | 16.6 | −11.7 | 13.7 |
| area | res10-a | 60.9 | 25.9 | 0.3 | 30.2 | 4.8 | 30.5 |
| end-point | W0-a | 16.5 | 17.6 | 0.1 | 36.3 | 7.0 | 37.9 |
| end-point | W0-b | 0.0 | 1.1 | 0.0 | 4.6 | 0.1 | 8.0 |
| end-point | X5-y30-a | 29.3 | 18.5 | 0.4 | 17.0 | −1.4 | 12.6 |
| end-point | res10-a | 39.0 | 24.8 | 0.3 | 35.5 | 5.9 | 37.9 |
| peak | W0-a | 18.2 | 40.6 | 0.2 | 57.1 | 6.8 | 58.3 |
| peak | W0-b | 0.0 | 5.7 | 0.0 | 16.0 | 0.2 | 18.9 |
| peak | X5-y30-a | 35.1 | 37.4 | 0.7 | 28.3 | −2.7 | 24.2 |
| peak | res10-a | 42.9 | 39.1 | 0.3 | 45.7 | 4.8 | 46.3 |

- **Refund:** taking it away removes the rise.
- **Timing and later tax on growth** are what is left on one line with no refund: at most 1.4 points together. The runs do not separate one from the other.
- **Recipient's tax:** on one line the gift and the estate are taxed together. Apart, the rate is lower.
- **Split and no refund together** goes either way (−12.1 to 8.0 at share 1; X5-y30-a falls under the area rule).
- The 1.4 bound is measured on these four scenarios and three rules only.

## 2. Follow the refund

Death form, share 1, one recipient, % of GDP, years 31 to 100. The refund joins what passes at death and is taxed in the heirs' hands.

| rule | scenario | giver's refund | heirs' tax, refund not paid | heirs' tax, refund paid | extra tax per pound of refund |
|---|---|---|---|---|---|
| area | W0-a | 2.37 | 1.15 | 2.00 | 0.36 |
| area | W0-b | 5.16 | 3.09 | 5.13 | 0.40 |
| area | X5-y30-a | 1.66 | 1.18 | 1.83 | 0.39 |
| area | res10-a | 2.18 | 1.19 | 1.96 | 0.36 |
| peak | W0-a | 4.11 | 1.26 | 2.57 | 0.32 |
| peak | W0-b | 8.58 | 3.55 | 6.90 | 0.39 |
| peak | X5-y30-a | 2.86 | 1.45 | 2.44 | 0.35 |
| peak | res10-a | 3.80 | 1.31 | 2.52 | 0.32 |

The end-point rule refunds nothing at share 1, so it has no row. The model keeps the rest with the heir: it does not show it spent or given on.

Spent or given on, one-holder hand case (`cases.md` section 3; giver holds 10, gives 5 to a holder of nothing, death form not involved; positive is paid to the fund):

| rule | refund | kept to death | spent | given on |
|---|---|---|---|---|
| area | 3.12 | 2.31 | −0.35 | 0.50 |
| end-point | 2.74 | 4.91 | 2.41 | 3.54 |
| peak | 3.40 | 4.80 | 1.61 | 3.18 |

Columns 3 to 5 are the net to the fund over the gift, what follows and the death. Spending or giving the refund is itself a fall, refunded again, so both raise less than keeping it.

## 3. Costs and recipients together

### Death form, share 0 / 1: the cost

Years 31 to 100 for receipts and value given.

| rule | scenario | tier 1, % | fast taxes retired, P50 year | fund, year 100, % GDP | receipts less refunds, % GDP | value given, % GDP |
|---|---|---|---|---|---|---|
| area | W0-a | 30 / 77 | 87 / 91 | 1405 / 1339 | 4.03 / 3.67 | 11.13 |
| area | W0-b | 0 / 15 | 67 / 71 | 1718 / 1694 | 10.50 / 9.87 | 24.01 |
| area | X5-y30-a | 70 / 98 | 167 / 173 | 548 / 482 | 2.61 / 2.11 | 12.50 |
| area | res10-a | 61 / 91 | 70 / 74 | 1701 / 1630 | 3.89 / 3.41 | 11.64 |
| end-point | W0-a | 16 / 17 | 84 / 84 | 1451 / 1453 | 4.06 / 4.05 | 9.19 |
| end-point | W0-b | 0 / 0 | 66 / 66 | 1732 / 1735 | 10.34 / 10.32 | 19.77 |
| end-point | X5-y30-a | 29 / 31 | 163 / 163 | 597 / 596 | 2.83 / 2.83 | 10.74 |
| end-point | res10-a | 39 / 40 | 68 / 68 | 1733 / 1734 | 3.95 / 3.94 | 9.62 |
| peak | W0-a | 18 / 87 | 84 / 89 | 1451 / 1368 | 4.05 / 3.50 | 10.38 |
| peak | W0-b | 0 / 28 | 66 / 70 | 1731 / 1693 | 10.34 / 9.36 | 22.30 |
| peak | X5-y30-a | 35 / 91 | 163 / 172 | 594 / 502 | 2.83 / 2.11 | 11.70 |
| peak | res10-a | 43 / 94 | 68 / 72 | 1735 / 1677 | 3.94 / 3.24 | 10.90 |

Number who receive: one heir per estate with "one line"; the model does not hold who they are, what they already had, or concentration among them. No count is taken from this form.

### Reconciliation, death form, share 1, % of GDP, years 31 to 100

| rule | scenario | recipient | value given | giver's refund | tax at the death step on heirs and recipients | of it on the gift | net to fund at the step (tax less refund) |
|---|---|---|---|---|---|---|---|
| area | W0-a | one line | 11.13 | 2.37 | 2.00 | not apart | −0.37 |
| area | W0-a | apart, 1 | 11.69 | 2.53 | 1.02 | 0.52 | −1.51 |
| area | W0-a | apart, 10,000 | 12.38 | 2.96 | 0.59 | 0.01 | −2.37 |
| area | W0-b | one line | 24.01 | 5.16 | 5.13 | not apart | −0.03 |
| area | W0-b | apart, 1 | 25.91 | 5.76 | 3.18 | 2.08 | −2.58 |
| area | W0-b | apart, 10,000 | 27.97 | 6.85 | 1.40 | 0.01 | −5.45 |
| area | X5-y30-a | one line | 12.50 | 1.66 | 1.83 | not apart | 0.17 |
| area | X5-y30-a | apart, 1 | 12.86 | 1.75 | 0.99 | 0.73 | −0.75 |
| area | X5-y30-a | apart, 10,000 | 13.58 | 2.20 | 0.32 | 0.01 | −1.88 |
| area | res10-a | one line | 11.64 | 2.18 | 1.96 | not apart | −0.22 |
| area | res10-a | apart, 1 | 12.23 | 2.33 | 0.98 | 0.57 | −1.35 |
| area | res10-a | apart, 10,000 | 12.95 | 2.78 | 0.50 | 0.01 | −2.27 |
| end-point | W0-a | one line | 9.19 | 0.00 | 1.25 | not apart | 1.25 |
| end-point | W0-a | apart, 1 | 9.48 | 0.00 | 0.70 | 0.69 | 0.70 |
| end-point | W0-a | apart, 10,000 | 10.49 | 0.00 | 0.03 | 0.01 | 0.03 |
| end-point | W0-b | one line | 19.77 | 0.00 | 3.54 | not apart | 3.54 |
| end-point | W0-b | apart, 1 | 20.89 | 0.00 | 2.56 | 2.53 | 2.56 |
| end-point | W0-b | apart, 10,000 | 24.49 | 0.00 | 0.07 | 0.02 | 0.07 |
| end-point | X5-y30-a | one line | 10.74 | 0.00 | 1.44 | not apart | 1.44 |
| end-point | X5-y30-a | apart, 1 | 11.04 | 0.00 | 1.00 | 1.00 | 1.00 |
| end-point | X5-y30-a | apart, 10,000 | 12.17 | 0.00 | 0.02 | 0.02 | 0.02 |
| end-point | res10-a | one line | 9.62 | 0.00 | 1.30 | not apart | 1.30 |
| end-point | res10-a | apart, 1 | 9.93 | 0.00 | 0.75 | 0.74 | 0.75 |
| end-point | res10-a | apart, 10,000 | 11.03 | 0.00 | 0.03 | 0.01 | 0.03 |
| peak | W0-a | one line | 10.38 | 4.11 | 2.57 | not apart | −1.54 |
| peak | W0-a | apart, 1 | 10.88 | 4.35 | 1.66 | 0.90 | −2.69 |
| peak | W0-a | apart, 10,000 | 12.02 | 5.14 | 0.92 | 0.01 | −4.21 |
| peak | W0-b | one line | 22.30 | 8.58 | 6.90 | not apart | −1.68 |
| peak | W0-b | apart, 1 | 24.21 | 9.52 | 5.11 | 3.39 | −4.41 |
| peak | W0-b | apart, 10,000 | 27.75 | 11.72 | 2.02 | 0.02 | −9.70 |
| peak | X5-y30-a | one line | 11.70 | 2.86 | 2.44 | not apart | −0.42 |
| peak | X5-y30-a | apart, 1 | 12.13 | 3.04 | 1.64 | 1.24 | −1.40 |
| peak | X5-y30-a | apart, 10,000 | 13.36 | 3.82 | 0.49 | 0.02 | −3.33 |
| peak | res10-a | one line | 10.90 | 3.80 | 2.52 | not apart | −1.28 |
| peak | res10-a | apart, 1 | 11.45 | 4.04 | 1.62 | 0.97 | −2.42 |
| peak | res10-a | apart, 10,000 | 12.65 | 4.85 | 0.81 | 0.02 | −4.04 |

- Tax on later growth is not recorded apart from other tax; it is in receipts.
- The refund is kept (passes to the heir). Spent and given on: hand cases only.
- Value given excludes the inherited pension, which the model does not tax at a death.
- Apart from the WDT paid and refunded, the death form moves value from giver to heir; no separate conservation check was run on it.

### Life form: who receives

350 rich-list givers. "Above threshold" at receipt: yes for 350, 3,500 and 35,000 recipients; no for 3.5 million. Area rule, W0-a; other rules and scenarios in `tables.md` sections 4 and 6. Recipients here start with GBP 1,000; `tables.md` also has GBP 10m.

| recipients | gift | each gets, GBP m | givers, year 30, % | recipients, year 30, % | givers, year 100, % | recipients, year 100, % |
|---|---|---|---|---|---|---|
| 350 | none | — | 0.504 | 0.000 | 0.007 | 0.000 |
| 350 | once | 1,000 once | 0.307 | 0.176 | 0.007 | 0.006 |
| 350 | yearly | 40 a year | 0.406 | 0.144 | 0.005 | 0.008 |
| 3,500 | none | — | 0.504 | 0.000 | 0.007 | 0.000 |
| 3,500 | once | 100 once | 0.305 | 0.593 | 0.007 | 0.052 |
| 35,000 | none | — | 0.504 | 0.000 | 0.007 | 0.000 |
| 35,000 | once | 10 once | 0.300 | 1.404 | 0.007 | 0.371 |
| 3.5 million | none | — | 0.515 | 0.034 | 0.008 | 0.028 |
| 3.5 million | once | 0.1 once | 0.298 | 3.149 | 0.007 | 3.964 |
| 3.5 million | yearly | 0.004 a year | 0.404 | 1.695 | 0.005 | 2.342 |

- **Value:** about GBP 351bn given in year 1 (once) or 14bn (yearly); given equals received (`design.md`'s small case, 10% once: 69.99bn each way).
- **Number of recipients** hardly changes the rich list's share; it changes what recipients keep. Smaller holdings pay lower rates.
- **Before and after** is the givers' plus recipients' share: at year 30, once, 0.50% before; 0.48% with 1 recipient a giver, 0.90% with 10, 1.70% with 100, 3.45% with 10,000. From 10 recipients a giver up, the joint share rises: the gift escapes the higher rates, while each holds less. No whole-population measure (Gini, top 1%) was taken.
- **Fiscal, every rule and scenario, each against its own share-0 baseline:** tier 1 −1.4 to 3.7 points; receipts years 1 to 30 −0.46 to 0.05% of GDP once and −0.24 to 0.03 yearly, the fall being with 10,000 recipients; refunds years 1 to 30 −0.01 to 0.01.
- **Not evidence about the refund:** a gift in year 1 comes before the giver has paid much, so little can be refunded. The giver's refund and the recipient's tax on receipt are not recorded apart in this form.
- **Recipient lines alone move results** (no gift): tier 1 by up to −9.1 points, receipts by up to 0.47% of GDP (`tables.md` section 5). They take a host line's income and liquid holdings.

## 4. How far the model holds recipients

| case | held |
|---|---|
| 1 to 10,000 recipients of rich-list givers | life form |
| recipients with nothing, or rich | nearly (at least GBP 1,000); one wealth per run; no mix (mix: `cases.md` section 1) |
| givers below the rich list | death form only, one recipient |
| a gift at a chosen age or year | no |
| charity | not in runs; hand cases only |

**Charity (hand cases, `cases.md` section 2).** Spends within the year: the fund pays the giver's refund and gets nothing back. Accumulates: taxed on receipt at its controller's rate, so a controller with little gives less back than one with 10. Spends down later: refunded, up to what that controller paid. No one accepts: the top rate, with no refund, and the fund gains.

## 5. Gift shares

The shares 0.1, 0.25, 0.5 and 1 (death), 50% once and 2% a year (life) are **assumed**. One rough anchor: UK lifetime transfers are about a fifth of the annual flow of inheritances ([IFS R243](https://ifs.org.uk/sites/default/files/2023-02/Who%20gives%20wealth%20transfers%20to%20whom%20and%20when_1.pdf), read as a search extract only), which would put about a sixth of all transfers in life. That is today's tax law and all households, not behaviour under the WDT. It falls between 0.1 and 0.25:

Tier 1, change from share 0, points (death form, one recipient):

| rule | gift share | W0-a | W0-b | X5-y30-a | res10-a |
|---|---|---|---|---|---|
| area | 0.1 | 8.4 | 0.2 | 8.3 | 8.8 |
| area | 0.25 | 20.7 | 1.3 | 18.6 | 17.1 |
| area | 0.5 | 37.4 | 6.4 | 25.8 | 25.9 |
| area | 1 | 46.9 | 15.2 | 28.2 | 30.2 |
| end-point | 0.1 | 5.1 | 0.1 | 5.8 | 8.0 |
| end-point | 0.25 | 12.1 | 0.5 | 14.0 | 18.4 |
| end-point | 0.5 | 17.6 | 1.1 | 18.5 | 24.8 |
| end-point | 1 | 0.5 | 0.0 | 1.2 | 0.8 |
| peak | 0.1 | 5.6 | 0.2 | 7.2 | 9.2 |
| peak | 0.25 | 17.1 | 0.8 | 17.8 | 22.9 |
| peak | 0.5 | 40.6 | 5.7 | 37.4 | 39.1 |
| peak | 1 | 68.9 | 28.5 | 55.9 | 51.4 |

## Share 0 against 560c

36 cell-seeds, six columns: largest difference 0 (`tables.md` section 1).

## Not held

Who gives and when under the WDT; control and benefit of a gift (`project/WDT-attribution.md`); any lower government spending; behaviour of recipients.
