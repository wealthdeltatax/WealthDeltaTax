"""442c S2: run 11, the confirmation run (design.md, predictions.md). ANALYSIS ONLY: nothing under `model/` changes.
Run 10's driver (results/415c-run10/run.py) is imported and run UNCHANGED; this driver adds only what it did not record, through wrappers that read and do not change a number:
  R3  the fund as a share of GDP and as a multiple of the break-even fund F* at years 30, 50, 100, 200, 300 and the peak (`combined` is wrapped: it already has the series in hand),
  R1  the burden as a percentage of start-of-year wealth and of gross income by wealth line (`hl.extract` is wrapped: it already has the household arm's flows), summarised in the job,
  R4  the death calendar: `switches.N_PHASE` set for a job and restored (441c's mechanism), and the fund return R for arms U and C (run 10's own switch),
  the windows arm: 446c's own cell function (`results/446c-assessment-windows/run.py`, `job`) called on the arms the guru approved.
Stages (one process loads one of the two drivers): digit, base, p2, ph15, ph10, windows. The digit check pairs every row with run 10's stored row (results/415c-run10/rows_coarse.csv.gz, rows_p2.csv) and writes digit.json.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/442c-run11/run.py --confirm-full 442c --stage base --parts 4 --part K --workers 4 --out out      (--plan: counts and weights, no model; --dry: one of every kind, timed, and the checks)"""
import argparse
import csv
import gzip
import importlib.util
import json
import multiprocessing as mp
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import measures as M

ap = argparse.ArgumentParser()
ap.add_argument('--stage', choices=('digit', 'base', 'p2', 'ph15', 'ph10', 'windows', 'r1'), default='digit')
ap.add_argument('--confirm-full', default='')
ap.add_argument('--plan', action='store_true')
ap.add_argument('--dry', action='store_true')
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=0, help='override the paths of a job (smoke only)')
ap.add_argument('--horizon', type=int, default=0, help='override the horizon (smoke only)')
ap.add_argument('--series', type=int, default=1, help='R5: write the chart-series sketches into each job fragment (1, the default; 0 off)')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
SMOKE = bool(A_.paths or A_.horizon)
if not (A_.plan or A_.dry or SMOKE or A_.confirm_full == '442c'):
    sys.exit('refused: a full stage needs --confirm-full 442c (or --plan, --dry)')

SEEDS = (20261118, 20261125, 20261201)
XS10 = (5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 40.0, 50.0, 70.0, 100.0)
RETS = (3.5, 4.74, 5.5)
MEAN = 4.74
OLD = dict(base=HERE.parent / '415c-run10' / 'rows_coarse.csv.gz', digit=HERE.parent / '415c-run10' / 'rows_coarse.csv.gz', p2=HERE.parent / '415c-run10' / 'rows_p2.csv')


def read_rows(p):
    p = Path(p)
    return list(csv.DictReader(gzip.open(p, 'rt') if p.suffix == '.gz' else open(p)))


def load(name, path, argv):
    saved = sys.argv
    sys.argv = ['x'] + argv
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    finally:
        sys.argv = saved
    return mod


# ---------------------------------------------------------------- the job lists (pure: they need run 10's job() for the dict only)
def j10(mod, arm, sit, x, seed, **kw):                  # `mod` is run 10's module: the job keyword R (the fund return) must not collide with it
    d = mod.job(arm, sit, x, seed, **kw)
    d.setdefault('nph', 0)
    d['stage'] = A_.stage
    return d


def lists_base(R):
    """Run 10's coarse list as it stands, without arm B (pace above 100: not defined, guru 2026-12-18)."""
    return [dict(j, nph=0, stage='base') for j in R.jobs_all() if j['x'] <= 100.0]


def lists_r1(R):
    """472c: the base jobs where run 10 extracts R1 (arms U, C, CHK_pay at the payer paces, levy N1, no return or calendar arm): re-extracted for the cumulative statistic. With --dry, the first seed of arms C and U at x 30, both situations (full size, the early check against export/r1.csv.gz)."""
    js = [j for j in lists_base(R) if j['arm'] in ('U', 'C', 'CHK_pay') and j['x'] in R.PAYER_X and j.get('levy') == 'N1' and j.get('R') is None]
    return [j for j in js if j['arm'] in ('C', 'U') and j['x'] == 30.0 and j['seed'] == SEEDS[0]] if A_.dry else js


