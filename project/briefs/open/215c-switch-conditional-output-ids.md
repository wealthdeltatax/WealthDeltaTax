# 215: Output ids that exist only with a switch on (manifest and validator)

- **Status:** review; Agent 5, branch `brief/215-switch-conditional-ids`, merged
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
- **Done:** all of the brief; report below
- **Next:** guru: wording of `metrics.md` P8 to P13, the 216c points under Risks, retire
- **Decisions:** author 2026-11-30: ids OP8 to OP13, absent `run.switches` all off, 8 extra files, merge if all pass; 2026-12-01: ninth file
- **Gotchas:** a new manifest id also moves `metrics.json`, page cards, the tripwire `output_ids` value, the 2.10 table, id pins and `accept.sh` step 5
- **Resume:** nothing
- **Not run:** `quick` and `rough` byte comparison (smoke size done), convergence, the split proof, `accept.sh` whole
- **State:** brief 215c merged, ready to retire
<!-- progress:end -->

Change report
- Task: brief 215c, output ids that exist only with a switch on.
- Files changed: `model-specs/outputs.yml` (version `stage-A17-switch-ids-2026-11-30`, `switches` in `run_fields_added`, OP8 to OP13 with `needs_switch`); `model-specs/metrics.md` (P8 to P13); `model/tools/validate_outputs.py` (V7, V8, V12, `not_reached`); `runner/out_revenue.py` (declares the ids, computes nothing); `out/assemble.py` (an id with a switch and no samples is an empty entry); `architecture.md` 2.10 (ids, count 46); `metrics.json`, fixture, FUND and POL cards (generated); `make_fixture.py`; tripwire `output_ids` value; tests `test_validate_outputs.py`, `test_build_metrics.py`, `test_out.py`, `test_out_revenue.py`, `test_arm_switch.py`.
- What is different now: a final file needs a switch id's cells only when its switch is true. Ids: OP8 replacement time, OP11 political failure, OP12 pauses (`replacement`); OP9 fill period, OP10 fund failure, OP13 L backstop (`waterfall`). `wealth_link` is a known switch with no id. A run today writes the six as empty entries.
- New or changed interfaces: manifest key `needs_switch`; run field `switches` (name to bool; absent means all off; a wrong shape or name is a V8 error); marker `not_reached` for OP8 and OP9.
- Acceptance criteria:
  1. Met. Smoke file, `--final`, switches off: no V7, with the six as empty entries and with them removed (its other errors are those of a provisional smoke file). `waterfall` true: V7 on OP9, OP10, OP13; `replacement` true: OP8, OP11, OP12. Switch off with cells: six V12 warnings. The tests and the CLI on a finalised fixture show the same for entries absent.
  2. Met, with two differences. Smoke size against main 5a8ab481, one point and two points: every existing output equal; at one point the file is byte-equal to main once the six empty entries are removed and the two manifest fields swapped. Version and hash changed once, pinned in the fixture. The legacy digest did not need a re-pin (it does not move with the manifest). `quick` and `rough` not compared.
  3. Met. `build_metrics.py` 0 errors; `check_agent_docs.py` passes.
- Deviations from the brief: nine files outside Touches, approved by the author: `out/assemble.py`, `architecture.md`, `test_out.py`, `test_out_revenue.py`, `metrics.json`, FUND and POL cards, the tripwire baseline (one hash, edited by hand, not `--baseline`), `test_arm_switch.py`. The ids are in the file as empty entries, not left out, because `accept.sh` step 5 requires every manifest id. `run.switches` is listed in `run_fields_added` but not required yet. `test_groups.py` unchanged. No ledger row (no speed lever; smoke 20 to 21 s on main, 19 to 22 s here).
- Risks / follow-ups (guru):
  1. 216c: `writer.run_block` refuses unknown run keys, so `switches` must join `OPTIONAL` in `out/writer.py`, which is not in its Touches. After that V8 can require the field.
  2. 216c: its "validates under `--final`" can only mean no V7: a rough run is refused as final (`run.size`, status).
  3. Section 9 does not fix how yearly amounts become one number per path (OP10 unpaid, OP11 shortfall, OP13 draw: sum or largest), or what `lo` and `hi` hold for a share line.
  4. No id for "S below target years" (section 9, not in the brief's list) or for the release and replacement draws.
  5. A switched-off empty entry marked `not_run` in a part that ran is not flagged.
  6. `metrics.md` P8 to P13 wording is from section 9, for review.
- Instruction friction: one entry (215c) in `project/agents/friction-log.md`.
- Verification (final code): model suite 514 passed, 8 deselected; smoke tests 11; data 118; gate 16, 1 deselected; project 40; tools 18; website: cards 8, glossary 27, hooks 67, nav 59, pages 28, retired 13, layout 40 skipped; tripwire pass (only `output_ids` moved); validator on the fixture per switch value; `check_agent_docs.py` and the lane plan check pass.
- Overview sections likely needing an update: the output manifest (40 to 46 outputs) and the SWF redesign status.
- Commit / branch: `brief/215-switch-conditional-ids`, merged to main.
