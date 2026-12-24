# Depends-on graph (all briefs)

| Brief | Folder | Depends on | Status |
|---|---|---|---|
| 001c | done | 003s, 004s, 005g, 006c, 008g, 010s | built (merged) |
| 002g | done | none | built (merged) |
| 003s | done | 002 (merged). Order: 1st of the cleanup set; independent of 004, 006, 008, so they may run in parallel. | built (merged) |
| 004s | done | 002 (merged); 003 only if both edit `deploy.yml` descriptions. Order: with 003, 006, 008 (parallel). | ready |
| 005g | done | 002. Order: guru lane, any time; must be merged before 001c starts. | built (merged) |
| 006c | done | 002 (merged). Does not wait for 001. Order: parallel with 003s, 004s, 008g. Must be merged before 010s, which renames th | built (merged) |
| 007w | done | author's paper rewrite. Order: last; nothing else waits on it. | dropped (obsolete under the restructure, 2026-11-17; retired) |
| 008g | done | 002. Order: guru lane; any time before 001c. | built (merged) |
| 009c | done | nothing open (148c merged; 057c paused and independent); the author's ruling of 2026-11-24 (remove from the tree, keep i | ready now (057c is paused and 148c has merged; 009c touches none of th |
| 010s | done | 006c (so the deletions happen at the old paths). Order: after 003s, which also edits the deploy workflow. | built (merged) |
| 011g | done | 001c (merged; synthesis in `docs/model-audit/synthesis.md`) | done (stages A to D complete; 040g D2 approved 2026-11-18); retired |
| 012r | done | 011g stages A and A2 (both passed) | built (merged 2026-11-17; retired) |
| 013g | done | 011g (model v3 design) for the data gate; 012r feeds it | done, retired 2026-11-17 (stages A to E passed; the rewrite runs as wr |
| 014g | done | 011g (A2 passed), 012r (merged), 013g stage B (merged). Runs in parallel with the other two of 014g, 015g and 016g. | built (merged and integrated 2026-11-17; retired) |
| 015g | done | 011g (A2 passed), 012r (merged), 013g stage B (merged). Runs in parallel with the other two of 014g, 015g and 016g. | built (merged and integrated 2026-11-17; retired) |
| 016g | done | 011g (A2 passed), 012r (merged), 013g stage B (merged). Runs in parallel with the other two of 014g, 015g and 016g. | built (merged and integrated 2026-11-17; retired) |
| 017s | done | 013g stage C (merged); part of 013g stage D. Runs in parallel with 2 (with 018s, 019s, 020w, 021s). | ready |
| 018s | done | 013g stage C (merged); part of 013g stage D. Runs in parallel with 2 (with 017s, 019s, 020w, 021s). | ready |
| 019s | done | 013g stage C (merged); part of 013g stage D. Runs in parallel with 2 (with 017s, 018s, 020w, 021s). | ready |
| 020w | done | 013g stage C (merged); part of 013g stage D. Runs in parallel with 2 (with 017s, 018s, 019s, 021s). | ready |
| 021s | done | 013g stage C (merged); part of 013g stage D. Runs in parallel with 2 (with 017s, 018s, 019s, 020w). | ready |
| 022r | done | 012r (merged), 014g to 016g (merged). Runs in parallel with 023r, 024r. | built (merged 2026-11-17; retired) |
| 023r | done | 012r (merged), 014g to 016g (merged). Runs in parallel with 022r, 024r. | built (merged 2026-11-17; retired) |
| 024r | done | 012r (merged), 014g to 016g (merged). Runs in parallel with 022r, 023r. | done, merged, retired 2026-11-17 (014g 11 met by the follow-up that re |
| 025w | done | 013g stages B and C (merged); `docs/restructure/shortcodes.md` and `docs/restructure/ids-map.md` (merged). Runs in paral | ready |
| 026g | done | 013g stages A to C; 017s to 021s and 025w (all merged); `outputs.yml` as amended by 025w | done, merged, retired 2026-11-17 |
| 027r | done | 012r and 022r to 024r (merged into `docs/model-v3/inputs.md`, 260 rows) | done, merged |
| 028r | done | 024r (merged). Runs in parallel with 027r. | ready |
| 029s | done | none (site.md approved) | done, merged 2026-11-18 (author accepted ids old-<stem> and the 15 men |
| 030c | done | none | done, merged 2026-11-18 (guru fixed the manifest units; rulings in `do |
| 031s | done | none | done, merged 2026-11-18 (author: merge the label; the revenue calculat |
| 032r | done | none | done, merged by the agent 2026-11-18; guru accepted the new input unit |
| 033c | done | 029s and 030c for real inputs (soft: build against the formats in the Read files and fixtures; wire to the real files wh | done, merged 2026-11-18 (the eight assumed formats accepted by the gur |
| 034c | done | none (reads `registry/pages.yml` if 029s has landed) | done, merged, retired 2026-11-18 |
| 035g | done | 011g (stages A, A2 and B passed; this is its stage C1). Starts now; item 4 waits for 036r. Stage C2 (architecture) is br | done: C1 approved by the author 2026-11-18 (retired) |
| 036r | done | none. Feeds 035g (stage C), which waits for it on the return module only. | done, merged, retired 2026-11-18 |
| 037c | done | none | done, merged 2026-11-18 (author answers: refund rule tau x loss; envel |
| 038c | done | none (reads `registry/inputs.json` if 030c has landed; otherwise `inputs.md`) | done, merged, retired 2026-11-18 |
| 039g | done | 035g (C1 approved), 037c, 038c, 036r (return module only) | done, approved 2026-11-18 (C1 approved 2026-11-18; 037c, 038c and 036r |
| 040g | done | 039g | done; retired |
| 041r | done | 036r merged (done); 035g items 1 and 4 decided | ready |
| 042r | done | 036r merged (done) | ready |
| 043r | done | none (032r merged; all literature PDFs are now in `Research/`) | ready |
| 044c | done | nothing open (009c merged); the author's answers of 2026-11-24 (below). `project/restructure/file-layout.md` is the 2026 | done, retired 2026-11-26 (umbrella; the reorganisation is complete: 16 |
| 045g | done | none (architecture approved 2026-11-18) | done, merged 2026-11-18 |
| 046c | done | none (architecture approved) | ready |
| 047c | done | 046 (the tests scaffold) | done, merged and retired 2026-11-18 |
| 048c | done | 047 | ready |
| 049c | done | none (can start at once) | ready |
| 050c | done | 048 | ready |
| 051c | done | 048, 049, 067, 068, 069 (all merged) | ready |
| 052c | done | 049, 050, 051 | done |
| 053c | done | 052 | ready |
| 054c | done | 052 | ready |
| 055c | done | 053, 054 | retired 2026-11-20 (merged `e4993a4`; the empty feasible region is car |
| 056c | done | 045, 046 | done (retired 2026-11-18) |
| 057c | done | 055 (merged), 056; for a complete `--final` file also 084c to 088c and the ruling in 089c (a provisional smoke run may s | done, merged 2026-11-26 (author: merge now; long runs `test_converge.p |
| 058c | done | none (045g and 056c are merged) | ready |
| 059r | done | none (043r is merged) | ready |
| 060c | done | none (B1 029s and B2 030c are merged; 032r and 043r supply the sidecars) | ready |
| 061s | done | none open (029s, the page registry, is merged) | ready |
| 062s | done | B1 (029s, merged) | ready |
| 063s | done | none (029s merged, so `registry/pages.yml` exists) | ready |
| 064s | done | none (B1, `registry/pages.yml`, is merged) | ready |
| 065g | done | none (058c and 060c are merged) | done, merged 2026-11-19 |
| 066c | done | none (048c is merged) | ready |
| 067c | done | 048c (merged), 066c (manifest rulings; they touch `build_gbr.py` and `manifest.json`, so run 067c after 066c merges); ** | done, merged and retired 2026-11-19 |
| 068g | done | none | done, merged 2026-11-19 |
| 069r | done | 067c (merged), 068g (merged) | done, merged and retired 2026-11-19 |
| 070c | done | none (067c and 051c are merged) | done |
| 071g | done | none (068g and 069r are merged) | done, merged 2026-11-19 |
| 072g | done | none | done, merged 2026-11-19 |
| 073c | done | 051c (merged), 072g (tail rows) | done (072g merged 2026-11-19) |
| 074c | done | 052c on branch `brief/052c-rework` (this brief continues on that branch), 073c (merged) | done, awaiting the author |
| 075c | done | none | ready |
| 076c | done | none | ready |
| 077c | done | none | ready |
| 078c | done | none (074c's table is on branch `brief/052c-rework`: `git show origin/brief/052c-rework:docs/model-v3/i1-gap.md`) | ready |
| 079g | done | none (053c's code change is separate and does not touch these files) | done, merged 2026-11-20 |
| 080r | done | none | ready |
| 081g | done | none | done, merged 2026-11-20 |
| 083c | done | 055c (merged to `main`, `e4993a4`). | retired 2026-11-20 (report `docs/model-v3/f1-diagnostic/report.md`) |
| 084c | done | 055c (merged, `e4993a4`) | retired 2026-11-20 (merged `b821489`) |
| 085c | done | 084c | retired 2026-11-20 (merged `4cc6a64`) |
| 086c | done | 084c | retired 2026-11-20 (merged `0c025e4`) |
| 087c | done | 084c | ready |
| 088c | done | 084c | retired 2026-11-20 (merged `13747b0`) |
| 089c | done | 084c, 088c, 083c, 140c (the household-arm diagnostic, 2026-11-23) and the author's ruling on the feasibility rule after  | ready (139c and 150c merged; design set 2026-11-23, below; block 1 don |
| 090c | done | none (084c merged) | retired 2026-11-20 (merged `4958609`) |
| 091g | done |  | done, merged 2026-11-20 |
| 092c | done | none (084c, 055c merged). Blocks 085c, 086c, 087c, 088c (they resume after this merges). | done; reviewed and retired 2026-11-20 |
| 093r | done | none (090c merged) | ready |
| 094r | done | 093r (merged) | ready |
| 095r | done | 093r (merged); runs in parallel with 094r | ready |
| 096r | done | 094r and 095r (both reported and reviewed) | ready |
| 097r | done | none | ready |
| 098r | done | none | done, merged 2026-11-21 |
| 099r | done | none | ready |
| 100r | done | none | retired 2026-11-21 (merged to main, guru review) |
| 101r | done | 097r, 098r, 099r, 100r (merged) | ready |
| 102r | done | 097r, 098r, 099r, 100r (merged); runs in parallel with 101r | ready |
| 103r | done | 101r and 102r (both reported and reviewed) | ready |
| 104r | done | 103r (merged) | ready |
| 105c | done | 102r (merged) | ready |
| 106c | done | 105c (merged) | ready |
| 107c | done | 106c (merged) | ready |
| 108c | done | 104r (merged), 106c (merged) | ready |
| 109c | done | 108c (merged), 107c (merged) | ready |
| 110c | done | 108c, 109c (merged) | ready |
| 111c | done | 110c (merged) | ready |
| 112r | done | 108c, 110c, 111c (merged) | ready |
| 113c | done | 112r (merged) | ready |
| 114c | done | 113c (merged: `tests/model_v3/fixtures/legacy_digest.json`) | ready |
| 115c | done | 114c (merged), 109c (pack v2) | ready |
| 116c | done | 115c, 114c, 113c (merged) | ready |
| 117c | done | 116c, 115c, 114c, 113c (merged) | ready |
| 118c | done | 117c, 116c (merged) | ready |
| 119c | done | 118c (merged) | ready |
| 120c | done | 119c (merged) | ready |
| 121c | done | 120c (merged) | ready |
| 122c | done | 121c (merged) | ready |
| 123c | done | 121c (merged) | ready |
| 124c | done | 123c (merged) | ready |
| 125c | done | 123c (merged); independent of 124c | ready |
| 126c | done | 123c (merged); 122c (merged) | ready |
| 127c | done | 124c (merged) | ready |
| 128c | done | 127c (merged), 132c (merged) | ready (start after 132c is merged: both touch `arm.py` and the ledger) |
| 129r | done | 125c (merged) | ready |
| 130c | done | nothing; best run when no research brief is writing under `docs/research/` | ready (released 2026-11-23: all agents free; low priority, no code dep |
| 131r | done | 129r (recorded); 125c (merged) | ready |
| 132c | done | 127c (merged), 120c (ledger) | ready (coordinate with 128c: both touch `arm.py` and the ledger; which |
| 133c | done | 132c (merged) | ready |
| 134r | done | 132c (merged) | research complete; awaiting author ruling |
| 135c | done | 128c (merged), 133c (merged) | ready (after 133c merges: both touch the hook and the kernel cap) |
| 136c | done | 124c (merged); independent of 133c (runs at the three grid points that complete) | ready |
| 137c | done | 127c, 132c, 133c (merged) | ready (after 133c merged) |
| 138c | done | 136c (merged), 137c, 135c | ready (after 137c and 135c: all three touch `arm.py`) |
| 139c | done | 134r, 131r (merged), 138c | ready (after 137c, 135c, 138c: the fund-return switch must exist first |
| 140c | done | 083c (archived), 126c (merged); the `market` fund case needs 138c | ready (can start now on the current arm; rerun the fund `market` case  |
| 145r | done | 129r (merged), 131r (merged) | ready (research only; can start now; feeds 147c and 148c) |
| 146r | done | 128c (merged), 129r (merged) | ready (research only; can start now; feeds 147c and 148c) |
| 147c | done | 119c, 124c, 125c (merged), 139c, 145r (merged, accepted), 146r (top-tail mapping) | ready (code; after 139c and the evidence in 145r and 146r; touches `ar |
| 148c | done | 132c, 133c, 128c (merged), 139c, 147c, 145r (merged, accepted), 146r (GDP process) | ready (code; after 147c and the evidence in 145r and 146r; touches `ar |
| 149c | done | 140c (the `safe` case merged: `docs/model-v3/f1-household/f1_household.py`), 083c (archived) | ready (read-only diagnostic; can start now) |
| 150c | done | 057c (blocks 1 to 2 on its branch), 124c, 128c (merged) | ready (after 057c block 3; can start the timing block now) |
| 151c | done | 057c (merged), 150c (merged), 044c/164c (merged; paths in this brief are now `model/model_v3/...`, `project/...`; map in | done, merged 2026-11-27 (byte comparison: the two quick files differ o |
| 152c | done | 179c (the profile says whether it is worth it), 171c | done, merged 2026-11-28 |
| 153c | done | 180c (the kernel spike report: if a compiled kernel makes an evaluation several times cheaper, fewer evaluations per roo | done, closed unmerged 2026-11-28 (bar not met: 1.44x against 2x; the o |
| 154c | done | 151c (both change `runner.py`, which is at its 360-line budget; do not edit it in parallel). 176c helps (bench) but does | done, merged 2026-11-27 |
| 160c | done | 044c R1 merged and reviewed; no other branch touching these paths | done, merged 2026-11-25 |
| 161c | done | 044c R1 merged and reviewed; no other branch touching these paths | done, merged 2026-11-25 |
| 162c | done | 160c, 161c and 165c merged (done 2026-11-25); no other branch open | done, merged 2026-11-25 |
| 163c | done | 162c merged | done, merged 2026-11-25 |
| 164c | done | 163c merged; read `website/notes/rehearsal-report.md` (164c section) | done, merged 2026-11-26 |
| 165c | done | 044c R1 round 2 merged (it is: the map and the checks are on `main`) | done, merged 2026-11-25 |
| 166c | done | nothing (089c, 149c, 140c are merged) | done, merged 2026-11-25 |
| 167c | done | 160c, 161c and 165c merged (done); no other branch may touch paths while this runs | dropped by the author 2026-11-25 before it started (stages run one at  |
| 168c | done | 057c and 164c (both merged 2026-11-26) | done in part, merged 2026-11-26 (workflow, fast, smoke, converge and a |
| 169c | done | 168c (workflow on main), 057c, 164c | retired 2026-11-26 (superseded by 170c and 172c; its branch work merge |
| 170c | done | 169c stage A (b), stage B and the difference report (branch `brief/169-numerics`, bb36bc25) | done, merged 2026-11-26 (author: merge now; gate G1 stays deselected i |
| 171c | done | 170c | done, merged 2026-11-28 |
| 172c | done | 170c merged to main 2026-11-26 (the branch is merged; start from main; stages A below are done: both CPU families green, | done, merged 2026-11-27 (converge run 45895885796: C2, C3, C4 passed;  |
| 173c | done | 164c (merged) | done, merged 2026-11-26 |
| 174r | done | nothing; read-only on the model and pack | done, retired 2026-11-26 |
| 175r | done | 174r (merged in part) | done, retired 2026-11-26 |
| 176c | done | none (runs alongside 151c and 171c; disjoint files) | done, merged and retired 2026-11-27 |
| 177c | done | 154c (the budget is set from its figure), 176c (bench) | done, merged 2026-11-28 |
| 178c | done | 154c (both change `run.py`; do not edit it in parallel) | done, merged 2026-11-28 |
| 179c | done | 151c, 154c, 176c | done, merged 2026-11-28 |
| 180c | done | 176c (bench). Stage A does not wait for 179c: if its profile has landed, read it; if not, a 10-minute `cProfile` of `eva | done, stopped after stage A (author: stop), merged 2026-11-27 (report  |
| 181c | done | 183c (split run on Actions), 171c (zero tolerance), 151c and 154c (byte-identical levers; merged first so the baseline c | done, merged 2026-11-28 (provisional baseline, not the first official  |
| 182c | done | none. Reads `run.py` as it is on main; 154c and 178c change it later, so the design names the seams, not line numbers. | done, merged 2026-11-27 (design in `results/182c-split-run/design.md`; open |
| 183c | done | 182c (design), 154c and 178c (both change `run.py`; build on top of them, not beside them) | done, merged 2026-11-28 (stages A to D; stage E dropped, 181c is the c |
| 184c | done | none (touches `project/tools/`, the open briefs' header lines, `project/lane-plan.html` and `project/STATUS.md`, none of | done, merged 2026-11-27 |
| 185r | done | none (the agent's first brief; also a test of the inbox and the note format) | done, closed 2026-11-27 |
| 186c | done | 151c (merged: `heads`), 154c (both change `runner/runner.py`, at its 360-line budget; do not edit it in parallel), 176c  | done, merged 2026-11-28 |
| 187c | done | none (statistics only; works on either numerics path; the pins are not touched) | done, merged 2026-11-28 (not yet run on Actions: `run_noise` untested) |
| 188g | done | 179c (it names what is left to speed up; the specification does not wait for the kernel spike). Evidence to read: the Op | done; retired 2026-11-30 (specification written and ruled by the autho |
| 189c | done | none (171c, 178c, 179c, 186c merged) | done, no model change (stop note), merged 2026-11-28 |
| 190c | done | 187c (noise by path count); 178c (`--parts`) and 189c are merged or in progress and only make it faster | done, merged 2026-11-28 (hosted-runner time not yet measured: `run_rou |
| 191c | done | none (152c touches the same evaluation path; if it merges first, build on it) | done, merged 2026-11-28 |
| 192c | done | none (190c merged: its study found the named values identical at 20, 200 and 1,000 paths) | done, merged 2026-11-28 (stopped at the proof; follow-up 193c) |
| 193c | done | 192c (proof, merged: O7, OD1 and OW2 read return paths; the other ids are scenario constants when the market-path switch | done, merged 2026-11-29 |
| 194c | done | 191c (merged: the finding), none else. Best merged before the first official run. | done, merged 2026-11-29 |
| 195c | done | 151c, 152c, 191c, 194c (merged); 153c (closed: root method is not the lever) | done, merged 2026-11-29 |
| 196c | done | 193c (merged: the support group runs at n paths, everything else at 1); 187c (the data-derived C1 limits and the method) | done, merged 2026-11-29 |
| 197c | done | 186c, 190c (merged: the map is 56 s at 20 paths, about 59 s at 50, so its cost is nearly path-independent); 192c (the ma | done, merged 2026-11-29 |
| 198c | done | 151c, 179c (the tornado runs at 3.5 to 4.1x its floor); 189c (array-pass rewrites gave 1 to 4%: do not repeat); 195c (so | done, merged 2026-11-29 |
| 199c | done | 177c (the timings by CPU); 181c (the final-run record of CPUs per job) | done, merged 2026-11-29 |
| 200c | done | 197c (merged: idea (e), the estimate and the profile), 192c, 193c, 195c (merged). 198c (tornado call count, Agent 5) is  | done, merged 2026-11-29 |
| 201c | done | 183c (split run), 181c (the record), 195c (merged: a root is now about 3.5x cheaper, so batch cost changes), 199c (merge | done, merged 2026-11-29 |
| 202c | done | 199c (merged: the run record has the CPU for single jobs but not for the 24 batches) | done, merged 2026-11-29 |
| 203c | done | 193c, 194c, 195c, 197c (merged); 201c (soft: even batches would improve its wall time, but it need not wait) | done, merged 2026-11-29 |
| 204r | done | none. Read first: `project/agents/agent-openai.md`, `project/inbox/README.md`, `project/decisions.md` entry of 2026-11-2 | done, merged 2026-11-29 |
| 205r | done | none. Read first: `project/agents/agent-openai.md`, `project/inbox/README.md`, `project/decisions.md` entry of 2026-11-2 | done, merged 2026-11-29 |
| 206r | done | 174r and 175r (done: the six retired taxes, the scripts and the held IFS workbook) | done, merged 2026-11-29 |
| 207c | done | 200c (merged: the batched walk this changes), 205r and 206r (evidence for A) | done; retired 2026-11-30 (guru review: criteria met as the author rule |
| 208c | done | 213c, 204r (precedents), 206r (bands) | done; reviewed and retired by the guru 2026-12-01 (E3 fixed before mer |
| 209c | done | 206r (per-tax link to wealth), 175r (history) | done; retired 2026-12-01 (guru review: criteria met; CI result and dif |
| 210r | done | 185r, 204r, 205r, 206r (done; the OpenAI notes' web figures are `unverified`) | done, merged 2026-11-29 |
| 211c | done | the speed-up programme (done), the friction triage of 2026-11-29 (`project/agents/friction-log-archive.md`, "Triage 2026 | done; retired 2026-11-30 (guru review: criteria met) |
| 212c | done | none. Do it before the artifacts of runs 46250340949 and 46291247976 expire on 2026-12-13 | done; retired 2026-11-30 (guru review: criteria met) |
| 213c | done | 207c (merged), 188g (revised specification) | done; reviewed and retired by the guru 2026-12-01 (early check reprodu |
| 214c | done | 207c (the finding), 213c (the consumer) | done; retired 2026-12-01 (guru review: criteria met; CI result and dif |
| 215c | done | 086c (the precedent for manifest amendments), 208c report 6.2 (the blocker) | done; retired 2026-12-01 (guru review: criteria met) |
| 216c | done | 213c, 208c, 214c, 215c, 219c | done; retired 2026-12-01 (guru review: criteria met after Review 1; di |
| 217c | done | 216c | done; retired 2026-12-02 (guru review: criteria met; report and merged |
| 218r | done | none | done; retired 2026-12-01 (guru review: criteria met; GOV.A gap closed  |
| 219c | done | 213c, 208c | done; retired 2026-12-01 (guru review: criteria met; CI result and dif |
| 220c | done | 168c (the Model checks workflow), 176c (bench) | done; reviewed and retired by the guru 2026-12-01 (CI green on main at |
| 221c | done | 214c (finding), 121c (the `paths` option) | done; retired 2026-12-02 (guru review: criteria met; pre-merge CI gree |
| 222c | done | 220c | done; retired 2026-12-01 (guru review: criteria met after Review 1; di |
| 223c | done | 221c part A (report on branch `brief/221-household-headline`: merge that branch first) | done; retired 2026-12-01 (guru review: criteria met; diff and CI resul |
| 224c | done | 223c | done; retired 2026-12-02 (guru review: criteria met; diff and CI resul |
| 225c | done | 222c | done; retired 2026-12-02 (guru review: criteria met; diff and CI resul |
| 226r | done | none | done; retired 2026-12-02 (guru review: evidence note met; the adult co |
| 227c | done | 226r, 217c (stage 1 report and driver) | done; retired 2026-12-02 (guru review: criteria met as the brief allow |
| 228c | done | 217c (retired; on `main` in `results/217c-screening/`: stages 1 and 2, 400 points per arm, per-path records and yearly series | done; retired 2026-12-02 (guru review: criteria met as the brief allow |
| 229c | done | 217c (retired; data in `results/217c-screening/`) | done; retired 2026-12-02 (guru review: criteria met; report read, no r |
| 230c | done | 228c (retired; `results/230c-dashboard/`), 217c data in `results/217c-screening/` | done; retired 2026-12-02 (guru review: criteria met; the 233c-based bu |
| 231c | done | 217c (retired) | done; retired 2026-12-02 (guru review: criteria met; 0 differences aga |
| 232c | done | 221c part B (the headline household run with market paths), 228c and 230c (the page) | done; retired 2026-12-02 (guru review: criteria met; headline tab from |
| 233c | done | 231c (retired; `results/217c-screening/sweep_series2.py`), 230c (the page that reads these) | done; retired 2026-12-02 (guru review: criteria met; 0 differences; fo |
| 234c | done | 221c part B (market paths in the headline run) | done; retired 2026-12-02 (guru review: criteria met; pull request 24 m |
| 235c | done | 217c data; the guru base-point read (below) | done; retired 2026-12-02 (guru review: criteria met; answer (b) with ( |
| 236r | done | 235c is the model side; this is the evidence | done; retired 2026-12-02 (OpenAI note OA-20261202-03 ingested to `rese |
| 237c | done | 235c and 236r (both retired) | done; retired 2026-12-03 (wealth growth of 1.1 percent a year moves th |
| 238c | done | 229c (a pause cannot undo a cut already made), 235c (retired: no fault on the receipts side) | done; retired 2026-12-02 (guru review: criteria met; no-rule point 0 d |
| 239c | done | 235c (retired: no fault, so no model fix to wait for; 237c may change the calibration later and a rerun then is cheap),  | done; retired 2026-12-03 (boundary located at 1,000 paths: x = 2.26%) |
| 240c | done | 217c, 233c (series and per-path records) | done; retired 2026-12-02 (guru review: criteria met; 0 differences aga |
| 241c | done | 221c, 234c (merged); full run 4 (`results/181c-final-run/2026-12-02-run4/`) | done; retired 2026-12-03 (I1 fix (dead threshold 1e-7) merged in PR 31 |
| 242c | done | 232c (the headline-run tab and its loader), 230c | done; retired 2026-12-03 (dashboard All outputs tab, acceptance criter |
| 243c | done | run 4 (0 of 3 points met their target), 221c (the feasibility map) | done; decided by default 2026-12-02 (option 1: schedules chosen on fix |
| 244c | done | 217c, 233c, 235c (retired); runs beside 237c, 238c (different questions) | done; retired 2026-12-03 (L drain diagnostics: real depletion by commi |
| 245c | done | none (best done while no other agent is changing `.github/workflows/model-checks.yml`) | done; retired 2026-12-03 (jobs, inputs and the full size renamed, old  |
| 246c | done | 235c, 238c, 240c (retired) | done; retired 2026-12-03 (phase two is about a third of the failures,  |
| 247c | done | 235c, 236r (retired), 237c (the driver override for wealth growth) | done; retired 2026-12-03 (reinvest sweep 0 to 100 percent of the yield |
| 248c | done | 235c (retired) | done; retired 2026-12-03 (only fixed real pounds (no indexation) keeps |
| 249c | done | 235c, 238c, 240c (retired) | done; retired 2026-12-03 (stylised rate and pace rules do not settle L |
| 250c | done | none | done; retired 2026-12-03 (repo size audit: pack 339 MiB, 62 percent is |
| 251c | done | 247c (retired; the reinvest driver), 239c (the 1,000-path boundary method), 241c | done; retired 2026-12-03 (headline cases run at 1,000 paths and three  |
| 252c | done | 237c, 247c (both retired), 235c (the F1 to F4 factors) | done; retired 2026-12-03 (the 237c and 247c gap is a class effect: all |
| 253c | done | 249c (retired; `results/249c-council-rule/council.py` and its two workflows), 247c (the reinvest override), 238c (brakes) | done; retired 2026-12-03 (council 2 by 2 at 247c s 50 and 85: only the |
| 254c | done | 247c, 235c, 236r | done; retired 2026-12-03 (247c double counts: the saving rule already  |
| 255c | done | 251c (`results/251c-headline-cases/`), 253c (`results/253c-council-two/`), 254c (`results/254c-double-count/corrected.py` and `mapping. | done; retired 2026-12-04 (corrected shares: growth 1.1 percent boundar |
| 256c | done | 255c (retired; `results/255c-council-corrected/`, `results/255c-headline-corrected/`), 253c (rules G1 to G5), 254c (the corrected  | done; retired 2026-12-04 (PR 46; stall rules S1 to S5 reach 0.00% fund |
| 257c | done | 255c, 254c, 252c, 241c | done; retired 2026-12-04 (PR 45; high-overlap boundary 3.19 and 4.88;  |
| 258c | done | 230c, 232c, 242c (the dashboard), 246c to 255c (data), 235c, 244c | done; retired 2026-12-04 (merged by agent 6 earlier; nine study tabs b |
| 259c | done | none (analysis; reads the legacy papers and the model) | done; retired 2026-12-04 (PR 48; WFR rebuilt from first principles: ra |
| 260c | done | 246c (phase two), 255c, 252c, 237c | done; retired 2026-12-04 (PR 49; nine taxes take 110 years at the 217c |
| 261c | done | none (research and arithmetic; no model run) | done; retired 2026-12-04 (PR 51; literature table, four of nine taxes  |
| 262c | done | 252c (retired; `results/252c-gap/`), 255c, 254c | done; retired 2026-12-04 (PR 54; hypothesis false: boundary unchanged  |
| 263c | done | 255c (retired; `results/255c-council-corrected/`), 253c (G1 to G5); read 256c (a council tuned to a stall) when it lands and  | done; retired 2026-12-04 (PR 52; FR3 and FR4 give zero fund failure in |
| 265c | done | 249c and 253c (the rate rules that failed), 255c | done; retired 2026-12-04 (PR 50; hypothesis not shown: L stays above 1 |
| 266c | done | 246c, 255c; read 261c (the efficiency table) if it exists | done; retired 2026-12-05 (PR 59; at equal pound pace the order does no |
| 267c | done | 232c (M7 headline) and 255c (corrected inputs) | done; retired 2026-12-04 (PR 53; median zone 0.93 to 1.07 at 20m; obse |
| 268c | done | the briefs listed in Needs; their reports say which ideas worked | done |
| 269c | done | 255c, 253c (reversals are counted), 256c if landed | done; retired 2026-12-05 (PR 58; re-entry valve halves fund failure bu |
| 270c | done | 255c (corrected inputs), 246c (the six, corporation tax among them); read 260c's report if it has landed, do not wait | done; retired 2026-12-05 (PR 57; corporate levy as a lever: boundary r |
| 271c | done | 259c (done) | done; retired 2026-12-05 (PR 60; priced state risk: WDT is not cheapes |
| 272c | done | 256c (done); 265c if landed (same driver family) | done; retired 2026-12-05 (PR 55; best detector D5_n10_m8: 13% hold on  |
| 273c | done | 259c (done) | done; retired 2026-12-05 (PR 56; non-payer crossings add 3.6 to 6.3% t |
| 274c | done | 267c (done) | done |
| 275c | done | none; best run when few agents are mid-brief (it edits the files they read), so start it when the author says | done; retired 2026-12-05 (PR 61; role-first names on branches, commits |
| 276c | done | 266c (done) | done |
| 277c | done | 266c, 268c, 276c (done) | done |
| 278c | done | 268c (done) | done |
| 279c | done | 278c (done) | ready |
| 280c | done | 278c (done), 279c (done) | review; pull request 72: relative 1e-12 in `assess` (the author ruled  |
| 281c | done | 259c (done), 271c (done) | underway; handover from agent 4 (out of tokens), see the note at the e |
| 282c | done | 258c (done), 268c (done) | ready |
| 283r | done | none (284c is the model side; this is the evidence) | ready |
| 284c | done | 270c (done), 283r (done) | review (PR open) |
| 285c | done | 268c (done), 270c (done), 284c | review (PR open) |
| 286c | done | 260c (done), 268c (done), 277c (done), 284c | ready |
| 287c | done | 268c (done) | ready |
| 288c | done | 268c, 277c, 279c (done), 280c, 284c, 285c, 286c, 287c (done), 293c, 294c, 295c, 296c (done: 293c, 296c); and the phased  | done (PRs 116, 140, 141, 145, 147, 153); the numbers are provisional ( |
| 289r | done | 281c (the welfare extension holds a part for this evidence) | ready |
| 290c | done | 281c, 289r (done) | ready |
| 291c | done | 275c (done) | ready |
| 292c | done | 268c, 279c, 287c (done) | ready |
| 293c | done | 284c (done), 285c (done) | ready |
| 294c | done | 260c (done), 268c (done), 286c (done) | ready |
| 295c | done | 268c (done), 279c (done) | review (PR open) |
| 296c | done | 268c (done), 287c (done) | ready |
| 298c | done | 293c, 296c (done); merge main first: 294c and 295c may change `arm.py` `_check` (one comparison) | ready |
| 299c | done | 293c, 296c, 298c, 300c (done). Stage 3 uses 294c's reshaped schedules and 301c's levy phase-in: read them when merged, o | ready |
| 300c | done | 296c (done) | ready |
| 301c | done | 285c, 293c (done); horizons past 100 years come from 295c when it is merged | ready |
| 302c | done | 190c, 222c, 245c (done) | ready |
| 303c | done | 296c, 298c, 300c (done) | ready |
| 304c | done | 213c, 219c (done) | ready |
| 305c | done | 296c, 300c, 303c (done) | ready |
| 306c | done | 294c, 295c, 298c, 301c (done) | ready |
| 307c | done | 293c, 298c, 301c (done) | ready |
| 308c | done | 268c, 295c, 299c (done) | ready |
| 309c | done | 299c, 303c (done) | ready |
| 310c | done | 299c, 301c, 304c | ready |
| 311c | done | 306c, 294c, 295c, 299c | ready |
| 312c | done | 307c (done) | done |
| 313c | done | 309c, 310c, 304c (done) | done |
| 314c | done | 308c, 268c (done) | ready |
| 315c | done | 305c, 296c (done) | done |
| 316c | done | 304c (done), 313c | done |
| 317c | done | 298c, 299c, 303c, 314c | done |
| 318c | done | 305c, 315c | done |
| 319c | done | 298c, 299c, 303c (done), 312c (smooth pace), 315c (`maj50`, M16b) | done |
| 320c | done | 306c, 313c | done |
| 321c | done | 306c, 311c, 314c (done) | done |
| 322r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 323r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 324r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 325r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 326r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 327r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 328r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 329r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 330r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 331r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 332r | done | `model-specs/lever-register.md` (the lever whose evidence this note supplies) | done |
| 333c | done | 311c (done) | done |
| 334c | done | `model-specs/lever-register.md` (contract), 333c (signed effects), 313c, 319c, 321c (done) | done |
| 335c | done | 307c (done), `research/notes/OA-20261208-01-*` | done |
| 336c | done | 213c (the L* target), 304c (fund cost), 313c (promise cover) in flight | done |
| 337r | done | 012r (the I-D9 method), 332r (done: no joint income and wealth table exists) | done |
| 338c | done | 335c (the finding), 307c, 255c, 268c | done |
| 339c | done | 313c (done), 309c, 310c, 304c | done |
| 340c | done | 336c (done), 207c, 213c, 338c | done |
| 341c | done | 338c (done), 255c, 268c, 335c, OA-20261202-03 (wealth over GDP evidence), OA-20261208-01 (no payer-specific rate) | done |
| 342c | done | 288c, 334c (the writer), `model-specs/hand-picked-point-draft.md`, `model-specs/lever-register.md` | done (PRs 162, 166, 168) |
| 343c | done | none | done |
| 344c | done | none | done |
| 345c | done | none | done |
| 346c | done | none | done |
| 347c | done | none | done |
| 348c | done | none | done |
| 349c | done | 340c (done), 336c (done), 341c | done |
| 350c | done | 349c (done), 336c (done), 341c | done (S1 PR 128, S2 PR 137 merged 2026-12-10) |
| 351c | done | 343c (done), 345c (done) | done |
| 352c | done | 343c (done), 345c (done) | done (PR 143 merged 2026-12-11) |
| 353c | done | 343c (done), 345c (done) | done (PR 134, PR 136 merged 2026-12-10) |
| 354c | done | 315c (done), 345c (done) | done (PR 130 merged 2026-12-10) |
| 355c | done | 315c (done), 345c (done) | done |
| 356c | done | 341c (done), 268c, 292c | done (PR 135 merged 2026-12-10; the author picks the headline x from t |
| 357r | done | `data/country-packs/GBR/receipts.csv`; `model-specs/swf-redesign.md` (Taxes, line 77); `model-specs/country-pack.md` | done |
| 358c | done | none | done |
| 359c | done | 356c (done), 350c (done), 293c, 310c | done (PR 138 merged 2026-12-11) |
| 360c | done | 350c (done), 336c | done (PR 139 merged 2026-12-11) |
| 361c | done | 360c (done), 336c | done (PR 142 merged 2026-12-11) |
| 362c | done | 358c (done), 354c (done) | done (PR 144 merged 2026-12-11; sizes provisional, see decisions) |
| 363r | done | `model-specs/assumptions-ledger.md`; `results/268c-council-scenario/pace-map-tranche.md`; `results/361c-fund-cap-fix/report.md`; ` | done (answered by OA-20261211-01) |
| 364c | done | 288c (done), 361c (done), 359c (done); 382c and 383c (read at S1: where failures start, how L grows); `model-specs/pace. | done |
| 365c | done | 345c (done), 358c (done), OA-20261211-01 | done (PR 146 merged 2026-12-11) |
| 366c | done | 362c (done), 316c, 359c (done) | done (PR 148 merged 2026-12-11) |
| 367c | done | 358c (done), 366c (done), 288c (for S2) | done (PRs 149, 159) |
| 368c | done | 359c (done), 366c (done) | done (PR 151) |
| 369r | done | OA-20261208-11; `model-specs/assumptions-ledger.md` (income by wealth, I-D9) | done (answered by OA-20261211-03) |
| 370c | done | 365c (done), 288c; 382c (the failure definitions it applies) | done |
| 371r | done | OA-20261208-01 to -12; `model-specs/effects.md`; `model-specs/capital-allocation-note.md`; 342c | done (answered by OA-20261211-04) |
| 372c | done | 348c (done), 288c, 367c | done (PR 161); the author has read the note (2026-12-12) and keeps it  |
| 373c | done | 359c (done), 361c (done), 366c (done), 288c (for S3 only) | done (PRs 150, 163) |
| 374c | done | 288c, 373c, 342c (for the effects comparison) | done; S1 PR 203, S2 PR 207, S3 PR 211 merged; closed by the author 202 |
| 375c | done | `model-specs/assumptions-ledger.md`, `model-specs/lever-register.md` (both done) | done (PR 152) |
| 376r | done | OA-20261208-01 to -12; `model-specs/effects.md`; 342c; 371r; 369r | done (answered by OA-20261212-02) |
| 377r | done | `results/308c-current-system-comparator/report.md`; 376r | done (answered by OA-20261212-03) |
| 378c | done | 288c; 377r; 376r; 342c; `results/308c-current-system-comparator/` | done |
| 379c | done | 342c; 369r; 376r; 288c; 364c (optional) | done; 342c's bracket is read (the failure map moves modestly, not in k |
| 380c | done | 288c (merged) | done (PR 155) |
| 381c | done | 288c (merged); 380c (same driver, sequential) | done (PR 156) |
| 382c | done | 288c (done); `results/181c-final-run/2026-12-11-run8/`; 370c (applies the result) | done (PR 157); the author's ruling on the proposed definitions is pend |
| 383c | done | 288c (done); 361c (done); 384r (the evidence on size and influence); 364c (the response) | done |
| 384r | done | `results/181c-final-run/2026-12-11-run8/run-record.md` (L over GDP); 383c reads the note | done (answered by OA-20261212-01) |
| 385c | done | 288c (done); 319c (done); 298c and 317c (the threshold path lever); 380c and 381c (done); 373c (the dashboard view waits | done |
| 386c | done | 364c (S2 merged); 385c (the threshold grid, read); 382c (the runway signal); 298c and 317c (the threshold path lever) | done |
| 387c | done | none | done |
| 388c | done | 370c (done); 382c (the axes) | done |
| 389c | done | 378c (done: the vintage moves no conclusion, the WDT relief was re-sized not re-solved); 372c (done) | done; S1 PR 178, S2 PR 195 merged 2026-12-13 |
| 390c | done | 383c S2 (found the gap); 389c (the same pack, independent) | done |
| 391c | done | 383c (done: why L grows); 361c (fund-cap-fix); 364c (the council control) | done |
| 392c | done | 288c (run 8, done); 364c, 370c, 380c, 381c, 342c (done); 385c; 386c; 388c; 389c; 391c | done; S1 PR 189, S2 PRs 199, 205 and 213 merged 2026-12-14 |
| 393w | done | 392c; 372c (done) | done (cancelled by the author 2026-12-13: the old papers are not being |
| 394c | done | 375c (done: the table of 436 rows); 389c (the pack rebase changes rows) | done; S1 PR 187, S2 PR 193 merged 2026-12-13 |
| 395r | done | 375c (done); 394c (the list of unsourced rows, soft) | done |
| 396c | done | 383c (done: why L grows); 391c (the stock cap); 364c (the council); `project/inbox/from-openai/` and `research/notes/OA- | done; S1 PR 185, S2 PR 190, S3 PR 202 merged 2026-12-13 |
| 397c | done | 294c (the schedule levers and the stored solves); 259c (`lam`); 286c (the effective-rate frontier); 249c (the 100% cap); | done; S1 PR 179, S2 PR 186 merged 2026-12-13 |
| 398c | done | 383c (done: the growth of L); 235c (the effective rate drifts down); 342c and 288c (the run 8 cells) | done |
| 399c | done | 364c (done: the pace control); 386c; 397c; 259c (`lam`); 382c (the failure axes) | done; S1 to S3 merged (PRs 182, 194, 210, 216); retired 2026-12-14 |
| 400c | done | 399c; 364c; 342c (the effects bracket); 382c (the failure axes) | done; S1 to S3 merged (PRs 182, 204, 220); retired 2026-12-14 |
| 401c | done | 383c (L reaches 1,000% of GDP; the return is I-D1a, 4.74% mean); 395r; 398c; 391c | done; PR 191 merged 2026-12-13 (PR 188 landed on a stacked base and wa |
| 402r | done | 395r (done); 390c and 389c use its findings; 394c (the sourceless rows) | done; delivered by the OpenAI agent as OA-20261213-07 to 16 and OA-202 |
| 403c | done | 388c (done: the headline printer, page and dashboard); 382c (the axes) | done; PR 196 merged 2026-12-13 |
| 404c | done | 389c (S1 merged; S2 the check run); OA-20261213-01 (the reconciliation with the merged pack); OA-20261212-18 | done; S1 PR 200, S2 PR 206 merged 2026-12-14 |
| 405c | done | 402r (S3 asked for it; the OpenAI agent cannot open the binary); 390c (done); OA-20261212-17, OA-20261213-03 and -04 | done; PR 201 merged 2026-12-13 |
| 406w | done | the merged reports (378c, 383c, 385c, 386c, 388c, 390c, 391c, 397c, 398c, 401c); 392c and 399c later | done; S1 PR 197 merged 2026-12-13; S2 not done: closed by the author ( |
| 407c | done | nothing; do it while few branches are open (the guru will say when) | done; S1 to S4 merged (PRs 208, 214, 221, 227); retired 2026-12-14 |
| 408c | done | 392c; 399c; 400c; 406w | done; PR 234 merged and retired 2026-12-15 |
| 409c | done | 398c; 392c; 399c; 400c | done; PR 237 merged and retired 2026-12-15 |
| 410c | done | 321c; 311c; 342c; 401c | done; S1 to S3 merged (PR 231); retired 2026-12-15 |
| 411c | done | 284c; 293c; 301c; 285c | done; merged (PR 229); retired 2026-12-15 |
| 412c | done | 399c; 293c; 411c | done; merged (PR 232, rebuilt from PR 230); retired 2026-12-15 |
| 413c | done | 401c; 392c; 408c | done; S1 to S3 merged (PR 228); retired 2026-12-15 |
| 414w | done | 406w; 399c; 400c; 408c | done; PR 243 merged and retired 2026-12-16 |
| 415c | done | 392c; 399c; 400c; 408c to 413c; 425c; 426c; 431c; 433c | done; PR 251 merged and retired 2026-12-18 |
| 416r | done | 395r; 394c; 402r | done; PR 263 merged and retired 2026-12-19 |
| 417c | open | none | ready (run 11 merged 2026-12-20); moved after run 11 (442c) as a separ |
| 418c | open | none | ready (run 11 merged 2026-12-20); moved after run 11 (442c) as a separ |
| 419c | done | 411c | done; PR 236 merged and retired 2026-12-15 |
| 420c | done | 407c | done; PR 235 merged and retired 2026-12-15 |
| 421c | done | 419c | done; PR 239 merged and retired 2026-12-15 |
| 422r | done | 413c | closed 2026-12-15 (author): the OpenAI note OA-20261215-01 is taken as |
| 423c | done | 413c; 401c | done; PR 240 merged and retired 2026-12-15 |
| 424c | done | 419c | done; PR 238 merged and retired 2026-12-15 |
| 425c | done | 421c; 419c | done; PR 241 merged and retired 2026-12-16 (switch off by default; the |
| 426c | done | 413c; 409c; 425c; OA-20261216-01 | done; PRs 242 and 247 merged and retired 2026-12-16 (S1, S2, S3 and th |
| 427c | done | OA-20261216-03; 426c; 431c; 433c | done; PR 249 merged and retired 2026-12-17 |
| 428c | done | 267c; 274c; 425c; 431c (the fund, for the population run's cells only; not a Need) | done; PR 250 merged and retired 2026-12-17 |
| 429c | done | 259c; 271c; 281c | done; PR 244 merged and retired 2026-12-16 |
| 430c | done | 354c; 259c | done; PR 245 merged and retired 2026-12-16 |
| 431c | done | 313c; 339c; 340c; 361c; 396c; 426c (S1, S2); OA-20261216-01; OA-20261216-02 | done; PR 246 merged and retired 2026-12-17 |
| 432c | done | 430c; 434c; 426c; 431c; 415c | retired 2026-12-18 without a run: absorbed into 434c as S5a (the house |
| 433c | done | 421c; 425c | done; PR 248 merged and retired 2026-12-17 |
| 434c | done | 430c; 428c (its measure, on `code/428c-declaration-thorough` until it merges); 433c; OA-20261216-03 | done; PR 253 merged and retired 2026-12-19 (S5 superseded: 443c merged |
| 435c | done | 410c; 415c (the grid's driver pattern); 430c; 434c; 431c | done; PR 252 merged and retired 2026-12-18 |
| 436c | done | 336c; 360c; 361c; 391c; 426c; 431c; 433c | done; PR 254 merged and retired 2026-12-18 |
| 437w | done | 415c; 435c; 436c; 428c; 434c; 414w | done; PR 258 merged and retired 2026-12-19 |
| 438c | open | 437w; 416r; 417c; 418c; 442c; 451c; 460r; 461c; 427c | hold; assigned to agent 6 (author, 2026-12-17); waits for the audits ( |
| 439r | done | 414w | done; reviewed twice by OpenAI (OA-20261218-01, -03), the guru's corre |
| 440c | done | 428c (the rough sweep, `results/428c-declaration-thorough/sweep.md`, now on `main`) | done; PR 255 merged and retired 2026-12-18 |
| 441c | done | 149c (the static phase comparison); 415c; 433c | done; PR 259 merged and retired 2026-12-18 |
| 442c | done | 415c (run 10: the design and driver this repeats); 416r (the source audit); 450c (the fund target); 437w; 434c; 435c; 44 | done; PR 271 merged and retired 2026-12-20; the chart series (R5) move |
| 443c | done | 434c (S1 to S4: the household-arm block driver, merged); 415c (run 10's per-path outputs); 435c (the R channel, 410c); 4 | done; PR 256 merged and retired 2026-12-19 |
| 444c | done | 443c (the model update and the definition); 415c (run 10's base); 435c (R); 434c; 436c; 433c | done; PR 260 merged and retired 2026-12-19 |
| 445c | done | 415c (run 10's base); 434c (the household arm's per-person net positions, merged PR 253); 443c and 444c (read only; this | done; PR 257 merged and retired 2026-12-19 |
| 446c | done | 415c (run 10's base); 436c (the fund's reserve and the identity); 443c (the smoothed-bill code); OA-20261218-10; the old | done; PR 270 merged and retired (squash c95ddfcd, 2026-12-20); the stu |
| 447r | done | 416r (S3 and S4 take this brief's notes as their web evidence) | done; retired 2026-12-19 (no PR: the reader's notes; R06 correction OA |
| 448c | done | 443c, 444c; 354c (the incidence of the nine); OA-20261219-11 | done; PR 261 merged and retired 2026-12-19 |
| 449c | done | 444c (found it); 443c | done; PR 262 merged and retired 2026-12-19 |
| 450c | done | 436c (the break-even fund F*); 336c, 361c, 391c (the caps and their release); 426c (the rule this may replace); 436c's r | done; PR 267 merged and retired 2026-12-20; verdict: the gap cap fails |
| 451c | open | none | hold; agent 2 after 466c (author, 2026-12-20); mechanical; start only  |
| 452r | done | 416r (the ledger and the ranked lists); 447r (the reader format and rules) | done; the reader's R10, B08 and file checks (OA-20261219-32 to -36) ap |
| 453r | done | 416r; 452r (for the last step) | done; PR 265 merged and retired 2026-12-20 |
| 454r | done | 416r; 452r; 453r | done 2026-12-20 17:40; the author's 23 rulings and the two answers (W1 |
| 455r | done | 452r, 453r (retired); 447r (the reader format) | done; PR 266 merged and retired 2026-12-20 |
| 456c | done | 450c (the verdict: no cap that follows the retired gap keeps the promise); 431c (the gate, `sustain_gate`); 436c (the br | done; PR 268 merged and retired 2026-12-20; verdict: no arm beats the  |
| 457r | open | 455r (retired); 458r and 459r say which of these are still needed after the agents have tried | ready; the author, when convenient (2026-12-20 18:10: after 462r the l |
| 458r | done | 416r, 455r (retired); OA-20261220-05 | done; PR 269 merged and retired 2026-12-20; all 364 open rows classifi |
| 459r | done | 455r (retired); 458r (which rows are retrieval problems) | done 2026-12-20; the reader's notes OA-20261220-08 to -11 (R12-A, -B,  |
| 460r | open | 454r (the rulings); 457r; 458r (the rows proposed for application without the author) | ready; agent 5 for the edits, the guru for the rules; 462r is merged,  |
| 461c | open | 442c (run 11: the design and driver this repeats); 454r to 460r (the source rulings); 417c and 418c (audit findings, if  | hold; agent 5 after 460r and 451c (author, 2026-12-20); Manual mode |
| 462r | done | 459r (the reader's notes, done); 458r (the classification); 455r and 453r (how earlier rounds were ingested) | done; PR 272 merged and retired 2026-12-20 (the ledger and the apply t |
| 463c | open | 442c (R2, R5: the export format); 437w (the statement); `results/230c-dashboard/` (the existing dashboard, which stays) | hold; agent 4 (author, 2026-12-20); waits for its Needs |
| 464c | open | 442c (the grid and export); 463c (the data layer and house style); `results/230c-dashboard/explorer-design.md` (parallel coor | hold; agent 4 (author, 2026-12-20); waits for its Needs |
| 465r | open | 462r (retired: it lists these seven rows as public pages no reader opened) | hold; OpenAI (the author runs it with the reader when convenient; 2026 |
| 466c | open | 442c (retired: run 11 stages done, R5 code built and dry-checked, series not produced) | ready; agent 2 (author, 2026-12-20), Manual mode |
