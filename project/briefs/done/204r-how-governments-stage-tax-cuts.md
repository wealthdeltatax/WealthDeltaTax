# 204: How governments stage the reduction of a large tax (precedents for the percentage-cut rule)

- **Status:** done, merged 2026-11-29
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-29
- **Depends on:** none. Read first: `project/agents/agent-openai.md`, `project/inbox/README.md`, `project/decisions.md` entry of 2026-11-29 (188g discussion), `research/notes/OA-20261127-01` to `03` (what is already covered)
- **Read:** the 2026-11-29 and 2026-11-25 SWF entries in `project/decisions.md`; `model-specs/metrics.md` M1e and P5 (today's one-tax-at-a-time trigger)

## Goal
The redesign replaces taxes by a percentage reduction of each tax per year, set by a governing council, as relief becomes available (the six double-counting taxes first, then income tax, NI and VAT). Find real cases of a large tax being cut or phased out in steps, so the author can ground the speed and shape of the rule. Mechanisms and figures, not a recommendation. Public sources only.

## Questions (one note per two questions)
1. **Speed and shape.** Cases where a major tax was reduced in steps over years: UK corporation tax main rate (2008 to 2017), UK NI rate cuts (2022 to 2025) and the Class 4 and employee changes, Sweden (wealth tax 2007, inheritance tax 2005, property tax cap), Ireland, Canada's GST cuts, New Zealand's GST introduction in reverse (rate rises), Australia's carbon tax, Estonia and Slovakia flat-tax reforms, US state phase-outs of income, estate or property tax (for example Kansas, North Carolina, Ohio). For each: start and end rate or receipts as a share of GDP, steps per year, the size of a step, what financed it, whether it was reversed or paused.
2. **Funding, pauses and reversals.** For the same cases, what funded each step (a named fund, a surplus, growth, other taxes) and what stopped or reversed a staged cut (a shock, a change of government, a deficit rule). Note any step rule that was automatic (triggered by revenue or a fund level) rather than discretionary: for example Alaska's budget-reserve rule, Sweden's surplus target, Chile's structural balance, state "trigger" tax cuts in the US.
3. **Council and stakeholder control.** Cases where taxpayers or their representatives helped decide which taxes to cut first and by how much (earmarked or hypothecated taxes, tax-and-dividend schemes, citizen assemblies, Alaska's dividend politics, municipal participatory budgets). What the track record says about which taxes went first.

## Output
Two or three notes in `project/inbox/from-openai/` (header as in the guide, `type: web-research`, `in-reply-to: 204r`): a table per question (case, rule, figure with flag `reported`/`derived`/`estimated`, source with date read), what is weak or conflicting, and a "relevance to our design" paragraph naming the term it bears on (step size, order, trigger, funding, reversal) as a **range or option to test**.

## Acceptance criteria
- Every figure has a URL, date read, page or table, and a flag; web claims are `unverified`.
- At least eight distinct cases across at least five countries; any named candidate that could not be found is listed with the reason.
- Where a source gives a per-year step as a percentage of the tax, it is stated as such, so the percentage rule can use it.

## Out of scope
Recommending a rule, UK tax data held in the repo, anything in the model.
