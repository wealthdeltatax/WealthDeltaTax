"""506c: what sets the edges of the tolerant zone. ANALYSIS ONLY, no model or default change. 478c S3's zone runs (recommended policy, end-point rule, business mix, verification 5%, seed 20261118, 200 paths) at
alpha 0.95 and 1.05, both openings, on the two centrals; every flow of each death phase is recorded up to the first death, and the change in a rich line's net wealth at death against honest is split into parts that add
up exactly:  flows by kind, each as `assessed` (the change in credited tax: base and rate together) and `handover` (value moved less credited tax: units handed over or refunded at the declared price);  inheritance tax;
`compounding` (the rest: growth, saving and pension settlement on the difference). Every part is -(change)/honest net wealth, averaged over phases and paths, adult-weighted over the rich lines (478c's mean_ratio).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/506c-tolerant-zone-width/run.py --sc 0|1 --out out      (--plan: S2's cells; --paths: smoke)
S2 (`--job N`): the zone itself, one lever at a time: each job walks one cell on one central (478c's alpha grid, both openings, 200 paths) and writes zone.csv; tables.py reads the edges."""
import argparse
import csv
import importlib.util
import os
import sys
from dataclasses import replace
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

# S2: one lever at a time from the recommended policy. `d`: levers; the other keys are applied by this driver.
D = lambda **k: dict(d=k)
AREA = dict(assessment_rule='area')
CELLS = {
    'control': {}, 'area': D(**AREA),
    'check-none': dict(lam=(0, 0)), 'check-C0': dict(lam=(0, 5)), 'check-C20': dict(lam=(20, 5)), 'check-D0': dict(lam=(5, 0)), 'check-D20': dict(lam=(5, 20)), 'check-20': dict(lam=(20, 20)),
    'verify-death': dict(death_verify=True),
    'area-units': D(**AREA, refund_form='units', refund_start='low', refund_unit_share=0.5), 'area-units-all': D(**AREA, refund_form='units', refund_start='low', refund_unit_share=1.0),
    'd-reset': D(route_d_timing='reset'), 'd-reset-soft5': D(route_d_timing='reset', route_d_resets='soft5', death_waiver='any'), 'd-reset-fall': D(route_d_timing='reset', route_d_resets='fall', death_waiver='any'),
    'floor': D(settlement_floor='on'),
    'area-k1.2': dict(d=AREA, sched=lambda s: dict(k_ln=1.2)), 'area-tau0': dict(d=AREA, sched=lambda s: dict(tau_0=0.056 if '-a-' in s else 0.053)),       # 505c's equal-revenue (years 1-30) estimates
    'threshold-half': dict(threshold=0.5), 'threshold-double': dict(threshold=2.0),
    'first-only': dict(persist='first'), 'register-mix': dict(mix='register'), 'full-self': dict(mix='full_self'),
    'return3.5': dict(ret='r3.5-l3'), 'return5.5': dict(ret='r5.5-l1'),
    # together (a second run): the levers that widened the zone, on the confirmed area rule
    'area-D20': dict(d=AREA, lam=(5, 20)), 'area-units-D20': dict(d=dict(AREA, refund_form='units', refund_start='low', refund_unit_share=0.5), lam=(5, 20)), 'area-d-reset': D(**AREA, route_d_timing='reset'),
}
S.MIXES['full_self'] = (0.33, 1.0, 1.0)                    # all fungible and all non-fungible wealth self-declared (478c S2's mix)
NOW = {}                                                   # the cell being walked
ZERO = 1e-6                                                # millions: a line ending at or below this has nothing


def jobs():
    return [(n, sn) for sn in S.CENTRAL for n in CELLS]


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
    s['units'] = book.U * book.price                       # 499c: fund units held, which the walk's death wealth leaves out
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


def setup_levers(out):
    """Wrap 478c's setup with this brief's levers (all read from NOW, empty for S1 and the control)."""
    E.setup(out, 0, 0)
    from model_v3.runner import runner as rn, switches as sw
    R = E.ENV['R']
    core, shaped, env_of, design = R.hl.cs.ct.core, rn.shaped, rn.env_of, E.design_levers

    def design_levers(c):
        lv = design(c)
        lv.update(NOW.get('d') or {})
        return lv

    def core_(ctx, *x, **y):
        lv = NOW.get('d') or {}
        if NOW.get('sched'):
            y = dict(y, spec={**y['spec'], **NOW['sched']})
        return core(replace(ctx, area=lv.get('assessment_rule') == 'area', settle=sw.settlement(lv)), *x, **y)

    def shaped_(ctx, theta, ratio):
        b = shaped(ctx, theta, ratio)
        return replace(b, w_min=b.w_min * NOW['threshold']) if NOW.get('threshold') else b

    def env(*x, **kw):
        o = env_of(*x, **kw)
        if NOW.get('lam'):
            o.lam.update(lam_C=NOW['lam'][0] / 100, lam_D=NOW['lam'][1] / 100)
        if NOW.get('death_verify'):
            o.lam.update(death_verify=True)
        return o
    def mean_ratio(a, b, w, lines):
        """478c's, but a death case in which the honest line ends with nothing (under Route D resets some do: 0 / 0) is left out. The same number where there is none."""
        import numpy as np
        ok = b > ZERO
        x = np.nanmean(np.where(ok, a / np.where(ok, b, 1.0), np.nan), axis=(0, 1))
        return float((x[lines] * w[lines]).sum() / w[lines].sum())
    E.ENV['measure']['summarise'].__globals__['mean_ratio'] = mean_ratio
    E.design_levers, R.hl.cs.ct.core, rn.shaped, rn.env_of = design_levers, core_, shaped_, env


