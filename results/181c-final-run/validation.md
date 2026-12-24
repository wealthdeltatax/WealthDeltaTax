# Merged final-size outputs: hash and validation (brief 181c)

| field | value |
|---|---|
| file | `results/181c-final-run/outputs.json` (the merged file, committed: 377,679 bytes, as the 057c evidence files are) |
| sha256 | `564392c12610edeb07a28ae94dd241e7fb0b2fa097b3716b1a1b9f2ab7d29d64` |
| Actions run | 46155421750 (`split-merge`), artifact `split-merged-outputs`, 14-day retention from 2026-11-28 (expires 2026-12-12) |
| source SHA | 2646dab (branch `brief/181-final-run`; model code identical to main e276491, workflow-only diff) |
| validator | `python -I model/tools/validate_outputs.py results/181c-final-run/outputs.json`: PASS, 0 errors, 12 warnings (V10 OP6 series; 3 manifest notes) |
| read back | run 46161458599, job `read-merged`: the same sha256 and size, validator PASS |
| status | provisional (not `--final`) |
