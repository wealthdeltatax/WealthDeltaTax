# 205: How volatile are receipts from taxes on wealth, against income and consumption taxes? (evidence for A)

- **Status:** done, merged 2026-11-29
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** none. Read first: `project/agents/agent-openai.md`, `project/inbox/README.md`, `project/decisions.md` entry of 2026-11-29 (188g discussion: the author expects A, the reserve and cap unit, to follow receipts because wealth at that scale cannot fluctuate much)
- **Read:** `research/notes/174r-retired-tax-trends.md` (UK retired-tax volatility, already done: do not repeat it); `model-specs/metrics.md` P1, P7

## Goal
The author's expectation is that wealth-based receipts are stable enough for the reserve unit A to follow them. Test it against other countries' data: how volatile are receipts from taxes on net wealth, estates, gains and property compared with income, payroll and consumption taxes, and how do they behave in a downturn (falls, lags, refunds or reliefs). Public sources only; ranges, no recommendation.

## Questions (one note per two questions)
1. **Annual volatility and downturn behaviour.** Net wealth taxes (Switzerland cantonal, Norway, Spain, France ISF, Sweden before 2007, Netherlands box 3, Argentina bienes personales, Colombia), recurrent property taxes, estate and inheritance taxes, capital gains taxes. OECD Revenue Statistics (categories 4000 and 1200), national statistics, IMF or OECD papers on revenue volatility by tax base (for example Bruce, Fox and Tuttle; Dye and McGuire; Sobel and Holcombe; Mattoon and McGranahan). For each: the coefficient of variation or sd of the annual change as a share of GDP, the worst year, and the response in 2008 to 2009 and 2020.
2. **Wealth-level and receipts link.** How closely do wealth-tax receipts follow the underlying wealth stock (asset prices, valuation lags, smoothing in the assessment, annual versus transaction bases)? Cases where assessment smoothing (multi-year averages, frozen valuations) reduced volatility. Evidence on refunds and clawbacks when asset values fall (loss carry-back, valuation appeals, deferral).

## Output
Two notes in `project/inbox/from-openai/` (`type: web-research`, `in-reply-to: 205r`): a table per question (tax, country, period, figure with flag `reported`/`derived`/`estimated`, source with date read), what is weak or conflicting, and a "relevance to our design" paragraph on A (current receipts against a trailing mean, window length) as a **range or option to test**.

## Acceptance criteria
- Every figure has a URL, date read, page or table, and a flag; web claims are `unverified`.
- At least five countries and at least three tax bases; the note says where a series could not be found.
- A short statement of what the evidence says about the author's expectation (supported, partly, contradicted), with the reasons, not a verdict beyond the sources.

## Out of scope
UK retired-tax series (174r), recommending A, anything in the model.
