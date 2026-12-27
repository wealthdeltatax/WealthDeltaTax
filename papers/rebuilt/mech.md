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

<!-- 529w S3 draft. Each paragraph's comment gives its source: a WDT.md point, or a legacy section where the paragraph is argument and states no rule. Parts 2, 5, 6, 10 and 11 are not drafted. -->

\newpage

# 1. Purpose

Tax systems in developed democracies treat a rise in the value of what a person owns very differently from a rise in what they earn. Wages are taxed as they arrive. A holding of shares, a company or a building can grow for decades and owe nothing on that growth until the owner chooses to sell, and the owner of a large holding often has the means to put that choice off indefinitely. As more of the largest fortunes is held in assets and less is drawn as income, the difference between these two treatments matters more. [citation] <!-- legacy WP 1 -->

The Wealth Delta Tax (WDT) starts from the change. It taxes changes in net worth, so that a person who has become richer over a period contributes on the amount by which they have become richer, whether or not anything has been sold. When that change is assessed and settled depends on the assessment window the household has chosen and on the route each asset takes, which are set out below. <!-- WDT 1.1 -->

The revenue has a stated destination. It is used to build a fund, and then to retire the taxes in place today. The order matters, because a state that refunds losses as well as taxing gains must be able to pay in a bad year, and a tax that is retired on the strength of revenue that has not yet proved itself may have to be brought back. <!-- WDT 1.2; second sentence argument, legacy WP 4.1 -->

The tax is progressive on changes. It places no one-off levy on the wealth that already exists. The view behind this is that wealth is better spread steadily, as it is made and passed on, than redistributed sharply at a single moment. That is a view about which path is preferable, and the mechanism does not guarantee that wealth will in fact spread. <!-- WDT 1.3 -->

The measure of success follows from the destination of the revenue. What counts is the good that reaches households as taxes are retired, weighed against how far replacement gets and what is put at risk by the fund, or whatever else backs the promise to refund. <!-- WDT 1.4 -->

There is also a practical reason for the shape of the design. The people with the most to be assessed are the people with the most means to resist a system that only takes. They can move, restructure what they own, or bring pressure to bear on the institutions that would assess them, and it would be rational for them to do so. A state that shares in gains and stands aside from losses gives them every reason to try. The WDT therefore returns money when net worth falls, within limits set out later in this paper. The argument for doing so is partly one of fair dealing and partly one of durability: a tax that offers something in a losing year should attract a less determined opposition than one that offers nothing. Whether it would is a claim about behaviour that remains to be tested. [citation] <!-- legacy WP 1.1; refunds WDT 5.1 -->

\newpage

# 3. Who is assessed, on what, and the records

## 3.1 The base

The base of the tax is the change in a person's net worth. Debts already owed, unpaid liens among them, reduce net worth in the ordinary way. The bill being assessed is not deducted before it is calculated, and WDT payments and refunds are left out of the change, so that paying the tax does not itself register as a loss and receiving a refund does not register as a gain. <!-- WDT 3.1 -->

The choice of base separates the WDT from two familiar alternatives. An annual tax on the stock of wealth charges a large holding in a year when it has not grown at all, and may charge it in a year when it has shrunk. A tax on spending ignores an increase in wealth until the money is spent, which for the largest holdings may be never. Taxing the change follows the older view that a person is enriched when their command over resources increases, and that this is the event a tax on economic gain ought to notice. [citation] <!-- legacy WP 3.1 -->

It also answers a question of timing that a tax on the stock cannot. Wealth that exists when a new tax arrives was built under other terms, by people who could not have known what would later be asked of it. Wealth made afterwards is made by people who know the terms in advance. This is an argument about procedure, and it does not by itself show that the terms are just; a harsh tax announced early would pass the same test. It does explain why the change is the natural place to begin. [citation] <!-- legacy MF 3.3; no one-off levy, WDT 1.3 -->

## 3.2 The records

A change can only be measured against something. Each assessment uses the previous assessment record and the current submission, and nothing further back. The taxpayer controls their historical records, which are kept encrypted and authenticated, with independent backup and recovery. The administrator authenticates what was submitted and does not need routine access to the history. A body with appropriate jurisdiction may require disclosure, for example in a fraud investigation. The rates at which tax was paid in the past play no part in the calculation. <!-- WDT 2.2 -->

A tax on wealth invites the worry that the state will come to hold a detailed and permanent account of each wealthy household. The arrangement above is meant to meet that worry without weakening the assessment, which needs to know that a record is authentic far more than it needs to keep it. <!-- argument on WDT 2.2 -->

