# Parameter provenance: a source, a date and a status for every number the model reads

Brief 375c (K. Ogata with the guru, 2026-12-11), stages S1 to S3. A critic's "here is the right number" should be a one-line change: this table says, for each numeric input, what the value is, where the repo says it comes from, when, how wide the evidence is and what kind of evidence it is. **No value is changed by this table, and no model run was made.**
**Generated (394c):** `python3 -I project/tools/build_parameter_provenance.py` rewrites this file and the csv from the register, `levers.json`, the pack manifest and the source tables of `model-specs/inputs.md`; the hand-kept columns (evidence kind, ledger and lever-register links, notes, the lever rows) are in `parameter-provenance-curated.csv`; a test fails when the committed files differ from the output.
The sibling `parameter-provenance.csv` has the same rows with the full source text and a note column. A test (`tests/model/data/test_parameter_provenance.py`) fails if a parameter in a parameter file has no row, if a row has no parameter, if a value drifted from its file, or if a status is not one of the four.

## What this table is, and is not

- **Sources are the repo's own record.** Every source below is copied from the input register (`model-specs/inputs.md` and `inputs-added/`), the lever register, the assumptions ledger or the pack manifest, with the date and URL that record gives. **I did not re-read any source for this table**: "date" is the access date the register records, not a date this table was checked. Where the record names no source, the row says so.
- **Status** is a rule applied to what the repo records, not a new judgement (rules below). "Not evidenced" is a valid status: it marks an input with no recorded source, which the swept range stands in for.
- **Range** is the register's own Low and High (the spread across studies where they disagree; no study is preferred, and the swept range is that spread). Levers carry their grid or default instead.

Parameter files covered (the brief named `WDT_Params.toml`, which no longer exists; these are what the model reads now):
1. `data/input-register/inputs.json`: the input register, one row per input ({{N_REG}}).
2. `model/model_v3/levers.json`: the levers' defaults and grids, one row per numeric or choice lever, the `axes` grids and `threshold_path` entries one row each ({{N_LEV}}); the `*_note` fields and `pack_mappings` are text and mappings, not values.
3. `data/country-packs/GBR/`: the country pack's data files, one row per file, with the manifest's source, date and licence ({{N_PACK}} files). The numbers inside the CSVs are published data; they are not listed one by one.
**Not covered:** numbers fixed in code (tolerances, phase counts, the `N_PHASE` 10, solver bounds) are in `model-specs/assumptions-ledger.md` where they scale or normalise something, and are otherwise not inventoried; `results/292c-headline/` holds a driver, no parameter file; `model-specs/hand-picked-point-draft.md` is a draft of a point, not an input file.

## Status rules

| Status | Rule (mechanical, from the repo's records) |
|---|---|
| data | register row not marked (J), citing only sources whose record names a held file, a dataset, a table or an official statistics series; a pack file the manifest names; an environment lever whose lever-register row names an input row or says sourced |
| literature | register row not marked (J), citing at least one source that is a paper, report or web page |
| assumption | register row marked (J) (judgement), whether or not it also cites sources; a policy lever (a design choice, lever-register section 2); an environment lever with no evidence named |
| not evidenced | register row with no source and not marked (J); an effect lever (assumed, default zero), a judgement constant or a lever with no lever-register row; a pack file the manifest does not name |

Because "assumption" takes every (J) row, a (J) row that rests on a dataset (for example I-D4a, the wealth-to-GDP ratio from the ONS survey) is "assumption" here; its `sources` column still lists the data it rests on. The note column in the csv says so.

## Counts (S1)

{{COUNTS}}

## The rows with no source (394c)

{{SOURCELESS}}

## Ranking of the not-evidenced rows (394c)

Ranked by how far the failure axes move across the row's own range, **from the reads that already exist**; no run was made for this section. A ranking within one read is an order, not a value: the reads sit on different bases (311c on the pre-389c pack at the old pace, run 8 on the 31.46% pack, 385c on 3,000 paths), and the rerun of run 8 on the rebased pack (389c) moves its numbers by about a point. Effect levers have no range of their own (assumed, default 0), so their move is read at the largest size 311c ran. The summary counts above are regenerated with the table; OA-20261212-14 found the old hand-kept counts stale.

{{RANKING}}

## Sources (from the register's source tables)

Codes used by the rows below. Citation, date and licence as the register records them; "-" where it records none. URLs are the register's; they were not re-fetched for this table.

| Code | Source | Date recorded | Licence |
|---|---|---|---|
{{SOURCES}}

## Table

Columns: **Parameter** (register id, `levers.<name>` or `pack.GBR.<file>`); **Value** (the central value or default); **Unit**; **Low / High** (the register's range, empty for levers and pack files); **Sources** (codes above, or the file the row comes from); **Date** (access or retrieval date the record gives); **Status**; **Ledger** (the assumptions-ledger rows that name the parameter); **Lever row** (the lever-register row that names it, i.e. where it is swept or set).

| Parameter | What | Value | Unit | Low | High | Sources | Date | Status | Ledger | Lever row |
|---|---|---|---|---|---|---|---|---|---|---|
{{ROWS}}

## How to propose a correction (for outside readers)

1. Find the parameter in the table (search the id, or the name in the "What" column). The row says what the model uses now, where that came from and how wide the evidence is.
2. Open an issue or a pull request that names the parameter, **the number you propose, its unit, and a source we can read** (a URL or a file, with the table or page). A number without a source is recorded as an assumption, not as evidence.
3. If a study you cite disagrees with the one the row cites, say so: the register keeps the spread as the range and sweeps it; it does not prefer one study. Your figure becomes the Low or High of the row, or a second source, not a replacement.
4. A change to a value is made in the input register (`model-specs/inputs.md`, then `model/tools/build_inputs.py`), in `model/model_v3/levers.json` or in the pack, by the code agent under a brief, and this table is regenerated; the test fails if the table and the files disagree. Nothing in the model runs on a proposal until it is merged.
5. "Not evidenced" rows are where a better number is most useful: they mark a lever swept wide because nothing pins it.
