"""284c S0: the calibration read of v2's corporate levy. Runs on Actions (.github/workflows/levy-calib.yml): python -I results/270c-corporate-levy/calib_284c.py --out out
No model is run. It repeats v2's levy arithmetic (rates_core.py, `_levy_base`, `levy_base_median`, `calibrate_levy`, `levy_path` at the commit before 11e22e0, which removed v2) on the JST series and reports (1) the median window-mean levy base over every country and window, nominal and real, (2) the entry rate tau0 that makes the median levy equal the target (3.08% of GDP, and 3.47%), (3) the UK-window levy that follows, to set beside 2.77 to 2.88, (4) the guru's magnitude check on UK 1950-2020 and what rate would give 2.82 with 283r's market cap (84.1%).
v2's wdt_jst.py (windows) is read from git; the panel columns are rebuilt here as v2's `panel` builds them. Never prints the JSON in full."""
import sys, os, json, argparse, subprocess, tempfile, importlib.util
import numpy as np, pandas as pd

ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); A = ap.parse_args()
os.makedirs(A.out, exist_ok=True)
rev = subprocess.check_output(['git', 'rev-parse', '11e22e0^'], text=True).strip()
tmp = tempfile.mkdtemp()
for f in ('wdt_jst.py', 'jst_r6.json'):
    open(f'{tmp}/{f}', 'wb').write(subprocess.check_output(['git', 'show', f'{rev}:model_v2/{f}']))
spec = importlib.util.spec_from_file_location('wdt_jst', f'{tmp}/wdt_jst.py'); W = importlib.util.module_from_spec(spec); sys.modules['wdt_jst'] = W; spec.loader.exec_module(W)
J = json.load(open(f'{tmp}/jst_r6.json'))

LV = dict(tau=0.70, f_inc=0.10, f_attr=0.488, mc_gdp=0.876)       # v2 defaults, WDT_Params.toml [rates.defaults].levy
T = 100
RET = ['capital_tr', 'eq_tr', 'housing_tr', 'risky_tr', 'safe_tr', 'bond_tr', 'eq_capgain']; FIS = ['gdp', 'expenditure', 'revenue', 'cpi', 'pop', 'hpnom']


def panel(iso):
    c = J['countries'][iso]
    ser = lambda v: pd.Series([np.nan if x is None else x for x in c['series'][v]], index=pd.Index(c['years'], name='year'), dtype=float)
    d = pd.DataFrame({v: ser(v) for v in RET + FIS})
    d['infl'] = d['cpi'].pct_change()
    for r in RET:
        d[f'{r}_real'] = (1.0 + d[r]) / (1.0 + d['infl']) - 1.0
    d['exp_gdp'] = d['expenditure'] / d['gdp']; d['gdpg'] = d['gdp'].pct_change(); d['gpc'] = (d['gdp'] / d['pop']).pct_change()
    d['gpc_real'] = (1.0 + d['gpc']) / (1.0 + d['infl']) - 1.0
    return d


def base(eqg, gdpg, infl, kind):
    eqg, gdpg, infl = (np.asarray(x, float) for x in (eqg, gdpg, infl))
    if kind == 'real':
        eqg, gdpg = (1.0 + eqg) / (1.0 + infl) - 1.0, (1.0 + gdpg) / (1.0 + infl) - 1.0
    return np.maximum(0.0, eqg) / (1.0 + gdpg)


COLS = ['capital_tr_real', 'safe_tr_real', 'risky_tr_real', 'exp_gdp', 'infl', 'gpc', 'gpc_real', 'eq_capgain', 'gdpg']
allw = {'nominal': [], 'real': []}; uk = {'nominal': [], 'real': []}; ukyears = None
for iso in sorted(J['countries']):
    d = panel(iso)
    for w in W.loop_windows(W.usable_years(d, COLS), T, wrap=True):
        sub = d.reindex(w['years'])
        for k in allw:
            m = float(base(sub['eq_capgain'], sub['gdpg'], sub['infl'], k).mean()); allw[k].append(m)
            if iso == 'GBR': uk[k].append(m)
out = dict(commit_before_removal=rev, windows_all=len(allw['nominal']), windows_uk=len(uk['nominal']), params=LV, T=T)
out['base_median_all'] = {k: float(np.median(v)) for k, v in allw.items()}
out['base_uk'] = {k: dict(median=float(np.median(v)), mean=float(np.mean(v))) for k, v in uk.items()}
out['solve'] = {}
for tgt in (0.0308, 0.0347):
    for k in ('nominal', 'real'):
        need = tgt / (LV['mc_gdp'] * out['base_median_all'][k])           # tau f_inc + tau0 f_attr
        tau0 = (need - LV['tau'] * LV['f_inc']) / LV['f_attr']
        levy = [need * LV['mc_gdp'] * b for b in uk[k]]
        out['solve'][f'target{tgt:.4f}_{k}'] = dict(need_rate=need, tau0=tau0, tau0_floored=max(tau0, 0.0), uk_window_levy_pct_gdp=dict(median=100 * float(np.median(levy)), mean=100 * float(np.mean(levy)), p10=100 * float(np.percentile(levy, 10)), p90=100 * float(np.percentile(levy, 90))))
# the guru's check: UK, 1950-2020
d = panel('GBR'); d = d.loc[1950:2020]
chk = {}
for k, col in (('real', 'eq_capgain_real'), ('nominal', 'eq_capgain')):
    g = d[col].dropna()
    chk[k] = dict(n=int(len(g)), mean=float(g.mean()), share_up=float((g > 0).mean()), mean_positive=float(g[g > 0].mean()), mean_max0=float(np.maximum(g, 0).mean()))
out['uk_1950_2020_equity_price_return'] = chk
for k in chk:
    for tau in (0.04, 0.15):
        for mc in (0.841, 0.636, 1.753):
            out.setdefault('gross_pct_gdp', {})[f'{k}_tau{tau}_mc{mc}_max0'] = 100 * tau * mc * chk[k]['mean_max0']
            out.setdefault('gross_pct_gdp_by_positive_mean', {})[f'{k}_tau{tau}_mc{mc}'] = 100 * tau * mc * chk[k]['share_up'] * chk[k]['mean_positive']
out['tau_giving_2p82_with_mc_0p841'] = {k: 0.0282 / (0.841 * chk[k]['mean_max0']) for k in chk}
out['tau_giving_2p82_on_uk_median_base'] = {k: 0.0282 / (0.841 * out['base_uk'][k]['median']) for k in uk}
json.dump(out, open(f'{A.out}/calib.json', 'w'), indent=1)
md = ['# 284c S0 calibration read of v2', '', '```json', json.dumps(out, indent=1), '```']
open(f'{A.out}/tables.md', 'w').write('\n'.join(md) + '\n'); print('\n'.join(md))
