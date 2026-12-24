"""280c: which tolerance stops dust from deciding the allocation in `kernel.assess`. Run by hand from the repo root:
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/278c-batch-dependence/tol_280c.py STAGE --out DIR [--cand NAME] [--setting NAME]
STAGE: perturb (the brief's perturbation test), stress (the same, every one of the 14 lines in turn; not part of the bar), batches (200 against 2 x 100 and each path alone), moved (outcomes and fields against no tolerance), pins (legacy digest, test_groups digest, the tripwire's four household cases; a fresh process).
A candidate is applied by inserting one line into the source of `kernel.assess` in memory; `none` inserts nothing; `model` leaves the module as it is on disk (after the change).
Setting: the 268c council, situation a, x 15, scenario none, seed 20261118, the first 200 paths of a 200-path draw (`council`), and the model's parallel rule at x 5 with no council (`parallel`).
The perturbation: at year 45, route A's price V of line 13 (278c's seed line RL1) is multiplied by 1 + 4.4e-16, `one_line`: path 59, phase 5 only (the literal reading); `all_paths`: that line on every path and phase."""
import sys, json, argparse, importlib.util, inspect

ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('perturb', 'stress', 'batches', 'moved', 'pins'))
ap.add_argument('--out', required=True)
ap.add_argument('--cand', default='none,a9,a12,rel')
ap.add_argument('--setting', default='council,parallel')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', 'checks']


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


import numpy as np
from model_v3.core import kernel as K

CANDS = {'none': None, 'a9': '1e-9', 'a12': '1e-12', 'rel': '1e-12 * (W_new + W_prev)'}
MARK = '    up = delta > 0.0\n'
ON_DISK = K.assess


def use(name):
    if name == 'model' or CANDS[name] is None:
        K.assess = ON_DISK
        return
    src = inspect.getsource(ON_DISK)
    assert src.count(MARK) == 1 and 'np.abs(v) < ' not in src, 'the module already has a tolerance, or the marker moved'
    ns = {}
    exec(compile(src.replace(MARK, f'    d = {{r: np.where(np.abs(v) < {CANDS[name]}, 0.0, v) for r, v in d.items()}}\n' + MARK), f'assess-{name}', 'exec'), K.__dict__, ns)
    K.assess = ns['assess']


def save(r, tag=''):
    json.dump(r, open(f'{ARGS.out}/tol280_{ARGS.stage}{tag}.json', 'w'), indent=1)


if ARGS.stage == 'pins':
    res = {}
    tw = load('tw', 'project/restructure/move_tripwire.py')
    ld = load('ld', 'tests/model/model_v3/test_legacy_digest.py')
    want = json.loads(tw.BASELINE.read_text())['checks']['evaluation']
    fix = json.loads(ld.FIX.read_text())
    from model_v3.core import pack as pk, returns as rt
    from model_v3.runner import runner as R
    import yaml
    for name in ARGS.cand.split(','):
        use(name)
        got = tw.c_evaluation()
        leg = ld.compute()
        lv, out = json.loads((ld.ROOT / 'model/model_v3/levers.json').read_text()), yaml.safe_load((ld.ROOT / 'model-specs/outputs.yml').read_text())
        tier1 = next(o for o in out['outputs'] if o['id'] == 'OT1')['by']['input']
        ctx = R.context(pk.load_pack(ld.ROOT / 'data/country-packs/GBR'), pk.load_register(ld.ROOT / 'data/input-register/inputs.json'), lv, tier1, [o['id'] for o in out['outputs']])
        from types import SimpleNamespace as NS
        real, R.GROUPS = R.GROUPS, (NS(NAME='x', IDS=(), per_path=lambda raw, env, again: {}, cells=lambda e: {}),)      # as test_groups pins it: with an empty group only
        groups = R.digest(R.level1(ctx, {'S': dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)}, rt.streams(7)['level1_paths'], n=40, chunk=20)[0])
        R.GROUPS = real
        want_leg = fix['digest']
        res[name] = dict(tripwire_household_cases_differing=[f'{c}.{k}' for c, v in want.items() if isinstance(v, dict) for k in v if got[c][k] != v[k]],
                         legacy_digest_differing=[f'{s}.{k}' for s in leg for k, v in dict(samples=leg[s]['samples'], **leg[s]['groups']).items() if v != dict(samples=want_leg[s]['samples'], **want_leg[s]['groups'])[k]],
                         test_groups_digest=groups, test_groups_pin_equal=groups == [l.split("'")[1] for l in (ld.ROOT / 'tests/model/model_v3/test_groups.py').read_text().splitlines() if l.startswith('PIN = ')][0])
        print(name, json.dumps(res[name]), flush=True)
        save(res, '_' + ARGS.cand.replace(',', '_'))
    sys.exit()

m = load('run268', 'results/268c-council-scenario/run.py')
from model_v3.runner import arm

