"""276c: the model's `retirement_order` option against 266c's driver, on the same paths. CHECK ONLY: writes nothing unless --dump.
Loads `ro.py` (266c, unchanged) for its settings: household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118, scenario none, corrected reinvestment (codes 1 and 2). For each code:
  default    the model (lever 'parallel') against 266c's `par` (the study's own copy of the rule): per-path fields that differ, and the largest difference in D;
  ascending  pace 'share' against `S-asc` at x 15, pace 'pounds' against `M-asc` at x 5: largest difference in D (% of GDP, every year and path), in each tax's replaced receipts, and paths whose success differs;
  E1         (the register's central extra-cut case, not run by 266c) pace 'pounds' against 'parallel' in the model: largest difference in D.
Exit 1 if a difference is 1e-12 or more, or a path or field differs.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I tests/model/model_v3/repro_266c.py [--paths 50] [--dump FILE]
--dump FILE writes the default run's per-path record and D (E0 and E1, both codes) so that it can be compared with another commit's (this part needs neither ro.py's variants nor the new option)."""
import sys, argparse, importlib.util, pickle
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=50)
ap.add_argument('--dump')
A = ap.parse_args()
sys.argv = ['x']
spec = importlib.util.spec_from_file_location('ro', 'results/266c-retirement-order/ro.py')
ro = importlib.util.module_from_spec(spec)
sys.modules['ro'] = ro
spec.loader.exec_module(ro)
import numpy as np

st, ct, sw, s4 = ro.st, ro.ct, ro.sw, ro.s4
ctx, th, gr, gd = sw.setup('household', A.paths)
ctx = replace(ctx, sret=None)   # 497c: 266c predates the safe rate on S, so it is reproduced with the lever off (at 1.46 the E1 check's rounding noise passes 1e-12)
ro.C.MODE['y'] = float(ctx.arm['inputs']['yreg']['mid'])
PLAIN = ct.rp.Replacement                                                          # the model's own class, before any study puts a hook in its place


def model(x, extra=0, order=None):
    """The model itself (no study hook): ct.core's rows, the rule's class as shipped; `order` None leaves the lever file's setting."""
    assert ct.rv.rp.Replacement is PLAIN
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': extra, 'I-D8q': 0.75, 'I-D8m': 20.0}
    c = ctx if order is None else replace(ctx, order=order)
    return ct.R.core_run(replace(c, fund=ct.fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)


def gaps(a, b):
    D = float(np.abs(np.asarray(a.r['M1d'], float) - np.asarray(b.r['M1d'], float)).max())
    each = max(float(np.abs(np.asarray(a.r['M1e'][k], float) - np.asarray(b.r['M1e'][k], float)).max()) for k in a.r['M1e'])
    pa, pb = sw.per_path(a.r), sw.per_path(b.r)
    fields = sum(int(not np.array_equal(pa[k], pb[k], equal_nan=True)) for k in pa)
    return D, each, int((s4.size4(a)[1] != s4.size4(b)[1]).sum()), fields


def main():
    bad, dump = [], {}
    for code in (1, 2):
        st.set_code(code, ctx)
        if A.dump:
            for e in (0, 1):
                r = model(5, e)
                dump[(code, e)] = (sw.per_path(r.r), np.asarray(r.r['M1d'], float), {k: np.asarray(v, float) for k, v in r.r['M1e'].items()})
            continue
        D, each, fail, fields = gaps(model(5), ro.once('par', code, 5, ctx, th, gr, gd)[0])
        print(f'code {code} default vs 266c par, x 5: D {D:.3g}, per tax {each:.3g}, success paths differing {fail}, per-path fields differing {fields}')
        bad += [f'default code {code}'] if D or each or fail or fields else []
        for name, pace, x in (('S-asc', 'share', 15), ('M-asc', 'pounds', 5)):
            a = model(x, order=dict(order='ascending', pace=pace))
            D, each, fail, fields = gaps(a, ro.once(name, code, x, ctx, th, gr, gd)[0])
            moved = gaps(a, model(x))[1]                                            # the option must not be the parallel rule under another name
            print(f'code {code} ascending/{pace} vs 266c {name}, x {x}: D {D:.3g}, per tax {each:.3g}, success paths differing {fail}, per-path fields differing {fields}; a tax differs from parallel by up to {moved:.3g}')
            bad += [f'{name} code {code}'] if not (D < 1e-12 and each < 1e-12 and fail == 0 and moved > 1e-3) else []
        D, each, fail, _ = gaps(model(5, 1, dict(order='ascending', pace='pounds')), model(5, 1))
        print(f'code {code} E1 ascending/pounds vs parallel, x 5: D {D:.3g}, per tax {each:.3g}, success paths differing {fail}')
        bad += [f'E1 code {code}'] if not (D < 1e-12 and fail == 0 and each > 1e-3) else []
    if A.dump:
        pickle.dump(dump, open(A.dump, 'wb'))
        return 0
    print('FAILED: ' + ', '.join(bad) if bad else 'all checks hold')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
