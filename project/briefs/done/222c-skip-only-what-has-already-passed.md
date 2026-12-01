# 222: Skip tests only for code that has already passed

- **Status:** done; retired 2026-12-01 (guru review: criteria met after Review 1; diff and CI runs read, no rerun)
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-01
- **Depends on:** 220c
- **Read:** `.github/workflows/model-checks.yml` (the `fast` job: `concurrency`, the change detection step, the dispatch inputs); `project/tools/docs_only.py` and `tests/project/tools/test_docs_only.py`; `AGENTS.md` Tests; `results/ci-test-levels/report.md`

## Goal
One full run for each version of the tested files, and never a green result for tested files that no full run has passed (the author's rule of one test pass, 2026-12-01).

## What is wrong today (guru, read from the workflow; neither fault has yet let code through)
On a push to `main` the change detection compares with the commit before the push (`github.event.before`), and `fast` cancels an older run on the same ref.
1. A documents-only push made while a code run is going cancels it. The new run sees only documents and skips: the code is never tested on `main`.
2. After a failed code run, a documents-only push skips the suites and shows green.
3. A pull request tests a commit in full, and after the fast-forward the run on `main` tests it in full again (214c: runs 46634052814 and 46636734090, 16 and 11 minutes).
4. `project/lane-plan-lanes.json` and `project/brief-suggestions.md` are not on the documents list, though no suite or the tripwire reads them (the guru searched `tests/model`, `tests/website`, `website/build`, `model` and the tripwire). The guru edits both in routine sweeps, so a records-only push runs everything (17b18a5, 2026-12-01).
Each merged code change of 2026-12-01 up to 214c has a passing full run, so nothing needs retesting.

## Design
On a push to `main` and on a pull request, skip the heavy steps only if there is an earlier commit that (a) passed a run of `fast` in which the suites, the model suite and the tripwire all ran, and (b) differs from the commit under test only in documents of the `docs_only.py` list, or not at all. The job summary names that run. A cancelled, failed or skipping run never counts. A run from a fork never counts (the repository is public and a fork can edit the workflow). Any error, or no such run found: everything runs. How the passing commit is found is yours (the REST API, with the read permission it needs); the list of documents stays in one place. An empty difference from a proven pass means skip; with no proven pass it means run.
Add the two files of fault 4 to the list, in `docs_only.py` and in `AGENTS.md` Tests rule 1 (the test compares them).
Also set `run_accept` to false by default: a manual run with `run_converge` otherwise starts the five-hour job too (209c friction entry).

## Touches
`.github/workflows/model-checks.yml`, `project/tools/docs_only.py`, `tests/project/tools/test_docs_only.py`, `results/ci-test-levels/report.md` (append), `AGENTS.md` (the file list in Tests rule 1 only), `project/agents/friction-log.md` (append only), `project/lane-plan.html` and the agent table in `project/STATUS.md` (generated; only if this header changes).

## Acceptance criteria
- Unit tests, with the run history given as data: no proven pass, run; a proven pass and only documents since, skip; a proven pass and one other file since, run; a failed or cancelled or skipping run after the pass does not count as a pass, and tested files changed by it still run; a fork's run does not count.
- Shown on GitHub with run links: a pull request with a tested-file change runs everything; the run on `main` after its fast-forward skips and names that run; a later documents-only push skips.
- Faults 1 and 2 shown closed by a unit test each (a throwaway branch is not required).
- A change to either file of fault 4 alone counts as documents only.
- A plain manual run starts `fast` only.

## Checks to run
The tests of `docs_only.py`; the pull-request run.

## Out of scope
The `speed` job; splitting or parallel tests; what any test checks.

## Open questions
None.

## Review 1 (guru, 2026-12-01): two fixes, then review again
The proven-pass rule, its tests and the runs on 3418b1c and dbb18ea are as designed. Not retired:
1. **A moved code file reads as documents only (probe, because the goal says never).** `changed` runs `git diff --name-only`, which reports a rename by its new path alone. In a temporary repo, `git mv model/a.py project/inbox/a.py` gave `['project/inbox/a.py']`, verdict `docs`. Fix with `--no-renames` and add that case as a test. (The fault is older than this brief.)
2. **The fast-forward case is not shown.** The run on `main` that skipped (46651091422) took 3418b1c, rebased from the tested 3c18320, so GitHub left PR #9 open. The rule reads the base from the run's `pull_requests` list. That list is now empty on the runs of merged PRs #10 (46651431990) and #8, and filled on #9's run. A true fast-forward merges the PR at once, so the rule would likely find no base and run everything again (safe, but fault 3 stays). Closing #9 would likely drop its run as proof too. Suggested, your choice: a pull-request run checks out the head commit (`ref: ${{ github.event.pull_request.head.sha }}`), so every pass proves `head_sha` and no base is needed; the push to `main` still compares the whole trees. Do not let an older run that tested a merge commit count under the new rule without the base check. Show a true fast-forward on GitHub with run links, in the report.
Added to Touches: nothing. Close PR #9 when done.

## Implementation notes
<!-- progress:start -->
- **Done:** Review 1, both fixes, merged at 14fbe82 (PR #11). (1) `changed` uses `--no-renames`; test `test_a_moved_file_is_not_documents_only` fails without it (mutation checked). (2) A pull-request run checks out its head commit; a pull-request run counts only if its job has that checkout step, so older runs that tested a merge commit never count; the base check is gone. Fast-forward shown: PR #11 run 46655679569 (full, green) then the same commit pushed to `main`, run 46658627303 skipped and named it. PR #9 closed. Links in `results/ci-test-levels/report.md`.
- **Next:** guru review.
- **Decisions:** push and manual runs count as before (they test their head_sha); manual runs always run everything; at most 40 job lists read.
- **Gotchas:** a fork's pull request checks out the fork's head through `repository:`; not exercised.
- **Resume:** none.
- **Not run:** no fork pull request; no manual dispatch.
- **State:** merged at 14fbe82; in review
<!-- progress:end -->