L, PATH, LINE, PHASE, YEAR, BUMP = 14, 59, 13, 4, 45, 1.0 + 4.4e-16          # PHASE is 0-based: 278c's phase 5
RULES = {'council': (m.COUNCIL, 15), 'parallel': ({}, 5)}
PRE = arm.HouseholdHook.pre


def go(setting, cols=slice(0, 200), bump=None):
    """One run; `bump` is None, ('one_line', line) or ('all_paths', line)."""
    council, x = RULES[setting]
    hit = []
    if bump:
        def pre(self, book, t, g):
            if t == YEAR:
                P = len(range(200)[cols]) if isinstance(cols, slice) else len(cols)
                assert book.n % (P * L) == 0
                V = book.R['A']['V'].copy().reshape(-1, P, L)
                before = V.copy()
                if bump[0] == 'one_line':
                    assert V.shape[0] == 10, 'one_line needs the phase batch'
                    V[PHASE, PATH, bump[1]] *= BUMP
                else:
                    V[:, :, bump[1]] *= BUMP
                hit.append(int((V != before).sum()))
                book.R['A']['V'] = V.reshape(-1)
            return PRE(self, book, t, g)
        arm.HouseholdHook.pre = pre
    try:
        ctx, th, gr, gd = m.context(20261118, 200)
        m.set_sit('a', ctx)
        raw = m.ct.core(ctx, {**th, 'I-D7a': m.LEVY}, gr[:, cols], gd[:, cols], x, council=dict(council), adv=None)
        c = m.collect(raw, m.ct.HOOK[0], None)
    finally:
        arm.HouseholdHook.pre = PRE
    a = dict(receipts=np.asarray(raw.r['M1a']), refunds=np.asarray(raw.run['refund']), L=np.asarray(raw.r['fund']['L']))
    return a, c, sum(hit)


def rel(a, b):
    r = np.abs(a - b) / np.maximum(np.maximum(np.abs(a), np.abs(b)), 1e-12)
    return np.where(np.isnan(r), 0.0, r)


def compare(base, other):
    out = {}
    for k, v in base.items():
        r = rel(v, other[k])
        out[k] = dict(max_rel_year100=float(r[99].max()), max_rel_any_year=float(r.max()), paths_over_1e6_year100=int((r[99] > 1e-6).sum()), paths_over_0p1pct_any_year=int((r > 1e-3).any(axis=0).sum()),
                      paths_any_bit=int((v != other[k]).any(axis=0).sum()))
    return out


import os
os.environ['WDT_PHASE_BATCH'] = '1'                      # one walk shape for every run, so one line of one phase can be addressed (278c: the phase loop gives the same bytes)
tag = '_' + ARGS.cand.replace(',', '_') + '_' + ARGS.setting.replace(',', '_')
res = {}
for setting in ARGS.setting.split(','):
    for name in ARGS.cand.split(','):
        use(name)
        key = f'{name} | {setting}'
        base, cb, _ = go(setting)
        if ARGS.stage == 'perturb':
            res[key] = {}
            for kind in ('one_line', 'all_paths'):
                a, c, n = go(setting, bump=(kind, LINE))
                res[key][kind] = dict(prices_changed=n, **compare(base, a))
        elif ARGS.stage == 'stress':
            res[key] = {}
            for line in range(L):
                a, c, n = go(setting, bump=('all_paths', line))
                res[key][line] = dict(prices_changed=n, **compare(base, a))
        elif ARGS.stage == 'batches':
            halves = [go(setting, slice(0, 100)), go(setting, slice(100, 200))]
            alone = [go(setting, slice(i, i + 1)) for i in range(200)]
            row = {}
            for what, parts in (('2x100', halves), ('alone', alone)):
                d = {}
                for k, v in {**base, **cb}.items():
                    j = np.concatenate([(p[0] | p[1])[k] for p in parts], axis=-1)
                    same = (v == j) | ((v != v) & (j != j))
                    n = int((~same.reshape(-1, same.shape[-1])).any(axis=0).sum())
                    if n:
                        d[k] = dict(paths=n, max_rel=float(rel(v, j).max()))
                row[what] = d
            res[key] = row
        else:                                                # moved: against no tolerance, same batch
            use('none')
            old, co, _ = go(setting)
            fields = {}
            for k, v in co.items():
                same = (v == cb[k]) | ((v != v) & (cb[k] != cb[k]))
                if not same.all():
                    fields[k] = dict(paths=int((~same.reshape(-1, same.shape[-1])).any(axis=0).sum()), max_rel=float(rel(v.astype(float), cb[k].astype(float)).max()),
                                     max_abs=float(np.nanmax(np.abs(v.astype(float) - cb[k].astype(float)))))
            res[key] = dict(arrays=compare(old, base), collected_fields_differing=fields)
        print(key, json.dumps(res[key]), flush=True)
        save(res, tag)
