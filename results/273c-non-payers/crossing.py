"""273c: who crosses W_min, and are non-payers' savings enough. ANALYSIS ONLY: nothing under `model/` changes (the model's base and the 217c rate function are imported and read).
Inputs: ONS WAS Round 8 Table 2.11 (individuals by age band, by household total wealth band, April 2020 to March 2022; `data/rates/totalwealthtables.xlsx`, rows 69 to 74: adults 16 and over, integer percentages as printed),
the household wealth equivalent of W_min of I-D4c (1.78 times W_min = 267,412 pounds, central), the corrected growth cases of 255c (1.1% and 2.1% a year of payer wealth over GDP, `results/255c-headline-corrected`), and the 258c/259c evidence.
Method (a synthetic cohort, rank-preserving): an adult of age a0 below the household threshold H* sits at quantile q of the age-a0 wealth distribution (log-linear between the printed band edges, ages interpolated between band mid-points 20, 30, 40, 50, 60 and 72 for 65+;
ages above 85 hold the age-85 distribution, so mortality is ignored and heirs take the quantile). After t years: ln W = ln Q_a0(q) + L (ln Q_(a0+t)(q) - ln Q_a0(q)) + g t, with L the life-cycle weight (1: the full cross-sectional age gradient, an upper bound because it mixes cohort effects; 0: none) and g the extra growth over GDP
(W_min is indexed to GDP per head, so wealth over GDP is what crosses it). Reading A: g is the case's growth on all wealth (the 237c/252c reading); reading B: the corrected reading puts the reinvestment on net financial and pension only, so g = case x (net financial + pension share of the non-payer deciles D4 to D7) / (the same share of payers, D8 to D10, wealth-weighted).
Added base: the crossers' wealth (per adult = household wealth / 1.78) over the payers' wealth at that year (the model's own base, lines at or above w_min, grown with g); a tax-weight proxy with the 217c rate function (rate(W) x W, a stock-equivalent, not the delta tax).
Adequacy: Resolution Foundation shares (259c) with the M4b and M4c tax saving of run 5 (S_central, p10 and p90; the model has no central), at stated saving shares of the gain.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/273c-non-payers/crossing.py [--out results/273c-non-payers]"""
import sys, json, csv, argparse, importlib.util, os
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--out', default='results/273c-non-payers')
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
import openpyxl
from model_v3.core import schedule as sc
from model_v3.runner import runner as R

H_STAR = 267412.0                       # household wealth equivalent of W_min = 150,000 (I-D4c central: 1.78 x W_min)
PER_ADULT = 1.78                        # adults per household at the threshold (the same row), converts household wealth to wealth per adult
EDGES = np.array([2e3, 20e3, 85e3, 200e3, 300e3, 500e3, 1e6, 2e7])           # the printed band edges, with a floor and a cap for the open ends
AGES = np.array([20., 30., 40., 50., 60., 72.])
CASES = {'g0': 0.0, 'g1': 0.011, 'g2': 0.021}
SPEC = dict(k_ln=1.0, tau_0=0.04, tau_m=0.9, ratio=0.5)
YEARS = (0, 5, 10, 15, 20, 25, 30)
M = 400                                  # quantile points per single-age cohort


def table_211():
    ws = openpyxl.load_workbook('data/rates/totalwealthtables.xlsx', read_only=True, data_only=True)['Table 2.11']
    rows = [r for r in ws.iter_rows(values_only=True)][67:74]                   # April 2020 to March 2022: 16-24 ... 65+ (spreadsheet rows 69 to 74) and 'All persons' (75)
    out = []
    for r in rows[1:7]:
        out.append(([float(x) for x in r[2:9]], float(r[10])))
    chk = rows[0][0]
    assert str(chk).startswith('April 2020') or str(rows[1][1]) == '16-24', rows[0][:3]
    return out


