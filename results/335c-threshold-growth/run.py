"""335c: why the lowest wealth lines grow 3.2 to 6.2% a year against a threshold index of 1.57%. ANALYSIS ONLY: nothing under `model/` changes; no default changes.
Setting: the 268c council, household arm (`median_mid`), the fixed threshold, seed 20261118 (as 307c's payers stage). Situations: raw = no reinvestment boost (the pack's lines with the household arm's class returns as set),
a = 1.1% growth, net financial and pension reinvested (255c, s 68.64%), b = 2.1% growth, all four classes (+3.509 pp). The x of a and b is the 268c solved x (solve_<sit>_20261118.json).
Stages (--stage), each a job of the caller:
  contrib  per situation: (1) the lines of the household arm walked untaxed on the mean path (the scenario class rates, no path deviation; a line below the threshold pays nothing, so this is the walk of a line
           until it crosses), the year's growth split exactly into the class returns at the year-1 class weights, the drift of the class weights, the debt rule (a negative property or net financial balance earns 0)
           and the new saving and pension accrual; (2) the kernel's own 200-path run, the 307c measure (median ratio to the threshold, growth, first year above), to tie the split to the 307c figures.
  replace  per situation a and b: the model's run, and the same run with the growth of the lowest lines (D1 to D5) or of the ten lines D1 to D10a capped at 1.57% and at 2.1% a year, 1,000 paths: the payer share
           and the share of paths in which the nine are never fully replaced. The cap is a shift of the line's yearly growth by the mean-path excess over the rate (a driver patch of `HouseholdHook._year`,
           per line and year, class balances scaled together; off, the run is the model's). Nothing of it is a lever.
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/335c-threshold-growth/run.py --stage contrib --workers N --out DIR   (--smoke: 40 paths)"""
import sys, os, json, time, argparse, importlib.util, subprocess, traceback

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', default='contrib', choices=('contrib', 'replace'))
ap.add_argument('--workers', type=int, default=1)             # accepted for the caller; the stages run in one process
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--stage', 'payers', '--workers', '1']       # 307c's argument parser runs at import; its stages sit under __main__ and do not run
_spec = importlib.util.spec_from_file_location('run307', 'results/307c-pace-rule-anomalies/run.py')
P7 = importlib.util.module_from_spec(_spec)
sys.modules['run307'] = P7
_spec.loader.exec_module(P7)
sys.argv = _argv
import numpy as np
from model_v3.runner import arm as ARM

m = P7.m                                                       # 268c's driver module
SEED = 20261118
CLS = ARM.CLASSES
LOW5, ALL10 = 5, 10                                            # the lines D1 to D5 and D1 to D10a (the base's first lines, bottom to top)
RATES = (0.0210, 0.0157)
SNAP = (1, 2, 5, 10, 20, 30, 50, 75, 100)
YRS = (1, 10, 20, 30, 50, 70, 100)
m.SIT['raw'] = dict(label='no reinvestment boost', fp=0.0, all=0.0, target=0.0, welfare='')       # set_sit clears the 247c override for it
SITS = ('raw', 'a', 'b')

CAP, OFF, APPLIED = {}, {'d': None}, [0]
_PRE = ARM.HouseholdHook.pre


