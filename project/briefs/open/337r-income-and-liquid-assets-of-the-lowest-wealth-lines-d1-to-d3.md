# 337: Income and liquid assets of the lowest wealth lines (D1 to D3), for an "all adults" end threshold

- **Status:** ready
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-08 (from 319c's suggestion in `project/brief-suggestions.md`)
- **Depends on:** 012r (the I-D9 method), 332r (done: no joint income and wealth table exists)
- **Read:** `project/agents/agent-research.md`; `research/notes/012r-b1-derivations.md` (the `income_by_wealth` method, I-D9a to I-D9h); `data/rates/totalwealthtables.xlsx` (Table 2.6); `research/notes/OA-20261208-11-uk-wages-and-joint-income-wealth-data.md`; `project/brief-suggestions.md` (the 319c entry)

## Goal
319c's threshold map cannot run an end threshold at or below the D3 wealth line (about £45,000 an adult): `core/base.py` refuses a line at or above the threshold that has no income or liquid assets, and the register rows I-D9a to d cover D4 and above only. The author wants the "all adults" end, so D1 to D3 need rows. `band_composition.csv` already gives net financial wealth 0% for D1 to D3 (liquid assets zero) and no income.

## Design
A research note in the `OA` form (a derivation, not a model change), following the 012r method:
1. From ONS WAS Round 8 Table 2.6 (`data/rates/totalwealthtables.xlsx`) and the nearest tables the pack holds, derive for each of the lines D1, D2 and D3: household gross income per adult, and liquid assets (cash, current and savings accounts, net of unsecured debt) per adult, in the model's units and price year, as a **low, central and high** judgement row each. State the formula, the table and cell, and the date read.
2. Cross-check against a second source (ONS household income by wealth decile where published; Resolution Foundation, IFS or DWP households below average income; Family Resources Survey; Financial Lives survey for savings buffers). Say where the two disagree and by how much.
3. Say what the D1 to D3 groups are (negative or near-zero net wealth: renters, young adults, people in debt), whether the income of D1 to D3 differs a lot from D4 (it should not be assumed to be lower: many have earnings), and any break in the series (the Round 8 to Round 9 gap, the pension valuation break).
4. A plain statement of what could not be checked, including the absence of a joint distribution.

## Touches
A note on `inbox/openai` (the guru ingests it into `research/notes/` and writes the register rows I-D9 for D1 to D3); then a code brief (`base.py`: bands D1-3 in `BANDS` and `IDS`, default unchanged, test) by the guru. No repo file otherwise.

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
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** ready
<!-- progress:end -->