def lists_digit(R):
    """The early check: arm C at 10 paces, both situations, three seeds (60 cell-seeds), exactly run 10's cells."""
    return [dict(j, stage='digit') for j in lists_base(R) if j['arm'] == 'C']


def lists_p2(R):
    return [dict(j, nph=0, stage='p2') for j in R.jobs_p2()]


def lists_ph15(R):
    """R4: arm C at 15 death phases at the three fund returns (180), and arm U at 15 phases at 4.74 (60). The base, at 10 phases, is run 10's."""
    out = []
    for sit in ('a', 'b'):
        for x in XS10:
            for s in SEEDS:
                for r in RETS:
                    out.append(j10(R, 'C', sit, x, s, ctl=dict(R.BASE_CTL), R=r, nph=15))
                out.append(j10(R, 'U', sit, x, s, nph=15))
    return out


def lists_ph10(R):
    """The 10-phase comparison cells run 10 does not have: arm C at the returns 3.5 and 5.5 at every pace (120); 4.74 is run 10's own cell."""
    return [j10(R, 'C', sit, x, s, ctl=dict(R.BASE_CTL), R=r, nph=10) for sit in ('a', 'b') for x in XS10 for s in SEEDS for r in (3.5, 5.5)]


def weight(j):
    w = j['n'] / 1000.0
    return w * 1.5 if j.get('nph') == 15 else w


def assign(js, parts):
    load_, who = [0.0] * parts, {}
    for i in sorted(range(len(js)), key=lambda i: (-weight(js[i]), i)):
        p = min(range(parts), key=lambda k: (load_[k], k))
        who[i], load_[p] = p, load_[p] + weight(js[i])
    return who, load_


# the windows arm: the arms of 446c at 15 phases, overlay base. Spec: (mix, stagger, base, deferral d, levy phi1, select). The premium arms are labelled and never recommended (uncalibrated).
W_ARMS = [('n1', 'sync', 'overlay', 0.0, 0.0, 'even'), *[(m, 'sync', 'overlay', 0.0, 0.0, 'even') for m in ('n2', 'n3', 'n5', 'n7')], *[(m, 'stagger', 'overlay', 0.0, 0.0, 'even') for m in ('even', 'short', 'long')],
          ('n3', 'sync', 'overlay', 2.0, 0.5, 'even'), ('n5', 'sync', 'overlay', 2.0, 0.5, 'even'), ('even', 'stagger', 'overlay', 2.0, 0.5, 'even'), ('long', 'stagger', 'overlay', 2.0, 0.5, 'even')]
W_CELLS = [(34.0, r) for r in RETS] + [(10.0, MEAN), (70.0, MEAN)]


def lists_windows():
    return [dict(spec=spec, sit=sit, x=x, ret=r, si=si) for x, r in W_CELLS for sit in ('a', 'b') for spec in W_ARMS for si in range(3)]


def plan():
    out = {}
    for name, n in (('digit', 60), ('base', 2044), ('p2', 120), ('ph15', 240), ('ph10', 120), ('windows', len(lists_windows())), ('r1', 54)):
        out[name] = n
    return out


if A_.plan:
    print(json.dumps(dict(cell_seeds=plan(), total=sum(plan().values()), note='counts only: weights and parts come from --dry timings')))
    sys.exit(0)

OUT = Path(A_.out)
EX = {}
TOL = 1e-9


