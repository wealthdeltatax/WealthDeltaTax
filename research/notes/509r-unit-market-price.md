---
id: 509r
brief: project/briefs/open/509r-the-market-price-of-fund-units.md
question: What would set the traded price of a fund unit against its unit price, and can the model say anything about it?
repo-commit: origin/main, 2026-12-26
status: current
---

# 509r: the market price of fund units

## Answer
Paying tax at the unit price gives units a floor that is strong while cash bills are large next to the units for sale, and weak exactly when many are for sale and few bills are due. It gives little ceiling. The model cannot predict a discount: it has no seller, buyer or market. **Recommendation: stress it as an input** (a haircut on what a unit refund is worth to a holder who must sell), and do not model a market.

## What sets the price
Terms: the *unit price* is the fund's net assets over supply, struck once a year on assessment day (507c, `results/507c-fund-units/report.md` S1 §3). The *market price* is what units change hands for.

1. **Floor, from paying tax.** A payer with a cash bill buys a unit below the unit price and tenders it. This works only while units can be transferred (vesting), and only up to the bills due.
2. **Timing of the floor.** The value is received on assessment day at the price struck then. Between assessments a buyer carries the risk of the next strike, so the market price follows the *expected next* unit price less a return for waiting and risk, not the last published one. After a price is struck, a fall in the assets lets a payer buy cheaply and tender at the old price, at the fund's cost in forgone cash (left to the market by the author).
3. **Weak ceiling.** Above the unit price nobody buys to pay tax. A holder with a bill may sell instead of tendering, which adds supply, but only units already held. With supply fixed, a premium can persist. OA-20261225-04 §2 calls the anchor two-sided; the upper side is the weaker one.
4. **Redemption after vesting** anchors the price to the discounted unit price at the redemption date. 507c pays redemptions from L only and defers what L cannot pay, so this anchor weakens in the same bad years.

## When the floor fails
- **A common downturn.** Refunds issue units just as bills shrink. Under the area rule the recipients are those whose wealth fell, who have no bill; the units must go to someone else who does. If returns are dispersed there are such buyers; in a market-wide fall there are fewer.
- **Concentrated holders.** A few large holders selling at once can exceed a year's willing buyers.
- **Restricted transfer.** A vesting period that also bars sale removes the floor for unvested units.
- **Frictions.** Dealing costs, doubt about the valuation and buyers' own cash limits leave a gap that no one finds worth closing.

**Scale on the model's figures** (507c run 51913216655, cell `base`, W0-a, three seeds; percentiles across paths, so the two lines are not the same path):

| % of GDP | year 10 | year 30 | year 100 |
|---|---|---|---|
| outside claim, 95th percentile | 0.39 to 0.46 | 0.71 to 0.96 | 3.5 to 4.0 |
| tax paid in money in the year, median | 0.40 to 0.45 | 1.6 to 1.9 | 0.56 to 0.76 |

The median outside claim is 0 at years 10 and 30 and 0.2 at year 100. So bills cover the units in ordinary paths many times over, but in a high-issue tail the stock can reach several years of a low year's bills. In W0-b the claim is far smaller.

## Evidence
| Case | What was seen | Bearing |
|---|---|---|
| UK investment trusts | average discount 16.9% on 31 October 2023, 12.5% at end 2022, 17.7% at end 2008 ([AIC](https://www.theaic.co.uk/aic/news/press-releases/investment-company-discounts-widest-since-2008)) | a tradable claim on priced assets can sit well below them for long periods |
| Closed-end funds | discounts move together and with investor sentiment (Lee, Shleifer and Thaler, [NBER w3465](https://www.nber.org/papers/w3465)); funds harder to arbitrage have larger discounts (Gemmill and Thomas, [J. Finance 2002](https://ideas.repec.org/a/bla/jfinan/v57y2002i6p2571-2594.html)) | discounts are common to all holders in a bad year, so not diversifiable |
| Limits of arbitrage | arbitrage needs capital and bears risk, and can fail when prices are furthest out (Shleifer and Vishny, [J. Finance 1997](https://ideas.repec.org/a/bla/jfinan/v52y1997i1p35-55.html)) | do not rely on outside arbitrageurs in a crash |
| Gates | BREIT limits repurchases to 2% of net assets a month and 5% a quarter, and requests exceeded both ([WealthManagement, 2022](https://www.wealthmanagement.com/investment/blackstone-s-69-billion-real-estate-giant-hits-redemption-limit)) | the nearest analogue of L-only, deferred redemption |
| Suspensions | UK property funds suspended dealing in March 2020 when valuers reported material uncertainty ([FCA](https://www.fca.org.uk/news/statements/property-fund-suspensions)) | a unit price can lose authority when assets cannot be valued |
| US transferable tax credits | about 91 to 94 cents per dollar in 2024; timing against tax payment dates affects price ([Crux](https://www.crux.com/blog/how-supply-and-demand-affect-tax-credit-prices-throughout-the-year)) | even a near-certain tax offset sells below face, and demand follows the tax calendar |
| California IOUs, 2009 | accepted for state taxes at face ([announcement as reported](https://volokh.com/posts/1248557870.shtml)); one buyer advertised 85 cents ([listing as reported](https://thefacultylounge.org/2009/07/the-secondary-market-in-california-ious)) | tax acceptance did not stop a discount offer; weak evidence, one advertisement, and the IOUs had a fixed redemption date |

The closed-end fund cases have no tax use, so they overstate the discount to expect; the tax credits have no price risk, so they understate it.

## Can the model say anything?
**Not about the discount.** It steps once a year, has no order to sell, no matching of holders with payers and no price other than the unit price. `unit_holders` sets the shares of bills paid in units and of units redeemed; it does not choose them from a price.

A market model would need: who holds units and who owes cash, jointly and within the year; why a holder sells (liquidity need) and what a buyer demands for waiting; dealing costs; and transfer rules. None of these has a source in the repo.

**About what a discount would cost, yes.** The fund's own books are at the unit price, so a market discount does not change them directly; it would raise the share of bills paid in units, which `unit_holders` already varies. It does lower what a unit refund is worth to a holder who sells.

## Recommendation
1. **Stress, as an input:** value unit refunds that are sold at (1 − d), with d = 0, 10, 20 and 30%. The cases above run from about 6 to 18%; 30% allows for a worse one. Apply it to household relief and, if wanted, to spending out of refunds. It can be computed from saved series without changing the fund's books. As an upper bound, d times units issued: in `base` W0-a at year 100 the 95th percentile of issue is 1.5 to 1.7% of GDP, so d = 20% is about 0.3% of GDP in that year and nothing in the median path.
2. **Say in the papers only** that tax settlement supports the price from below, not that it pegs it.
3. **Revisit** if a design allows units to be held widely by people who owe no tax, or restricts their transfer.

## Limits
- Sources were read through page summaries; the Lee, Gemmill and Shleifer items at abstract level only.
- The stress values are a judgement from unlike cases, not an estimate.
- The percentile comparison is not a path-by-path cover ratio; that needs outside units and bills from the same path.
- Nothing here sets issuance or vesting rules (out of scope).
