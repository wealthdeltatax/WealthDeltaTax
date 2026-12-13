---
id: OA-20261213-05
type: repo-question
question: How far has the notes-only inbox/openai branch diverged from the current main commit?
in-reply-to: 402r
supersedes: none
repo-commit: 749646d
sources: GitHub branch comparison, `main` and `inbox/openai`, read 2026-12-13
verified: read-only
confidence: high
status: new
---

## Answer

At the time these 402r follow-up notes were pushed, `main` was at `749646d` and `inbox/openai` was at `f69e46f`. The branch comparison reports `inbox/openai` as **119 commits ahead and 847 commits behind main**, with a common ancestor at `1e260a2`. This is a substantial divergence; the branch should not be merged wholesale.

## Evidence

The session-start instructions say to read current `main`, write new markdown notes only to `inbox/openai`, and say when main has moved a lot. The branch comparison is a read-only GitHub result at 2026-12-13. The three 402r notes were committed on `inbox/openai` after reading main `749646d`.

## What I could not check

I did not inspect every intervening commit or determine which branch-only files should be retained. No merge or cherry-pick was attempted.

## Suggested next step

Have the guru copy the five new 2026-12-13 notes individually from `inbox/openai` into main or the intended review location, rather than merging the divergent branch.
