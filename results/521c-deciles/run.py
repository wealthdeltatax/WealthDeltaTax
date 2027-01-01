"""521c: who pays and who is relieved, by decile, on 508c's design. ANALYSIS ONLY, no model change. 508c's cells (recommended policy, two centrals, 3 seeds, area and end-point arms) are run by 508c's own
driver; this one only reads each finished walk: per wealth line, the tax assessed net of refunds, the part at deaths and the liens written off; per income decile, the relief (share of each tax retired x its
incidence). One file a cell-seed in out/dec/; tables.py makes the tables. Needs results/508c-new-design/run.py (on main once 508c is merged).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/521c-deciles/run.py --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('n508', HERE.parent / '508c-new-design' / 'run.py')
N = importlib.util.module_from_spec(spec)
sys.modules['n508'] = N
spec.loader.exec_module(N)
C, E, S = N.C, N.E, N.S

ARMS = ('area', 'endpoint')
PERIODS = (('y1_10', 1, 10), ('y11_30', 11, 30), ('y31_100', 31, 100), ('after_retirement', None, None))
BUILDS = []                                                                          # one list an arm build; in it one list a household hook: its lien account by year
LIEN = ('wo', 'xnew', 'accr')                                                        # written off; carried as a lien without moving in the walk; interest
BASE_SETUP, BASE_WORK = E.setup, E.work


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [N.one(have[f'{S.T.POLICY}|{s}'], arm, 'central', E.SEEDS) for arm in ARMS for s in S.CENTRALS]


def recorder(cls, log):
    class Recorder(cls):
        def lien(self):
            d = super().lien()
            log.append({k: d[k] for k in LIEN})
            return d
    return Recorder


def setup(*a, **k):
    R = BASE_SETUP(*a, **k)
    from model_v3.runner import runner as rn
    build = rn.ab.build

    def keep(*x, **y):
        ar = build(*x, **y)
        hooks = []                                                                   # an arm may be built and never walked: `written_off` takes the last build that walked
        BUILDS.append(hooks)

        def make(m=ar.make):
            hook, log = m(), []
            hooks.append(log)
            hook.__class__ = recorder(type(hook), log)
            return hook
        object.__setattr__(ar, 'make', make)
        return ar
    rn.ab.build = keep
    return R


def lien_lines(T, L, P):
    """{name: (T, L, P) millions of pounds an adult}: the walk's lien account by line, the mean over death phases."""
    import numpy as np
    walked = [[x for x in b if x] for b in BUILDS]
    logs = next((b for b in reversed(walked) if b), [])
    assert logs and all(len(x) == T for x in logs), [[len(x) for x in b] for b in BUILDS]
    out = {k: np.zeros((T, L, P)) for k in LIEN}
    for k in LIEN:
        for t in range(T):
            x = np.concatenate([np.broadcast_to(log[t][k], np.shape(log[t][k]) or (P * L,)) for log in logs])
            out[k][t] = x.reshape(-1, P, L).mean(axis=0).T
    return out


def periods(x, ret):
    """Per period and path, the mean over the period's years of x (T, ..., P); 'after_retirement' from the path's year all nine are retired (nan if never)."""
    import numpy as np
    T = x.shape[0]
    year = np.arange(1, T + 1)[:, None]
    out = []
    for _, lo, hi in PERIODS:
        m = (year >= ret[None]) & (ret[None] > 0) if lo is None else np.broadcast_to((year >= lo) & (year <= hi), (T, len(ret)))
        mm = m.reshape((T,) + (1,) * (x.ndim - 2) + (len(ret),))
        n = m.sum(axis=0)
        out.append(np.where(n > 0, (x * mm).sum(axis=0) / np.maximum(n, 1), np.nan))
    return np.stack(out).astype(np.float32)


def deciles(c, out):
    import numpy as np
    from model_v3.core import burden as bd
    from model_v3.runner import runner as rn
    got = E.ENV['got']
    raw, hk = got['raw'], got['hk']
    base, fl = raw.base, raw.fl
    L = len(base.labels)
    T, P = fl['idx'].shape
    nph = fl['net'].shape[1] // L
    line = lambda k: np.asarray(fl[k]).reshape(T, nph, L, P).mean(axis=1)            # millions of pounds an adult
    idx = np.asarray(fl['idx'])
    lien = lien_lines(T, L, P)
    A = base.adults_k.sum()
    for k in LIEN:
        ledger = np.asarray(raw.run['ledger']['rec'][k])
        mine = np.einsum('tlp,l->tp', lien[k], base.weights) * A
        assert np.allclose(mine, ledger, rtol=1e-6, atol=1e-6), (f'lien {k} differs from the ledger', float(np.abs(mine - ledger).max()))
    aph = np.asarray(base.adults_k, float) / np.asarray(base.households_k, float)
    gbp = lambda x: 1e6 * x / idx[:, None, :] * aph[None, :, None]                   # pounds a household a year, base year
    net, death = gbp(line('net')), gbp(line('death'))
    wo, xnew, accr = (gbp(lien[k]) for k in LIEN)
    names = list(hk.names)[:9]
    ctx = E.ENV['NOW']['ctx']
    pack = ctx.pack
    bill = bd.pack_deciles(pack)[0]
    inc = {}
    for m in ('etb', 'proportional'):
        x = bd.incidence(pack, names, ctx.mp['parts'], ctx.mp['payer_taxes'], m)
        inc[m] = x * float(bill.sum() / x.sum())                                     # 354c: the nine rescaled to the household tax bill
    if len(raw.order) == 9:                                                           # the run's own incidence (incidence_scope nine) is one of the two
        assert list(raw.order) == names and np.allclose(inc[ctx.inc], raw.inc), 'the incidence differs from the run\'s'
    phi = np.asarray(hk.PHI, float)[:T, :9]
    sav = {m: np.einsum('tkp,kd->tdp', phi, v) for m, v in inc.items()}
    levy = 1e6 * (np.asarray(raw.r['M1b'], float)[:T] / 100.0 * np.asarray(raw.r['gdp'], float)[:T]) / idx / base.households_k.sum()      # pounds a household
    ret = np.asarray(hk.time(1.0, None), float)
    ret = np.where(np.isfinite(ret) & (ret > 0) & (ret <= T), ret, 0)
    res = dict(labels=np.array([str(x) for x in base.labels]), households_k=base.households_k, adults_k=base.adults_k, wealth=base.wealth, retired_year=ret,
               corporation_tax_shares={m: v[names.index('corporation_tax')] / v[names.index('corporation_tax')].sum() for m, v in inc.items()}['etb'])
    for k, v in (('net', net), ('death', death), ('wo', wo), ('xnew', xnew), ('accr', accr), ('sav_etb', sav['etb']), ('sav_prop', sav['proportional']), ('levy', levy)):
        res[f'{k}_year'] = v.mean(axis=-1).astype(np.float32)
        res[f'{k}_period'] = periods(v, ret)
    d = Path(out) / 'dec'
    d.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(d / f"{c['cell'].replace('|', '_')}_{c['seed']}.npz", **res)


def work(item):
    BUILDS.clear()
    i, row, ser, err = BASE_WORK(item)
    if err:
        return i, row, ser, err
    try:
        deciles(item[1], E.ENV['out'])
        return i, row, ser, None
    except Exception as e:
        import traceback
        return i, None, [], f'{item[1]["cell"]} seed {item[1]["seed"]} 521c: {type(e).__name__}: {e}\n{traceback.format_exc()[-2000:]}'


E.setup, E.work = setup, work

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    E.main('521c', cells(), a, lambda j: 320.0)
