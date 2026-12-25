"""506c S1: what sets the edges of the tolerant zone. ANALYSIS ONLY, no model or default change. 478c S3's zone runs (recommended policy, end-point rule, business mix, verification 5%, seed 20261118, 200 paths) at
alpha 0.95 and 1.05, both openings, on the two centrals; every flow of each death phase is recorded up to the first death, and the change in a rich line's net wealth at death against honest is split into parts that add
up exactly:  flows by kind, each as `assessed` (the change in credited tax: base and rate together) and `handover` (value moved less credited tax: units handed over or refunded at the declared price);  inheritance tax;
`compounding` (the rest: growth, saving and pension settlement on the difference). Every part is -(change)/honest net wealth, averaged over phases and paths, adult-weighted over the rich lines (478c's mean_ratio).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/506c-tolerant-zone-width/run.py --sc 0|1 --out out      (--plan: S2's cells; --paths: smoke)"""
import argparse
import csv
import importlib.util
import os
import sys
from pathlib import Path

os.environ['WDT_PHASE_BATCH'] = '0'                        # one book per death phase, so the flows are a phase's (bit for bit the batched walk)
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s478', HERE.parent / '478c-tolerant-zone-repinned' / 's3.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s478'] = S
spec.loader.exec_module(S)
E = S.E

ALPHAS, OPENINGS, MIX, VERIFY = (0.95, 1.05), ('alpha', 'honest'), 'business', 5.0
KINDS = dict(tax='life', reset_D='life', verify_death='death', tax_death_C='death', tax_death='death', death_D='death', death_forced='death', death_B='death', tax_heir='heir')
ROUTE = dict(A='AB', B='AB', C='C', Cv='C', D='D')
PARTS = tuple(f'{k}_{r}' for k in ('life', 'death', 'heir') for r in ('AB', 'C', 'D'))
PHASES = []                                                # of the last walk: per death phase, the book and its sums to the first death

# S2: one lever at a time from the recommended policy. 499c's cells are added when it merges.
LEVERS = {
    'control': {}, 'area': dict(assessment_rule='area'), 'verify0': dict(verify=0.0), 'verify20': dict(verify=20.0), 'verify-death': dict(death_verify=True), 'first-only': dict(persist='first'),
    'register-mix': dict(mix='register'), 'return3.5': dict(sit='r3.5'), 'return5.5': dict(sit='r5.5'), 'd-reset': dict(route_d_timing='reset'), 'd-reset-fall': dict(route_d_timing='reset', route_d_resets='fall'),
    'floor': dict(settlement_floor='on'), 'curve-k1.25': dict(curve='k 1.25'), 'curve-tau0': dict(curve='tau_0 0.056'), 'window': dict(window='delta'),
}


def record(book, ops):
    import numpy as np
    if not PHASES or PHASES[-1]['book'] is not book:
        PHASES.append(dict(book=book, done=False, v={p: np.zeros(book.n) for p in PARTS}, c={p: np.zeros(book.n) for p in PARTS}, lost=np.zeros(book.n)))
    s = PHASES[-1]
    if s['done']:
        return
    for kind, fl in ops:
        if kind in KINDS:
            for key, d in (('v', fl.value), ('c', fl.credited)):
                for r, x in d.items():
                    s[key][f'{KINDS[kind]}_{ROUTE[r]}'] += x
    s['lost'] = book.lost_refund.copy()
    s['done'] = any(kind == 'tax_heir' for kind, _ in ops)


def patch():
    from model_v3.core import kernel as K, revenue as rv
    year, death, walk = K.step_year, K.step_death, rv.run_lines

    def step_year(book, *a, **k):
        ops = year(book, *a, **k)
        record(book, ops)
        return ops

    def step_death(book, *a, **k):
        ops = death(book, *a, **k)
        record(book, ops)
        return ops

    def run_lines(*a, **k):
        PHASES.clear()                                     # the declaration walks in passes: the last is kept
        return walk(*a, **k)
    K.step_year, K.step_death, rv.run_lines = step_year, step_death, run_lines


