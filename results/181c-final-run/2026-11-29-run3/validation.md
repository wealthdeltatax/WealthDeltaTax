# Merged final-size outputs: hash and validation (briefs 212c; run 46291247976)

| field | value |
|---|---|
| file | `results/181c-final-run/2026-11-29-run3/outputs.json` (the merged file, committed: 377,676 bytes) |
| sha256 | `3ccd3955303d83210f7cc83c5f3858810e127a27a1e6c040cc79cce8c411e7c5` |
| Actions run | 46291247976 (`split-merge`), artifact `split-merged-outputs` (id 15321974495), expires 2026-12-13 |
| source SHA | `7338ea5ef2c57cb04607817db6da7a86928a7fb4` (main) |
| read back | run 46371963250, job `read-merged`: the same sha256 and size, validator PASS |
| validator | PASS, 0 errors, 12 warnings (V10 OP6 series; 3 manifest notes), the same text as for run 2 apart from the path |
| status | provisional (not `--final`) |

## Validator output
`python -I model/tools/validate_outputs.py results/181c-final-run/2026-11-29-run3/outputs.json` on the decoded file:

```
validate_outputs: results/181c-final-run/2026-11-29-run3/outputs.json (mode default, run.status provisional)
manifest notes (outputs.yml against hooks.md):
  M1   warning manifest: ids the hooks.md section 4.1 regex O[A-Z]?[0-9]+[a-z]? does not match: OH1b2, DH1a, DH1b, DH1c, CK1
  M3   warning manifest: summary 'point' is not one of the forms in hooks.md section 3.3: OH1b2, DH1b, DH1c
  M4   warning manifest: outputs with lines: hooks.md section 3.2 has no line key for a cell; this validator requires a cell field 'line' for: O1, O5, O6, O8, OW3, OB1, OR1, OD1, OM1, OF1, CK1
findings:
  V10  warning OP6 cells[0]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[1]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[2]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[3]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[4]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[5]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[6]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[7]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[8]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[9]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[10]: manifest declares series: true but the cell has none
  V10  warning OP6 cells[11]: manifest declares series: true but the cell has none
rules:
  V1   ok                     schema equals wdt-outputs/1
  V2   ok                     outputs keys are manifest ids; summary matches the manifest
  V3   ok                     cell dimensions and vocabulary values match the manifest
  V4   ok                     no two cells of an output share a key
  V5   ok                     numeric fields are present and finite (null only when provisional)
  V6   ok                     ordering: p10<=p90, lo<=hi (error); mean, point inside range (warning); tornado order
  V7   ok                     coverage: every manifest id present, cells equal the full product (error when final)
  V8   ok                     run metadata: manifest version and hash, country pack, status, date
  V9   ok                     inputs_sha256 equals the hash of data/input-register/inputs.json (error when final)
  V10  0 error(s), 12 warning(s) series: integer t from 1, strictly increasing, reported years present
  V11  ok                     every year in a by.year vocabulary has a cell (error when final)
  V12  ok                     unknown top-level, entry, cell, run and level 2 fields (warning)
result: PASS (0 error(s), 12 warning(s))
```
