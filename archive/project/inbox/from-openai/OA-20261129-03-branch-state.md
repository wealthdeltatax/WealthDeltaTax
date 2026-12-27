---
id: OA-20261129-03
type: discussion
question: What repository and inbox-branch state underlies the 204r research notes?
in-reply-to: 204r
supersedes: none
repo-commit: fd889bc5
sources: project/agents/openai-session-start.md (read 2026-11-29); project/agents/agent-openai.md (read 2026-11-29); GitHub compare wealthdeltatax/WealthDeltaTax, inbox/openai...main (read 2026-11-29)
verified: read-only
confidence: high
status: new
---

## Answer

The two 204r research notes were written against `main` at `fd889bc5` (full SHA `fd889bc5db2fd41f8130d0a8ee7e7b001973829c`). At the start of this session, `inbox/openai` was at `ca9a7457` and had diverged from main: the comparison reported main 50 commits ahead of the inbox branch and the inbox branch 7 commits ahead of main. The notes were added as new Markdown files directly to the existing `inbox/openai` branch. No rebase, merge, main-branch write, or edit to an existing file was made.

## Evidence

- `project/agents/openai-session-start.md` says: “You read the repository (`main`) and push new markdown files to the branch `inbox/openai`. Nothing else.”
- The same file says to note the short main commit in every note and to mention when main has moved a lot.
- The guide says: “Never edit or overwrite a file that exists” and “Never push to `main`.”
- GitHub compare, base `ca9a74572360e709961ed15d3dfdc8586950eaaf` (`inbox/openai`), head `fd889bc5db2fd41f8130d0a8ee7e7b001973829c` (`main`): status `diverged`, `ahead_by=50`, `behind_by=7`.
- New notes: `OA-20261129-01-tax-cut-schedules.md` and `OA-20261129-02-funding-triggers-and-stakeholders.md`.

## What I could not check

I did not attempt to reconcile the divergent branch with main; that would require changing branch history or bringing unrelated repository changes into the notes branch, outside the notes-only remit.

## Suggested next step

The guru should copy the two research notes (and this branch-state note if useful) from `origin/inbox/openai` onto main by path, following `project/inbox/README.md`; do not merge the branch wholesale.
