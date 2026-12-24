"""496c: run 13, behavioural responses (design: results/475c-behaviour-design/design.md sections 3 to 6; brief 496c). Scenario values, never a forecast or a default. ANALYSIS ONLY.
One policy (author 2026-12-24): Fast with T2, council runway band 40 to 80. The control arm is 488c's: `short_reserve_return` 1.46 flat, engine wrapped, stepped. Every arm is the control with one response changed (the two combined
arms excepted), on the same seeds and paths. Stage 1: every arm on the two central scenarios; stage 2: the arms named by `--arms` on the two adverse ones (chosen after the author has read stage 1).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/496c-behaviour/run.py --stage 1 --groups 60 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only, --arms: smoke)"""
import importlib.util
import sys
from dataclasses import replace
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '484c-pilot'))
sys.path.insert(0, str(HERE.parent / '488c-confirmation'))
import engine as E

spec = importlib.util.spec_from_file_location('run488', HERE.parent / '488c-confirmation' / 'run.py')
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)                                                          # 488c: its setup (the short reserve), work and write_csv (the measures) are now the engine's
P = C.P

CENTRAL, ADVERSE = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1'), ('W0-a-r3.5-l3', 'X1-1929-y30-a')
TODAY = 12.0                                                                        # I-D5a: the loss of base already in the control


def arms():
    """{arm: dict(levers=, d5a=, z=, ret=)}. `d5a` replaces the loss at launch, % (below 0: more base); `ret` points added to the fund's mean return."""
    a = {'control': {}}
    lever = lambda **k: dict(levers=k)
    for t in (-30, -17, -7, 0, 7, 12, 17, 30):                                      # flat: the total change against no erosion (-12 is the control)
        a[f'base-flat{t:+d}'] = dict(d5a=-float(t))
    for v in (5, 12, 18):                                                           # rate-dependent, at a 1% rate, against today's 12% loss
        a[f'base-rate-{v}'] = lever(effect_erosion_pct=-v)
        a[f'base-rate+{v}'] = lever(effect_erosion_pct=v)
    for m in (-2, 2):
        a[f'migration{m:+d}'] = lever(effect_migration_pct=m)
    for p in (-0.9, -0.5, -0.25, 0.25, 0.5, 0.9):
        a[f'saving{p:+g}'] = lever(effect_base_pts=p)
    for z in (5.0, 1.0, 0.2):
        a[f'price-z{z:g}'] = dict(z=z)
    for x in (0.25, 0.75):
        a[f'return+{x:g}'] = dict(ret=x, levers=dict(effect_base_pts=x))
    for g in (-0.25, 0.1, 0.25, 0.5):
        a[f'growth{g:+g}'] = lever(effect_growth_pts=g)
    a['growth+0.25-pass1'] = lever(effect_growth_pts=0.25, effect_asset_pass=1)
    a['growth+0.25-y20'] = lever(effect_growth_pts=0.25, effect_growth_start=20)
    for d in (-0.5, -0.25, 0.25, 0.5):
        a[f'borrowing{d:+g}'] = lever(effect_debt_pct=d)
    for e in (0.5, 0.7, 0.8, 0.9, 1.1, 1.25):
        a[f'taxshare-e{e:g}'] = lever(effect_spend_elast=e)
    # the two combined arms: the middle value of each response, all one way (a reading of design.md section 5, for the author)
    a['all-adverse'] = dict(z=1.0, levers=dict(effect_erosion_pct=-12, effect_base_pts=-0.25, effect_growth_pts=-0.25, effect_debt_pct=-0.25, effect_spend_elast=1.1))
    a['all-favourable'] = dict(ret=0.25, levers=dict(effect_erosion_pct=12, effect_base_pts=0.25, effect_growth_pts=0.25, effect_debt_pct=0.25, effect_spend_elast=0.9))
    return a


ARMS = arms()
SCEN = C.SCENARIOS


