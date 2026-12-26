# 512c S1: strategies, futures and today's rules

No model change. Hand cases on the kernel (S2). One holder, opening value 10 (GBP m), ten years, study schedule, threshold index 1.

## Strategies

| strategy | declared value over true value | C (yearly, tax in shares) | D (soft reset) | A, B (priced) |
|---|---|---|---|---|
| true (the reference) | 1 | yearly | reset yearly at true value | no declaration |
| low 0.8, low 0.95 | 0.8, 0.95 | yearly | reset yearly at that value | not open |
| high 1.05, 1.2, 2 | 1.05, 1.2, 2 | yearly | reset yearly at that value | not open |
| hold the last figure | opening value | yearly | same as not declaring | not open |
| not declare | basis unchanged | not allowed | never reset | not open |
| enter 0.8 to 2 | that value at the grandfathered opening and every year after (506c's grandfathered holder) | yearly | basis entered and reset at that value | not open |

A and B holdings are priced, so there is nothing to choose: they are one row in the results.

## Futures

Values, GBP m, years 0 to 10: rise (10 to 20 in equal steps), flat, fall (10 to 5), rise then fall (10, 20, 10), fall then rise (10, 5, 10), volatile (10, 14, 9, 15, 8, 16, 10, 17, 11, 18, 12). Futures are listed, not weighted.

Each ends three ways:

- **nothing:** the holder still declares as before at year 10.
- **sale:** sold at the true price in year 10 and that year's assessment uses it.
- **death:** at year 10. A forced auction for D unless a reset within the grace period waives it (the waiver takes a soft reset, as ruled). The heir sells one year later at the true price, so that a deferred bill is counted and not scored as escaped.

## Checks

- **never fire:** no corrective auction; death does not check C.
- **fire at their rates:** corrective auction with a 5% a year chance (I-D14a, I-D14b), certain catch, trigger 10% (scenario; 502c swept 10, 25, 50%), no charge, no refund when it lowers a value; death checks C. Results are expected values over the first year it is caught; after that the holder declares truly. Sizes 0.95 and 1.05 are under the trigger and are never caught.

## Rules used

Area rule; refunds in fund units with the floor and the lower-of cap (units sold after 3 years), as ruled, though the refund levers are off in the model's default. Today's-refunds form is run beside it.

## Measure

- **End wealth** (undiscounted): what the holder ends with, against the same path declared truly.
- **Discounted:** present value at 4.74% of net tax paid when true, less under the strategy. Positive: the holder gains.
- "Neither": within 0.01 (0.1% of the opening value).
- The state column is the difference in net tax, for information.

## Today's rules (GOV.UK, fetched December 2026)

| | rule | source |
|---|---|---|
| CGT | 24% on gains realised on sale or gift; exempt amount 3,000; losses carried forward; none at death | gov.uk/capital-gains-tax/rates, /losses; CG30430; HS282 |
| Gift | disposal at market value; the recipient's base cost is that value (spouse and charity gifts aside) | CG12920 |
| IHT | 40% above 325,000; a gift is free after 7 years, taper 32 to 8% in years 3 to 7; 3,000 a year exempt | gov.uk/inheritance-tax, /gifts |
| Base at death | a value ascertained for IHT becomes the heir's CGT cost | TCGA 1992 s274; CG32210 |
| Business relief | 100% on the first 2.5m, 50% above (from 6 April 2026) | gov.uk news, business relief threshold |
| Penalty, inaccuracy | of the extra tax: careless 0 to 30%, deliberate 20 to 70%, deliberate and concealed 30 to 100%; reduced for disclosure | gov.uk/guidance/penalties-an-overview-for-agents-and-advisers |

**Today's strategies** are the same ratios applied to the figure that is filed: sale proceeds or gift value (CGT), estate value (IHT). "Hold the last figure" files the old value; "enter" overstates or understates the base cost.

A gift or estate is run twice: the recipient or heir sells a year later at the true price, or keeps it (the filed value is then never used again). A loss is used against other gains at 24% (assumed). The donor survives seven years.

**No detection:** the filed figure stands. **With detection:** no reliable yearly probability is published, so the result is the break-even chance of being caught, 1 / (1 + penalty rate), before interest: 77% at a 30% penalty, 59% at 70%, 50% at 100%. Below it misdeclaring pays on average.

**What detection costs** (both systems): money, a more adversarial relation between state and taxpayer, and a power either side can use strategically (author).
