# 346: Split decisions by topic and trim status

- **Status:** ready (S2 released; secondary, interruptible: stop when 288c is ready to start)
- **Agent:** 2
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

## S2 released (guru, 2026-12-10)
Move the STATUS 'Recently done' entries dated 2026-12-07 and older, unchanged, to `project/status-archive.md`; keep 2026-12-08 onwards and the open sections in STATUS; add a pointer; refresh 'Last updated'. The agent table block is generated: leave it.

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
- **Done:** S1 (merged, PR 127). S2: the 245 "Recently done" entries dated 2026-12-07 and older moved unchanged to `project/status-archive.md` (newest first); STATUS keeps the 17 entries from 2026-12-08 on, the open sections and a pointer; "Last updated" already read 2026-12-10; the agent table block untouched. Every non-blank line of the old STATUS is in STATUS or the archive (checked by script). `check_agent_docs.py` and `build_lane_plan.py --check`: both exit 0. No file under `model/` touched.
- **Next:** none; the guru may later move the dated items in "Runs started" the same way (not in this brief).
- **Resume:** nothing to resume.
- **State:** done (S2 awaiting merge)
<!-- progress:end -->
