# 355: Register I-D4a recomputed from the pack

- **Status:** ready (secondary; small, no model change)
- **Agent:** 3
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-10
- **Depends on:** 315c (done), 345c (done)
- **Read:** `model-specs/inputs.md` I-D4a; `data/country-packs/GBR/wealth_distribution.csv`; `project/judgement-decisions.md`; `model/studies/tornado/` (the only readers of I-D4a)

## Goal
I-D4a (household wealth to GDP, central 5.94) uses calendar-2021 GDP of 2,284 (OECD via FRED, not held); the pack the household arm reads gives 13,568 / 2,211.48 = 6.14. The author ruled (2026-12-10): recompute the row from the pack.

## Design
Set the central to 6.14 from the pack's own figures; recompute low and high on the same basis only if their sources allow (otherwise leave them and say so in the row); mark the row a judgement row `(J)` with a line in `judgement-decisions.md`; regenerate `inputs.json` with its script; update `stock-floor-hypothesis.md` line 208's use of 5.94 or note it as the older figure. The household arm reads the pack, so no headline number moves; the old tornado studies read I-D4a and are historic (say so). Run the register and project checks.

## Stages
- S1: the row, the judgement line, the regenerated register
- S2: the checks and the change report

## Touches
`model-specs/inputs.md`, `data/input-register/inputs.json` (regenerated), `project/judgement-decisions.md`, `model-specs/stock-floor-hypothesis.md`.

## Acceptance criteria
- The row reads 6.14 with its source and a `(J)` mark; the register count text is right; the project checks pass.

## Checks to run
The model tests, `tests/project`, the tripwire, the lever smoke, `python3 project/tools/check_agent_docs.py`.

## Out of scope
Any model change.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** I-D4a central 5.94 to 6.14 (13,568 / 2,211.48, the pack's rows `wealth_total` and `gdp`), `(J)` mark, decision line `fixed at 6.14 | 2026-12-10`, register regenerated (375 rows), `stock-floor-hypothesis.md` line 208 marked as the older figure.
- **Next:** read `standard-checks` on the PR.
- **Decisions:** low 5.80 and high 7.5 left (sources not held, stated in the row); the figure in line 208 was not recomputed, only marked.
- **Gotchas:** the runner reads I-D4a's central as `ctx.centre` and scales by `theta / centre`; a draw of I-D4a is now centred on 6.14. A default run uses the central itself, so the ratio stays 1; a sampled run moves. CI decides.
- **Resume:** none.
- **Not run:** nothing locally except `build_inputs.py` (the register generator, as the brief says) and `check_agent_docs.py`.
- **State:** review
<!-- progress:end -->


## Change report
**Done.** I-D4a central is 6.14 from the pack, marked (J), with a decision line and the regenerated `inputs.json`; low and high unchanged and said so in the row; `stock-floor-hypothesis.md` line 208 marked as the older 5.94. The old tornado studies still read their own 5.94 and are historic.
**Check.** The runner scales wealth by `theta['I-D4a'] / centre['I-D4a']`: a sampled run (not the default run) draws around the new central. `standard-checks` is the test of whether any pinned figure moves.
**Outside Touches (stale pins, regenerated or re-pinned):** `tests/model/data/fixtures/outputs.fixture.json` (hash of `inputs.json`), `tests/model/model_v3/test_pack.py` (asserted 5.94), the tripwire baseline `inputs.json` hash (77ca2c54 to b0f30198; legacy digest unchanged). `standard-checks` green on the last push.
**Verdict: NEEDS THE AUTHOR** (the three files above, the re-pin on the author's word).
