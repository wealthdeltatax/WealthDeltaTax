# 347: Index the results and the research notes

- **Status:** review (secondary; released by the author 2026-12-10 while 288c waits)
- **Agent:** 5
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
- **Done:** S1 and S2. `results/INDEX.md` (117 folders) and `research/notes/INDEX.md` (62 notes), one row each: brief, run id or commit, one-line finding, register rows, status. S2: `check_agent_docs.py` prints no warnings on main (0 binaries without a reading copy; 61 of 61 have one), so no copies were made.
- **Next:** the guru reads the indexes and the status labels (superseded rows are marked from the reports' own text and the double-count finding of 254c).
- **Decisions:** the brief counted 113 folders and 62 notes; main has 117 folders. Findings are the report's own headline, shortened or hand-condensed, not recomputed. Where a report states no run id or commit, the row shows the commit that first added the folder (51 share `4e23a124`: history before 2026-12-07 was bulk-imported).
- **Gotchas:** none.
- **Resume:**
- **Not run:** no study, no tripwire (nothing under `model/` touched).
- **State:** review
<!-- progress:end -->

```
Change report
- Task: 347c, index the results and the research notes
- Files changed: results/INDEX.md (new); research/notes/INDEX.md (new); this brief
- What is different now: every results folder and every note has one row (brief, run id or commit, finding, register rows, status).
- New or changed interfaces: none
- Acceptance criteria: every folder and note has a row with brief, run id or commit and finding: met (117 and 62 rows; folders and notes without a stated run id show the adding commit); no existing file other than additions changes: met (git diff --stat shows only the two new files and this brief)
- Deviations from the brief: 117 folders, not 113; S2 had no warnings left to clear
- Risks / follow-ups: status labels (superseded) rest on the reports' text and 254c; the register-rows column lists only rows the report names; the guru may want a one-line finding rewritten
- Instruction friction: none
- Verification: row counts checked against `ls` in a script; check_agent_docs run (no output, exit 0)
- Commit / branch: code/347-index
```
