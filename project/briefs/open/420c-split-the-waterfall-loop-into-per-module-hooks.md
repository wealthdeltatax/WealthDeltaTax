# 420: Split the waterfall loop into per-module hooks

- **Status:** ready; assigned to agent 6 (author, 2026-12-15), Automated mode; waits only on its Needs line
- **Agent:** 6
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-15
- **Depends on:** 407c
- **Read:** `model/model_v3/core/waterfall.py`; `model-specs/architecture.md` budgets; `project/agents/reference/code/conventions.md` budget rule; `project/brief-suggestions.md` entry "core/waterfall.py takes every lever's hook in one loop"

## Goal
Every lever that touches the year loop adds lines to `core/waterfall.py` (four PRs merged together took it past its budget, 376 against 375). Move each lever's per-year step into its own module behind a small hook, so a new lever adds a file and one registration line, not lines inside the loop.

## Decisions (author, 2026-12-15)
Write it, unassigned.

## Design
Behaviour must not change: every lever-smoke `outputs.json` is byte-identical before and after, and the tripwire passes without a re-pin. Start with the hooks already in the loop (the coupled-retirement `cpl` block, `pd` debt paydown, `rsz`/`share` return-size, fund cap release). Each hook is a function `(t, state) -> contributions` in the lever's own module, registered in an ordered list; the loop calls the list. Order is the current order and is written in one place. Keep the waterfall under its budget with room; lower the row in `architecture.md` to the new size.

## Touches
`model/model_v3/core/waterfall.py` and the lever modules (`core/asset_base.py`, `core/levy.py`, `core/effects.py`, `core/replacement.py`), `model-specs/architecture.md` rows, one test that the hook order is the stated order.

## Stages and session budget
- S1: one hook moved (the smallest), smoke byte-identical. Checkpoint: pushed; check: that lever's smoke entry.
- S2: the rest, one PR. Checkpoint: pushed; check: all lever smoke entries byte-identical, tripwire.
Stages are the order of work, not session limits; each stage ends with a push.

## Inputs and early check (build stages)
Record every smoke entry's `outputs.json` hash before the change (`/tmp`-style script as in PR 233); stop and report if any differs after S1.

## Acceptance criteria
All lever smoke entries byte-identical; `test_budget.py` passes with `core/waterfall.py` at least 40 lines under its old row; no lever default changes.

## Checks to run
The local pre-push check (`AGENTS.md`), the touched levers' smoke entries, `tests/model/model_v3/test_budget.py`.

## Out of scope
New levers; changing any number the model produces.

## Open questions
None.

## Implementation notes
Progress and change reports: `project/progress/420c.md`.
