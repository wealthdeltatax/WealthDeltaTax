# 188: SWF redesign specification

- **Status:** done; retired 2026-11-30 (specification written and ruled by the author the same day)
- **Agent:** 2
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-11-27
- **Depends on:** 179c (it names what is left to speed up; the specification does not wait for the kernel spike). Evidence to read: the OpenAI precedent notes in `research/notes/` (OA-20261127-01 to 03) and the 2026-11-25 SWF terms in `project/decisions.md`.

## Goal
Write the specification for the redesigned sovereign wealth fund (short reserve as the ring-fenced refund reserve, long reserve as stabiliser, the cap at short plus long, excess release as accelerated tax replacement, replacement time as the headline outcome), as ranges and labelled options to test, with the precedent evidence beside each choice. Released by the author; written by Agent 2.

## Evidence from the research (2026-11-29; the specification must use it, each choice with its precedent or the statement that none exists)
- Notes (all in `research/notes/`): `OA-20261127-01` to `03` (185r: fund caps, reserve sizing, drawdown and protection), `OA-20261129-01` and `02` (204r: staged tax cuts, funding, pauses, control), `OA-20261129-07` and `09` (205r: volatility of wealth-based receipts, receipts against the wealth stock, valuation smoothing, refunds), `174r-retired-tax-trends.md` and `206r-nine-taxes-and-wealth.md` (the nine taxes against GDP and wealth). Web figures in the OpenAI notes are unverified until 210r reports; cite them as such.
- **Cap and excess release (185r, narrowed by 210r):** make no novelty claim. In the seven funds surveyed we found no rule that moves an existing stock above a maximum out of the fund; the nearest are Botswana (residual allocation above a liquidity floor) and the FDIC (target ratio, discretionary dividends). Rules that redirect new deposits once a cap is reached exist in US state rainy-day funds (some send the excess to tax relief), Ghana and Chile's Pension Reserve Fund. Cite those as precedents for the destination, not as a gap.
- **Step rule (204r):** staged cuts in practice are fixed percentage-point steps on a legislated schedule (Ireland corporation tax 32 to 12.5% in five annual steps; UK 30 to 19% over nine years; Canada GST 7 to 5% in two; UK employee NIC 12 to 8% in 2024). As a share of the remaining rate a step ran from 0.8% to 22%; UK corporation tax mostly 4 to 9%. The author's example (income tax halved over 50 years) is about 1.4% of the remaining tax a year, below every precedent step. Ask open: step as a share of the remaining tax or of the original.
- **Author's mechanical rule (2026-11-29):** cut taxes x% a year; pause if the long reserve falls below a threshold; resume when it recovers; the cut is bounded by the cash from revenue and the fund release. Specify: the cash bound (smaller of x% and what revenue plus release can fund without breaching the short reserve); one threshold or a pause level below a resume level; threshold as a multiple of A; an optional maximum pause. Precedent: schedules are suspended under stress (Estonia 2009, Kansas 2015 to 2017, Australia 2014, Sweden half-step to abolition); the nearest automatic trigger is North Carolina (0.50 point step when General Fund revenue passes a threshold, floor 2.49%).
- **Order and control (204r):** no general order rule (not smallest or least popular first); no case where taxpayers chose the order among several taxes; Alaska's dividend gives a constituency, not an order. A council of WDT taxpayers choosing the order is novel: state it as such. Four separable design variables to define: the source of each cut, the formula that authorises a step, the authority that picks the next tax, the route for pausing or reversing.
- **A and the reserves (205r):** the author's view that A follows receipts is partly supported: Norway's net-wealth-tax receipts sd 0.026 points of mainland GDP (2016 to 2020) against 0.105 to 0.360 for VAT, social contributions and income tax; France's ISF sd 0.022 (2006 to 2017) but a 14.3% fall in 2009 against a 4.1% fall in taxable wealth; OECD buoyancy: corporate tax 2.1 to 2.5, VAT 1.1, income tax 1.0, property 0.8 to 1.0, social contributions 0.9. The WDT taxes the annual change in a stock, so its net receipts should be more volatile than these stock taxes: their evidence is a lower bound. Options to specify and test: A as current receipts, or a trailing mean with a window length; the short reserve sized to a stress-year refund (Canada's corporate loss carry-back refunds hit $6.8bn in 2008, 14.2% of that year's corporate income tax, so refund demand can jump in a downturn). A no-code study of the existing outputs (M1a across paths and years) can size the window; not briefed, the author to ask.
- **Retired-tax switch (206r):** no single rule fits the nine taxes: eight moved more than 0.15 points of GDP between 1978-81 and 2018-21; the six together 5.60 to 6.85, income tax, NI and VAT together 17.79 to 20.96 per cent of GDP. Co-move with a wealth measure (sign only; 14 of 81 tests significant, about 4 expected by chance; n = 21): capital gains tax, inheritance tax, stamp duties, income tax, NI. Neither: corporation tax, business rates, council tax, VAT. Nominal GDP growth alone also explains the four 'neither' taxes' moves, so those are not clean wealth evidence. Specify a per-tax setting (GDP share or wealth, elasticity as a range), not a single rule.
- **Realism check:** a stylised path must stay inside the historical bands: typical year-to-year movement 0.3 to 0.4 points of GDP for the six together and for income tax; trough-to-peak up to about 2.7 points for the six.

## Touches
`model-specs/` (a new specification file), `project/decisions.md`. No model code.

## Acceptance criteria
- Every term of the redesign defined with its range or option set and the precedent for it (or the statement that none exists).
- The retired-tax switch and the feasibility rule settled or listed as open questions for the author.

## Out of scope
Any change to `model/`; running anything.

## Implementation notes
<!-- progress:start -->
- **Done:** `model-specs/swf-redesign.md` (14 sections); decisions entry 2026-11-30. Author rulings 2026-11-30: feasibility rule confirmed (F1 at least 75%, M2 short at most 2.0, M4a short at least 0, as a secondary check); step is a fixed share of the original (D2). The author's example figures are guesses and carry no weight. Retired-tax switch settled as per tax with an eta grid. Briefs 207c, 208c, 209c rewritten with Touches, register rows, inputs and acceptance.
- **Next:** none; the author starts the code group.
- **Resume:** merged to `main`.
- **State:** done
<!-- progress:end -->
