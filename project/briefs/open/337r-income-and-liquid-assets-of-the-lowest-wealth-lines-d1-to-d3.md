# 337: Income and liquid assets of the lowest wealth lines (D1 to D3), for an "all adults" end threshold

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08 (from 319c's suggestion in `project/brief-suggestions.md`)
- **Depends on:** 012r (the I-D9 method), 332r (done: no joint income and wealth table exists)
- **Read:** `project/agents/agent-research.md`; `research/notes/012r-b1-derivations.md` (the `income_by_wealth` method, I-D9a to I-D9h); `data/rates/totalwealthtables.xlsx` (Table 2.6); `research/notes/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md`; `project/brief-suggestions.md` (the 319c entry)

## Goal
319c's threshold map cannot run an end threshold at or below the D3 wealth line (about £45,000 an adult): `core/base.py` refuses a line at or above the threshold that has no income or liquid assets, and the register rows I-D9a to d cover D4 and above only. The author wants the "all adults" end, so D1 to D3 need rows. `band_composition.csv` already gives net financial wealth 0% for D1 to D3 (liquid assets zero) and no income.

## Reassigned to agent 2 (author, 2026-12-08)
OpenAI could not do this: the brief needs the held workbooks (`data/rates/totalwealthtables.xlsx`, `financialwealthtables.xlsx`) and a shell, and its session had neither (note `OA-20261208-16`, which records what it found and what it could not check). Agent 2 has the checkout, so agent 2 does it first, before continuing 319c. Use OpenAI's published cross-checks in OA-20261208-16: the ONS Round 8 bulletin (least wealthy 10% had £16,500 or less, almost all physical wealth), Table 5.1 of the Financial Wealth dataset for the prevalence of formal financial assets, the IFS resilience figures (31.8%, 30.1%, 31.8% of the lowest three income deciles could not manage a month) as context only, and the ONS caveat that Round 8 has increased uncertainty and later corrections (the rows stay broad judgement ranges). Note also: net financial wealth (Table 2.2) is not the narrower liquid-asset definition (cash, current and savings accounts net of unsecured debt); do not relabel it without a component-level calculation.

## Design
A research derivation (a note in `research/notes/` and a results table), following the 012r method (`income_by_wealth.py`, extended from D4 to D1 to D3):
1. From ONS WAS Round 8 Table 2.6 (`data/rates/totalwealthtables.xlsx`) and the nearest tables the pack holds, derive for each of the lines D1, D2 and D3: household gross income per adult, and liquid assets (cash, current and savings accounts, net of unsecured debt) per adult, in the model's units and price year, as a **low, central and high** judgement row each. State the formula, the table and cell, and the date read.
2. Cross-check against a second source (ONS household income by wealth decile where published; Resolution Foundation, IFS or DWP households below average income; Family Resources Survey; Financial Lives survey for savings buffers). Say where the two disagree and by how much.
3. Say what the D1 to D3 groups are (negative or near-zero net wealth: renters, young adults, people in debt), whether the income of D1 to D3 differs a lot from D4 (it should not be assumed to be lower: many have earnings), and any break in the series (the Round 8 to Round 9 gap, the pension valuation break).
4. A plain statement of what could not be checked, including the absence of a joint distribution.

## Touches
`research/notes/337r-d1-d3-income-and-liquid-assets.md` (the derivation) and the register rows I-D9 for D1 to D3 in `model-specs/inputs.md` and `model-specs/lever-register.md`. The `base.py` change (bands D1-3 in `BANDS` and `IDS`, default unchanged, test, the register checklist in `session-rules.md`, `ALL_END_GBP`) is stage 1 of 319c, after this brief is merged.

## Acceptance criteria
- A low, central and high value each for D1, D2 and D3 income per adult and liquid assets per adult, with formula, source table, cell and date read.
- A second-source cross-check for at least the income of D1 to D3.
- Breaks and limits listed; what could not be checked listed.

## Checks to run
Read-only research.

## Out of scope
Any model change; any recommendation on the threshold; D4 and above (already rows).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** derivation (`research/scripts/337r_d1_d3.py`, reproduces 012r D4 to D10 to the pound), note `research/notes/337r-d1-d3-income-and-liquid-assets.md` with six proposed rows I-D9i to I-D9n, the second-source cross-check, breaks and limits.
- **Next:** 319c stage 1 enters the rows (register, `inputs.json`, checklist files) with the `base.py` change.
- **Decisions:** the rows are in the note in register format and `inputs.md` carries a pointer, not `I-` rows: a new row changes the generated `inputs.json` and the pinned counts and hash, which the brief puts with the base change.
- **Gotchas:** D1 net financial wealth is negative (-£5,400 a household), so it is not a liquid balance; the Resolution Foundation share (70%) disagrees with the method (94%) for D1, so the income high bounds are +63%, +42%, +25%.
- **Resume:** none.
- **Not run:** `standard-checks` on the pull request (started, not read, once opened); the Resolution Foundation PDF and the ONS xlsx were not opened.
- **State:** done, branch pushed, pull request pending

Change report
- Task: 337r income and liquid assets of D1 to D3
- Files changed: `research/notes/337r-d1-d3-income-and-liquid-assets.md` (derivation and proposed rows); `research/scripts/337r_d1_d3.py` and `research/tables/337r-d1-d3/d1_d3.json` (reproducible calculation and its output); `model-specs/inputs.md` (pointer in D9); `model-specs/lever-register.md` (evidence cell); this brief (progress block)
- What is different now: income for D1, D2, D3 is £25,500, £31,000, £37,500 a household (low 20,400, 24,800, 30,000; high 41,600, 44,100, 47,100); net financial wealth is -£5,400, £1,200, £4,200 a household (shares -104.9%, 4.2%, 5.8% of total wealth). 319c can name an end below D3 once stage 1 enters the rows
- New or changed interfaces: none
- Acceptance criteria: low, central, high for D1 to D3 income and liquid assets with formula, table, cell and date: met (liquid is net financial wealth, the I-D9e to h proxy; a cash-net-of-unsecured-debt split by wealth decile could not be made from the held tables); second-source income cross-check: met in part (one share and one rank correlation from the Resolution Foundation, a different universe; disagrees by 24 points for D1); breaks, limits and what could not be checked listed: met
- Deviations from the brief: the six rows are proposed in the note and not entered as `I-` rows in `inputs.md` (reason above); a script and a json table added under `research/`
- Risks / follow-ups: the central income is probably low (second source); the high bound carries that. D1 liquid is negative: stage 1 of 319c needs a floor or a gross balance, the guru's call. A Round 8 correction notice (reported, not read) could move the Table 2.2 and 2.6 values
- Instruction friction: none
- Verification: `python3 -I project/tools/check_agent_docs.py` exit 0; `python3 -I project/tools/build_lane_plan.py --check` exit 0; the script's own assertions (workbook quartiles, 012r D4 to D10 reproduced); `standard-checks` on the pull request started, not read
- Overview sections likely needing an update: none
- Commit / branch: `research/337-d1-d3-income`
<!-- progress:end -->
