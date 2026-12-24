"""427c S3 item 5: the cost and memory of a run 10 cell by kind, and the size of the per-path council record (408c). A calibration, not a study: one seed, 1,000 paths, 300 years a cell, the lien ON (the default since 433c),
run in a pool of `--workers` processes one cell a process (as results/292c-headline/run.py does), so the wall and the peak memory are those of a part's job. Read-only on the model and the drivers.
Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/427c-pre-run-10/cost.py --workers {nproc} --out out [--smoke]"""
import sys, os, io, json, time, argparse, resource, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
A = ap.parse_args()
SEED, N = 20261118, (20 if A.smoke else 1000)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '392c', '--suite', 'run9', '--chunk', '1000', '--workers', '1']
s = importlib.util.spec_from_file_location('hr9', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(s)
sys.modules['hr9'] = hr
s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np
import model_v3.runner.switches as SW
AR = hr.AR
LIEN = [True]
SW.pension_gain_lien = lambda levers: True if LIEN[0] else None
SW.lien_netting = lambda levers: None
PHASE2 = dict(phase2_f=0.5, phase2_year=20)
# kind, arm or driver call, situation, x, setting
KINDS = [('point, unreactive', 'unreactive_pair', None), ('council lag 1', 'council', dict(lag=1)), ('council lag 1, two phases (409c)', 'two_phase', PHASE2),
         ('fund cap 2 x GDP (391c)', 'fund_cap_gdp', dict(lag=1, g=2.0)), ('threshold as second control (386c)', 'council_threshold', dict(lag=0)), ('threshold descent (385c)', 'descent', dict(end=300_000.0, years=50))]
JOBS = [(k, a, st, sit, x, lien) for (k, a, st) in KINDS for sit in ('a', 'b') for x in (10.0, 34.0) for lien in ((True, False) if (a == 'council' and sit == 'a' and x == 10.0) else (True,))]


def one(j):
    k, a, st, sit, x, lien = j
    LIEN[0] = lien
    t0 = time.time()
    rec = {}
    try:
        if a == 'two_phase':
            ctl = dict(AR.BASE_CTL, lag=1, **PHASE2)
            AR.CTL[0] = ctl
            raw, hk, ctx0, th2, _ = hr.run_cell(hr.cell(sit, x=x, levy='N1'), SEED, 0, N)
            AR.CTL[0] = None
        else:
            rows = AR.cell_rows(hr, a, sit, x, st or {}, (SEED,), N)
            raw = hk = None
        if hk is not None and getattr(hk, 'ctl', None) is not None and hasattr(hk.ctl, 'LEVEL'):
            L = np.asarray(hk.ctl.LEVEL)
            b = io.BytesIO(); np.savez_compressed(b, lv=L.astype(np.int8))
            ch = int((np.diff(L, axis=0) != 0).sum())
            rec = dict(level_shape=list(L.shape), level_dtype=str(L.dtype), level_raw_mb=round(L.nbytes / 1e6, 2), level_int8_zip_mb=round(b.tell() / 1e6, 3), changes_per_path=round(ch / L.shape[1], 1))
        err = None
    except Exception as e:
        err = repr(e)[:300]
    return dict(kind=k, sit=sit, x=x, lien=lien, wall_s=round(time.time() - t0, 1), peak_mb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024), err=err, **rec)


if __name__ == '__main__':
    out = Path(A.out); out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with mp.get_context('fork').Pool(A.workers, maxtasksperchild=1) as p:
        res = list(p.imap_unordered(one, JOBS, chunksize=1))
    res.sort(key=lambda r: (r['kind'], r['sit'], r['x'], not r['lien']))
    json.dump(dict(workers=A.workers, paths=N, seed=SEED, total_wall_s=round(time.time() - t0), cpu_count=os.cpu_count(), jobs=res), open(out / 'cost.json', 'w'), indent=1)
    for r in res:
        print(r, flush=True)
    print('total wall', round(time.time() - t0), 's', len(res), 'jobs', 'workers', A.workers)
    sys.exit(1 if any(r['err'] for r in res) else 0)
