# 341: Wealth growth anchored to the evidence rate

- **Status:** done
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
- **Done:** S1, S2 and S3 built, run and read; report `results/line-anchor/report.md`; draft PR 123; `standard-checks` green on 9f83b840 (run 48484568493), main merged since (re-run on the push).
- **Next:** the author reads the reading in the report (what `external` anchors) and the guru merges; then re-solve x under the two levers (brief suggestion) before 288c.
- **Resume:** `git fetch`, check out `code/341-line-anchor`.
- **State:** done (PR 123 merged, retired 2026-12-10)
<!-- progress:end -->

### Change report (code, 2026-12-10)
**NEEDS THE AUTHOR.** Two reasons: the diff reaches outside `Touches` (the mechanical ripple of a new lever and module, listed below), and the study changes what the anchor means (below).

**What changed.** `model/model_v3/runner/line_anchor.py` (new, layer 3.55): levers `line_anchor` (`arm` default, `external`) and `line_anchor_pct` (default 1.1, -5 to 10). Under `external` the lines' aggregate growth before tax equals the index plus the points: the saving and accrual are scaled first, then every class gain (255c's yield included) if those at zero leave the arm above; a ceiling. One line in `arm.py` (`_year` reads `self.scale`, so the factors act inside 255c's wrapper), one field in `runner.py`, `levers.json` and `lever_smoke.json` (two rows), `conftest.py` (layer), `architecture.md` (budget), `lever-register.md`, `model-specs/line-anchor.md`, the tripwire's `levers_sha256` re-pinned (no other hash moved), `tests/model/model_v3/test_line_anchor.py`, `results/line-anchor/` and `.github/workflows/line-anchor.yml`.

**Default unchanged.** `arm`: `hook` and `scenario` return what they are given; `arm.py`'s added line is a no-op while `self.scale` is `None`. `standard-checks` (tripwire, budget, rules, 731 passed on the first push, 2 failures from a docstring wording since fixed) green on 9f83b840, run 48484568493.

**Criteria.** (1) Decomposition: `results/line-anchor/report.md`, S1. (2) The lever with `arm` byte for byte and the aggregate equal to the anchor: 1e-9 a year on the real lines in the test, 1.10 and 2.10 in the walk (run 48484562285). (3) Study, arm against external, persons against cohort, both situations, 1,000 paths x 3 seeds, 300 years: the report. (4) The 288c description of the point: the report's last section.

**Runs (read).** S1 48396648072 (first 48396081960); smokes 48396435683, 48481437442 (found the wrapper bug), 48482931893; study and anchored walk 48484562285 (commit 9f83b840).

**For the author.** (a) The situations were calibrated on the taxed payer measure (237c), which reads 1.05 and 2.05 in the kernel; the untaxed arm outgrows the anchors by the tax (0.50, 1.19) and volatility (0.27, 0.16), not by an error. `external` anchors the untaxed aggregate, and the taxed payer growth then reads 0.31 and 1.09; confirm that is the reading. (b) Situation b stays at 148 to 297 times GDP at year 300 at the exact evidence rate: a mean reversion is out of scope. (c) x was not re-solved: brief suggestion, before 288c. (d) The b nine's seed spread is 10 and 36 years: three seeds do not settle it.

