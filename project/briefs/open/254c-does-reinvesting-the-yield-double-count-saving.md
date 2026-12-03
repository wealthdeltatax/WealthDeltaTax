# 254: Does reinvesting the yield (247c) double count what saving already retains?

- **Status:** ready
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
