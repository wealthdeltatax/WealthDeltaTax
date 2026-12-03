# 250: Repo size and history audit, with cleanup suggestions (analysis only)

- **Status:** done; retired 2026-12-03 (repo size audit: pack 339 MiB, 62 percent is dead history, growth is npz under results/; merged PR 39; decisions with the author)
- **Agent:** 6
- **Needs:** none
- **Length:** 2
- **Author/date:** K. Ogata with the guru, 2026-12-03
- **Depends on:** none
- **Read:** `results/` (screening npz, boundary, dashboard, final-run), `.gitignore`, `.github/workflows/model-checks.yml` (checkout depth), `project/agents/agent-code.md` (result-file rules)

## Goal
The repo's `.git` is about 357 MB and growing with every study (`results/screening/` alone holds about 45 MB of npz; `results/dashboard/index.html` is about 10 MB and is rebuilt often). The author does not know what size is sensible and wants the full outputs of runs kept on hand for comparison and data analysis, so Git LFS may be set up eventually. Measure, then suggest. **No rule is changed, nothing is deleted, no history is rewritten** in this brief.

## Design
1. **Measure.** In `results/repo-size/report.md`: `.git` size and packed size; clone time and size, full and `--depth 1`; the 30 largest blobs ever committed (path, size, first commit, still in the tree or not); size by top-level folder in the tree and in history; the biggest growth by month and by brief; files rewritten many times (rebuilt `index.html`, outputs.json, npz) and what each rewrite cost in history.
2. **Cost today.** What the size costs: CI checkout time per job (from the workflow logs of the last full run), local clone, GitHub limits in force (1 GB repo advice, 100 MB per file, warnings), headroom at the current growth rate.
3. **Classify the tree.** Every folder under `results/` into: small and kept (reports, csv, drivers), rebuildable from a committed driver (say how long a rebuild takes), irreplaceable (a read run's `outputs.json`, a baseline). Say which large files in the tree are tracked but rebuildable.
4. **Options, each with size effect, effort and risk:** (a) leave as is; (b) stop committing rebuildable large files from now on; (c) Git LFS for npz and full outputs (what to set up, GitHub's free allowance and price, how CI and agents fetch, what breaks for clones without LFS, how to migrate existing files with `git lfs migrate` and whether that rewrites history); (d) release assets or an artifact store for run outputs; (e) history rewrite with `git filter-repo` (what it would save, what it breaks: open PRs, branches, links to commits, run records that cite SHAs). Recommend one path and the order of steps.
5. **Full outputs on hand.** Propose a layout so every full run's complete `outputs.json` and any per-path data stay comparable (naming, index file, a small loader or compare script if one is missing) under the option chosen.

## Touches
`results/repo-size/` only. No change to `model/`, `.gitignore`, workflows or `AGENTS.md`.

## Acceptance criteria
- A measured table of the largest blobs and of growth by folder and by month.
- The classification of every `results/` folder.
- All five option rows filled with sizes, and one recommendation with an ordered plan.
- Nothing deleted, moved or rewritten (a diff outside `results/repo-size/` is empty).

## Report back
Change report as in `AGENTS.md`, plus the decisions the author must take.

<!-- progress:start -->
- **Done:** measured on a full clone (`analyse.py`: blobs, folders, months, days, briefs, rewrites, totals), classified the 51 `results/` folders, scratch-copy scenarios for filter-repo (A1) and LFS (D1), options table, recommendation, layout, `report.md`.
- **Next:** the author decides the items in "Decisions"; a separate brief for any rule change ((b) touches `agent-code.md` and `.gitignore`).
- **Decisions:** (1) the clone and tree were measured on 2026-12-03 as a snapshot. (2) A1 and D1 were run on copies only. (3) No price is quoted: GitHub's docs give none.
- **Gotchas:** the working clone is shallow, so `analyse.py` needs a full clone as its argument; for D1 remove remote-tracking refs before `gc` or the old npz stay reachable.
- **Resume:** `git checkout brief/250`.
- **Not run:** the account's plan check, release-asset limits, a re-measure of rebuild times.
- **State:** done, awaiting author decisions
<!-- progress:end -->

```
Change report
- Task: 250c repo size and history audit (analysis only)
- Files changed: results/repo-size/analyse.py, report.md, blobs_top30.csv, folders.csv, months.csv, days.csv, briefs.csv, rewrites.csv, totals.json, results_folders.json; this brief.
- What is different now: nothing in the repo behaves differently. Findings: pack 339 MiB (full clone 16 s, depth 1 12 s and 129 MiB); 62% of blob disk size is history-only, five dead paths hold about 197 MB; growth is npz under results/ (about 29 MB a day in the December studies, 118 MB of npz in the tree); LFS would save about 22% of the pack and not shrink an LFS-fetching clone; filter-repo would save 60% but change 94% of commit hashes. Recommended: (b) from now on, (d) with an index for full outputs, no LFS now, and a decision on (e) taken early.
- New or changed interfaces: none (analyse.py is read-only: python -I results/repo-size/analyse.py <full clone>).
- Acceptance criteria: measured table of largest blobs and growth by folder and month: met. Classification of every results/ folder: met. Five option rows with sizes and one recommendation with an ordered plan: met. Nothing deleted, moved or rewritten, diff outside results/repo-size/ empty: met apart from this brief file, which carries the required progress block and change report.
- Deviations from the brief: none. The brief's "about 357 MB" is 339 MiB (356 MB) in a full clone.
- Risks / follow-ups: one snapshot and a bursty growth history; scenario sizes are from copies; release-asset limits and the account plan were not checked.
- Instruction friction: none
- Verification: every figure in the report taken from the generated tables or the scratch-copy runs; check_agent_docs and build_lane_plan --check run before the commit; tests run on Actions.
- Overview sections likely needing an update: none.
- Merge: see the pull request
- Commit / branch: brief/250
```
