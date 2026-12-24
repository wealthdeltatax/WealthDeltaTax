# 250c: repo size and history audit

Analysis only. Nothing was deleted, moved or rewritten, and nothing outside `results/250c-repo-size/` changed. Measured on 2026-12-03 on a full clone of `main` plus all 78 remote branches (1,421 commits, 0 tags). Script `analyse.py` (read-only, `python -I results/250c-repo-size/analyse.py <full clone>`); tables `blobs_top30.csv`, `folders.csv`, `months.csv`, `days.csv`, `briefs.csv`, `rewrites.csv`, `totals.json`, `results_folders.json`. "Raw" is the uncompressed blob size; "disk" is the object's size in the pack, which is what a clone pays. A delta's disk size depends on what it is stored against, so disk figures per file are a guide, not an exact share.

## Answer
- **The size today is not a problem and the one thing that matters is a shape, not a number.** The pack is 339 MiB (GitHub reports 342 MB), well under GitHub's 1 GB advice and 5 GB "strongly recommended" ceiling. No file is near 50 MiB in the history of a kept path except `wid_long.csv` (52.9 MB, over the 50 MiB warning line; it is in the tree under `data/wid/` and costs 3 MB on disk).
- **62% of the pack (218 of 354 MB of blob disk size) is blob versions that are no longer in the tree.** Five dead paths hold about 197 MB: `model/OUTPUTS` 86.5, `model_v2/audit_d0` 56.9, `model_v1/OUTPUTS` 25.7, `site/tools` 16.0, `model_new_2/SS` 12.3 (plus `model_v2/wid_out` 5.4). They are history only; a rewrite is the only way to remove them.
- **The growth that continues is npz files under `results/`:** 118 MB of the 153 MB `results/` tree. December's studies added about 29 MB a day while they ran (217c 24.9, 247c 15.1, 237c 14.8, 246c 5.0 MB), and 84 MB in the two days 2 to 3 December. At that rate the 1 GB advice is reached in about 3 weeks of continuous studies; at the whole-period average (about 100 MB a month) in about 6 months.
- **Git LFS saves little here** (about 76 MiB of the 339, 22%, and the LFS store then holds 111 MB, so a clone that fetches LFS data does not shrink), and it breaks clones and CI that skip LFS. **`filter-repo` saves most (339 to 135 MiB, 60%) but rewrites 94% of the commit hashes** and is the author's call.
- **Recommendation:** (b) now, (d) for full run outputs, an index and a layout (section 5), LFS not now, and a decision on (e) taken once, early, with the cost in section 4 in view.

## 1. Measurements
**Clone and `.git`**
| | Time | Pack size |
|---|---|---|
| Full clone (all branches) | 16.1 s | 339.2 MiB (`.git` 340 MB, 17,348 objects) |
| `--depth 1` | 12.3 s | 128.6 MiB |
| This session's working clone (depth 50) | | 228 MiB (`.git` 268 MB) |

Working tree about 514 MB (`data/` 273 MB raw and `results/` 153 MB). Trees and commits are 1.2 MB: the pack is blobs. A depth-1 clone is still 129 MiB because the current tree is itself 136 MB on disk. All times are from this sandbox through the proxy and are indicative.

**Blobs:** 8,401 blobs, 1,095 MB raw, 354 MB on disk; 135.6 MB of that disk size is in blobs that are in the HEAD tree and 218.3 MB is not.

**The 30 largest blobs ever committed** (`blobs_top30.csv` has path, size, first commit, date, still in the tree). Raw MB, disk MB in brackets, abridged:
| Raw MB (disk) | Path | First seen | In tree now |
|---|---|---|---|
| 52.9 (3.0) | `model_new_2/wid_out/wid_long.csv` (now `data/wid/`) | 11-15 | yes (moved) |
| 35.9 (0.6) and 12 more WAS dictionaries 8 to 26 | `docs/research/data/129r/ukda_data_dictionaries/*.rtf` (now `data/`) | 11-22 | yes (moved); 100:1 compression, about 3 MB for all |
| 33.2 (33.2) | `model_new_2/audit_d0/Research/5a SaezZucman2016.zip` | 11-15 | no |
| 29.0 (10.4) | `model_new_2/SS/sweep_out/all_windows.csv` | 11-15 | no |
| 21.9 (19.5) | `.../5c SaezZucman2016QJEAppendix.pdf` | 11-15 | no |
| 10.4 / 10.1 / 10.0 / 9.7 / 8.5 (1.6 / 0.0 / 0.9 / 2.1 / 0.1) | `results/230c-dashboard/index.html`, five versions | 12-02 to 12-03 | latest yes |
| 5.6 (5.3), 4.9 (4.4) | `Research/…IFS_Green_Budget…pdf`, `Koster_How-do-households…pdf` | 11-18 | no (moved) |
| 4.8 (4.6) | `results/246c-phase-two/phase_two_series.npz` | 12-03 | yes |
| 4.8 (1.4) | `model/OUTPUTS/VAL/val_data.json` | 10-16 | no |
| 4.0 (2.7) | `results/217c-screening/legacy_2_N_paths.npz` | 12-02 | yes |

