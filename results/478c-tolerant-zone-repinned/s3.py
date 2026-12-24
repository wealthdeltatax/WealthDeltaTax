"""478c S3: the tolerant zone and the declaration haircut on the recommended policy (Fast T2, council runway band 40 to 80; author 2026-12-24), on 488c's cells and driver. ANALYSIS ONLY.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/478c-tolerant-zone-repinned/s3.py --arm hair|zone [--groups G --group K] [--workers N] [--paths N] [--only ids] [--plan] --out out
Arm hair: 488c's 37 scenarios, 3 seeds of 1,000 paths, with every WDT receipt scaled by 1 - h (428c ruling 8), h 5, 10, 15, 20%; h 0 on the two central scenarios (first seed) as the check against 488c's rows.
  The walk is stepped, so the factor is applied to each year's receipts before the fund reads them. Every row must read `stepped`.
  The columns 488c reads from the burden's line flows (burden, equity, payers) are of the taxpayers' walk and are NOT cut.
Arm zone: 428c's measure (measure.py: records, summarise; unchanged) on the policy's cell, 200 paths, seed 20261118: alpha against honest, two openings, verification rate (Routes C and D together) 0 to 20% on the two central scenarios
  (business and register mixes), 5% at the low and high fund return (business). Declaration walks in passes (core/stepping.py refuses it); the row records why and the paths left unsettled."""
import ast
import csv
import importlib.util
import multiprocessing as mp
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE.parent
sys.path.insert(0, str(RESULTS / '484c-pilot'))
sys.path.insert(0, str(RESULTS / '488c-confirmation'))


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


P = load('p488', RESULTS / '488c-confirmation' / 'run.py')                        # patches E.setup, E.work, E.write_csv at import
E = P.E

POLICY = 'fast-T2-band40-80'
HAIR = (0.05, 0.10, 0.15, 0.20)
CENTRAL = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1')
RETURNS = ('W0-a-r3.5-l3', 'W0-b-r3.5-l3', 'W0-a-r5.5-l1', 'W0-b-r5.5-l1')
VERIFY = (0.0, 2.5, 5.0, 10.0, 20.0)
ALPHAS = (0.1, 0.5, 0.8, 0.9, 0.95, 1.05, 1.1, 1.25, 2.0, 5.0)                    # S2b's short grid (1 is the honest run)
ZONE_PATHS = 200
MIXES = dict(business=(0.33, 8 / 58, 17 / 42), register=None)                     # measure.py's
TAXES = ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')
STATE = dict(cut=0.0, mix=None, zero=False, declare=None, verify=None)


def measure_functions():
    """measure.py's functions, unchanged: the module itself loads its own run 10 at import, so only its definitions are compiled here."""
    import numpy as np
    want = {'iht', 'rates', 'records', 'mean_ratio', 'ce', 'summarise'}
    tree = ast.parse((HERE / 'measure.py').read_text())
    tree.body = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in want]
    ns = dict(np=np, STATE=STATE, TAXES=TAXES, NIL=0.5, IHT=0.4)
    exec(compile(tree, 'measure.py', 'exec'), ns)
    return ns


def cut_run(run, k, t=None):
    """Scale the WDT's receipts of a walk by k, in place: all years, or year t (0-based)."""
    at = slice(None) if t is None else t
    for key in TAXES + ('assessed',):
        run[key][at] *= k
    for part in ('rc', 'rec'):
        for v in run.get('ledger', {}).get(part, {}).values():
            v[at] *= k


BASE_SETUP = E.setup


def setup(*a, **k):
    R = BASE_SETUP(*a, **k)
    import numpy as np
    from model_v3.core import revenue as rv
    from model_v3.runner import runner as rn
    walk, shaped, env_of, core = rv.run_lines, rn.shaped, rn.env_of, R.hl.cs.ct.core

    def run_lines(base, rate_fn, *x, **kw):
        if STATE['zero']:                                                          # the current system: no WDT
            fn = rate_fn
            rate_fn = lambda *p, **q: 0.0 * np.asarray(fn(*p, **q), float)
        factor, drive = 1.0 - STATE['cut'], kw.get('drive')
        if factor == 1.0:
            return walk(base, rate_fn, *x, **kw)
        if drive is None:
            run = walk(base, rate_fn, *x, **kw)
            cut_run(run, factor)
            return run

        def stepped(run, advance):
            def year(t, thr_row, mu_row):
                advance(t, thr_row, mu_row)
                cut_run(run, factor, t)
            return drive(run, year)
        return walk(base, rate_fn, *x, **dict(kw, drive=stepped))

    def shaped_mix(ctx, theta, ratio):
        b = shaped(ctx, theta, ratio)
        m = STATE['mix'] and MIXES[STATE['mix']]
        if not m:
            return b
        f, sc, sd = m
        return replace(b, V0={r: b.wealth * s for r, s in dict(A=f * (1 - sc), B=(1 - f) * (1 - sd), C=f * sc, D=(1 - f) * sd).items()})

    def env(*x, **kw):
        out = env_of(*x, **kw)
        if STATE['verify'] is not None:
            out.lam.update(lam_C=STATE['verify'] / 100, lam_D=STATE['verify'] / 100)
        return out

    def core_declare(ctx, *x, **kw):
        if STATE['declare']:
            ctx = replace(ctx, declare=STATE['declare'])
        return core(ctx, *x, **kw)
    rv.run_lines, rn.shaped, rn.env_of, R.hl.cs.ct.core = run_lines, shaped_mix, env, core_declare
    E.ENV['measure'] = measure_functions()
    return R


E.setup = setup


