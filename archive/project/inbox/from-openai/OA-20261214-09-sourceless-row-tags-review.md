---
id: OA-20261214-09
type: brief-deliverable
question: What can be established for the sourceless rows tagged by 394c, without inventing sources or changing the provenance table?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: `model-specs/parameter-provenance.md` (394c “The rows with no source” and ranking, main dbde9b7); `model-specs/parameter-provenance-curated.csv` (curated rows and questions, main dbde9b7); `model-specs/inputs.md` (I-D1g, I-D4b, I-D7e, I-D7j, I-D8a, main dbde9b7); `model-specs/lever-register.md` (policy and effect levers, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**The sourceless tags separate four different problems; they should not all be “fixed” by attaching a citation.** Judgement rows (J) are deliberate assumptions and should remain labelled as such. Rows that refer to another input or are computed in the register inherit a derivation/source trail, not an independent source. Rows backed only by a project note need an external source only where the underlying claim is actually empirical. Levers without register rows are design or model-structure choices, not missing observations. The pack's unlisted JST file is the one source-manifest gap worth tracing to the existing JST R6 attribution.

The eight one-line research questions in the curated table are answered in OA-20261214-01 to -08. The results are mixed: official ONS sources were identified for I-D7e and I-D7j; I-D1g's formula is clear but its 117/0.30 inputs remain unreproduced; I-D8a, I-D8b, `levers.horizon_years`, `levers.schedule_family` and `levers.threshold_basis` remain design choices or unsupported claims rather than newly evidenced quantities.

## Evidence by tag

| 394c tag | Rows / treatment |
|---|---|
| **J (judgement, with stated reason)** | Keep the 66 J-tagged rows as assumptions. The table already states why each is a judgement (framing value, scenario grid, v2 carry-over, or author choice). A citation to the project document that records the choice does not turn it into empirical evidence. This includes the D13 route/framing rows, D14 run settings, D15 elasticity grid, C1/C2 comparator assumptions, and the explicitly judged D1, D4, D7 and D8 rows. |
| **Refers to another row's sources** | I-D9f–h refer to I-D9e; I-D9m–n refer to I-D9l; I-D8c refers to I-D8b. Preserve the dependency. Do not duplicate the parent source as if each derived row were an independent observation. |
| **Computed in the register** | I-D7c is derived from I-D7a over I-D7b. I-D1g is a separate effective-sample calculation; its arithmetic is correct, but the 117 and 0.30 inputs need reproduction from the actual return series (OA-20261214-01). |
| **Repo document or note only** | I-D7e and I-D7j now have direct ONS source candidates (OA-20261214-02 and -03). I-D8a remains a project design choice. I-D8b's 6–10 year v2 range cannot be assigned to the long reserve alone without the old output definition. The 394c table also asks about `levers.horizon_years`; the 100-year period is an analysis convention, not an externally validated political horizon. |
| **Lever with no register row** | The 394c list includes `levers.axes.threshold_ratio`, `levers.horizon_years`, `levers.corporate_levy`, `levers.threshold_path.path`, `levers.fund_cost`, the effect levers, `levers.incidence`, `levers.incidence_scope`, `levers.fund_cap_gdp`, `levers.rate_control`, and the four `levers.return_size_*` entries. These are not observations waiting for an external citation. They need a register row or an explicit design/effect label if they remain live; effects are assumed and zero is the evidence-backed value. |
| **Pack file not named by manifest** | `pack.GBR.source/jst_r6.json`: the current manifest already attributes `returns.csv` and `public_expenditure.csv` to JST Macrohistory R6. The pack source path should be traced to the manifest/build provenance, but the source family itself is not unknown: https://www.macrohistory.net/database (R6, read 2026-12-14). |

## Count and scope discrepancy to preserve

The 394c markdown says “100 rows cite no source”, while the tag breakdown in the same brief's progress note and the 2026-12-13 decisions entry says 95 sourceless rows (66 J + 12 register-reference/computed/repo-note + 16 unregistered levers + 1 pack file = 95). I have not reconciled this five-row discrepancy by guessing which count is right. The current curated CSV has no separate `tag` header; the tag descriptions are in the generated `parameter-provenance.md` table. Treat the markdown tag table as the classification record and ask the generator owner to reconcile the count before changing the CSV.

## What I could not check

I did not change the curated CSV, the generated markdown, the input register or any status. I did not re-read every J-tagged source row: by definition those rows are recorded judgements, and the task is not to convert them into empirical estimates. The legacy v2 output behind I-D8b was not recovered. The exact build-time path for `jst_r6.json` was not traced.

## Suggested next step

Have the guru reconcile the 95/100 count and the absent CSV tag column against the 394c generator, then add the ONS source IDs for I-D7e and I-D7j if the primary workbook is accepted. Keep the remaining judgement, design and unreproduced-computation tags intact.
