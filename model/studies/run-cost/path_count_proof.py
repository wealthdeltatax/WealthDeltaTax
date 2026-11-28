#!/usr/bin/env python3
"""path_count_proof.py -- brief 192c: compare the bodies of two sets of level 1 point units made at different --paths, leaf by leaf, grouped by output id.
Make the units (quick size, a plan made once with `--unit plan`, parts level1,map, one directory per path count):
    run.main(['--size','quick','--paths',N,'--parts','level1,map','--unit','point:median_mid','--plan-file',PLAN,'--out','/tmp/b192/nN','--run-date','2026-11-28'])  for each of the 5 points
    python -I model/studies/run-cost/path_count_proof.py nA nB      (directories under /tmp/b192; prints per point: bytes equal or the differing leaves by id, first leaf with both values)"""
import json,sys,numpy as np
pts=['median_mid','max_mid','median_low','min_mid','median_high']
def flat(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from flat(v,f'{p}/{k}')
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from flat(v,f'{p}[{i}]')
    else: yield p,x
a,b=sys.argv[1],sys.argv[2]
for pt in pts:
    try: A=json.load(open(f'/tmp/b192/{a}/point_{pt}.json'))['body']; B=json.load(open(f'/tmp/b192/{b}/point_{pt}.json'))['body']
    except FileNotFoundError: print(pt,'missing'); continue
    fa,fb=dict(flat(A)),dict(flat(B)); diff=[k for k in set(fa)|set(fb) if fa.get(k)!=fb.get(k)]
    print(pt,'bytes equal' if json.dumps(A,sort_keys=True)==json.dumps(B,sort_keys=True) else f'{len(diff)} differences', len(fa),'leaves')
    ids={}
    for k in diff: ids.setdefault(k.split('/')[2] if k.count('/')>2 else k,[]).append(k)
    for i,ks in sorted(ids.items()): print('   ',i,len(ks),ks[0][:110],fa.get(ks[0]),fb.get(ks[0]))