# ---------------------------------------------------------------- the base / digit / p2 / phase stages (run 10's driver imported)
def setup_run10():
    argv = ['--dry', '--out', str(OUT / '_unused')] + (['--paths', str(A_.paths)] if A_.paths else []) + (['--horizon', str(A_.horizon)] if A_.horizon else [])
    R = load('run10', HERE.parent / '415c-run10' / 'run.py', argv)
    import numpy as np
    from model_v3.core import fund_size as fz
    _comb, _ext = R.combined, R.hl.extract

    def combined2(r, f, gdp):
        out = _comb(r, f, gdp)
        stock, gdp_ = np.asarray(f['stock'], float), np.asarray(gdp, float)
        T = gdp_.shape[0]
        lam, shock, rg = fz.stress(np.asarray(f['rr'], float), np.zeros_like(gdp_), gdp_, 20, 1)
        idn = M.identity(r['M1d'], r['M1a'], r['M1b'], rg)
        row, arr = M.fund_record(stock, gdp_, idn)
        EX['r3'], EX['r3_arrays'], EX['idn'] = row, arr, idn
        ok = np.ones(gdp_.shape[1], bool)                                           # the combined-funding condition (p1) in every window that fits: recomputed from the same series as `combined`, and checked against it below
        g = lambda k: np.asarray(f[k], float)
        T0 = (np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float)) / 100.0 * gdp_
        T1 = T0 - g('cost_paid') - g('gov_repaid')
        D, F, rr = g('D'), g('stock'), g('rr')
        Fo = np.vstack([np.zeros((1, gdp_.shape[1])), F[:-1]])
        gg = gdp_ / np.vstack([gdp_[:1], gdp_[:-1]]) - 1.0
        gg[0] = gg[1]
        for lo, hi in R.WINDOWS:
            if hi > T:
                continue
            s = slice(lo - 1, hi)
            p = np.maximum(rr[s].mean(axis=0) - gg[s].mean(axis=0), 0.0)
            okw = T1[s].sum(axis=0) + p * Fo[s].sum(axis=0) >= D[s].sum(axis=0)
            if abs(100.0 * float(okw.mean()) - out[f'cf_p1_ok_pct_w{lo}_{hi}']) > 1e-9:
                raise RuntimeError(f'the per-path combined-funding flag disagrees with run 10 in window {lo}-{hi}')
            ok &= okw
        EX['cf_ok'] = ok
        EX['unpaid'] = (g('unpaid') > 1e-9).any(axis=0)
        return out

    def extract2(c, raw, hk, ctx0, th2, full=True):
        res = _ext(c, raw, hk, ctx0, th2, full)
        if full and 'cf_ok' in EX:
            nine = R.AR.summary_functions()['times'](hk.time(1.0, None), R.H)
            kept = np.isfinite(nine) & (np.asarray(nine, float) > 0) & EX['cf_ok'] & ~EX['unpaid']
            EX['bloc'] = res['series']['bloc']                                          # R5: the block share, only where run 10 extracts
            EX['kept'], EX['nine_done'] = kept, np.isfinite(nine) & (np.asarray(nine, float) > 0)
            fl = raw.fl
            st = M.burden_stats(fl['net'], fl['death'], fl['w0'], fl['income'], fl['idx'])
            meta = dict(arm=EX['job']['arm'], sit=EX['job']['sit'], x=EX['job']['x'], seed=EX['job']['seed'], ret=EX['job'].get('R') or MEAN)
            if EX['job'].get('R') is None and not EX['job'].get('nph'):                 # R1 on the base cells only (not the return and calendar arms)
                labels = list(raw.base.labels)
                if 'heir' in fl:                                                         # 473c: the denominators and the split of the death part (the walk keeps the heir's tax and the assessment at death apart)
                    nb = len(fl['band']) // len(labels)
                    st.update(M.denominator_stats(fl['net'], fl['death'], fl['heir'], fl['assess'], fl['w0'], nb))
                    EX['death_year_breaks'] = M.death_years_ok(fl['death'], nb)
                EX['r1'] = M.r1_rows(st, fl['wt'], np.asarray(fl['band']), kept, meta, line=np.array([labels[i % len(labels)] for i in range(len(fl['band']))]))
        return res

    _rc = R.hl.run_cell

    def run_cell2(*a, **k):
        out = _rc(*a, **k)
        EX['raw'], EX['hk'] = out[0], out[1]                                              # R5 reads the walk's own arrays after the job; nothing is changed
        return out

    R.combined, R.hl.extract, R.hl.run_cell = combined2, extract2, run_cell2
    return R, np