def build():
    t = table_211()
    pct = np.array([p for p, _ in t]) / 100.0
    pop = np.array([n for _, n in t])
    cum = np.cumsum(pct, axis=1)
    cum = cum / cum[:, -1:]                                                    # integer percentages may not sum to 100
    F = np.concatenate([np.zeros((6, 1)), cum], axis=1)                         # cumulative share at EDGES (2e3 floor ... 2e7 cap)
    return F, pop


def Fage(F, a):
    a = np.clip(a, AGES[0], AGES[-1])
    return np.array([np.interp(a, AGES, F[:, k]) for k in range(F.shape[1])]) + 1e-9 * np.arange(F.shape[1])


def Q(F, a, q):
    return np.exp(np.interp(q, Fage(F, a), np.log(EDGES)))


def cdf(F, a, w):
    return np.interp(np.log(w), np.log(EDGES), Fage(F, a))


def cohorts(F, pop):
    """Single ages 16 to 84: (age, persons)."""
    spans = [(16, 24), (25, 34), (35, 44), (45, 54), (55, 64), (65, 84)]
    return [(a, pop[i] / (hi - lo + 1)) for i, (lo, hi) in enumerate(spans) for a in range(lo, hi + 1)]


def project(F, pop, g, L, years=range(31)):
    """For each year: persons (adults, millions) among the year-0 non-payers that sit at or above H*, their wealth per adult (pounds, sum in bn), and the cohort's year-0 non-payers."""
    ev = {t: dict(n=0.0, wealth_bn=0.0, w_all=[], c_all=[], ever=0.0) for t in years}
    non0 = 0.0
    ages = cohorts(F, pop)
    for a0, n0 in ages:
        f0 = float(cdf(F, a0, H_STAR))
        q = (np.arange(M) + 0.5) / M * f0
        m = n0 * f0 / M
        non0 += n0 * f0
        w0 = Q(F, a0, q)
        ever = np.zeros(M, bool)
        for t in years:
            at = min(a0 + t, 85)
            lw = np.log(w0) + L * (np.log(Q(F, at, q)) - np.log(w0)) + g * t
            w = np.exp(lw)
            up = w >= H_STAR
            ever |= up
            e = ev[t]
            e['n'] += m * up.sum()
            e['wealth_bn'] += m * (w[up] / PER_ADULT).sum() / 1e3             # persons (thousands as printed: weighted totals are persons) x pounds per adult -> pounds; /1e3 below
            e['ever'] += m * ever.sum()
            e['w_all'].append(w[up] / PER_ADULT)
            e['c_all'].append(np.full(up.sum(), m))
    return ev, non0


