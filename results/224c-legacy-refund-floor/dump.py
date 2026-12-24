"""Dump the legacy arm's level-1 samples of the digest test (seeds 7, 11) to one JSON file: python -I dump.py OUT.json (from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4)."""
import sys
sys.path.insert(0, 'model'); sys.path.insert(0, 'tests/model/model_v3')
from model_v3 import numerics  # noqa: F401
import json
import numpy as np
import test_legacy_digest as t
from model_v3.core import pack as pk, returns as rt
from model_v3.runner import runner as R
import yaml

lv, out = json.loads(open('model/model_v3/levers.json').read()), yaml.safe_load(open('model-specs/outputs.yml').read())
tier1 = next(o for o in out['outputs'] if o['id'] == 'OT1')['by']['input']
ctx = R.context(pk.load_pack(t.ROOT / 'data/country-packs/GBR'), pk.load_register(t.ROOT / 'data/input-register/inputs.json'), lv, tier1, [o['id'] for o in out['outputs']], [o['id'] for o in out['outputs'] if o.get('once_not_per_schedule')])
res = {}
for seed in t.SEEDS:
    s = R.level1(ctx, t.SPECS, rt.streams(seed)['level1_paths'], n=t.N, chunk=t.CHUNK)[0]
    for oid, v in s.items():
        for k, a in (v.items() if isinstance(v, dict) else [('', v)]):
            res[f'{seed}|{oid}|{k}'] = np.asarray(a, float).ravel().tolist()
json.dump(res, open(sys.argv[1], 'w'))
print(len(res), 'arrays')
