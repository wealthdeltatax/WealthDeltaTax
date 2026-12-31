# 530: Guards and tooling tidy

- **Status:** ready; part 1 merged (PR 351); the rest may start (534c is merged)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-27
- **Depends on:** 526g
- **Read:** `archive/project/2026-12-27/brief-suggestions-finished.md` (the entries marked with this number); the files they name

## Goal
Silent settings are refused or recorded, and small tooling faults are gone.

## Design
1. Refuse a `threshold_path` that the council walk would drop (`rate_control` on, path not `controlled`).
2. Refuse or label `pace_carry` and `retirement_pace` under `retirement_order: parallel`.
3. Add the written-off lien to the account residual in `runner/arm.py`.
4. One file for the Python version and pins, read by both workflows.
5. Add the missing rows to `results/INDEX.md`, or generate it.
6. Drop the fixed assumption count in the dashboard build test (it already compares ids).
7. Retire outputs O7 and OD1 (author, 27 December): remove them from `model-specs/outputs.yml`, the code that fills them and the dashboard. Stored run results are not edited.

## Touches
`model/model_v3/`, `tests/`, `.github/workflows/`, `results/INDEX.md`, `model-specs/outputs.yml`, `model-specs/metrics.md`, the dashboard build.

## Stages and session budget
One stage; pull request.

## Acceptance criteria
Default runs byte for byte as before, apart from O7 and OD1 being absent; each refusal has a test.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Anything not listed.

## Open questions
None.

## After 508c's rerun (guru with the author, 2026-12-28)

Item 3 may be partly done: 508c added the yearly lien write-off to the account residual. Check what is left.

## Released 2026-12-29: order and conflicts (author, with the guru)

- Moved to agent 5. Two pull requests.
- Now, from `main`: items 4, 5 and 6 (version pins, `results/INDEX.md`, the dashboard test). Do not edit 508c's workflow or a workflow of a run in progress; 508c's takes the shared pin file when it is merged.
- After 534c is merged: items 1, 2, 3 and 7. They sit where 531c, 534c and 508c work (`runner/`, `core/kernel.py`), so building them sooner would collide.
- No longer waits for 521c.

## Added (guru, 2026-12-31): what the finished briefs change
- 534c is merged, so items 1, 2, 3 and 7 may start. 554c (agent 5) and 557c (agent 3) also edit `core/kernel.py`: merge `main` first.
- Item 8 (friction, 540c): `.github/workflows/read-reusable.yml` runs `sha256sum art/*`, which fails when the artifact holds a folder. Hash files with `find art -type f` and let `project/tools/decode_read.py` take a relative path.

## Added (guru, 2026-12-31): from the results in since
- Item 9 (friction, 558r): `tests/project/test_source_check_458.py` lists brief tags by hand, so every brief adding an open row edits it. Accept any row dated after 458r, and say in `bib-conventions.md` that a new entry needs a ledger row.

## Added (guru, 2026-12-31): the digest pin (author)
The author approves re-pinning the legacy digest for the retired O7 and OD1 (pull request 373). Capture it after pull request 369 has merged and `main` is merged into the branch, since 369 re-pins the same file. Show that only the two retired ids differ.
