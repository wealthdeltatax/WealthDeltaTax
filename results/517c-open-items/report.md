# 517c: the open items of WDT.md section 11, explained

For the author, before ruling. Theory and existing results; no new runs. Nothing here rules anything. Section 10 of this report is the closing table.

**Reading the figures.** Model figures are results under named scenarios, not forecasts, and behaviour is mostly assumed. "a" and "b" are the model's two central scenarios (b is the kinder to the fund). Pairs written "x / y" are a / b. **Tier 1**: the long reserve has to pay a refund the short one could not; nothing goes unpaid. **Tier 2**: a refund goes unpaid. Hand cases follow one holder and one asset who knows the future, which is the worst case for gaming.

## 1. Area or end-point

**What it is.** How a change in net worth is rated. End-point: the whole change at the rate of the new wealth. Area: each slice between old and new wealth at that slice's own rate, so the tax is the area under the rate curve.

**Choices.** Area or end-point. (The threshold, windows and refund rules are separate settings and work with either.)

**What changes, and for whom.** Schedule: 4% entry, 90% ceiling, £ millions (505c and 510c hand cases).

| case | end-point | area |
|---|---|---|
| tax on a rise 5 to 8 | 1.92 | 1.80 |
| tax on an inheritance of 10 (heir starts from zero) | 6.81 (68%) | 4.90 (49%) |
| 10 up to 100 and back, cash: taxed, then refunded | 78.5, then 61.3; holder 17.2 worse off | 75.0, then 75.0; nil |
| top holder 100 to 200, dies holding: reaches the heir | 14.0 | 21.6 |

- **End-point** charges more on a jump, so a large rise in one year costs a little more than the same rise spread over several. A round trip leaves the holder behind.
- **Area** treats a path and its end alike. That removes the penalty on lumpy gains and on round trips. It also removes a brake: under area with refunds in units and the cap counted at the value when received, declaring high just before a known fall gains (6.85 against 5.86 honest). The lower-of cap closes this in the hand cases (510c).

**Known.** Whole economy, today's refunds, eight scenarios (505c):
- Area raises 11 to 13% less in years 1 to 30 (2.79 to 2.44% of GDP in a, 4.67 to 4.17 in b), about the same in years 31 to 100 and 2 to 5% more after.
- Tier 1 is more frequent (27 to 39% of paths in a). Tier 2 and replacement shortfalls stay at or under 0.4% under both.
- Retirement of taxes comes 1 to 3 years later; the fund at year 100 is 2 to 8% smaller.
- Matching end-point's early receipts under area takes about a 5.3 to 5.6% entry rate or a steeper curve (an interpolation, not a run).

With refunds in units (510c, two centrals) the gap narrows in safety: tier 1 is 11.8% under area and 2.3% under end-point in a, 0.0% under both in b.

**What 508c will add.** Both rules on the full new design, over the three policies and 37 scenarios, tails at 10,000 paths, the lower-of cap, and one area cell at a 5.5% entry rate.

**Not known.** How people behave differently under the two (timing of gains, route choice). How far the end-point qualities you value matter in figures: they have not been written down as a test.

**Cheapest way to find out.** Read 508c. Before that, write one line per end-point quality you want to keep, so that 508c's output or a hand case can be checked against it.

**Recommendation.** None until 508c. On present figures the two are close as whole designs; the choice is early receipts and a brake on lumpy gains (end-point) against round trips that net to zero and lighter inheritance (area).

## 2. The rate ceiling

**What it is.** The rate the curve approaches for very large wealth. It is a share of the change, not of wealth.

**Choices.** 50, 70 or 90% have been tried. Above 100% the tax takes more than the gain.

**What changes, and for whom.** Entry rate 4%, inheritance from zero, computed by hand with the model's schedule function:

| ceiling | rate at £1m / £10m / £100m | tax on £1m | on £10m: area (end-point) | on £100m: area (end-point) |
|---|---|---|---|---|
| 50% | 18 / 43 / 49% | £0.10m | £3.3m (£4.3m) | £46m (£49m) |
| 70% | 20 / 56 / 68% | £0.11m | £4.2m (£5.6m) | £64m (£68m) |
| 90% | 21 / 68 / 87% | £0.11m | £4.9m (£6.8m) | £80m (£87m) |

The ceiling hardly touches gains around £1m and settles what is taken from tens of millions upward. It also caps the extra tax a high opening declaration causes later (WDT.md 10.2).

**Known.** 397c varied only the ceiling (end-point rule, an older policy with a council that does not react): from 50 to 150%, taxes replaced at year 30 moved from 0.92 to 0.98% of GDP (a) and 1.31 to 1.45 (b). Paths with a replacement shortfall fell from 18% to 13% (a) and stayed under 1% (b). Entry rate, curve steepness and threshold move failure more than the ceiling does.

**Not known.** The ceiling under the area rule and the current policy. Any effect on behaviour (leaving, holding back gains, declaring), which is where a ceiling is likely to matter most.

**Cheapest way to find out.** A small study after 508c: 50, 70 and 90% on the two central scenarios under each rule, about the size of 505c. It will not answer the behaviour question.

**Recommendation.** None on the value: it is a judgement about large fortunes more than a fund-safety question. Keep it at or below 100%, and leave 90% as the labelled illustration for 508c.
