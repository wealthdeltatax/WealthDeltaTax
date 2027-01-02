# 565c S1: can one gift reach several recipients without a model change?

Analysis and design only. No full run. Small case `smallest.py` (rough, 20 paths, run in the session); hand cases `hand.py` to `hand.md`.

## Answer

- **Yes for rich-list givers, no for everyone else.** The lever `top_gift` (503c, `runner/transfers.py`) already splits a gift among `to` recipients, each on a line of their own, taxed and refunded by the ordinary rules.
- **It is a lifetime transfer in its own year** (year 1, or every year), not 561c's death-step form.
- **For all other holders only 561c's death-step form exists without a model change**, with one recipient. Figures from it must say so.

## Small case

Rich-list lines give 10% of their wealth in year 1. Recipients hold GBP 1,000.

| recipients per giver | givers | recipients | given = received, GBP bn | adults and wealth unchanged |
|---|---|---|---|---|
| 1 | 350 | 350 | 69.99 | yes |
| 10 | 350 | 3,500 | 69.99 | yes |
| 100 | 350 | 35,000 | 69.99 | yes |
| 10,000 | 350 | 3,500,000 | 69.99 | yes |

## What `top_gift` holds and what it does not

| asked for | held without a model change |
|---|---|
| 1 to 10,000 recipients | yes |
| recipients with no wealth | nearly: at least GBP 1,000 |
| rich recipients | yes, one wealth per run |
| poor and rich recipients in one gift | no |
| givers below the rich list | no |
| a gift in a chosen year, or at an age | no: year 1 or yearly |
| giver's refund | yes, by the ordinary assessment; it stays in the giver's line |
| refund then spent | no: `top_gift` and `top_spending` cannot be set together |
| charity that spends within the year | no as a recipient (`top_spending` is the nearest, for the giver) |
| charity that accumulates, one unrelated controller | yes, as one recipient line, if its own starting wealth is the controller's |
| charity that accumulates then spends down | no |
| share nobody accepts (top rate, no refunds) | no |

Recipient lines are carved from D8 (start under GBP 1m) or D10b, and take that line's income and liquid holdings. Pension is not given.

## Proposed S2 (needs the guru)

1. **Why tier 1 moves (561c's death-step form).** No edit to `model/`: the driver patches the gift step, as 561c's driver already patches the death step. Arms, each against share 0: the full gift; the giver's refund not paid; the recipient taxed apart from the estate (`F(estate) + n F(gift / n)`, n = 1, 10, 100, 10,000); both. The differences give the refund, the tax on receipt and what is left (timing and later tax on growth). The split arm is a measurement device: it keeps one line after the assessment, so it does not hold the recipients' later rates.
2. **Lifetime gifts, rich list.** `top_gift` under area, end-point and peak: to = 1, 10, 100, 10,000; recipient wealth GBP 1,000 and GBP 10m; once and yearly; shares assumed unless a source is found.
3. **Recipients, charity and the refund.** One-holder cases on the kernel for what the lines cannot hold: mixed recipients, the four charity cases, and refund kept, spent or given on.
4. **Share 0** compared with 560c's cells.

**If all holders must give in life, split among recipients:** that is a model change (givers by band, gift year, recipient mix). I do not propose it for this brief; 1 to 3 answer its questions, with the limits above.

## 527g: does a giver gain from a high agreed figure on a Route D gift?

**Not in any case tried.** Hand cases (`hand.md`): area, end-point and peak; other wealth 0.05, 10, 1,000; four states of what was paid before; figures 5, 10, 14, 30 against a true value of 10; basis 10; 72 rows.

- **Reset and gift in one assessment:** the figure cancels. The giver's result is the same at any figure.
- **Reset assessed first:** a figure above 10 is never better than 10 for the giver, and is often much worse (the bill is due, the refund is limited by the cap and floor).
- **A figure below the true value** is sometimes a little better for the giver (5 rows of 72).
- **Giver and recipient together:** in every row the total is lowest at figure 5, below the true value, and higher at 14 or 30 than at 10. A low figure splits the gain across two assessments at lower rates.
- **Recipient later resetting down** from 14 or 30: the refund does not make up the extra tax.
- **So the pressure is towards a low figure,** which auctions act against; auctions are not in these cases.

Limits: one item, no time between assessments, no returns, death or liens. The states of "paid before" are set, not earned. The recipient's later change is the whole of true value less figure; a part sold to pay the tax is not priced apart.

## One gift split (hand.md section 3)

The giver's refund does not depend on the number of recipients. Their tax on receipt does: with nothing to start with, it is zero once each share is below the threshold (100 recipients of GBP 50k). With GBP 1m each it falls from about 2.2 to 2.9 (one recipient) to about 1.07 (10,000), on a gift of 5; with GBP 100m each it hardly changes with the number.