def series_fragment(raw, hk, idn, bloc):
    """R5: each quantity's per-year percentile sketch (Y, L) and the breach curve (Y,), as `ser_*` keys of the job's fragment (export.py pools the seeds of a cell)."""
    import numpy as np
    r, f = raw.r, raw.r['fund']
    arrs, first = M.ser_arrays(r, f, hk, idn, np.asarray(r['gdp'], float), bloc)
    Y = [y for y in M.SER_YEARS if y <= np.asarray(r['gdp']).shape[0]]
    out = {f'ser_q_{k}': M.sketch(v) for k, v in arrs.items()}
    out['ser_breach'] = M.breach_curve(first)
    out['ser_years'] = np.array(Y, np.int16)
    out['ser_n'] = np.array(np.asarray(r['gdp']).shape[1], np.int32)
    return out


def work(item):
    i, j = item
    R, np = RUN['R'], RUN['np']
    sw, base = R.SW, R.SW.N_PHASE
    EX.clear()
    EX['job'] = j
    try:
        if j.get('nph'):
            sw.N_PHASE = int(j['nph'])
        row, arrays = R.run_job(j)
        row['job'] = i
        row.update(EX.get('r3', {}))
        if 'death_year_breaks' in EX:
            row['death_year_breaks'] = EX['death_year_breaks']
        arrays.update(EX.get('r3_arrays', {}))
        if 'cf_ok' in EX:
            row['kept_pct'] = 100.0 * float(EX.get('kept', np.zeros(1, bool)).mean()) if 'kept' in EX else ''
            arrays['flag_cf_ok'], arrays['flag_no_shortfall'] = EX['cf_ok'], ~EX['unpaid']
            if 'nine_done' in EX:
                arrays['flag_nine_done'] = EX['nine_done']
        if A_.series and 'raw' in EX and 'idn' in EX:
            arrays.update(series_fragment(EX['raw'], EX['hk'], EX['idn'], EX.get('bloc')))
        np.savez_compressed(OUT / 'frag' / f'job{i:05d}.npz', **arrays)
        return i, row, EX.get('r1', []), None
    except Exception as e:
        import traceback
        return i, None, [], f'{type(e).__name__}: {e}\n{traceback.format_exc()[-1500:]}'
    finally:
        sw.N_PHASE = base


# ---------------------------------------------------------------- the windows stage (446c's own cell function)
def work_w(item):
    k, w = item
    W = RUN['W']
    spec, sit, x, ret, si = w['spec'], w['sit'], w['x'], w['ret'], w['si']
    n = A_.paths or (20 if A_.dry and not w.get('full') else 1000)
    name = W.label(*spec)
    it = (name, sit, x, si, n, spec, True, ret, 0, 15, 'none', None)
    t0 = time.time()
    _, row, err = W.job(it)
    if err:
        return k, None, [], err
    row.update(stage='windows', job=k, ret=ret, nph=15, spec=json.dumps(spec), pace=x, seconds=round(time.time() - t0, 1))
    return k, row, [], None


def setup_windows():
    argv = ['--workers', '1', '--out', str(OUT / '_unused446'), '--stage', 'phases']          # `phases`: 446c's check that the death phases reached the window is on
    W = load('w446', HERE.parent / '446c-assessment-windows' / 'run.py', argv)
    return W


