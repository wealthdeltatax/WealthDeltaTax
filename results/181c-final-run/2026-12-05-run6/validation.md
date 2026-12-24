# Validation, run 6

| file | sha256 | against the log |
|---|---|---|
| `council.json` | `03833396b635aea85b17ba8f0a29a8f4cb7e67a202fe64a2250f8d48bb064e8b` | equals `council_a.json` in the merge job of run 47515711843 and in the read job of run 47516754226 |

The model's output validator does not apply (this is not a model `outputs.json`). Checks made instead (`results/268c-council-scenario/checks.json`): the driver reproduces the stored 266c and 272c rows; `merge.py` fails unless the ten chunks hold 10,000 paths at one x.
