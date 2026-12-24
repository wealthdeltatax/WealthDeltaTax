# Validation, run 7

| file | sha256 | against the log |
|---|---|---|
| `council.json` | `92b484408dd88d22e546475169d79fd37ed9f750a2f7dd6704c868582b28d1b7` | equals `council_b.json` in the merge job of run 47515711843 and in the read job of run 47516754226 |

The model's output validator does not apply (this is not a model `outputs.json`). Checks made instead (`results/268c-council-scenario/checks.json`): the driver reproduces the stored 266c and 272c rows; `merge.py` fails unless the ten chunks hold 10,000 paths at one x.