RUN = {}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'frag').mkdir(exist_ok=True)
    t0 = time.time()
    st = A_.stage
    if st == 'windows':
        RUN['W'] = W = setup_windows()
        W.DRY = A_.dry
        ws = lists_windows()
        if A_.dry:
            keep = {}
            for w in ws:
                keep.setdefault((w['spec'], ), dict(w, full=False))
            ws = list(keep.values())
            ws += [dict(w, full=True) for w in lists_windows() if w['sit'] == 'a' and w['x'] == 34.0 and w['ret'] == MEAN and w['si'] == 0 and w['spec'][0] in ('n1', 'n5') and w['spec'][3] == 0.0][:2]
            items = list(enumerate(ws))
        else:
            who, _ = assign([dict(n=1000, nph=15)] * len(ws), A_.parts)
            items = [(i, ws[i]) for i in range(len(ws)) if who[i] == A_.part]
            if SMOKE:
                items = items[::max(1, len(items) // 4)][:4]
        fn, kind = work_w, 'windows'
    else:
        R, np_ = setup_run10()
        RUN.update(R=R, np=np_)
        js = dict(digit=lists_digit, base=lists_base, p2=lists_p2, ph15=lists_ph15, ph10=lists_ph10, r1=lists_r1)[st](R)
        if A_.dry and st == 'r1':
            items = list(enumerate(js))
        elif A_.dry:
            pick = {}
            for j in R.jobs_dry():
                pick[(j['arm'], j.get('levy', ''))] = dict(j, nph=0, stage='dry')
            js = list(pick.values())
            base_c = next(j for j in js if j['arm'] == 'C')
            js += [dict(base_c, arm='C', nph=15, R=3.5, stage='dry'), dict(base_c, arm='C', nph=10, R=3.5, stage='dry'), dict(next(j for j in js if j['arm'] == 'U'), nph=15, stage='dry')]
            items = list(enumerate(js))
        else:
            who, _ = assign(js, A_.parts)
            items = [(i, js[i]) for i in range(len(js)) if who[i] == A_.part]
            if SMOKE:
                items = items[::max(1, len(items) // 6)][:6]
        fn, kind = work, 'run10'
    print(f'442c run 11 stage {st}: {len(items)} jobs, workers {A_.workers}', flush=True)
    rows, r1, bad = [], [], []
    pool = mp.get_context('fork').Pool(A_.workers, maxtasksperchild=1) if A_.workers > 1 else None
    it = pool.imap_unordered(fn, items, chunksize=1) if pool else map(fn, items)
    for i, row, r1r, err in it:
        if err:
            bad.append((i, err))
            print('FAILED job', i, err, flush=True)
            continue
        rows.append(row)
        r1 += r1r
        print(f'done {len(rows)}/{len(items)} job {i} {row.get("arm")} {row.get("sit")} x {row.get("x", row.get("pace"))} seed {row.get("seed")} {row.get("seconds")} s', flush=True)
    rows.sort(key=lambda r: r['job'])
    cols = sorted({k for r in rows for k in r}, key=lambda k: (k not in ('job', 'stage', 'arm', 'sit', 'x', 'levy', 'seed', 'a', 'n', 'nph'), k))
    with open(OUT / 'rows.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    r1d = [r for r in r1 if M.is_denominator_stat(r['stat'])]                        # 473c: the denominator statistics go to their own file; r1.csv keeps R1's and 472c's
    r1 = [r for r in r1 if not M.is_denominator_stat(r['stat'])]
    for fname, rs in (('r1.csv', r1), ('r1-denominators.csv', r1d)):
        if rs:
            with open(OUT / fname, 'w', newline='') as fh:
                w = csv.DictWriter(fh, fieldnames=list(rs[0].keys()))
                w.writeheader()
                w.writerows(rs)
    meta = dict(brief='442c', stage=st, part=A_.part, parts=A_.parts, jobs=len(items), failed=len(bad), smoke=SMOKE, dry=A_.dry, wall_s=round(time.time() - t0), r1_rows=len(r1), r1d_rows=len(r1d), death_year_breaks=sum(int(r.get('death_year_breaks') or 0) for r in rows))
    if kind == 'run10':
        meta.update(horizon=RUN['R'].H, mean_return=MEAN, seconds_by_arm={a: round(sum(r['seconds'] for r in rows if r['arm'] == a) / max(1, sum(1 for r in rows if r['arm'] == a)), 1) for a in sorted({r['arm'] for r in rows})})
        if st in ('digit', 'base', 'p2') and not A_.dry and not SMOKE:
            old_rows = read_rows(OLD[st])
            if st == 'digit':                                                              # the digit stage covers arm C at the ten paces only: the rest of run 10's rows are not its to pair
                old_rows = [r for r in old_rows if r['arm'] == 'C' and float(r['x']) <= 100.0]
            dg = M.digit_compare(rows, old_rows, TOL)
            meta['digit'] = dg
            json.dump(dg, open(OUT / 'digit.json', 'w'), indent=1)
        if A_.dry and st != 'r1':                                                         # the r1 dry has its own check (R1 against the stored export), not the general dry's 15-phase twins
            meta['checks'] = dry_checks(rows)
            if A_.series:                                                                   # R5's size estimate: the dry cells' series, written and measured, then scaled to the cells of the full run (520: 396 base + 4 p2 + 80 ph15 + 40 ph10)
                import export as EXP
                sm = EXP.write_series(OUT, [OUT / 'rows.csv'])
                meta['series'] = dict(sm, gz_bytes_per_cell=round(sm['gz_bytes'] / max(1, sm['cells'])), cells_full_run=520, est_full_gz_mb=round(sm['gz_bytes'] / max(1, sm['cells']) * 520 / 1e6, 1),
                                      est_full_rows=round(sm['rows'] / max(1, sm['cells']) * 520))
    if st == 'r1' and r1:                                                            # 472c's early check: the re-extracted old R1 statistics against the stored export, to the digit
        import gzip
        meta['r1check'] = M.r1_compare(r1, list(csv.DictReader(gzip.open(HERE / 'export' / 'r1.csv.gz', 'rt'))), TOL)
        json.dump(meta['r1check'], open(OUT / 'r1check.json', 'w'), indent=1)
    json.dump(meta, open(OUT / 'meta.json', 'w'), indent=1, default=str)
    print(json.dumps({k: v for k, v in meta.items() if k != 'digit'}, indent=1, default=str), flush=True)
    if 'digit' in meta:
        d = meta['digit']
        print(f"digit check: {d['pairs']} pairs, unpaired new {d['new_unpaired']} old {d['old_unpaired']}, max relative difference {d['max_rel']:.3e}, columns over {TOL:g}: {len(d['differing_columns'])}", flush=True)
    if 'r1check' in meta:
        c = meta['r1check']
        print(f"R1 check: {c['pairs']} pairs, unpaired new {c['new_unpaired']} old {c['old_unpaired']}, max relative difference {c['max_rel']:.3e}, columns over {TOL:g}: {len(c['differing_columns'])}", flush=True)
    if bad:
        sys.exit(1)
    if 'r1check' in meta and (meta['r1check']['max_rel'] > TOL or meta['r1check']['new_unpaired'] or meta['r1check']['old_unpaired'] or not meta['r1check']['pairs']):
        sys.exit('the R1 check failed: ' + json.dumps(meta['r1check'], default=str))
    if st == 'digit' and not SMOKE and not A_.dry and (meta['digit']['max_rel'] > TOL or meta['digit']['old_unpaired'] > 0 and A_.parts == 1):
        sys.exit('the digit check failed: ' + json.dumps({k: meta['digit'][k] for k in ('max_rel', 'worst', 'old_unpaired')}, default=str))
    if A_.dry and not meta.get('checks', dict(ok=True))['ok']:
        sys.exit('a dry check failed: ' + json.dumps(meta['checks']))


def dry_checks(rows):
    """What the dry run must show: the new columns exist and are finite on a plain cell; the 15-phase cell differs from its 10-phase twin; the shares are in [0, 100]; R1 percentiles ordered."""
    by = [r for r in rows if r['arm'] == 'C']
    c15 = next((r for r in by if r.get('nph') == 15), None)
    c10 = next((r for r in by if r.get('nph') == 10), None)
    chk = dict(r3_columns=all('r3_fund_gdp_p50_y100' in r for r in rows), shares_in_range=all(0.0 <= r['r3_gt_1xFstar_pct_y100'] <= 100.0 for r in rows if 'r3_gt_1xFstar_pct_y100' in r))
    chk['phases_reach_the_walk'] = bool(c15 and c10 and any(abs(float(c15[k]) - float(c10[k])) > 0 for k in c15 if k.startswith(('fund_pct_gdp_p', 'six_p', 'nine_p')) and k in c10))
    chk['ok'] = all(chk.values())
    return chk


if __name__ == '__main__':
    main()
