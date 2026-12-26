# 522: Archive handled notes and old research folders

- **Status:** ready; agent 5 (author, 2026-12-26); after 519c
- **Agent:** 5
- **Needs:** ~519c
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-26
- **Depends on:** none
- **Read:** `project/inbox/README.md`, `project/inbox/index.md`; the listings of the folders below

## Goal
Less clutter: what has been dealt with moves under `archive/`, nothing is deleted.

## Decisions (author, 2026-12-26)
The housekeeping proposed after the 26 December archive pass.

## Design
1. `project/inbox/from-openai/`: move every note the index shows as dealt with to `archive/`, keeping names; fix the index links. Undealt notes stay.
2. `research/drop`, `research/legacy-model-plans`, `research/scaffold-audit`, `research/model-lessons`: move what no code, test or live document links to. Check by searching for paths; do not read `model-lessons`. The `drop` folder stays as a place for 457r's files.
3. The two PDFs in `literature/` that look like one paper (`1-s2.0-S0014292125001266-main.pdf`, `literature-1-s2-0-s0014292125001266-main.pdf`): confirm by hash and text; move the one nothing points to.
4. `website/notes/` and `project/restructure/` are not touched.

## Touches
`archive/`, `project/inbox/`, the four `research/` folders, `literature/` (the duplicate only), links that point at moved files.

## Stages and session budget
One stage; push after each of the three parts.

## Acceptance criteria
`tests/project` and `check_agent_docs.py` pass; no link points at a moved file; a list of what moved and what stayed, with why.

## Checks to run
`check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
Deleting; editing note contents; the site.

## Open questions
None.