def main():
    F, pop = build()
    adults = pop.sum()
    above0 = sum(n * (1 - float(cdf(F, a, H_STAR))) for a, n in cohorts(F, pop))
    print(f'adults 16+ {adults / 1e6:.2f} m; share at or above H* {100 * above0 / adults:.1f}% (I-D4b central 52.4%)', flush=True)
    ctx, th, gr, gd = sw.setup('household', 20)
    b = R.shaped(ctx, th, SPEC['ratio'])
    rate = sc.rate_function(SPEC['k_ln'], SPEC['tau_0'], SPEC['tau_m'], b.w_min, 'logistic_ln')
    pay = b.wealth >= b.w_min
    Wp_bn, Wp_pa, Wp_ad = b.wealth_bn[pay], b.wealth[pay], b.adults_k[pay]           # bn pounds, millions per adult, thousands of adults
    dec = {r['decile']: r for r in []}
    comp = list(csv.DictReader(open('data/country-packs/GBR/decile_composition.csv')))
    share = lambda d: sum(float(r['value']) for r in comp if r['decile'] == d and r['class'] in ('net_financial', 'pension')) / 100
    wt = {r['band']: float(r['value']) for r in csv.DictReader(open('data/country-packs/GBR/wealth_distribution.csv')) if r['variable'] == 'wealth_total'}
    np_share = np.mean([share(d) for d in ('D4', 'D5', 'D6', 'D7')])
    pay_share = sum(share(d) * wt[d] for d in ('D8', 'D9', 'D10')) / sum(wt[d] for d in ('D8', 'D9', 'D10'))
    ratio = float(np_share / pay_share)
    print(f'net financial + pension share: non-payer deciles D4-D7 {np_share:.3f}, payers D8-D10 {pay_share:.3f}, ratio {ratio:.3f}; w_min {b.w_min}; payer adults {Wp_ad.sum() / 1e3:.2f} m, payer wealth {Wp_bn.sum():.0f} bn', flush=True)
    res = []
    for ck, c in CASES.items():
        for rd in (('A', 'B') if c > 0 else ('A',)):
            g = c if rd == 'A' else c * ratio
            for L in (0.0, 1.0):
                ev, non0 = project(F, pop, g, L)
                row = dict(case=ck, reading=rd, g_np=g, life_cycle_weight=L, non_payers_m=non0 / 1e6, years={})
                for t in range(31):
                    e = ev[t]
                    w = np.concatenate(e['w_all']) if e['w_all'] else np.array([])
                    cw = np.concatenate(e['c_all']) if e['c_all'] else np.array([])
                    cross_bn = float((cw * w).sum() / 1e9)                              # persons x pounds per adult -> pounds -> bn
                    pay_t = float(Wp_bn.sum() * np.exp(c * t))                          # payers' wealth over GDP grows at the case's growth (its definition)
                    pa_t = Wp_pa * np.exp(c * t)
                    rev_pay = float((Wp_ad * 1e3 * pa_t * 1e6 * rate(pa_t)).sum() / 1e9)             # bn pounds: adults x wealth per adult x rate
                    wm = w / 1e6                                                        # pounds -> millions per adult
                    rev_cross = float((cw * w * rate(np.maximum(wm, b.w_min))).sum() / 1e9)
                    row['years'][t] = dict(cross_share=e['n'] / non0, cross_m=e['n'] / 1e6, ever_share=e['ever'] / non0, added_base_pct=100 * cross_bn / pay_t, added_taxweight_pct=100 * rev_cross / rev_pay,
                                           mean_wealth_per_adult=float(np.average(w, weights=cw)) if len(w) else None)
                res.append(row)
                y30 = row['years'][30]
                print(f"{ck} {rd} L{L:g}: crossing share y10 {100 * row['years'][10]['cross_share']:.1f}% y30 {100 * y30['cross_share']:.1f}% ({y30['cross_m']:.2f} m), added base y30 {y30['added_base_pct']:.2f}% of payer wealth, tax-weight proxy {y30['added_taxweight_pct']:.2f}%", flush=True)
    os.makedirs(A.out, exist_ok=True)
    json.dump(dict(adults_m=adults / 1e6, share_above=above0 / adults, h_star=H_STAR, per_adult=PER_ADULT, np_share=float(np_share), pay_share=float(pay_share), reading_B_ratio=ratio, w_min=float(b.w_min),
                   payer_wealth_bn=float(Wp_bn.sum()), payer_adults_m=float(Wp_ad.sum() / 1e3), runs=res), open(os.path.join(A.out, 'crossing.json'), 'w'), indent=1)
    with open(os.path.join(A.out, 'crossing.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['case', 'reading', 'life_cycle_weight', 'year', 'cross_share_of_nonpayers', 'crossers_m', 'ever_crossed_share', 'added_base_pct_of_payer_wealth', 'added_taxweight_pct', 'mean_wealth_per_adult_gbp'])
        for r in res:
            for t in range(31):
                y = r['years'][t]
                w.writerow([r['case'], r['reading'], r['life_cycle_weight'], t, round(y['cross_share'], 5), round(y['cross_m'], 4), round(y['ever_share'], 5), round(y['added_base_pct'], 4), round(y['added_taxweight_pct'], 4), round(y['mean_wealth_per_adult'] or 0, 0)])
    print('done', len(res), 'scenarios')


if __name__ == '__main__':
    main()