By raw size the large items are papers (pdf, zip) and RTF dictionaries; by disk size the npz files and the dead `model*/OUTPUTS` outputs cost far more, because npz is already compressed and does not delta.

**Size by folder** (`folders.csv`; history counts each distinct blob once at its first path):
| Folder | Tree MB | History raw MB | History disk MB |
|---|---|---|---|
| `model/` (97 files in tree; mostly the dead `OUTPUTS`) | 0.8 | 151 | 113.7 |
| `results/` | 153.3 | 184.6 | 88.0 |
| `model_new_2/` (gone from tree) | 0 | 198 | 78.2 |
| `Research/` (gone) | 0 | 35 | 30.0 |
| `site/` (gone) | 0 | 29 | 18.4 |
| `docs/` (gone, moved to `data/`, `literature/`) | 0 | 299 | 13.6 |
| `literature/` | 73.5 | 35 | 3.7 |
| `project/`, `tests/` | 3.1, 2.2 | 34, 33 | 1.4, 0.7 |

Within `results/` (tree MB / history disk MB): `screening` 66.1 / 34.4, `reinvest` 21.7 / 15.1, `wealth-growth` 19.5 / 14.7, `dashboard` 15.6 / 11.6, `phase-two` 5.7 / 5.0, `household-arm-run` 4.9, `commitment-brake` 3.1 / 1.9, `boundary` 2.8, `converge` 2.3, everything else under 2 MB each (together about 9 MB).

**Growth by month** (disk MB of blobs first committed that month; `months.csv`):
| Month | New blobs | Raw MB | Disk MB | Biggest folder |
|---|---|---|---|---|
| Aug | 741 | 47 | 16.9 | `site` 16.1 |
| Sep | 1,507 | 184 | 108.9 | `model` 105.2 |
| Oct | 33 | 16 | 8.5 | `model` 8.1 |
| Nov | 5,163 | 649 | 133.2 | `model_new_2` 78.2 |
| Dec (1st to 3rd) | 957 | 198 | 86.5 | `results/217c-screening` 34.4 |

