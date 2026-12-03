# 254: Does reinvesting the yield (247c) double count what saving already retains?

- **Status:** done; retired 2026-12-03 (247c double counts: the saving rule already retains 34 to 39 percent of the yield, mostly pension; corrected s is about 71 for 1.1 percent and about 100 for 2.1 percent growth; merged PR 40)
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** 247c, 235c, 236r
- **Read:** `results/reinvest/report.md` ("Does the yield enter the tax base", the caveat on double counting); `model/model_v3/runner/arm.py` (the household hook: saving, pension accrual, holding gain, the yield); `results/rate-trace/report.md` section 3 (the growth law); `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md` (ONS saving ratio DG5H, holding gains CWUR, the Resolution Foundation split of about three quarters passive gain to one quarter saving)

## Goal
247c adds s times the regime yield (4.26%) to the gain on net financial and pension wealth. Convention A in the specification says saving already carries the retained yield once. If the arm's saving rule already retains part of the yield, the extra gain at a given s is less than s times y, and the growth rates and boundaries quoted for s of 50 and 85 are too high. Find out, and map s to the true growth.

## Design
Analysis only; a driver or a read of the hook in `results/double-count/`. (1) Read the household hook and write down, in one table, every term of a household's wealth change in the arm (holding gain by class, saving from income, pension accrual, the yield and where it goes) and where the yield enters income and saving. (2) Trace a median payer over 30 years at s of 0 and 100: wealth change split into holding gain, saving, pension accrual, and the yield, and say whether any of the retained yield appears in both saving and gain. (3) Put a number on the overlap: the share of s times y that the saving rule already retains, at s of 0, 50, 85, 100. (4) Compare the arm's split of wealth growth into passive gain and saving with the UK evidence (about three quarters passive, one quarter saving; the national saving ratio and holding gains) at each s. (5) Give the corrected s that yields 1.1% and 2.1% a year of payer wealth over GDP, and the corrected boundary and success at x 5% by interpolation from the 247c table (state it is interpolated). If the overlap is zero, say so and show why. Do not change the model; if a fix is needed, write it up as a proposal with the exact lines.

## Touches
`results/double-count/` (report, small csv, a short script). Nothing under `model/`.

## Acceptance criteria
- The term table of the household wealth change and where the yield enters.
- The overlap as a share of s times y at four values of s, or a proof it is zero.
- The arm's passive against saving split against the UK evidence, per s.
- The corrected s for 1.1% and 2.1%.

## Out of scope
Changing the model or the register; other classes for the yield; council rules.

## Report back
Change report as in `AGENTS.md`.

## Implementation notes

Change report
- Task: 254c, does reinvesting the yield (247c) double count what saving already retains?
- Files changed: `results/double-count/trace.py` (term table, 30-year trace, overlap, passive split, ONS cross-check); `corrected.py` (247c sweep with the overlap taken out); `tables.py`; `report.md`; `terms.csv`, `trace.csv`, `overlap.csv`, `split.csv`, `ons.csv`, `mapping.csv`, `uniform_check.json`, `corrected_{low,high,uniform}.json`; this brief.
- What is different now: yes, 247c double counts. Saving (`sav × income`, and `acc × income` = D.8 over B.6g, which is almost all pension investment income) already retains 34 to 39% of the whole yield in year 1. The overlap is 34 to 39% of s·y at s 100, 38 to 45% at s 85, 52 to 61% at s 50 (year 1; 11 to 13% at s 100 in year 30). Corrected s (a rerun, not an interpolation): 1.1% a year needs s of about 70 to 72 (247c said 51); 2.1% needs about 99 to 100 (247c said 85). s 100 now gives 2.1% and a 75% boundary of 4.7 to 5.1, not 2.6% and 6.7.
- New or changed interfaces: scripts only; nothing under `model/`. Proposal (not made): replace the gain credit by `max(s·y·W − R, 0)` per line and year, as `corrected.py` wraps `HouseholdHook._year`.
- Acceptance criteria: (1) term table and where the yield enters: met (`terms.csv`, report section 1). (2) overlap at four values of s: met, s 0 (not defined, the whole-yield share shown), 50, 85, 100, with a low and a high reading of non-pension saving (`overlap.csv`). (3) passive against saving per s against the UK evidence: met (`split.csv`; passive 55% at s 0; as run 71 to 80% at s 50 to 100, but 37 to 27% when the yield is booked as saving; UK 75/25 matches 237c's holding-gain route, about 76% at 1.1%). (4) corrected s for 1.1% and 2.1%: met, with the interpolated reading from 247c alongside.
- Deviations from the brief: the corrected s comes from a rerun of the arm through a wrapper, with the 247c interpolation shown next to it; the wrapper with no overlap reproduces 247c (failure shares equal at s 50, within 0.005 at s 100).
- Risks / follow-ups: the share of non-pension saving that is yield is bracketed, not observed; pension part is the larger and better supported (D.8 against KZK9 £93.9bn). Pre-tax trace; rerun keeps the ledger class returns and the fund safe return at their 217c values. Saving 'min' and 'max' not run. One seed, 200 paths, directional. A model change (and a register row for s and the non-pension share) needs its own brief; guru to decide the default s.
- Instruction friction: none.
- Verification: `check_agent_docs.py` and `build_lane_plan.py --check` clean. No tests run locally, as the rules say; the tests run on the PR. Not run: other seeds, saving min and max.
- Overview sections likely needing an update: the 247c default-yield question (corrected s about 70 for 1.1%, about 100 for 2.1%).
- Commit / branch: see the PR, branch `brief/254-double-count-yield`.
