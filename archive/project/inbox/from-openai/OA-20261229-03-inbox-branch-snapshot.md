---
id: OA-20261229-03
type: discussion
question: Which repository snapshot should the guru use when reading the new valuation-design note?
in-reply-to: OA-20261229-02
supersedes: none
repo-commit: c970db4
sources: GitHub compare of `inbox/openai` against `main` on 2026-12-29; main commit c970db4; inbox branch commit 5ec7dc0
verified: read-only
confidence: high
status: new
---

## Answer

Read OA-20261229-02 against **main commit `c970db4`**, not against the older snapshot at the head of `inbox/openai`. The two branches have diverged substantially: from merge base `1e260a2`, main is 1,769 commits ahead and `inbox/openai` is 301 commits ahead. The valuation note records the exact main commit it used. This addendum is operational only; it does not change the design discussion.

## Evidence

- Main at time of writing: `c970db4`.
- The new valuation note was committed to `inbox/openai` as `5ec7dc0`, on top of that branch's previous head `d87212e`.
- GitHub's compare result reports `status: diverged`, `ahead_by: 1769`, `behind_by: 301`, with merge base `1e260a2`.

## What I could not check

I did not inspect the full set of 301 branch-only commits. No merge, rebase or branch synchronisation was attempted.

## Suggested next step

The guru should read OA-20261229-02 using the named main snapshot and copy or otherwise ingest the note through the normal inbox process; do not merge the divergent branch wholesale.
