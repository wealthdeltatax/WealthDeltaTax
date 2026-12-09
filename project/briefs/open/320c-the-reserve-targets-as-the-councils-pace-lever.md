# 320: The reserve targets as the council's pace lever

- **Status:** review (S1 and S2 done on PR 115; the PR conflicts with main in runner.py and mechanical files; the author keeps it with agent 3)
- **Agent:** 3
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-07
- **Depends on:** 306c, 313c
- **Read:** `model-specs/swf-redesign.md` (the targets: S* = s A, L* = max(3 A, n (D_t + Delta_t)); the pause at p L*; the cap C; section 6 on A); `model-specs/pace.md` (the fund must hold about p n = 2.25 years of the revenue already replaced); `results/pace-of-replacement/report.md` (306c: the levers it ranked did not include n or p); `results/promise-floor/` (313c); `project/decisions.md` (2026-11-29: A tied to receipts)

## Goal
The author's question: the reserves grow with GDP, is that necessary, and is their growth rate a lever the council can pull to speed tax replacement? Today L* is `max(3 A, n (D_t + Delta_t))`: it grows with the revenue already replaced (a share of GDP times the share retired) and with the next planned step, n years of it, and a step pauses when L is below p of L*. n and p are the council's reserve-growth levers. Rank them.

## Design
1. **Say what grows and why.** In a spec note (`model-specs/reserve-targets.md`): which part of the reserve scales with GDP (L*, through D_t), which does not (S* = s A, the refund scale, tied to receipts or fixed), and what each reserve covers: S the refunds, L the replacement of revenue if WDT receipts fall. The author's reasoning (shocks scale with GDP) tested: a refund scales with payers' wealth, not GDP; the replacement scales with GDP.
2. **Sweep** n in {0.5, 1, 2, 3, 5}, p in {0.5, 0.75, 0.9, 1}, s in {1, 3, 6} months of refunds (the swf-redesign grid), and A tied to GDP against tied to receipts (the 2026-11-29 note), both situations, the 268c council, 200 paths by three seeds, 300 years, tranche N 3 and the constant levy, `fund_cost: government`, the 313c promise floor on at its holding c.
3. **Report:** the six's and the nine's median time and never-share, years saved against n 3, p 0.75 (the base), political failure, fund failure (refund and cost), the refund promise under the 313c floor (does a smaller reserve break it), the reserve as % of GDP, the share of years paused. Rank n, p, s and the A choice by years saved per unit and by the promise's cost.
4. **Reading:** whether a smaller L* speeds replacement and what it costs the promise and the political failure share; whether the best setting is a clear pull for the council or trades a promise.

## Touches
`model-specs/reserve-targets.md` (new), `results/reserve-targets/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`), its workflow. No model code unless `A` tied to GDP is not a lever; if so, one lever, default unchanged, a test, a smoke entry and the guru checklist rows.

## Stages
- S1: the spec note and driver; dispatch with `[run]`; push. S2: read; report; change report; pull request.

## Acceptance criteria
- The spec states what scales with GDP and what covers what.
- A table of n, p, s and A against years saved, political failure and the promise, both situations, with run id, brief and commit.

## Out of scope
The cap's design, a new fund structure, the coupled retirement rule, the effects levers.
