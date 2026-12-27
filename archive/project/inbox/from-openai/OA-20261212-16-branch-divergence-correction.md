---
id: OA-20261212-16
type: discussion
question: Corrected branch-state record for the 395r source-audit notes.
in-reply-to: 395r
supersedes: OA-20261212-15
repo-commit: 6b9e59f
sources: GitHub compare `inbox/openai` to `main`, read 2026-12-12; `project/agents/openai-session-start.md`
verified: read-only
confidence: high
status: new
---

## Answer

Correction to OA-20261212-15: the comparison was run after the first seven source notes and the count-drift note had been committed, and it showed main 831 commits ahead of `inbox/openai`, with the inbox branch 113 commits ahead of main. The compared inbox branch head was `8490d16d38ae74bdc18021aa89630abe59ef7dad`; the merge base was `1e260a231079160b4e5e252197b68c430e032a00`.

## Evidence

Main read for this task: `6b9e59f943cf98ab47d0b95aefa58eaaaa936736`.

The earlier note incorrectly reported 112 branch-only commits and named `aa094159` as the branch head. That was the branch head before the final branch-state note was committed. This note supersedes it.

No rebase, merge or push to main was attempted. All source-audit notes remain new Markdown files on `inbox/openai`.

## What I could not check

I did not inspect or reconcile the 113 branch-only commits.

## Suggested next step

The guru should review or copy the new notes against current main, rather than merging the divergent branch wholesale.