def cells(stage, names=None):
    out = []
    for arm, k in ARMS.items():
        if names and arm not in names and arm != 'control':
            continue
        for sn in CENTRAL if stage == 1 else ADVERSE:
            s = SCEN[sn]
            P.SCEN[sn] = (s['sit'], s['window'], s['ret'], s['lag'], s['stress'])
            ret = s['ret'] if not k.get('ret') else (E.MEAN if s['ret'] is None else s['ret']) + k['ret']
            c = P.policy_cell('fast', 'T2', sn, seeds=E.SEEDS, band=(40, 80))
            c.update(cell=f'{arm}|{sn}', group='core', block=True, arm13=arm, levers13=k.get('levers', {}), d5a=k.get('d5a'), z=k.get('z'))
            if ret is not None:
                c['ret'] = ret
            out.append(c)
    return out


E.KEYS['arm13'] = ('str', 'key', '-', '496c: the response arm (control: 488c as it was)')
NOW = {}
SETUP, WORK = E.setup, E.work                                                       # 488c's


def setup(*a, **k):
    R = SETUP(*a, **k)
    import json
    from model_v3.core import effects as ef
    base = json.load(open('model/model_v3/levers.json'))
    inner, job = R.hl.cs.ct.core, R.job

    def core(ctx, theta, *x, **y):
        lv = {**base, **NOW['c']['levers13']}
        ctx = replace(ctx, eff=ef.setting(lv), eros=ef.erosion(lv))
        if NOW['c']['d5a'] is not None:
            theta = {**theta, 'I-D5a': NOW['c']['d5a']}
        return inner(ctx, theta, *x, **y)

    def job13(*x, **y):
        return dict(job(*x, **y), z=NOW['c']['z'])                                  # run 10's own return-size arm (B0, G0 its constants)
    R.hl.cs.ct.core, R.job = core, job13
    return R


def work(item):
    NOW['c'] = item[1]
    i, row, ser, err = WORK(item)
    if row is not None:
        row['arm13'] = item[1]['arm13']
        paths(i, item[1])
    return i, row, ser, err


def paths(i, c):
    """One line a path, so an arm is paired with the control by seed and path (the rows are percentiles over paths): peak shortfall and fund in % of GDP, mean M1a by window."""
    np, raw = E.ENV['np'], E.ENV['got']['raw']
    r, gdp = raw.r, np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    short = (100.0 * np.asarray(r['fund']['unmet'], float) / gdp).max(axis=0)
    fund = 100.0 * np.asarray(r['fund']['stock'], float) / gdp
    out = dict(short_peak=short, **{f'fund_y{y}': fund[y - 1] for y in (100, 300) if y <= T},
               **{f'm1a_y{lo}_{hi}': np.asarray(r['M1a'], float)[lo - 1:hi].mean(axis=0) for lo, hi in ((1, 30), (31, 100), (101, 300)) if hi <= T})
    with open(E.ENV['out'] / 'frag' / f'paths{i:05d}.csv', 'w') as fh:
        for k in range(P):
            fh.write(f"{c['cell']},{c['seed']},{k}," + ','.join(f'{v[k]:.4g}' for v in out.values()) + '\n')
    (E.ENV['out'] / 'frag' / 'paths-head.csv').write_text('cell,seed,path,' + ','.join(out) + '\n')


E.setup, E.work = setup, work


def sec(j):
    return 220.0                                                                    # 488c measured 138 s a cell-seed (12.8 runner-hours, 333); rate-dependent arms walk the phases one by one (not measured)


if __name__ == '__main__':
    ap = E.args_parser()
    ap.add_argument('--stage', type=int, default=1, choices=(1, 2))
    ap.add_argument('--arms', default='', help='comma separated arms (the control always runs); stage 2 needs them')
    a = ap.parse_args()
    names = [n for n in a.arms.split(',') if n]
    if set(names) - set(ARMS):
        sys.exit(f'unknown arms {sorted(set(names) - set(ARMS))}; known: {list(ARMS)}')
    if a.stage == 2 and not names:
        sys.exit('stage 2 needs --arms: the arms that moved a result in stage 1')
    C.M.selftest()
    E.main('496c', cells(a.stage, names), a, sec)
    frag = Path(a.out) / 'frag'
    if not a.plan:
        (Path(a.out) / 'paths.csv').write_text((frag / 'paths-head.csv').read_text() + ''.join(f.read_text() for f in sorted(frag.glob('paths0*.csv'))))
