---
title: "The Wealth Delta Tax: How the Tax Works"
shortcode: "MECH"
status: "draft"
keywords:
    - Wealth Delta Tax
    - wealth taxation
    - self-assessment
zenodo_doi: "10.5072/zenodo.TBD"
jel:
  - H24   # Personal income and other nonbusiness taxes and subsidies
  - D82   # Asymmetric and private information; Mechanism design
---

<!-- 529w S2 draft. Comments give each paragraph's source: a WDT.md point, a legacy section for argument, or a ruling not yet in WDT.md. Parts 2, 5, 6, 10 and 11 are not drafted. -->

\newpage

# 1. Purpose

A rise in the value of what a person owns makes them richer. Most tax systems leave that rise alone until something is sold, and a sale can often be put off for a long time, while wages are taxed as they are earned. [citation] <!-- legacy WP 1 -->

The Wealth Delta Tax (WDT) taxes changes in net worth. When a change is assessed and settled depends on the assessment window and on the route the asset takes. <!-- WDT 1.1 -->

What the tax raises is used to build a fund, and then to retire today's taxes. <!-- WDT 1.2 -->

The tax is progressive on changes and places no one-off levy on existing wealth. The view behind it is that spreading wealth steadily is better than sharp redistribution. The mechanism does not guarantee that wealth will spread. <!-- WDT 1.3 -->

The test of success is the good that reaches households as taxes are retired, weighed against how far replacement gets and what the fund, or whatever backs it, puts at risk. <!-- WDT 1.4 -->

The people with the most to be assessed also have the most means to resist a system that only takes. A tax that shares in gains and offers nothing in a losing year gives them a reason to fight it. The WDT therefore refunds falls as well as taxing rises. [citation] <!-- legacy WP 1.1; refunds: WDT 5.1 -->

\newpage

# 3. Who is assessed, on what, and the records

## 3.1 The base

The base is the change in net worth. Existing debts, unpaid liens among them, reduce it. The bill being assessed is not deducted first, and WDT payments and refunds are left out of the change. <!-- WDT 3.1 -->

This differs from an annual tax on the stock of wealth, which charges a large holding in a year when it has not grown. It also differs from a tax on spending, which ignores a gain until the money is spent. The base follows the view that enrichment counts when it happens. [citation] <!-- legacy WP 3.1 -->

## 3.2 The records

Each assessment uses the previous assessment record and the current submission to calculate the change. The taxpayer controls the historical records, which are kept encrypted and authenticated, with independent backup and recovery. The administrator authenticates what was submitted and does not need routine access to the history. A body with appropriate jurisdiction may require disclosure, for example in a fraud investigation. Tax rates paid in the past do not enter the calculation. <!-- WDT 2.2 -->

\newpage

# 4. Gifts, inheritance and death

## 4.1 Gifts and inheritance

A gift or inheritance is a rise for the recipient, who is taxed. A gift in life is also a fall for the giver, who is refunded under the usual rules. An estate passing at death is not a fall that is refunded. Transfers between spouses are treated the same way. <!-- WDT 3.2 -->

Splitting among several recipients lowers the tax, and this is intended. The result is a heavier charge on inheritance than today's, on purpose. Much of what death forces can be avoided by giving before death, at times that suit the family. <!-- WDT 3.2 -->

## 4.2 Death

The whole estate is valued at the next assessment cycle, which the heirs may have brought forward to the nearest year. The deceased's final net worth is calculated, then all their tax, which is taken from the estate. The estate's manager sells or borrows as they see fit. The rest is split as the will says, and each heir's change in net worth is calculated on that day and billed under the normal settlement rules. <!-- WDT 3.10 -->

The passing of the estate refunds nothing. A refund due to the deceased from the final valuation is added to what the heirs split, and taxed with it. While an estate is in long dispute the next assessment can be delayed, with the assets frozen. <!-- WDT 3.10 -->

\newpage

# 7. Valuation routes

## 7.1 The problem

Listed shares have a price every day. A private company, a house or a painting does not, and two competent valuers can differ widely without either being wrong. A tax that needs the state to find the true value first can be no better than that search. [citation] <!-- legacy VAL 1 -->

