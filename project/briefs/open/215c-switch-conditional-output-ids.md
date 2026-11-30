# 215: Output ids that exist only with a switch on (manifest and validator)

- **Status:** underway; Agent 5, branch `brief/215-switch-conditional-ids`
- **Agent:** 5
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-11-30
- **Depends on:** 086c (the precedent for manifest amendments), 208c report 6.2 (the blocker)
- **Read:** `model-specs/swf-redesign.md` section 9; `results/replacement-time/report.md` section 6.2 (on `brief/208-percentage-cut-replacement`); `model-specs/outputs.yml` (header, OP1, OP3, OP5, OF1); `model/tools/validate_outputs.py` (V7, V12, `run_fields_added`); `project/briefs/done/086c-v3-burden-outputs.md`

## Goal
The new fund and replacement outputs cannot be added to the manifest as things stand: V7 requires every manifest id in a `--final` file, so ids that exist only when a switch is on would fail a final run with the switches off. Give the manifest and the validator a way to mark them, and add the ids.

## Design (the guru's amendment text)
- `run` gets a field `switches` (a map name to bool: `waterfall`, `replacement`, and `wealth_link` for 209c); add it to the manifest's `run_fields_added` and have the run write it (the runner write is 216c; here the validator accepts the field and the fixture carries it).
- An outputs entry may carry `needs_switch: <name>`. V7: such an id is required in a final file only when `run.switches[name]` is true; when it is false or absent and cells for the id are present, V12 (a warning). The manifest version and hash change (the stage tag); re-pin the fixtures in `tests/model/data` and the legacy digest.
- The ids (working names; take the next free id in each family and tell the guru before the bump): replacement time T_G(q) by group and q, with the never-reached share as a marker (`needs_switch: replacement`; P5 stays the retirement year); fill period of S, of L and of both (`waterfall`); fund failure share with the unpaid refund and S-empty counts (`waterfall`); political failure share and the shortfall size and years (`replacement`); paused years and the longest pause (`replacement`); L backstop draws and L below target (`waterfall`). Units, decimals and horizons as the spec section 9 and the sibling ids; `kind: path`, elements FUND and POL.
- `model-specs/metrics.md`: one row per new metric, text from section 9 (the guru reviews the wording).

## Touches
`model-specs/outputs.yml`, `model-specs/metrics.md`, `model/tools/validate_outputs.py`, `tests/model/data/` (fixtures, pins, the manifest tests), `tests/model/gate`, `model/model_v3/runner/out_revenue.py` (stubs that return the ids empty with the switches off), `tests/model/model_v3/test_groups.py`, `results/speedup/ledger.md`, `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Acceptance criteria
- A `--final` smoke file with every switch off passes V7 with the new ids absent; the same file with a switch true and its ids missing fails V7; with a switch false and its ids present gives V12.
- All existing outputs byte-identical to main; the manifest version and hash changed once, pinned in the fixtures and the legacy digest.
- The ids have metrics rows and pass `check_agent_docs.py`.

## Checks to run
`tests/model/data`, `tests/model/gate` (one deselected as the guide says), `tests/website/cards`, `tests/project`, `python -I model/tools/validate_outputs.py` on a fixture with each switch value.

## Out of scope
Computing any value (208c, 213c); the runner (216c); `accept.sh` and the converge job.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:** built and pushed; fast suites, smoke tests (11), tripwire, three acceptance cases, byte-identity to main pass; switched-off ids are empty entries (`accept.sh` step 5 needs every id)
- **Next:** author ruling on one line in `tests/model/model_v3/test_arm_switch.py` (outside the approved files), then model suite, report, merge
- **Decisions:** author 2026-11-30: ids OP8 to OP13, absent `run.switches` all off, 8 extra files, merge if all pass
- **Gotchas:** model suite 513 pass, 1 fails: line 66 expects an assembly of no samples to hold only the withheld ids; the six empty entries are there too
- **Resume:** branch `brief/215-switch-conditional-ids`; `export NPY_DISABLE_CPU_FEATURES=X86_V4`
- **Not run:** change report
- **State:** NEEDS THE AUTHOR; block 3 pushed
<!-- progress:end -->
