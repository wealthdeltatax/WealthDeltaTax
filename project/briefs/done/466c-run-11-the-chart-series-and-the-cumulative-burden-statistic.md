# 466c: Run 11, the chart series and the cumulative burden statistic

- **Status:** done; PR 274 merged and retired 2026-12-21; the series (38.6 MB, sha256 fc3219b2...05af) committed at results/442c-run11/export/series.csv.gz; item 3 moved to 472c
- **Agent:** 2
- **Needs:** none
- **Length:** 1
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 442c (retired: run 11 stages done, R5 code built and dry-checked, series not produced)
- **Read:** `results/442c-run11/report.md` "Not done"; `results/442c-run11/export.py`, `measures.py`, `design.md`; `project/inbox/from-openai/OA-20261220-15-cumulative-r1-burden.md`

## Goal
1. **R5 series.** Run 11's six stages are done and the per-job `.npz` fragments with the `ser_*` sketches are in the workflow artifacts (runs 50651482874, 50654244055, 50657045651, 50657053841, 50657062119, 50657070670). The sandbox cannot reach the artifact host, so add an Actions job that downloads those artifacts and runs `export.py --series`. Estimate 22.1 MB gz. Under 25 MB: commit `results/442c-run11/export/series.csv.gz` and the manifest block. Over: workflow artifact with its hash in `manifest.json`. Report the real rows and bytes. Check the artifacts still exist (retention); if they have expired, say so and re-run only the stages needed.
2. **Block headline.** Read the block (beneficiary block share) from the series and add it to `report.md` as a short addendum with the verdict against run 10.
3. **Optional, the author decides first:** the cumulative burden statistic of OA-20261220-15: `100 * sum(net) / mean(w0)` over years 1 to 30 and 31 to 100, per line and path, weighted as the existing R1. It needs the base R1 jobs re-extracted (the arrays are not kept). Reporting only; nothing under `model/` changes. Do not start it without the author's yes.

## Done when
`series.csv.gz` (or its artifact and hash) is in place, the block verdict is written, tests pass, and the change report says the real size.

## Out of scope
Any model change; the chart generator (463c).

## Author's decisions (2026-12-20 23:52)
Item 3 (cumulative burden): yes, moved to its own brief 472c (it needs a long re-extraction and must follow the 451c rename; keeping it here would block 451c). Series location: the author commits `series.csv.gz` himself; the manifest's location line is updated then. Block digit check against run 10: skipped. 466c retires with items 1 and 2.
