# 285: Corporate levy sensitivity: the levy rate at P10 and P90, the credited share, and what the levy costs companies

- **Status:** ready
- **Agent:** 3
- **Needs:** 284c
- **Length:** 2
- **Asks:** whether the default `corporate_levy` becomes `credited`, once this reads
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 268c (done), 270c (done), 284c
- **Read:** `results/council-scenario/report.md` and `run.py` (the council cases and the two situations); `results/corporate-levy/report.md` and `levy.py`; 284c's change report and `model-specs/corporate-levy.md`; 283r's note in `research/notes/`; `project/agents/agent-code.md` (study rules in `AGENTS.md`: one study run per brief, dispatch only)

## Goal
Show how much of the 268c headline (success, completion time of the six and the nine, fund failure) rests on the levy once it is built as paper 6 describes, across the range of the levy rate, and say what the levy costs the companies that pay it. The reference is 268c's constant 2.82% of GDP.

## Design
Analysis only: nothing under `model/`. Driver `results/corporate-levy-credited/run.py` on 268c's council (G1 plus the stall hold, ascending order, phase two at 277c's parallel pace if the guru has recorded one, otherwise 268c's), both situations (a, b), scenario none and A1 to A4, seed 20261118.
1. **Cases (same paths):** constant 2.82% (reference, today's default); credited at central; tau at P10 and P90 (283r's range); s_in at its low and high; the joint low-low and high-high corners; no levy. Five seeds of 200 paths first to find the boundary x of each case (75% line), then 1,000 paths by three seeds at the three x nearest each boundary (270c's method).
2. **Report per case:** success (Wilson interval), fund failure, years to replace the six and the nine with the never-share, the boundary x, and the levy's share of receipts by decade (net, gross).
3. **The drain on companies.** For the gross levy: percent of GDP; as a share of the corporate profit base (283r); as a multiple of the corporation tax it replaces (3.37% of GDP) and of what companies pay today (283r's effective rate); by decade, P10, median, mean, P90; and in stall and crash paths (A1 to A4) against calm paths. State net of the credit what falls on shareholders inside the household base (nothing, by the credit) and outside it.
4. **Verdict table:** for each of the two situations, the 268c headline rows under the credited levy at P10, central and P90 beside 268c's constant-levy rows.
5. Not splittable: one driver, one table.

## Touches
`results/corporate-levy-credited/` (new: `run.py`, `tables.py`, `report.md`, `tables.md`, csv), `project/agents/friction-log.md`. Not `model/`.

## Acceptance criteria
- The neutral check: the `constant` case reproduces 268c's success and fund-failure figures for the same paths (0 differences), else stop and report.
- Every case in Design 1 reported for both situations; the tau and s_in ranges are 283r's, quoted with the note id.
- The drain table exists for all four adverse scenarios and the calm base.
- Every figure names its run id, brief and commit; the study starts by dispatch; nobody waits.

## Out of scope
Changing the default; incidence on shareholders beyond the credit (270c did the pass-through case); the phase-in timing study (270c); the higher-rate frontier (286c).

## Report back
Change report as in `AGENTS.md`.
