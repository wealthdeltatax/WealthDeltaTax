"""301c S1: where the 293c fund failures come from. ANALYSIS ONLY: nothing under `model/` changes.
293c reported 33 to 37% (a) and 9 to 12% (b) fund failure at the 75% boundary under the tranche levy, against 0% with the constant 2.82% levy, but the boundary pace differs by K (K 0: x 16.9 / 35.6; constant: 23.4 / 48.5).
Here the pace is FIXED, so pace and levy are separated: x in {5, 10, 15, 20, 25} and K in {0, 0.10, 0.18, 0.34, 0.50, 0.80} plus the constant levy, 1,000 paths by three seeds (20261118, 20261125, 20261201), the 268c council,
both situations, scenario none; plus the early-check points (constant at 23.4 a / 48.5 b, K 0 at 16.9 a / 35.6 b, 293c's boundaries).
Per path the first fund failure is the first year with an unpaid refund or an unpaid cost (`insolvent_year`, 1-based). For every failing path:
  loss run   a loss year (levy U_t = 0, i.e. the return g_t <= 0) within the w years BEFORE the failure year (w = 5; also 1 and 10), and whether the failure year itself is a loss year;
  L start    L at the start of the failure year (year-end L of the year before; L0 = 0) against its floor: 'empty' (L <= 1e-9), 'below' (0 < L < L*) or 'at or above L*' (the pace rule did not hold: the reserve was full);
  before fill the failure comes before the year both reserves first fill (`fill`; 0 = never filled);
  first cause: refund unpaid first, or cost unpaid first.
  cause     exclusive, in this order: slow fill (failure before the reserves fill), loss-year run (a loss year in the w = 5 years before, not slow fill), pace rule not holding (L at or above L* at the start, neither of the two), other.
Writes runs.jsonl (one row per case, situation, x, seed) and grid.json. Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/301c-levy-baseline/run.py --workers N --out DIR   (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                                  # 293c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_spec = importlib.util.spec_from_file_location('run293', 'results/293c-corporate-levy-tranche/run.py')
T = importlib.util.module_from_spec(_spec)
sys.modules['run293'] = T
_spec.loader.exec_module(T)
sys.argv = _argv
import numpy as np

m, SITS = T.m, T.SITS
SEEDS = T.SEEDS[:3]
N_PATHS = 40 if ARGS.smoke else 1000
XS = (10, 20) if ARGS.smoke else (5, 10, 15, 20, 25)
KS = (0.0, 0.10) if ARGS.smoke else (0.0, 0.10, 0.18, 0.34, 0.50, 0.80)
CASES = {'constant': T.CASES['constant']}
CASES.update({f'K{k:.2f}': dict(levy='tranche', K=k, label=f'tranche, K = {k:.2f}') for k in KS})
CHECK_PTS = {('constant', 'a'): 23.4, ('constant', 'b'): 48.5, ('K0.00', 'a'): 16.9, ('K0.00', 'b'): 35.6}      # 293c's boundaries (200 paths by five seeds)
WINDOWS = (1, 5, 10)
EPS = 1e-9


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def one(job):
    case, sit, x, seed = job
    t0 = time.time()
    spec = CASES.get(case) or T.CASES[case]
    ctx, th, gr, gd = m.context(seed, m.N_ALL)
    raw, hk = T.run_spec(spec, sit, float(x), seed, 0, N_PATHS)
    f, rec = raw.r['fund'], m.sw.per_path(raw.r)
    pol = np.asarray(rec['political_n']) > 0
    yr = np.asarray(rec['insolvent_year'])                         # first unpaid refund or cost, 1-based, 0 = none
    ff = yr > 0
    L, Lt = np.asarray(f['L']), np.asarray(f['L_target'])
    Tn, P = L.shape
    U = T.unit_levy(gr[:, :N_PATHS], gd[:, :N_PATHS])              # (T, P); zero in a loss year
    loss = np.asarray(U) <= 0.0
    fill = np.asarray(rec['fill'])
    ru, cu = np.asarray(rec['refund_unpaid_year']), np.asarray(rec['cost_unpaid_year'])
    row = dict(case=case, sit=sit, x=float(x), seed=seed, n=int(P), political_failures=int(pol.sum()), fund_failures=int(ff.sum()), brief='301c', commit=commit())
    idx = np.where(ff)[0]
    y = yr[idx].astype(int)
    row['first_year'] = y.tolist()
    Ls = np.array([L[yy - 2, p] if yy >= 2 else 0.0 for p, yy in zip(idx, y)], dtype=float)
    Lts = np.array([Lt[yy - 2, p] if yy >= 2 else Lt[0, p] for p, yy in zip(idx, y)], dtype=float)
    row['L_start_empty'] = int((Ls <= EPS).sum())
    row['L_start_below'] = int(((Ls > EPS) & (Ls < Lts - EPS)).sum())
    row['L_start_at_or_above'] = int((Ls >= Lts - EPS).sum())
    row['fail_year_is_loss'] = int(sum(loss[yy - 1, p] for p, yy in zip(idx, y)))
    run_w = {}
    for w in WINDOWS:
        run_w[w] = np.array([bool(loss[max(yy - 1 - w, 0):yy - 1, p].any()) for p, yy in zip(idx, y)], dtype=bool)
        row[f'loss_run_{w}'] = int(run_w[w].sum())
    before = np.array([(fill[p] == 0) or (yy < fill[p]) for p, yy in zip(idx, y)], dtype=bool)
    row['before_fill'] = int(before.sum())
    row['never_filled'] = int((fill[idx] == 0).sum())
    row['refund_first'] = int(sum((ru[p] > 0) and (cu[p] == 0 or ru[p] <= cu[p]) for p in idx))
    row['cost_first'] = int(len(idx) - row['refund_first'])
    row['cause_slow_fill'] = int(before.sum())
    row['cause_loss_run'] = int((~before & run_w[5]).sum())
    at = (Ls >= Lts - EPS)
    row['cause_pace_rule'] = int((~before & ~run_w[5] & at).sum())
    row['cause_other'] = int(len(idx) - row['cause_slow_fill'] - row['cause_loss_run'] - row['cause_pace_rule'])
    row['fill_year_mean'] = float(fill[fill > 0].mean()) if (fill > 0).any() else None
    row['fill_never'] = int((fill == 0).sum())
    row['loss_years_share'] = float(loss.mean())
    row['wall_s'] = round(time.time() - t0, 1)
    print('run', case, sit, f'x {x:g}', seed, 'political', row['political_failures'], 'fund', row['fund_failures'], f"{row['wall_s']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    jobs = [(c, s, x, sd) for c in CASES for s in SITS for x in XS for sd in SEEDS]
    jobs += [(c, s, x, sd) for (c, s), x in CHECK_PTS.items() if c in CASES for sd in SEEDS]
    t0 = time.time()
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        if ARGS.workers > 1:
            with mp.get_context('fork').Pool(ARGS.workers) as pool:
                for r in pool.imap_unordered(one, jobs, chunksize=1):
                    fh.write(json.dumps(r) + '\n')
                    fh.flush()
        else:
            for j in jobs:
                fh.write(json.dumps(one(j)) + '\n')
    json.dump(dict(brief='301c', stage=1, commit=commit(), seeds=list(SEEDS), paths=[0, N_PATHS], x=list(XS), K=list(KS), early_check_points={f'{c}|{s}': x for (c, s), x in CHECK_PTS.items()},
                   windows=list(WINDOWS), council='268c', scenario='none', cases=len(CASES), runs=len(jobs), wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid.json', 'w'), indent=1)


if __name__ == '__main__':
    main()
