"""267c: the tolerant zone in v3. ANALYSIS ONLY: nothing under `model/` changes.
The v3 declaration curve is `core/support.py: declaration_runs` (O7, OD1): one Route C line of V0 pounds, N = G holding years at declared ratio alpha, then a sale year where alpha drops out, on the legacy kernel
(no household arm), consumption 0, no verification hazard (lam_C 0), the kernel's default rules (c_cap 'units', verify_down 'allow'). This driver calls that function unchanged ("asis"), and a copy of it with the model's
own run settings passed in (`runs`, below: the same book and the same sale year, with `consumption`, `lam_C` and the two book rules as arguments) for the variants:
  asis   declaration_runs itself (c 0, lam_C 0, units, allow): what O7 and OD1 compute today
  c      consumption I-D14c, 3.5% of net worth a year
  lam    verification hazard I-D14a, 5% a year (Route C units move to the true-price tranche Cv at the hazard, expected value)
  both   c and lam together (the runner's own settings for the wealth lines)
  v2     c 3.5%, c_cap 'units_and_value', verify_down 'reset', lam 0: the rule set of the v1/v2 zone (specs/i1-gap.md)
Growth cases: g0 no extra growth; g1 and g2 add d to every year's growth of the line, d the 255c all-class extra gain that gives 1.1% and 2.1% a year of payer wealth over GDP (results/255c-headline-corrected/solve.json, cases 3 and 4).
The corrected reading (net financial and pension only) puts the reinvestment on two classes the Route C line does not hold, so on it the line is g0; g1 and g2 are what the curve does if the extra growth reached the line.
Bands: V0 of 20 (I-D14h, the O7 reference) and 5 (v2's other value) pounds m, and 1 added: w_min is 0.15 pounds m per adult at ratio 0.5, so 20 and 5 sit 133 and 33 times the threshold, on the schedule's plateau, and 1 is 6.7 times; the rate is the schedule's at that wealth (w_min of the ratio). Schedules: 217c (k_ln 1, tau_m 0.9), weaker (k_ln 0.5, tau_m 0.5), stronger (k_ln 2, tau_m 0.9); tau_0 0.04, ratio 0.5.
Third-party share: the line holds Route C for a share q and Route A (declared at the true price, no declaration) for the rest; q 1 is the O7 convention.
Paths: the 217c screening paths (seed 20261118, AR1 gross returns of the model's centre), the first G + 1 years, --paths of them. Denominators: TW(1) (the author's, 2026-11-16) and TW(alpha) (the line's true terminal wealth at that alpha).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/267c-tolerant-zone/zone.py [--paths 1000] [--out DIR] [--smoke]"""
import sys, json, time, argparse, importlib.util, subprocess, os, itertools
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--out', default='results/267c-tolerant-zone')
ap.add_argument('--smoke', action='store_true')
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x', '--arm', 'household']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


sw = _load('sw', 'results/217c-screening/sweep.py')
sys.argv = _argv
import numpy as np
from model_v3.core import kernel as K, schedule as sc, support as U
from model_v3.runner import runner as R

TOL = 2.0
SCHED = {'217c': dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5), 'weaker': dict(k_ln=0.5, tau_0=0.04, tau_m=0.5, ratio=0.5), 'stronger': dict(k_ln=2.0, tau_0=0.04, tau_m=0.9, ratio=0.5)}
BANDS = {'V20': 20.0, 'V5': 5.0, 'V1': 1.0}
GROWTH = {'g0': 0.0, 'g1': None, 'g2': None}                     # d filled from solve.json
VARIANTS = {'asis': None, 'c': dict(c=0.035), 'lam': dict(lam=0.05), 'both': dict(c=0.035, lam=0.05), 'v2': dict(c=0.035, cap='units_and_value', down='reset')}
Q = (1.0, 0.5, 0.25, 0.08)                                       # the Route C share of the line (I-D13c central 0.08; C and D together 0.25, 080r)
ALPHAS = sorted({0.5, 0.6, 0.78, 1.0, 1.5, 2.0, 3.0, 5.0} | {round(0.7 + 0.025 * i, 4) for i in range(25)})