\newpage

# 4. Gifts, inheritance and death

## 4.1 Gifts and inheritance

A gift or an inheritance leaves the recipient richer, and it is taxed as any other rise. A gift made in life also leaves the giver poorer, and the giver is refunded under the usual rules. An estate passing at death is different: the passing is not treated as a fall to be refunded. Transfers between spouses are treated in the same way as other gifts. <!-- WDT 3.2 -->

Two consequences are intended and should be stated plainly. A sum divided among several recipients attracts less tax than the same sum given to one, because each recipient is rated on their own change, and this encourages wealth to be divided. The overall charge on inheritance is also heavier than it is today. Much of what death forces on a family can be avoided by giving during life, at times that suit them. <!-- WDT 3.2 -->

## 4.2 Death

At death the whole estate is valued at the next assessment cycle, and the heirs may have that cycle brought forward to the nearest year. The final net worth of the person who has died is calculated, and then all the tax they owe, which is taken from the estate. Whoever manages the estate decides whether to sell or to borrow to meet it. What remains is divided as the will directs. Each heir's change in net worth is calculated on that day and billed under the ordinary rules of settlement. <!-- WDT 3.10 -->

The passing of the estate refunds nothing. If the final valuation shows that a refund was due to the person who has died, it is added to what the heirs divide between them, and taxed with it. Some estates are disputed for years. In that case the next assessment can be delayed, with the assets frozen in the meantime, so that nobody is billed for a share they may never receive. <!-- WDT 3.10; final clause argument -->

\newpage

# 7. Valuation routes

## 7.1 The problem of valuation

Every proposal to tax gains as they accrue meets the same objection: how is a private company to be valued each year? The question has force. A listed share has a price every day. A controlling stake in a family firm, a farm or a painting has none, and two competent valuers may differ by a large margin without either being careless. The difficulty is made worse by the fact that the valuer is usually engaged by the person whose tax depends on the answer. [citation] <!-- legacy VAL 1 -->

Much of the earlier literature supposes that the state must first discover the true value and can only then tax it. For many of the assets that matter most there is no single true value to discover. The WDT asks a narrower question, which is what should follow from a figure once someone has stood behind it. An owner may accept an independent professional valuation, or may declare a value of their own, and different consequences attach to each. A declared value becomes the basis from which later changes are measured. An owner who declares too little has not escaped the gain that was left out; it is waiting in the difference between the declared figure and the price eventually realised. The state does not have to certify the declaration. It has to apply what follows from it. [citation] <!-- legacy VAL 1, WP 3.7; rules WDT 4.1, 4.6 -->

This reframing does not remove the problem. Professional valuation is still needed where an owner chooses it, and the hardest assets remain hard. What changes is who carries the cost of being wrong.

## 7.2 Four routes

Two questions place an asset. Is it fungible, so that any one unit of it is as good as another? And does the owner accept an independent, competitively tendered professional valuation, or declare their own? The answers give four routes. <!-- WDT 4.1 -->

| | Accepts the professional value | Declares their own |
|---|---|---|
| **Fungible** | Route A | Route C |
| **Non-fungible** | Route B | Route D |

The choice is not permanent. An asset may change route at any assessment window, and no history is carried over from the old route; the difference in value enters the change in net worth, under the rules of the new one. Moving an asset into Route D counts as a soft reset, which is a fresh declaration of its value by the owner. Parts of one asset may follow different routes. An asset for which no professional valuation can be produced cannot use Route A or Route B. <!-- WDT 4.2 -->

## 7.3 When Route D bills arise

A Route D asset carries a basis, the value last established for it, and needs no fresh valuation at each window. A bill arises when a price is realised: by a sale, by an auction (even one after which the owner keeps the asset), by a soft or hard reset, or by death. A sale, an auction or a hard reset is assessed at the end of the window in which it falls. A soft reset is a declaration made on assessment day. Nothing short of death is therefore billed before a window ends. A gift is treated as a reset at the figure on which giver and recipient agree. <!-- WDT 3.7, 4.6 -->

## 7.4 The corrective auction

Self-declaration needs a backstop, because some declarations will be far from anything an independent observer would accept. The backstop is an auction, run by three Valuation Bodies. When one of the three finds a Route D declaration to be an outlier, it raises a flag and takes no further part. Each of the other two then produces its own sealed estimate without being told of the flag, and an auction is called only if both find that the gap is above the trigger. The threshold for action is deliberately demanding: the purpose is to catch declarations that are plainly wrong, and close professional disagreements are not its business. [citation] <!-- WDT 4.7; protocol: standing design, decisions 27 December (legacy VAL 11.3, GOV.B G.1, G.2) -->

