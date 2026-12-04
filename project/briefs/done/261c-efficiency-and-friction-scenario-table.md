# 261: Efficiency and friction after full replacement: a high-level scenario table from the literature

- **Status:** done; retired 2026-12-04 (PR 51; literature table, four of nine taxes unsourced; growth adjustment -0.004 to +0.02 pp a year)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-04
- **Depends on:** none (research and arithmetic; no model run)
- **Read:** `literature/` (the references already in the repo, including `literature/readable/TippetZucman2026.pdf.md`), `references.bib` and `internal.json` via the wdt-research skill; `papers/legacy/14_Environmental_Effects_and_Transmission_Channels.md`, `17_Scope_Boundary.md`; `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`; `results/nine-taxes/` when it exists (260c)

## Goal
The author wants a high-level, deliberately less detailed analysis of what the WDT does to the economy if it replaces the six double-counting taxes and then the other replaceable taxes (income tax, NICs, VAT): does it raise efficiency and lower friction? This is speculative by nature. Produce a scenario table with ranges and sources, not a new model, and say plainly where the evidence stops.

## Design
1. **Per tax, from the literature:** for each of the nine taxes, the marginal excess burden per pound of revenue (UK and international estimates: the Mirrlees Review and IFS work, Kleven, OECD tax and growth ranking, CBO, Auerbach and Hines), compliance and administration cost, evasion and avoidance, and the growth ranking (property and consumption taxes least harmful, corporate and personal income most). Low, central and high; every number with its source and year; a number you cannot source is left out, not guessed.
2. **For the WDT itself:** the evidence on wealth tax avoidance, evasion, emigration and mismeasurement (Brulhart and coauthors on Switzerland, Jakobsen and coauthors on Denmark and Sweden, Londono-Velez and Avila on Colombia, the Scheuer-Slemrod survey, Tippet and Zucman), what changes with a delta base (no valuation of illiquid assets? settlement and death clock?), and the repo's own papers on behavioural robustness (10, 10a), clearly marked as the author's, not independent evidence.
3. **The scenario table:** (a) the six replaced; (b) the nine replaced; each in low, central and high, giving the change in the tax wedge, the efficiency change as a share of GDP, the effect on investment and saving, the effect on labour supply, the compliance saving, and the cost side (avoidance and mismeasurement of the WDT base, the cost of a long transition). A column for confidence (high, medium, low) and a column for what would change the sign.
4. **Link to the model, one number:** convert the table into an adjustment to the wealth growth cases (the 1.1% and 2.1% over GDP): a range for the growth effect in percentage points, with the reason, so 255c and 260c can be reread with it. Do not rerun anything.
5. **Where it stops:** a short list of what the evidence cannot say (general equilibrium, political economy, the transition, an untested base) and what a better study would need.
Use the wdt-research skill's source discipline. No paper text; the output is the report.

## Touches
`results/efficiency/` (report.md, a csv of the table with sources). No paper, model or register changes; `references.bib` only if a new source is added through the wdt-research workflow.

## Acceptance criteria
- A sourced per-tax table for the nine taxes, and a sourced evidence table for wealth tax avoidance and emigration.
- The scenario table with low, central and high, a confidence column and the sign-change column.
- One growth-adjustment range in percentage points, with its reasoning, and the list of what the evidence cannot say.
- Every figure traceable to a source in the table.

## Out of scope
Any model run or change; a new theory of the economy; papers.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes
<!-- progress:start -->
- **Done:** report, per-tax table, wealth-tax evidence table, scenario table, growth range
- **Next:** merge when `standard-checks` is green on the head commit
- **Decisions:** efficiency per £1 of revenue; GDP-scaled grid kept as an upper-scale file, not an estimate; no bib changes (candidates listed)
- **Gotchas:** four of the nine taxes have no sourced excess burden; most sources read at abstract level
- **Resume:** branch brief/261-efficiency
- **Not run:** rough, model suites (nothing under model/); no workflow
- **State:** done, waiting for standard-checks
<!-- progress:end -->

### Change report
- Task: 261c, efficiency and friction after full replacement: a high-level scenario table from the literature
- Files changed: `results/efficiency/` (report.md, per_tax.csv, wealth_tax_evidence.csv, scenario_grid.csv); this brief
- What is different now: a literature study; nothing under `model/`, no register or paper change
- New or changed interfaces: none
- Acceptance criteria: per-tax table for the nine, sourced (excess burden for five taxes, gap, admin, growth ranking; council tax, business rates, CGT and IHT excess burden not sourced and left blank); wealth-tax avoidance and emigration table (8 studies); scenario table with low, central, high, confidence and sign-change; growth adjustment range −0.004 to +0.02 pp a year with derivation (savings response unquantified); list of what the evidence cannot say. Every figure carries its source in the csvs
- Deviations from the brief: the central case is a convention (mid of the sourced range), not an estimate; the scenario efficiency is per £1, with a GDP-scaled grid labelled not an estimate; Mirrlees, Kleven, CBO, Auerbach and Hines searched but no per-tax figure retrieved; `results/nine-taxes/` (260c) does not exist yet
- Risks / follow-ups: most sources read at abstract or snippet level; Australian model for the central excess burdens; the 0.71 stamp duty figure is secondary. Bib candidates listed in the report for the research role
- Instruction friction: none new
- Verification: no local tests (AGENTS.md Tests rule 2); `check_agent_docs.py` and `build_lane_plan.py --check` run; `standard-checks` started by the pull request, not read
- Overview sections likely needing an update: none
- Commit / branch: brief/261-efficiency; merge pending `standard-checks`

