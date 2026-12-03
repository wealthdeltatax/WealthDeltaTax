# 250: Repo size and history audit, with cleanup suggestions (analysis only)

- **Status:** ready
- **Agent:** none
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
