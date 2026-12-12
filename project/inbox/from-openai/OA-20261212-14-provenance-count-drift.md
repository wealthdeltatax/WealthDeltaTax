---
id: OA-20261212-14
type: repo-question
question: Do the current parameter-provenance summary counts and the 395r source-cluster counts still agree with the CSV at the main commit?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: `model-specs/parameter-provenance.md` headings "Counts (S1)" and "Status rules"; `model-specs/parameter-provenance.csv` (all rows); `project/briefs/open/395r-re-read-the-sources-behind-the-data-and-literature-rows.md` section "Design"
verified: read-only
confidence: high
status: new
---

## Answer

The current summary counts do not agree with the current CSV. At main commit 6b9e59f, the CSV has 437 data rows, including 51 lever rows, while the Markdown summary says 436 total and 50 levers. The CSV has 182 assumption rows while the summary says 181. The 395r design says SH11 has 51 rows, but the current CSV references SH11 in 56 rows. These look like stale summary counts after later changes, not evidence that the underlying parameter values are wrong.

## Evidence

At `model-specs/parameter-provenance.md`, heading "Counts (S1)", the summary states:

- Register inputs: 375 rows.
- Levers: 50 rows.
- Pack files: 11 rows.
- All: 436 rows.
- Status counts: 141 data, 75 literature, 181 assumption, 39 not evidenced.

I counted the current `model-specs/parameter-provenance.csv` at main commit 6b9e59f:

- 437 data rows, no blank parameter names and no duplicate parameter names.
- Kinds: 375 register, 51 lever, 11 pack.
- Statuses: 141 data, 75 literature, 182 assumption, 39 not evidenced.

The additional lever row is visible as `levers.line_anchor_pct` in the CSV. I have not established when it was added or whether the Markdown summary was meant to be regenerated.

The 395r brief's Design section describes SH11 as 51 rows. The current CSV has 56 rows with SH11 in the `sources` field. The five additional SH11-linked rows are I-D6a, I-D6h, I-D6o, I-D6p and I-D6q. They are the council-tax, business-rates and stamp-duty incidence cross-check rows sampled in OA-20261212-07.

## What I could not check

I did not inspect the commit history to identify exactly which later change introduced the extra lever and SH11 references. I did not edit or regenerate the provenance files.

## Suggested next step

Have the guru reconcile the CSV and Markdown counts, update the brief's SH11 row count if appropriate, and regenerate the summary from the current CSV rather than carrying forward the 375c counts.