def _pre(self, book, t, g):
    """Records the first hook of a run (CAP) and, when OFF['d'] is set, shifts the year's closing balances of the chosen lines (see `shift`). Off: the model's `pre`."""
    CAP.setdefault('hook', self)
    if OFF['d'] is None:
        return _PRE(self, book, t, g)
    if not getattr(self, '_wrapped', False):
        inner = self._year
        L = len(self.st['income'])

        def year(q, inc, sav, acc, gn):
            q1, acct = inner(q, inc, sav, acc, gn)
            tt = getattr(self, '_t', None)
            if tt is None:
                return q1, acct
            n = np.asarray(q['property']).shape[0]
            return shift(q, q1, acct, np.tile(OFF['d'][min(tt, len(OFF['d'])) - 1], n // L))
        self._year, self._wrapped = year, True
    self._t = t
    try:
        return _PRE(self, book, t, g)
    finally:
        self._t = None


ARM.HouseholdHook.pre = _pre


def shift(q, q1, acct, d):
    """The year's closing balances with the growth of each line lowered by d (a rate on the opening wealth): all four classes scaled by one factor, the account kept closed (dNW and CG fall by d x W0). d <= 0, W0 <= 0 or W1 <= 0: unchanged."""
    W0, W1 = sum(q[k] for k in CLS), sum(q1[k] for k in CLS)
    dd = np.where((d > 0) & (W0 > 0) & (W1 > 0) & (W1 - d * W0 > 0), d * W0, 0.0)
    if not dd.any():
        return q1, acct
    APPLIED[0] += int((dd > 0).sum())
    f = np.where(dd > 0, (W1 - dd) / np.where(W1 != 0, W1, 1.0), 1.0)
    acct = dict(acct)
    acct['dNW'], acct['CG'] = acct['dNW'] - dd, acct['CG'] - dd
    return {k: (v * f if k in CLS else v) for k, v in q1.items()}, acct


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def x_of(sit):
    return json.load(open(f"results/268c-council-scenario/solve_{'b' if sit == 'b' else 'a'}_{SEED}.json"))['x_used']


def krun(sit, n, x):
    """The 268c run of a situation (fixed threshold, scenario none), the first n paths of the seed's draw: (raw, hook). CAP['hook'] is the household hook of the run."""
    CAP.clear()
    raw, hk = m.core(sit, 0, n, m.COUNCIL, x, 'none', seed=SEED, n_draw=n)
    if 'hook' not in CAP:
        raise RuntimeError('the household hook was not seen: HouseholdHook.pre is not the one the run uses')
    return raw, hk


def fl(v):
    return None if v is None or not np.isfinite(v) else float(v)


# ---- the untaxed mean-path walk and the split of its growth ---------------------------------------------------------------------------------------------------------------------------------------------
def walk(hook, T=100, r=None, mask=None):
    """The lines of `hook` walked untaxed on the mean path, one entry per line. r None: the model; else the lines in `mask` have their yearly growth capped at r (shift d = the excess), d returned.
    Returns dict of (T, L) arrays: W0 (opening wealth), W1, parts of the growth (fractions of W0) and the shift d."""
    st, gn, gr = hook.st, hook.gn, hook.gr
    L = len(st['income'])
    inner = type(hook)._year
    q = {**{k: np.asarray(v, float).copy() for k, v in st['pos'].items()}, 'debt': np.zeros(L)}
    rate = {k: np.asarray(gn[k], float) for k in CLS}
    zero = np.zeros(L)
    out = {k: np.zeros((T, L)) for k in ('W0', 'W1', 'total', 'start_mix', 'drift', 'debt_rule', 'saving', 'accrual', 'd', 'check', *[f'ret_{c}' for c in CLS], *[f'w_{c}' for c in CLS])}
    w00 = None
    for t in range(1, T + 1):
        inc = np.asarray(st['income'], float) * (1.0 + gr) ** (t - 1)
        gt = ARM.returns(q, gn)
        W0 = sum(q[k] for k in CLS)
        q1, acct = inner(hook, q, inc, st['sav'], st['acc'], gt)
        W1 = sum(q1[k] for k in CLS)
        d = zero
        if r is not None:
            gam = np.where(W0 > 0, W1 / np.where(W0 > 0, W0, 1.0) - 1.0, 0.0)
            d = np.where(mask & (W0 > 0) & (gam > r), gam - r, 0.0)
            q1, acct = shift(q, q1, acct, d)
            W1 = sum(q1[k] for k in CLS)
        safe = np.where(W0 > 0, W0, np.nan)
        w = {k: q[k] / safe for k in CLS}
        w00 = w if w00 is None else w00
        neg = {k: (q[k] < 0) for k in ('property', 'net_financial')}
        ret = {k: np.asarray(gt[k], float) * q[k] / safe for k in CLS}
        saving, accrual = inc * np.asarray(st['sav'], float) / safe, inc * np.asarray(st['acc'], float) / safe
        out['W0'][t - 1], out['W1'][t - 1], out['d'][t - 1] = W0, W1, d
        out['total'][t - 1] = (W1 - W0) / safe
        out['start_mix'][t - 1] = sum(rate[k] * w00[k] for k in CLS)
        out['drift'][t - 1] = sum(rate[k] * (w[k] - w00[k]) for k in CLS)
        out['debt_rule'][t - 1] = -sum(np.where(neg[k], rate[k] * w[k], 0.0) for k in neg)
        out['saving'][t - 1], out['accrual'][t - 1] = saving, accrual
        for k in CLS:
            out[f'ret_{k}'][t - 1], out[f'w_{k}'][t - 1] = ret[k], w[k]
        shifted = out['total'][t - 1] + (d if r is not None else 0.0)
        out['check'][t - 1] = shifted - (sum(ret[k] for k in CLS) + saving + accrual)
        q = {k: v.copy() for k, v in q1.items()}
    return out


def cagr(w):
    """(L,) the mean path's yearly growth over the horizon from the opening wealth of year 1 to the closing wealth of year T."""
    T = len(w['W0'])
    a, b = w['W0'][0], w['W1'][-1]
    return np.where((a > 0) & (b > 0), (np.where(b > 0, b, 1.0) / np.where(a > 0, a, 1.0)) ** (1.0 / T) - 1.0, np.nan)


def ratio_growth(w, gdp_g, wmin):
    """(L,) the 307c measure on the mean path: the wealth over the threshold from year 1 to year T, times the index growth: growth of wealth a year."""
    T = len(w['W0'])
    idx = (1.0 + gdp_g) ** np.arange(1, T + 1)
    ratio = w['W0'] / (wmin * idx[:, None])
    a, b = ratio[0], ratio[-1]
    g = np.where((a > 0) & (b > 0), (np.where(b > 0, b, 1.0) / np.where(a > 0, a, 1.0)) ** (1.0 / (T - 1)) * (1.0 + gdp_g) - 1.0, np.nan)
    first = np.where((ratio >= 1.0).any(axis=0), (ratio >= 1.0).argmax(axis=0) + 1, 0)
    return g, ratio, first


def realised(raw, k=None):
    """The 307c measure from the kernel's run: median ratio to the threshold by line and year over phases and paths, growth a year, first year above (median over runs) and the share that never get there."""
    b, f = raw.base, raw.fl
    w0, idx = np.asarray(f['w0']), np.asarray(f['idx'])
    L = len(b.labels)
    ph = w0.shape[1] // L
    ratio = w0.reshape(w0.shape[0], ph, L, -1) / (b.w_min * idx)[:, None, None, :]
    med = np.median(ratio, axis=(1, 3))
    gi = float((idx[-1] / idx[0]).mean() ** (1 / (len(idx) - 1)) - 1)
    first = []
    for i in range(L):
        r = ratio[:, :, i, :]
        y = np.where((r >= 1.0).any(axis=0), (r >= 1.0).argmax(axis=0) + 1, 0)
        first.append(dict(never=float((y == 0).mean()), median=fl(np.median(y[y > 0])) if (y > 0).any() else None))
    growth = [fl((med[-1, i] / med[0, i]) ** (1 / (len(med) - 1)) * (1 + gi) - 1) if med[0, i] > 0 and med[-1, i] > 0 else None for i in range(L)]
    return dict(index_growth=gi, ratio_median={str(y): med[y - 1].tolist() for y in YRS}, growth=growth, first_year=first, phases=int(ph))


def pack(w, base, hook, gdp_g):
    """One situation's contribution record: snapshots of the split and its mean over the horizon, per line."""
    L = len(base.labels)
    g, ratio, first = ratio_growth(w, gdp_g, base.w_min)
    parts = ('total', 'start_mix', 'drift', 'debt_rule', 'saving', 'accrual', *[f'ret_{c}' for c in CLS])
    snap = {p: [w[p][y - 1].tolist() for y in SNAP] for p in parts}
    mean = {p: np.nanmean(np.where(np.isfinite(w[p]), w[p], np.nan), axis=0).tolist() for p in parts}
    return dict(labels=list(base.labels), snap_years=list(SNAP), w_min=float(base.w_min), gdp_g=float(gdp_g), wealth=np.asarray(base.wealth).tolist(), ratio_year1=(np.asarray(base.wealth) / base.w_min).tolist(),
                weights=np.asarray(base.weights).tolist(), start_weights={c: w[f'w_{c}'][0].tolist() for c in CLS}, end_weights={c: w[f'w_{c}'][-1].tolist() for c in CLS},
                class_rates={c: float(np.asarray(hook.gn[c]).mean()) for c in CLS}, income=np.asarray(hook.st['income']).tolist(), saving_ratio=np.asarray(hook.st['sav']).tolist(),
                accrual_share=np.asarray(hook.st['acc']).tolist(), income_growth=float(hook.gr), snap=snap, mean=mean, w0_year1=w['W0'][0].tolist(), w1_year100=w['W1'][-1].tolist(),
                cagr_meanpath=[fl(v) for v in cagr(w)], growth_meanpath_307=[fl(v) for v in g], first_above_meanpath=first.tolist(), check_max_abs=float(np.nanmax(np.abs(w['check']))))


def contrib_stage():
    n = 40 if ARGS.smoke else 200
    out = dict(stage='contrib', brief='335c', commit=commit(), seed=SEED, n=n, sits={})
    for sit in SITS:
        try:
            raw, hk = krun(sit, n, x_of(sit))
            hook = CAP['hook']
            gdp_g = float(m.context(SEED, n)[0].gdp_g)
            rec = pack(walk(hook), raw.base, hook, gdp_g)
            rec['x'], rec['kernel'] = x_of(sit), realised(raw)
            out['sits'][sit] = rec
            print('contrib', sit, 'ok', 'check', rec['check_max_abs'], flush=True)
        except Exception:
            out['sits'][sit] = dict(failed=traceback.format_exc()[-1500:])
            print('contrib', sit, 'FAILED', traceback.format_exc()[-600:], flush=True)
    json.dump(out, open(f'{ARGS.out}/contrib.json', 'w'))


# ---- the capped runs ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def measures(raw, hk):
    r = raw.run
    pay = np.asarray(r['payers'], float) / float(r['adults_k'])                           # (T, P): the share of adults paying
    t9, six = np.asarray(hk.time(1.0)), np.asarray(hk.time(1.0, hk.names[:hk.spec['n_one']]))
    rec = m.sw.per_path(raw.r)
    return dict(payers_median=np.median(pay, axis=1).tolist(), payers_mean_y100=float(pay[-1].mean()), payers_y100_all=float((pay[-1] >= 0.999).mean()), paths=int(pay.shape[1]),
                nine_never=float((t9 == 0).mean()), nine_median_year=fl(np.median(t9[t9 > 0])) if (t9 > 0).any() else None, six_never=float((six == 0).mean()),
                six_median_year=fl(np.median(six[six > 0])) if (six > 0).any() else None, fund_failure=float(np.asarray(rec['fund_fail']).mean()), political_failure=float((np.asarray(rec['political_n']) > 0).mean()))


def replace_stage():
    n = 40 if ARGS.smoke else 1000
    out = dict(stage='replace', brief='335c', commit=commit(), seed=SEED, n=n, cases={})
    for sit in ('a', 'b'):
        x = x_of(sit)
        try:
            OFF['d'] = None
            raw, hk = krun(sit, n, x)
            hook = CAP['hook']
            base, gdp_g = raw.base, float(m.context(SEED, n)[0].gdp_g)
            L = len(base.labels)
            out['cases'][f'{sit}/model'] = dict(sit=sit, rate=None, lines=0, x=x, **measures(raw, hk), cagr_meanpath=[fl(v) for v in cagr(walk(hook))], index_growth=gdp_g)
            print('replace', sit, 'model', flush=True)
        except Exception:
            out['cases'][f'{sit}/model'] = dict(failed=traceback.format_exc()[-1500:])
            print('replace', sit, 'model FAILED', traceback.format_exc()[-600:], flush=True)
            continue
        for lines, mask in ((LOW5, np.arange(L) < LOW5), (ALL10, np.arange(L) < ALL10)):
            for rt in RATES:
                key = f'{sit}/D1-{base.labels[lines - 1]}@{100 * rt:.2f}'
                try:
                    w = walk(hook, r=rt, mask=mask)
                    OFF['d'], APPLIED[0] = w['d'], 0
                    try:
                        raw2, hk2 = krun(sit, n, x)
                    finally:
                        OFF['d'] = None
                    if not APPLIED[0]:
                        raise RuntimeError('the shift was never applied: HouseholdHook._year is not the one the run uses')
                    out['cases'][key] = dict(sit=sit, rate=rt, lines=lines, x=x, applied=APPLIED[0], **measures(raw2, hk2), cagr_meanpath=[fl(v) for v in cagr(w)], index_growth=gdp_g)
                    print('replace', key, 'ok', flush=True)
                except Exception:
                    OFF['d'] = None
                    out['cases'][key] = dict(failed=traceback.format_exc()[-1500:])
                    print('replace', key, 'FAILED', traceback.format_exc()[-600:], flush=True)
        out['labels'] = list(base.labels)
        json.dump(out, open(f'{ARGS.out}/replace.json', 'w'))
    json.dump(out, open(f'{ARGS.out}/replace.json', 'w'))


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    contrib_stage() if ARGS.stage == 'contrib' else replace_stage()
    json.dump(dict(brief='335c', stage=ARGS.stage, commit=commit(), seed=SEED, smoke=ARGS.smoke, council='268c', wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta_{ARGS.stage}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
