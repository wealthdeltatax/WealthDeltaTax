# 347: Index the results and the research notes

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `results/` (113 folders), `research/notes/` (62 notes), `project/inbox/index.md`, `project/briefs/done/`, the output of `python3 project/tools/check_agent_docs.py` (24 warnings of sources with no readable copy)

## Goal
A single place to find any study or note: which brief made it, the run id, the commit, what it found in a line, and which register rows it feeds. Also clear the readable-copy warnings if the source files are in the repo.

## Design
Write `results/INDEX.md` and `research/notes/INDEX.md` (one row per folder or note; status current or superseded, with the superseding brief). Read the headline of each report; do not recompute. For the readable-copy warnings, produce the readable copy where the source is a file in the repo (the converter is in `project/tools/`); list the rest.

## Stages
- S1: the two indexes
- S2: the readable copies

## Touches
`results/INDEX.md`, `research/notes/INDEX.md`, `literature/readable/` (new copies only)

## Acceptance criteria
- Every results folder and every note has a row with brief, run id or commit, and a one-line finding.
- No existing file other than additions to `literature/readable/` changes.

## Checks to run
`python3 project/tools/check_agent_docs.py`; the tripwire if any file under `model/` is touched (it must not be).

## Out of scope
Any change to a model default or result; anything that touches the 288c run or its driver; a rerun of any study.

## Open questions
None.

## Implementation notes
<!-- progress:start -->
- **Done:**
- **Next:**
- **Decisions:**
- **Gotchas:**
- **Resume:**
- **Not run:**
- **State:** hold
<!-- progress:end -->