def runs(rate, g, V0, alphas, q=1.0, c=0.0, lam=0.0, cap='units', down='allow'):
    """`U.declaration_runs` with the run settings as arguments (the same book, the same sale year). q is the Route C share of V0, the rest Route A. Returns net, refunds, tw (A, P) and the verified share of the C units (A, P)."""
    g, alphas = np.asarray(g, float), np.asarray(alphas, float)
    N, P, nA = g.shape[0] - 1, g.shape[1], len(alphas)
    gm = np.tile(g, (1, nA))
    v0 = {'C': q * V0} | ({'A': (1.0 - q) * V0} if q < 1.0 else {})
    book = K.run_lines(rate, gm[:N], v0, consumption=c, alpha_C=np.repeat(alphas, P), lam_C=lam, n=nA * P, c_cap=cap, verify_down=down)
    cv = book.R['Cv']['f'] if 'Cv' in book.R else 0.0
    ver = cv / np.maximum(cv + book.R['C']['f'], 1e-300) if 'Cv' in book.R else np.zeros(nA * P)
    K.step_year(book, rate, 1.0, gm[N], 0.0, alpha_C=1.0)
    sh = lambda x: np.asarray(x).reshape(nA, P)
    return dict(net=sh(book.paid - book.refunded), refunds=sh(book.refunded), tw=sh(book.family_true()), ver=sh(ver))


def stat(x):
    x = np.asarray(x, float)
    return dict(mean=float(np.nanmean(x)), p10=float(np.nanpercentile(x, 10)), p50=float(np.nanpercentile(x, 50)), p90=float(np.nanpercentile(x, 90)))


def curves(r, al):
    """C.1 and M7d over TW(1), and C.1 over TW(alpha), (A, P) each."""
    i = int(np.flatnonzero(np.isclose(al, 1.0))[0])
    d = r['net'] - r['net'][i]
    ok = r['tw'][i] > 0
    c1 = np.where(ok, 100.0 * d / np.where(ok, r['tw'][i], 1.0), np.nan)
    lost = np.where(ok, 100.0 * (r['refunds'][i] - r['refunds']) / np.where(ok, r['tw'][i], 1.0), np.nan)
    c1a = np.where(r['tw'] > 0, 100.0 * d / np.where(r['tw'] > 0, r['tw'], 1.0), np.nan)
    return c1, lost, c1a


def zone_rows(al, c1):
    lo, hi = U.tolerant_zone(al, np.nan_to_num(c1, nan=0.0), TOL)
    a = np.asarray(al, float)
    out = {}
    for nm, e, end in (('lower', lo, a[0]), ('upper', hi, a[-1])):
        out[nm] = dict(**stat(e), share_at_grid_end=float(np.mean(np.isclose(e, end))))
    w = hi - lo
    out['width'] = stat(w)
    out['share_width_under_one_step'] = float(np.mean(w < 0.0251))                        # the zone is no wider than one fine-grid step: effectively empty
    return out


def at(al, x, a0):
    return stat(x[int(np.flatnonzero(np.isclose(al, a0))[0])])


