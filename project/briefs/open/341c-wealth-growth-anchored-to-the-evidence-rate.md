# 341: Wealth growth anchored to the evidence rate

- **Status:** ready
- **Agent:** 2
- **Needs:** none
- **Length:** 3
- **Asks:** none; the author ruled the external rate (2026-12-09)
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** 338c (done), 255c, 268c, 335c, OA-20261202-03 (wealth over GDP evidence), OA-20261208-01 (no payer-specific rate)
- **Read:** `results/line-growth/report.md` (the aggregate paragraph under Acceptance); `results/threshold-growth/report.md` (335c); `model-specs/line-growth.md`; `model/model_v3/core/arm.py`; `results/council-scenario/run.py` (the situations); `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md`

## Goal
338c holds the lowest lines to the household arm's own aggregate wealth growth, which is 3.24% a year in (a) and 4.92% in (b) over 100 years, against GDP at 1.57%. So wealth over GDP rises 1.7 and 3.4 points a year in the arm, which is a multiple of about 160 and 20,000 over 300 years. The evidence anchors (236r) are 0, 1.1 and 2.1% a year of wealth over GDP and are the definitions of the two situations. The arm's aggregate is above both. The author ruled (2026-12-09): anchor the arm to the external evidence rate. This is the likely cause of the base and the receipts at 244 and 2,506 % of GDP at year 300 (336c) and of the fund targets that grow without bound (340c measures it).

## Design
1. **Decompose the gap first (S1):** for both situations, the arm's aggregate growth over 100 years split into the class returns net of reinvestment, the 1% saving, the 5% pension accrual and 255c's reinvested yield, and the mix drift; against the anchors 1.1% and 2.1% over the GDP index (so 2.67% and 3.67% in total). Say which parts exceed the anchor and by how much, and whether the situation definitions (a) and (b) in `council-scenario/run.py` intend the arm's aggregate to equal the anchor.
2. **Lever `line_anchor`:** `arm` (default, today's, byte for byte) or `external`: the lines' total wealth growth, saving and accrual included, is scaled so the aggregate equals the situation's anchor (GDP index plus 1.1% in (a), plus 2.1% in (b)), by scaling the saving and accrual flows and, only if those cannot close the gap, the class returns pro rata (flag which). The cap of 338c `cohort` then holds lines to this external aggregate. State how this acts on D6 to D10a and the payer set.
3. **Study:** `arm` against `external`, `persons` against `cohort`, both situations, `fixed` threshold, 1,000 paths by three seeds, 300 years: wealth over GDP and receipts over GDP at years 50, 100, 150, 300; payer share; the six and the nine (median and never); political failure; unpaid-refund share. Say what it does to the headline and whether the receipts and the fund stay at a credible multiple of GDP.

## Stages
- S1: the decomposition (read-only) and the report of it
- S2: the lever and its invariants (aggregate equals the anchor to a stated tolerance; `arm` byte for byte), tests, smoke rows, spec
- S3: the study, the report, the change report, the 288c description of the point

## Touches
`model/model_v3/core/arm.py` (or the hook), `levers.json`, `lever_smoke.json`, `tests/model/model_v3/`, `model-specs/line-growth.md`, `results/line-anchor/`.

## Acceptance criteria
- `arm` is the old run byte for byte; the tripwire holds.
- With `external` the wealth-weighted aggregate growth equals the anchor over the GDP index within a stated tolerance, in both situations.
- The report gives the decomposition, the wealth and receipts over GDP by year, and the headline effect, for both values.

## Checks to run
The model test suite, `tests/project`, the tripwire, the lever smoke.

## Out of scope
Any change to a default; the headline run; a mean reversion of wealth to GDP (the author may ask later).

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** branch `code/341-line-anchor`, draft PR 123. S1 read (run 48396648072, `results/line-anchor/`): untaxed mean-path aggregate over the index 1.70 (a) and 3.31 (b) points (log), against the anchors 1.10 and 2.10; the taxed payer measure 255c calibrated is 1.05 and 2.05; the excess splits into volatility (0.27, 0.16) and tax (0.50, 1.19). S2 built: `runner/line_anchor.py` (levers `line_anchor`, `line_anchor_pct`), one line in `arm.py` (factors applied inside the year, so 255c's yield is scaled), tests, two smoke rows, `model-specs/line-anchor.md`, budget, register row, tripwire `levers_sha256` re-pinned. Anchored smoke 48482931893 reads 1.10 and 2.10 exactly. Standard-checks 48482939178: 731 passed, 2 failed (a docstring naming a tax and a body in `line_anchor.py` line 9), fixed.
- **Next:** read the study run (stages `anchored` and `study`: 8 cells x 3 seeds, 1,000 paths, 300 years); write `results/line-anchor/report.md`, the change report and the 288c description of the point; mark READY TO MERGE or NEEDS THE AUTHOR.
- **Decisions:** anchor = index plus points, additive; read at the scenario rates so path risk stays; a ceiling (nothing added where the arm is below); flows first, then every class gain incl. 255c's yield; x not re-solved for the study.
- **Gotchas:** 255c's reinvestment is a wrapper of `HouseholdHook._year` below any subclass: an anchor above it misses the yield (smoke 48481437442: 1.57 not 1.10); the factors are applied in `arm.py`'s own `_year`.
- **Resume:** `git fetch`, check out `code/341-line-anchor`, read the run's tables (`decode_read.py`).
- **Not run:** the change report.
- **State:** in progress (study run started, not read)
<!-- progress:end -->
