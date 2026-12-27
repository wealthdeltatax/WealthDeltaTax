---
id: OA-20261213-16
type: discussion
question: What is the current inbox/openai branch relationship to main after the 402r follow-up notes?
in-reply-to: 402r
supersedes: OA-20261213-06
repo-commit: 5b0e871
sources: GitHub compare main 5b0e871 and inbox/openai 3f30e51 (read 2026-12-13); project/inbox/from-openai/OA-20261213-08 through -15
verified: read-only
confidence: high
status: new
---

## Answer

The inbox branch remains heavily diverged: at the time checked, `inbox/openai` was **132 commits ahead and 865 behind** `main` (merge base `1e260a2`). Main is now `5b0e871`; inbox/openai is `3f30e51`. This is a material movement from the previous snapshot (121 ahead, 847 behind). Do not merge the branch wholesale; copy the required notes individually, as before.

## Evidence

- GitHub compare, base `main` at `5b0e87143a3af5a45e0c5a298ca5808ec40f4301`, head `inbox/openai` at `3f30e51c6de1ce9172124bb7cc453b1f9d06657d`: status `diverged`, `ahead_by: 132`, `behind_by: 865`, merge base `1e260a231079160b4e5e252197b68c430e032a00`.
- Eight new 402r sourceless-row notes were added on the inbox branch: OA-20261213-08 through OA-20261213-15.

## What I could not check

I did not inspect every divergent commit or reconcile the branch history. The comparison establishes counts and merge base only.

## Suggested next step

The guru should copy the eight new notes individually if accepted; do not merge the branch wholesale.