def walk_s2(c, mix, verify, alpha=1.0, opening='honest', persist='all'):
    """One walk under a declaration, the units held at the first death added to the estate (inheritance tax on them too)."""
    import numpy as np
    rec, own = S.walk_cell(c, mix, verify, alpha, opening, persist)
    raw = E.ENV['got']['raw']
    pay = raw.base.wealth >= raw.base.w_min
    P = raw.run['death_wealth'].shape[-2]
    U = np.stack([s['units'].reshape(P, -1)[:, pay] for s in PHASES])
    held = 0.0
    if U.any():
        estate = raw.run['death_wealth'][0][:, :, pay]
        phi = np.asarray(raw.r['repl']['phi'])[:, raw.r['repl']['names'].index('iht'), :]
        keep = np.stack([1.0 - phi[int(np.ceil((i + 1) * 30 / len(PHASES))) - 1] for i in range(len(PHASES))])[:, :, None]
        iht = E.ENV['measure']['iht']
        assert np.allclose(rec['net'], estate - keep * iht(estate)), 'the estate is not the one the records were made from'
        rec['net'] = estate + U - keep * iht(estate + U)
        held = float((U / rec['net']).mean())
    return rec, dict(own, units_share_of_estate=round(held, 6))


def s2(job, paths, alphas, out):
    name, sn = job
    spec = CELLS[name]
    NOW.clear()
    NOW.update({k: v for k, v in spec.items() if k in ('d', 'threshold', 'lam', 'death_verify')})
    if spec.get('sched'):
        NOW['sched'] = spec['sched'](sn)
    cell_sn = sn.split('-r')[0] + '-' + spec['ret'] if spec.get('ret') else sn
    c = dict(S.policy_cells()[cell_sn], seed=E.SEEDS[0], n=paths)
    mix, persist = spec.get('mix', MIX), spec.get('persist', 'all')
    verify = None if spec.get('lam') else VERIFY
    levers = {k: NOW.pop(k) for k in ('d', 'sched') if k in NOW}       # the current system has no WDT: no rule levers (a zeroed rate carries no area)
    cur = S.walk_cell(c, None, None, zero=True)[0]
    NOW.update(levers)
    hon, own0 = walk_s2(c, mix, verify)
    rows = []
    for alpha, opening in [(1.0, 'alpha')] + [(a, o) for o in OPENINGS for a in alphas]:
        rec, own = (hon, own0) if alpha == 1.0 else walk_s2(c, mix, verify, alpha, opening, persist)
        rows.append(dict(cell=name, scenario=sn, alpha=alpha, opening=opening, seed=c['seed'], paths=paths, excluded_share=round(float((hon['net'][:, :, hon['rich']] <= ZERO).mean()), 6), **E.ENV['measure']['summarise'](rec, hon, cur), **own))
        print(name, sn, alpha, opening, own['unsettled_paths'], flush=True)
    with (out / 'zone.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, list(rows[0]), lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)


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
    ap.add_argument('--sc', type=int, default=0, help='S1: the central scenario')
    ap.add_argument('--job', type=int, default=None, help='S2: the job; without it S1')
    ap.add_argument('--alphas', type=float, nargs='+', default=list(S.ALPHAS), help='S2, smoke only')
    ap.add_argument('--paths', type=int, default=S.ZONE_PATHS)
    ap.add_argument('--out', default='out')
    ap.add_argument('--plan', action='store_true')
    a = ap.parse_args()
    if a.plan:
        walks = 2 + len(S.ALPHAS) * len(OPENINGS)
        print(dict(cells=len(CELLS), scenarios=len(S.CENTRAL), jobs=len(jobs()), walks_a_job=walks, names=list(CELLS)))
        return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    setup_levers(a.out)
    patch()
    if a.job is not None:
        s2(jobs()[a.job], a.paths, a.alphas, out)
        return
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
