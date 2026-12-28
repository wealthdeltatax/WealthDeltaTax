# 543: How far can a declaration stray before it is checked, and what is that worth?

- **Status:** ready; agent 4 (author, 2026-12-28); S1 needs nothing from 508c's rerun
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** rule on the boundary and the model change at the end of S1
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** none for S1; 508c and 534c merged for S2
- **Read:** `project/WDT.md` 4.6, 4.7, 10.1, 10.2; `model/model_v3/core/declare.py`; `core/kernel.py` (`declare`); `results/428c-declaration-thorough/report.md`; `results/512c-declaration-test/`; `I-D14b` in `data/input-register/inputs.json`

## Goal
Find the envelope: how far a holder can declare from the true value without tripping a check that targets statistical outliers, and how much they gain inside it.

## Decisions (author, 2026-12-28)
- Expect the sensitive range to be near a ratio of 1 (about ±10% is taken to be moderately tax neutral for payers: a hypothesis to test). Extremes are still wanted.
- The chance of a check rises with how anomalous the declaration is. Boundaries follow conventional anomaly practice, such as 1 or 2 standard deviations.
- Coarse first, then finer where it matters.

## Design
1. **The measure.** A declaration is anomalous against what an independent source expects for a comparable asset over the same period, never against other declarations, which holders could move together. `z = ln(declared / expected) / σ`, with σ the spread of true values around that expectation.
2. **σ.** Source it by asset type (property, private company, chattels, others) and by the years since the last declaration, with citations. Where there is no source, carry a range and say so.
3. **Boundaries.** |z| of 1, 2 and 3, and one conventional fence from the sources. For each, say what share of honest holders is flagged: under a normal spread about 32% at 1, 5% at 2, 0.3% at 3. Check chance: a base rate inside, a higher one outside; also one smooth curve.
4. **Gain.** One holder, computed exactly on the study schedule, area and end-point, redeclaring every five years and once at entry. Ratios 0.90 to 1.10 in steps of 0.025, then 0.5, 0.8, 1.2, 1.5, 2, 5, 10; refine where the gain or the flag share changes fast. Several sizes of wealth and paths of true value, including a large rise and a fall. Gain in present value against honest declaration, and after the expected cost of being checked.
5. **The envelope.** For each boundary and σ: the largest misstatement left unflagged in each direction, and the gain there. Separately, what repeating it at every declaration does: a check on each step alone can be walked past; test a cumulative one.
6. **Model (S2, after the author rules).** A lever, off by default: the check chance depends on the declaration's z. The household model has no spread between assets of a class, so σ is its input. Run only the ratios near a boundary, both rules, central scenarios, paired with 508c's cells.

## Touches
`results/543c-declaration-envelope/`, a workflow named `543c-*`, `project/progress/543c.md`, `project/brief-suggestions.md`. S2 only: `core/declare.py`, `core/kernel.py`, `levers.json`, `lever_smoke/`, `tests/model/model_v3/`, `model-specs/lever-register.md`.

## Stages and session budget
- S1: points 1 to 5. No change under `model/`. Report, push, stop for the author.
- S2: point 6, pull request.

## Acceptance criteria
A table per asset type: boundary, largest unflagged misstatement up and down, gain there, share of honest holders flagged. Every σ is sourced or marked as assumed. Ratio 1 gives zero gain. The hand figures of `WDT.md` 10.2 reproduce.

## Checks to run
The driver's smallest case; `check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
508c's declaration cells and runs; penalties and detection by any other route; a change to the design or to `WDT.md`.

## Open questions
Which boundary the study treats as central (end of S1).