def policy_cells():
    return {c['cell'].split('|')[1]: c for c in P.cells() if c['cell'].startswith(POLICY + '|')}


def hair_cells():
    out = []
    for h in (0.0,) + HAIR:
        for sn, c in policy_cells().items():
            if h == 0.0 and sn not in CENTRAL:
                continue
            out.append(dict(c, cell=f'{POLICY}-h{round(100 * h)}|{sn}', hair=h, seeds=E.SEEDS[:1] if h == 0.0 else E.SEEDS))
    return out


BASE_WORK = E.work                                                                 # 488c's


def work_hair(item):
    h = item[1]['hair']
    STATE['cut'] = h
    E.OWN['haircut'] = ('float64', 'key', 'share', 'share of every WDT receipt taken off')
    try:
        i, row, ser, err = BASE_WORK(item)
    finally:
        STATE['cut'] = 0.0
    if row is not None:
        row['haircut'] = h
        for s in ser:
            s['haircut'] = h
        if row['stepped'] != 'stepped':
            return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]}: not stepped: {row["stepped"]}'
    return i, row, ser, err


def walk_cell(c, mix, verify, alpha=1.0, opening='honest', persist='all', zero=False):
    """One run 10 job of the policy's cell under a declaration: (records, what the policy run itself did)."""
    R, np, NOW, got = E.ENV['R'], E.ENV['np'], E.ENV['NOW'], E.ENV['got']
    from model_v3.core import declare as dc
    lv = E.design_levers(c)
    ctl = dict(E.BASE_CTL, lag=c['lag'], r_low=float(c['band'][0]), r_high=float(c['band'][1]))
    if c['policy'] or c['calendar'] or c['rate']:
        lv['council_control'] = dict(ctl)
    job = R.job(c['arm'], c['sit'], c['x'], c['seed'], n=c['n'], ctl=ctl, R=c['ret'])
    if c['policy'] and c['policy'].get('x_max'):
        job['x'] = 100.0 * c['policy']['x_max']
    STATE.update(mix=mix, verify=verify, zero=zero, declare=dc.setting({'declaration': dict(alpha=alpha, open=opening, persist=persist, years=[30, 100])}))
    NOW['lv'], phases = lv, R.SW.N_PHASE
    R.SW.N_PHASE = int(c['nph'])
    got.clear()
    try:
        R.run_job(job)
        raw = got['raw']
        rec = E.ENV['measure']['records'](raw)
        f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
        short = (100.0 * np.asarray(f['unmet'], float) / gdp).max(axis=0)
        thr = raw.thr or {}
        own = dict(shortfall_paths_pct_gt_0p5=float(100 * (short > 0.5).mean()), shortfall_paths_pct_gt_2=float(100 * (short > 2).mean()), unsettled_paths=int(np.sum(thr.get('unsettled', 0))),
                   passes=thr.get('passes', 1), stepped=str(thr.get('stepping')))
        return rec, own
    finally:
        NOW['lv'], R.SW.N_PHASE = None, phases
        STATE.update(mix=None, verify=None, zero=False, declare=None)


def zone_groups():
    out = [(sn, m, v) for sn in CENTRAL for m in MIXES for v in VERIFY]
    return out + [(sn, 'business', 5.0) for sn in RETURNS]


def zone_group(g, paths=0, alphas=ALPHAS):
    sn, mix, verify = g
    c = dict(policy_cells()[sn], seed=E.SEEDS[0], n=paths or ZONE_PATHS)
    cur = walk_cell(c, None, None, zero=True)[0]
    hon, hon_own = walk_cell(c, mix, verify)
    rows = []
    for alpha, opening in [(1.0, 'alpha')] + [(a, o) for o in ('alpha', 'honest') for a in alphas]:
        x, own = (hon, hon_own) if alpha == 1.0 else walk_cell(c, mix, verify, alpha, opening)
        rows.append(dict(scenario=sn, mix=mix, verify=verify, alpha=alpha, opening=opening, persist='all', seed=c['seed'], paths=c['n'], **E.ENV['measure']['summarise'](x, hon, cur), **own))
        print(sn, mix, verify, alpha, opening, own['passes'], own['unsettled_paths'], flush=True)
    return rows


def main_zone(a):
    groups = zone_groups()
    if a.only:
        groups = [g for g in groups if g[0] in a.only.split(',')]
    mine = groups[a.group::a.groups]
    if a.plan:
        print(dict(groups=len(groups), runs=len(groups) * (2 * len(ALPHAS) + 2), mine=len(mine)))
        return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    E.setup(a.out, a.paths, a.horizon)
    with mp.get_context('fork').Pool(a.workers, maxtasksperchild=1) as pool, (out / 'zone.csv').open('w', newline='') as fh:
        wr = None
        for rows in pool.imap_unordered(Zone(a.paths, tuple(a.alphas)), mine):
            for r in rows:
                if wr is None:
                    wr = csv.DictWriter(fh, list(r), lineterminator='\n')
                    wr.writeheader()
                wr.writerow(r)
            fh.flush()
    print('done')


class Zone:
    def __init__(self, paths, alphas):
        self.paths, self.alphas = paths, alphas

    def __call__(self, g):
        return zone_group(g, self.paths, self.alphas)


if __name__ == '__main__':
    ap = E.args_parser()
    ap.add_argument('--arm', choices=('hair', 'zone'), required=True)
    ap.add_argument('--alphas', type=float, nargs='+', default=list(ALPHAS), help='zone arm: smoke only')
    a = ap.parse_args()
    if a.arm == 'zone':
        main_zone(a)
    else:
        E.work = work_hair
        E.main('478c', hair_cells(), a, P.sec)