def one(c, alpha, opening, P):
    """One walk: the records 478c reads, and per (phase, path, rich line) the wealth, estate, flows and refunds lost."""
    import numpy as np
    rec, own = S.walk_cell(c, MIX, VERIFY, alpha, opening)
    raw = E.ENV['got']['raw']
    pay = raw.base.wealth >= raw.base.w_min
    rich = np.array([str(x).startswith('RL') for x in raw.base.labels])[pay]
    assert len(PHASES) == raw.run['death_wealth'][0].shape[0], len(PHASES)
    cube = lambda f: np.stack([f(s).reshape(P, -1)[:, pay][:, rich] for s in PHASES])
    x = dict(net=rec['net'][:, :, rich], estate=raw.run['death_wealth'][0][:, :, pay][:, :, rich], lost=cube(lambda s: s['lost']),
             v={p: cube(lambda s: s['v'][p]) for p in PARTS}, c={p: cube(lambda s: s['c'][p]) for p in PARTS})
    return rec, own, x, rec['w'][rich]


def split(x, hon, w):
    avg = lambda z: float((z.mean(axis=(0, 1)) * w).sum() / w.sum())
    rel = lambda d: avg(d / hon['net'])
    out = dict(ratio_less_1=avg(x['net'] / hon['net']) - 1.0)
    for p in PARTS:
        out[p + '_assessed'] = rel(hon['c'][p] - x['c'][p])
        out[p + '_handover'] = rel((hon['v'][p] - hon['c'][p]) - (x['v'][p] - x['c'][p]))
    out['inheritance_tax'] = rel((x['net'] - x['estate']) - (hon['net'] - hon['estate']))
    out['compounding'] = out['ratio_less_1'] - sum(out[p + k] for p in PARTS for k in ('_assessed', '_handover')) - out['inheritance_tax']
    out['refunds_lost_more'] = rel(x['lost'] - hon['lost'])       # memo: already inside the flows
    return {k: round(v, 6) for k, v in out.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sc', type=int, default=0)
    ap.add_argument('--paths', type=int, default=S.ZONE_PATHS)
    ap.add_argument('--out', default='out')
    ap.add_argument('--plan', action='store_true')
    a = ap.parse_args()
    if a.plan:
        walks = 1 + len(S.ALPHAS) * len(OPENINGS) + 1
        print(dict(cells=len(LEVERS), scenarios=len(S.CENTRAL), walks_a_cell=walks, walks=len(LEVERS) * len(S.CENTRAL) * walks, names=list(LEVERS)))
        return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    E.setup(a.out, 0, 0)
    patch()
    sn = S.CENTRAL[a.sc]
    c = dict(S.policy_cells()[sn], seed=E.SEEDS[0], n=a.paths)
    cur = S.walk_cell(c, None, None, zero=True)[0]
    hon_rec, _, hon, w = one(c, 1.0, 'honest', a.paths)
    old = {(r['scenario'], r['mix'], float(r['verify']), float(r['alpha']), r['opening']): r for r in csv.DictReader(open(S.HERE / 'zone-s3.csv'))}
    rows = []
    for opening in OPENINGS:
        for alpha in ALPHAS:
            rec, own, x, _ = one(c, alpha, opening, a.paths)
            sm = E.ENV['measure']['summarise'](rec, hon_rec, cur)
            was = old.get((sn, MIX, VERIFY, alpha, opening))
            rows.append(dict(scenario=sn, alpha=alpha, opening=opening, paths=a.paths, zone_rich=sm['wealth_vs_honest_rich'],
                             zone_478c=was['wealth_vs_honest_rich'] if was and a.paths == S.ZONE_PATHS else '', unsettled=own['unsettled_paths'], **split(x, hon, w)))
            print(rows[-1], flush=True)
    with (out / 'split.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)


if __name__ == '__main__':
    main()