The WDT lets the owner choose between an independent professional figure and their own, and attaches different consequences to each. On the self-declared routes the state does not certify the figure; it applies what follows from it. <!-- legacy VAL 1; WDT 4.1 -->

## 7.2 Four routes

Two questions place an asset at each assessment. Is it fungible? Does the owner accept an independent, competitively tendered professional valuation, or declare their own value? <!-- WDT 4.1 -->

| | Accepts the professional value | Declares their own |
|---|---|---|
| **Fungible** | Route A | Route C |
| **Non-fungible** | Route B | Route D |

An asset may change route at any window, with no history carried from the old one, and the difference in value enters the change in net worth. An asset for which no professional valuation can be produced cannot use Route A or B. <!-- WDT 4.2 -->

## 7.3 Route D events

A Route D asset carries a basis. A bill arises when a price is realised: by a sale, by an auction (even if the owner keeps the asset), by a soft or hard reset, or by death. The bill on a voluntary reset is due at once. <!-- WDT 4.6 -->

## 7.4 The corrective auction

Three Valuation Bodies run the corrective auction. When one finds a Route D declaration to be an outlier it raises a flag and takes no further part. The other two each produce a sealed estimate without being told of the flag, and an auction is called only if both find the gap above the trigger. [citation] <!-- author ruling 27 December (legacy VAL 11.3, GOV.B G.1, G.2 stand); not yet in WDT.md -->

A corrective auction that raises a value makes tax due. One that lowers it refunds nothing. An auction that draws no bid means the asset is worth nothing. The council may add a time charge, which is set at zero. <!-- WDT 4.7 -->

## 7.5 Death and Route D

Death forces an auction of Route D assets that have not been reset. A reset within a grace period set by the council avoids it. A reset at an old high value can cost the holder, who also has a hard reset and gifts to choose from. This is a trade-off the holder makes. <!-- WDT 4.8 -->

\newpage

# 8. Paying the bill

A taxpayer can be rich in assets and short of cash, and being unable to pay at once does not make them poor. <!-- WDT 2.7 -->

**Route A** bills are paid in cash, from the asset if wished. <!-- WDT 4.3 -->

**Route B** taxpayers choose how to find the money, with cash preferred. They may sell the asset, take a lien until a price is realised, borrow privately, or borrow from a state liquidity facility against the asset. Separately, at an assessment window any non-fungible asset may move to Route D, where the owner declares a value and settles when a price is realised. <!-- WDT 4.4 -->

**Route C** bills are paid in shares, which are then gone. The shares can be auctioned, and a sale of part values the whole holding. <!-- WDT 4.5 -->

Pensions are inside the base, and tax they cannot pay is a lien. <!-- WDT 4.9 -->

## 8.1 Liens, closure bonds and the liquidity facility

Liens, closure bonds and the liquidity facility sit together in one ring-fenced fund that can fail alone. <!-- author ruling 27 December; fund for the facility: WDT 4.10 -->

The council sets the price of the facility, likely the time value of money. Default ends in liquidation under bankruptcy rules, and a loan from the facility counts as debt. <!-- WDT 4.10 -->

*Gap: the design of this fund and its three instruments is left to be defined by experts (4.10).*

\newpage

# 9. Refunds

A fall in net worth is refunded, within the cap, the floor and the rules of the route. Liens are reduced first. <!-- WDT 5.1 -->

On Routes A and B the taxpayer chooses cash or fund units. Route C refunds are paid in units. On Route D the choice between cash and units follows a sale, hard reset or death auction, and a soft reset gives units. If units have no price, the refund is paid in cash under the same cap. <!-- WDT 5.2 -->

**Cap.** Refunds never exceed what the fund has received from that person. For Route C, shares not yet sold count at the lower of their value when received and their value at the time of the refund. <!-- WDT 5.3 -->

**Floor.** The fund keeps at least F(current net worth + tax paid and not refunded) − F(start), where F is the area under the marginal-rate curve and start is the earlier low. <!-- WDT 5.4 -->

\newpage