The consequences run in one direction for money and both for the basis. An auction that raises a value makes tax due. An auction that lowers it moves the basis down and refunds nothing, which denies a holder any profit from declaring high and then having the figure corrected. An auction that draws no bid means that the asset is worth nothing. The council may add a charge for time, and it is set at zero. <!-- WDT 4.7 -->

## 7.5 Death and Route D

A basis that is never tested could be carried from one generation to the next. For this reason death forces an auction of Route D assets that have not been reset. A reset made within a grace period set by the council avoids it. That choice has its own risk, since a reset at an old, high value can cost the holder later. A hard reset and gifts remain open to them, so this is a trade-off for the holder to weigh. <!-- WDT 4.8; first sentence argument, legacy VAL 6.5 -->

## 7.6 The public register

The public valuation register is kept. A declaration that can be seen is harder to contradict elsewhere, for instance when the same asset is offered to a lender at a very different figure. The tax no longer depends on the register in order to work. <!-- WDT 4.12; second sentence argument, legacy VAL 9 -->

\newpage

# 8. Paying the bill

A person can be rich in assets and short of cash. Being unable to pay at once does not make them poor, and it does not remove the liability; it is a problem about timing and form, and each route answers it differently. <!-- WDT 2.7 -->

On **Route A** the bill is paid in cash, which may be raised from the asset itself. <!-- WDT 4.3 -->

On **Route B** the taxpayer chooses how to find the money, with cash preferred. They may sell the asset, take a lien until a price is realised, borrow privately, or borrow from a state liquidity facility against the asset. A lien carries the fund's return as part of the bill, so that waiting is possible without being free, and it falls due at any realised price or at death. There is a further option. At an assessment window any non-fungible asset may move to Route D, where the owner declares its value and settles when a price is realised. <!-- WDT 4.4 -->

On **Route C** the bill is paid in shares, which are then gone. The shares can be auctioned, and the sale of a part puts a value on the whole holding. Paying in kind gives the declaration its weight: an owner who names a low figure for a company hands over an interest in it at that figure. <!-- WDT 4.5; last sentence argument, legacy VAL 5.2 -->

Pensions are inside the base, and tax that a pension cannot yet pay is held as a lien. <!-- WDT 4.9 -->

## 8.1 Liens, closure bonds and the liquidity facility

Liens, closure bonds and the liquidity facility sit together in one ring-fenced fund, separate from the rest, which can fail on its own. The facility is still being designed, as is the fund that holds it, and both are to be defined further by experts. What is settled is limited. The council sets the price of borrowing, likely the time value of money. A default ends in liquidation under the rules of bankruptcy, and a loan from the facility counts as a debt. <!-- WDT 4.10, 3.8 -->

\newpage

# 9. Refunds

When net worth falls, money is returned. The case for doing so was made in the first part of this paper: a state that takes a share of gains and none of losses is a partner only in good years, and owners of volatile holdings, founders among them, would have good reason to keep their wealth out of reach. A refund also has to be paid from somewhere, and a promise that could be broken in a downturn would be worth little. The refund is therefore bounded. It is paid within a cap, a floor and the rules of the route, and any lien is reduced first. Cancelling a lien in this way is not limited by the cap or the floor. <!-- WDT 5.1; argument legacy WP 3.5 -->

The form of a refund follows the route. On Routes A and B the taxpayer chooses between cash and units of the fund. Refunds on Route C are paid in units. On Route D the holder chooses after a sale, a hard reset or a death auction, and receives units after a soft reset, where the fall rests on their own declaration. If units have no price, the refund is paid in cash under the same cap. <!-- WDT 5.2; "rests on their own declaration" argument -->

**The cap.** Refunds to a person never exceed what the fund has received from that person. The WDT shares in the losses of someone who has contributed, and it is not an insurance against losses for someone who has not. Shares received on Route C and not yet sold are counted at the lower of their value when received and their value when the refund is made. <!-- WDT 5.3; second sentence argument, legacy WP 3.5 -->

**The floor.** The fund keeps at least F(current net worth + tax paid and not refunded) − F(start), where F is the area under the marginal-rate curve and start is the earlier low. <!-- WDT 5.4 -->

\newpage
