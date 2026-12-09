# 346: Split decisions by topic and trim status

- **Status:** hold (secondary task; released by the guru only after 288c is dispatched; the author's rule 2026-12-09: all focus goes to 288c)
- **Agent:** none
- **Needs:** none
- **Length:** 2
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-09
- **Depends on:** none
- **Read:** `project/decisions.md` (1,091 lines), `project/STATUS.md` (303 lines), `project/tools/check_agent_docs.py`

## Goal
Make the decision log and the status board quicker to read without losing any entry: an index of decisions by topic, and a STATUS that carries only current work.

## Design
Add `project/decisions-index.md`: topic headings (pace, fund, promise, effects, levy, data, process and so on), each listing the dated entries with a one-line summary and a line anchor. Leave `decisions.md` itself in its order, unchanged. Propose, in the same file, which STATUS sections are history; with the guru's say, move them to `project/status-archive.md`. Check that `check_agent_docs.py` and the lane-plan build still pass and that links to either file still resolve.

## Stages
- S1: the index
- S2: the STATUS trim (after the guru agrees the list)

## Touches
`project/decisions-index.md` (new), `project/status-archive.md` (new), `project/STATUS.md`

## Acceptance criteria
- Every dated entry of `decisions.md` appears in the index once.
- `decisions.md` has no changed line; the document checks pass.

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