def one(ctx, th, gr, key, sched, V0, d, var, q, al, gfix=None):
    spec = SCHED[sched]
    b = R.shaped(ctx, th, spec['ratio'])
    rate = sc.rate_function(spec['k_ln'], spec['tau_0'], spec['tau_m'], b.w_min, 'logistic_ln')
    g = gr[:b.G + 1] + d if gfix is None else np.full((b.G + 1, gr.shape[1]), gfix)
    v = VARIANTS[var]
    if var == 'asis' and q == 1.0:
        r = U.declaration_runs(rate, g, V0, al)
        r['ver'] = np.zeros_like(r['net'])
    else:
        v = v or {}
        r = runs(rate, g, V0, al, q=q, c=v.get('c', 0.0), lam=v.get('lam', 0.0), cap=v.get('cap', 'units'), down=v.get('down', 'allow'))
    c1, lost, c1a = curves(r, al)
    i1 = int(np.flatnonzero(np.isclose(al, 1.0))[0])
    COARSE = [int(np.flatnonzero(np.isclose(al, a))[0]) for a in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 5.0)]   # the manifest's eight alphas, as O7 and OD1 use
    return dict(key=key, sched=sched, V0=V0, w_min=float(b.w_min), G=int(b.G), d=d, var=var, q=q,
                curve={f'{a:g}': dict(net=stat(r['net'][j]), net_over_V0_pct=stat(100 * r['net'][j] / V0), refunds=stat(r['refunds'][j]), M7c=stat(c1[j]), M7d=stat(lost[j]), M7c_tw_alpha=stat(c1a[j]), share_inside=float(np.mean(np.abs(c1[j]) < TOL)), dTW_pct=stat(100 * (r['tw'][j] - r['tw'][i1]) / np.where(r['tw'][i1] > 0, r['tw'][i1], np.nan)), verified_share=stat(r['ver'][j]), tw=stat(r['tw'][j])) for j, a in enumerate(al)},
                zone_coarse=zone_rows(al[COARSE], c1[COARSE]), zone=zone_rows(al, c1), zone_tw_alpha=zone_rows(al, c1a), tw1=stat(r['tw'][i1]), net1=stat(r['net'][i1]))


def main():
    t0 = time.time()
    ctx, th, gr, gd = sw.setup('household', A.paths)
    sol = json.load(open('results/255c-headline-corrected/solve.json'))
    D = {'g0': 0.0, 'g1': float(sol['3']['param']), 'g2': float(sol['4']['param'])}
    al = np.array(ALPHAS)
    print('setup', f'{time.time() - t0:.0f} s', 'paths', gr.shape, 'grid', len(al), flush=True)
    jobs = []
    for gk, bk, sk, vk in itertools.product(D, BANDS, SCHED, VARIANTS):                      # growth, band, schedule, run settings, q 1
        jobs.append((gk, bk, sk, vk, 1.0))
    for bk, qv, vk in itertools.product(BANDS, Q[1:], ('asis', 'both')):                      # the third-party share, 217c, g0
        jobs.append(('g0', bk, '217c', vk, qv))
    for vk in ('asis', 'c', 'v2'):                                                            # v1's growth: constant 10.45% a year, N 30 (research/model-audit/v1-errors.md B1)
        jobs.append(('gconst', 'V20', '217c', vk, 1.0))
    if A.smoke:
        jobs = jobs[:4]
    out = []
    for gk, bk, sk, vk, qv in jobs:
        t1 = time.time()
        out.append(one(ctx, th, gr, f'{gk}/{bk}/{sk}/{vk}/q{qv:g}', sk, BANDS[bk], D.get(gk, 0.0), vk, qv, al, 0.1045 if gk == 'gconst' else None) | dict(growth=gk, band=bk))
        z = out[-1]['zone']
        print(f'{out[-1]["key"]}: zone {z["lower"]["p50"]:.3f}..{z["upper"]["p50"]:.3f} (median), w_min {out[-1]["w_min"]:.3g}, {time.time() - t1:.1f} s', flush=True)
    os.makedirs(A.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, paths=int(gr.shape[1]), seed=sw.SEED, tol=TOL, alphas=list(map(float, al)), d_growth=D, mean_g_v3_paths=float(gr[:31].mean()), sd_g_v3_paths=float(gr[:31].std()), gconst_v1=0.1045, bands=BANDS, schedules=SCHED, variants=VARIANTS, q=Q, seconds=round(time.time() - t0, 1), runs=out),
              open(os.path.join(A.out, 'results.json'), 'w'), indent=1)
    print('done:', len(out), 'runs', f'{time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()