**Growth by brief** (`briefs.csv`, by the brief number in the first commit's message). 3,337 blobs and 246 MB of disk are in commits that name no brief (September's `model/`, November's `model_new_2/`, imports). Of named briefs: 217c 24.9 MB (`results/217c-screening`), 247c 15.1 (`reinvest`), 237c 14.8 (`wealth-growth`), 246c 5.0 (`phase-two`), 129r 5.0 (research data), 233c 5.0, 231c 4.6, 228c 3.0, 230c 2.9, 242c 2.7. Per day (`days.csv`): 2 Dec 46.4 MB and 3 Dec 38.2 MB, 46 and 38 MB of it under `results/`; every other day since 15 Nov except 15 Nov (81, the `model_new_2` import) and 18 Nov (27) is under 7 MB.

**Files rewritten many times** (`rewrites.csv`): `results/230c-dashboard/index.html` has 5 versions over 10 commits: 48.7 MB raw but only **4.8 MB on disk**, because git delta-compresses the html well (about 1 MB per rebuild). It is a modest cost in git and would be the worst case in LFS (see option c). The next most rewritten files are deleted `model/OUTPUTS/VAL/*.png` (2 to 4 versions, 1 to 4 MB each). No `outputs.json` or npz has more than one version: studies write new files rather than overwrite, so rewrite cost is not today's problem; **new files are**.

## 2. Cost today
- **CI checkout:** all 14 jobs in `model-checks.yml` use `actions/checkout@v4` with `fetch-depth: 0`. Measured from six sampled jobs of the latest runs: 9 to 15 s per job (median 10 s), about 2% of job time. A shallow checkout would save a few seconds per job; it is not worth a change. A final-size full run takes about 64 min on Actions in its split jobs, so checkout is noise.
- **Local clone:** 16 s full, 12 s shallow in the sandbox. Fine.
- **GitHub limits** (from GitHub's docs, fetched 2026-12-03): a warning above 50 MiB per file, a block above 100 MiB; repo size ideally under 1 GB and under 5 GB strongly recommended; a push is limited to 2 GB. No file in the tree is near the block. One file (`data/wid/wid_long.csv`, 52.9 MB raw) is over the 50 MiB warning line and in the tree; it compresses to 3 MB, and GitHub measures the raw size at push. Repo size now: 342 MB, about a third of the 1 GB advice.
- **Headroom:** 658 MB to the 1 GB advice. At the study-sprint rate (29 MB a day, 2 to 3 December) that is 23 days; at the average since August (about 100 MB a month) 6 to 7 months; the 5 GB ceiling is far beyond either. The growth is lumpy: one study can add 25 MB (217c) and four studies in three days added 60 MB. Neither the clone time nor CI time is a cost today. **The real costs are a slower growth curve for every future clone (each npz is carried by every clone for ever) and the risk that the advice limit is reached, not anything felt now.**

## 3. Classification of `results/`
Every one of the 51 folders is in one class (details of size, extension and drivers per folder in `results_folders.json`). Rebuild times are the recorded `seconds` fields in the run JSON where one exists; the household arm is deterministic at a fixed seed (the 246c equality check reproduces a stored run exactly on the same code state), so "rebuildable" means by the same code state, and a later change to `model/` can change the numbers (as 241c did for one dust path).

**A. Small, kept (reports, csv, json, drivers).** Under 2 MB each and 9 MB together; never worth touching: `final-run` (1.9 MB), `057c-evidence`, `cell-baseline` (1.7, of which `cell_paths.csv` 1.5), `household-headline`, `speedup`, `194c-final-run`, `reserve-diagnostic`, `l-diagnostics`, `of1-ck1`, `f1-household`, `index-sensitivity`, `death-phases`, `household-vs-legacy`, `tornado`, `household-faults`, `population`, `rate-trace`, `household-arm-account`, `retired-tax-switch`, `p-trace`, `195c-evidence`, `returns`, `run-cost`, `household-refunds`, `replacement-time`, `split-run`, `fund-waterfall`, `household-arm-validation`, `153c-evidence`, `fund-cap`, `f1-diagnostic`, `wealth-ratio-diagnostic`, `naming`, `household-arm-lien`, `194c-evidence`, `fund-running-cost`, `feasibility-map`, `legacy-refund-floor`, `ci-test-levels`, `169c-numerics`, `wiring`, `kernel-wiring`.

**B. Irreplaceable.** `final-run`, `194c-final-run`, `057c-evidence`, `234c-household-headline/quick` (the `outputs.json` files that tests and CI read, and the records `181c-final-run/README.md` indexes), `cell-baseline/inputs_used.json` (read by a test), `household-arm-run` (4.8 MB of csv, 60 files, **no driver in the folder**: cannot be rebuilt from here). All small (about 10 MB). Keep in git for good.

**C. Rebuildable from a committed driver, and large (the 118 MB of npz).** Folder, npz size, driver, recorded rebuild time:
| Folder | MB (npz) | Driver | Rebuild |
|---|---|---|---|
| `screening` | 64.1 | `sweep.py`, `sweep_series2/3/4.py` | 36 min recorded (the longest) |
| `reinvest` | 21.0 | `run.py` | 5.6 min |
| `wealth-growth` | 19.2 | `run.py` | 3.9 min |
| `phase-two` | 5.5 | `run.py` | 1.2 min |
| `commitment-brake` | 2.9 | `brake.py` | 4.4 min |
| `boundary` | 2.7 | `boundary.py` | not recorded |
| `converge` | 2.3 | **none in the folder** | unknown |
| `dashboard` (`index.html` 10.4 MB, png 5.0) | 15.5 | `build.py` from the folders above | seconds, but it reads `screening` npz |

**Caveat that changes the rule:** 27 study scripts read committed npz files from earlier studies (for instance 246c's `run.py` and 247c's `tables.py` read `screening/household_2_X_*.npz`). So the `screening` npz are **baselines other studies chain on**, rebuildable in 36 minutes but only on the code state that made them. `tests/project/tools/test_dashboard_build.py` also reads `results/217c-screening` npz through `230c-dashboard/build.py`. Tests and CI otherwise read only small json (class B). `converge` and `household-arm-run` have no driver and so are class B in practice for anything that is not regenerated.

**The tracked-but-rebuildable large files** are therefore: all npz above (118 MB), `230c-dashboard/index.html` (10.4 MB, a build product) and its png (5 MB). Together 133 MB of the 153 MB, i.e. 87% of `results/`.

## 4. Options
Sizes are measured on scratch copies (never on the working repo): A1 is `git filter-repo --invert-paths` of `model/OUTPUTS`, `model_v2`, `model_v1`, `model_new_2`, `site/tools`; D1 is `git lfs migrate import --everything --include="*.npz"`.

| Option | Size effect | Effort | Risk |
|---|---|---|---|
| **(a) Leave as is** | None. Pack 339 MiB, growing at 29 MB a day in a sprint, 100 MB a month on average. 1 GB advice in 3 weeks to 6 months. | None. | Low now. A clone that grows each study forever; each npz is carried by every clone and agent session for the repo's life. |
| **(b) Stop committing rebuildable large files from now on** (keep small csv and json summaries, a `.md` with the rebuild command, a hash of the npz; npz kept as an Actions artifact or release asset, see d) | Saves what the studies would add: about 60 to 80% of a study's 5 to 25 MB (the npz). Existing 118 MB stays in history. Growth falls to about 1 to 3 MB per study. | Small: a rule in `agent-code.md` and `.gitignore` (both outside this brief, so the author must authorise), and a one-off decision for the 27 scripts that chain on committed npz (rebuild or fetch the baseline first). | Low to medium. A study that needs an old npz must fetch or rebuild it; stale baselines if the code moves. The dashboard build and its test read `screening` npz, so those must stay or the test must change. |
| **(c) Git LFS** for `*.npz` and full outputs | Scenario D1 on a copy: git pack 339 to 263 MiB (76 MiB saved, 22%); LFS store 111 MB (92 objects). **A clone that fetches LFS data is no smaller than today (263 + 111 > 339).** It helps only clones that skip LFS and future growth. LFS stores whole files, so a rebuilt `index.html` would cost about 48.7 MB in LFS against 4.8 MB in git: it must stay out of LFS. | Medium. `.gitattributes` rule, `git lfs install` for every agent environment, `lfs: true` in the checkout of every CI job that reads npz (the dashboard-build test does), `git lfs migrate import` for the old files. | **Rewrites history** if migrated (all 1,421 commits changed in the scratch test); not migrating leaves the old npz in git and saves only future growth. GitHub's free LFS allowance: **10 GiB storage and 10 GiB bandwidth** a month for Free, Pro and Free-for-organisations (250 GiB each for Team and Enterprise). Bandwidth counts CI downloads, source archives and forks against the repo owner: 14 CI jobs fetching 111 MB is 1.5 GB per CI run, so 6 or 7 full CI runs use the 10 GiB. Over quota with no payment method, clones get pointer files only and pushes are blocked. GitHub's docs give no dollar price (pricing calculator only), so none is quoted. A clone without LFS gets pointer files, which breaks study scripts that chain on npz. |
| **(d) Release assets or an artifact store for run outputs** | Same saving as (b) for the files moved: 118 MB of npz out of git for good if also removed from the tree, 0 added from now on. Per-asset and total limits of releases were not checked here (to confirm before use); Actions artifacts expire (90 days by default) and so are not a store. | Medium. A small upload and fetch script (`gh release upload`, `gh release download`) and an index with sha256 per file (section 5). | Low to medium. Network dependency: the workspace shell reaches only allow-listed hosts (usually package registries and GitHub), so GitHub releases are the likely workable host, to be confirmed; an asset can be deleted by mistake, and nothing in the git history guarantees it exists, so the index must hold the hash and the rebuild command. |
| **(e) History rewrite with `git filter-repo`** | Scenario A1: **339 to 135 MiB (60%)**. Five dead paths account for 197 MB. | Small to run (seconds), large to coordinate. | **Breaks:** 1,338 of 1,421 commit hashes change (83 unchanged), 8 empty commits are pruned; all 4 open PRs and all 78 remote branches must be rebased or recreated; every link to a commit changes; about 95 text citations of "commit/sha" in the repo and **39 results JSON files with a `"commit"` key** (run records) then point at hashes that no longer exist, and the record would have to carry the old-to-new commit map (`filter-repo` writes `commit-map`). Needs a force-push to `main` and a re-clone for every collaborator and agent. Irreversible after others have fetched. |

Each rewrite option also invalidates the brief's own premise that history is the record: run records cite a commit to say which code state made a number. A rewrite with a kept commit map and a one-line note per record is a manageable cost, but it is a cost the author must choose.

### Recommendation and order of steps
1. **Decide on (e) first, once, and soon.** The five dead paths are 60% of the pack and will not grow; the cost of a rewrite is lowest now (4 open PRs, 38 PRs in all) and rises with every study that cites a SHA. If the author wants the saving, do it **before** any other history-touching step (LFS migrate would also rewrite and should not be done twice). If the author does not want the churn, skip it: 339 MiB is not a problem.
2. **(b) from now on**, the cheapest saving: new studies commit the small csv and json summaries, the driver, the report and a `rebuild.md` line (command, commit, seed, minutes) and do **not** commit npz. This changes `agent-code.md` and `.gitignore`, which are outside this brief, so it is a separate brief for the author to approve.
3. **(d) for the full outputs worth keeping** (section 5): upload to a release (`runs-<date>` tag) and record the sha256 in the index; keep `outputs.json` files (0.38 MB each) in git.
4. **Baselines that others chain on** (`screening` 64 MB): keep in git for now (one-off cost already paid; moving them needs the dashboard test and 27 scripts reworked). Revisit after step 2 has run for a few studies.
5. **Do not set up LFS now.** It saves 22% of the pack, does not shrink an LFS-fetching clone, adds a 10 GiB bandwidth risk and a way for clones to break; (b) plus (d) give the same future saving without it. Revisit only if the author wants npz data to stay inside one clone.
6. **Review in three months** with `analyse.py` (it is re-runnable): the numbers to watch are the pack size and the monthly disk growth in `months.csv`.

## 5. Full outputs on hand: a layout that works under (b) plus (d)
The aim is that every full run's complete `outputs.json` and any per-path data stay comparable.
- **In git (small, always there):** `results/181c-final-run/<YYYY-MM-DD>-run<N>/outputs.json` (0.38 MB each; 13 distinct files today, so about 5 MB; at one a week it is 20 MB a year) and a `meta.json` beside it with `run_id`, `commit`, `seed`, `paths`, `arm`, `seconds`, `status`. The folder already exists and `181c-final-run/README.md` already indexes records (record, brief, run id, SHA, status; baseline `2026-11-29-run2`); keep that name pattern.
- **Index:** one machine-readable `results/181c-final-run/index.csv` (record, brief, run id, date, commit, paths, seconds, sha256 of `outputs.json`, `paths_asset` name, `paths_sha256`, `paths_where`). The README table can be generated from it.
- **Per-path data (large):** one npz per run named `<run id>_paths.npz` (and `_series.npz` where kept), uploaded to a release tagged `data-<run id>`; the index holds the file name, size and sha256, and `meta.json` the rebuild command. A fetch script checks the hash after download.
- **Comparable by construction:** each `outputs.json` carries the schema version, the commit and the parameters, so two runs compare only if their `schema`, `paths` and `arm` match; the compare tool refuses otherwise.
- **A small loader and compare script is missing:** none was found in `project/tools` or `model/model_v3/out` (the existing tools read single runs). Proposal for a separate brief: `project/tools/runs.py` with `list` (index), `get <id>` (fetch and verify the per-path asset), `diff <idA> <idB>` (keys of `outputs.json`, absolute and relative difference, flags the ones above a tolerance), run with `python -I`. It would not write the run files, only read them.

## What the author must decide
1. **Rewrite history (e) or not.** Saves 60% of the pack (339 to 135 MiB) and changes 94% of commit hashes, breaks 4 open PRs, 78 branches and the SHA citations in run records. Recommended only if the size is felt to matter; today it is not forced.
2. **Authorise (b):** a new rule, "no npz for rebuildable studies; summaries and a rebuild line only", in `agent-code.md` and `.gitignore` (one brief), and what happens to the 27 scripts that chain on committed npz.
3. **Where full outputs live (d):** release assets on this repo, or another store; and whether `screening` stays in git as the baseline.
4. **LFS:** the recommendation is no. If the author wants it anyway, the plan is `*.npz` only, `lfs: true` on the 14 checkout steps that need it, no migrate of old files, and a check of the plan the account is on (10 GiB bandwidth on the free plans).
5. **Whether to commit the loader and index brief** (section 5) and accept the layout.

## Limits
- One snapshot (3 December). Disk sizes of deltas depend on the pack and change with a `gc`. The scratch-copy scenarios (A1, D1) are measured on copies and not on the working repo; D1 was repeated after a first run that wrongly kept the old npz reachable through remote-tracking refs.
- Clone times are from this sandbox through the proxy and are not typical of a laptop. CI checkout time is six sampled jobs, not all.
- GitHub's limits are from its documentation on 2026-12-03 and may change; no price is quoted because the docs give none. The account's own plan (and so the LFS allowance that applies) was not checked; the repo is public and owned by a user account.
- Growth rates come from a short, bursty history (the first study sprint); the projection is a range, not a forecast.
- Rebuild times are the recorded run times, not re-measured; `boundary` and `converge` have none (and `converge` no driver).
