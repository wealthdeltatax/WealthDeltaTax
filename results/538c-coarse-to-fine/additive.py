"""538c S1: can a small run be added to? One 488c cell on 8 paths at once, and on paths 0 to 3 and 4 to 7 of the same seed: every per-path column must be equal. Then again with the council's two
cross-path medians (core/council_policy.py `see`: the returns and the GDP growth of the year, over the paths of the run) held at a constant. ANALYSIS ONLY, about 3 minutes, no model change.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/538c-coarse-to-fine/additive.py OUTDIR"""
import importlib.util
import sys

sys.path.insert(0, 'results/484c-pilot')
sys.path.insert(0, 'results/488c-confirmation')
spec = importlib.util.spec_from_file_location('c488', 'results/488c-confirmation/run.py')
C = importlib.util.module_from_spec(spec)
sys.modules['c488'] = C
spec.loader.exec_module(C)
E = C.E
CELLS = ('fast-T2-band40-80|W0-a-r3.5-l3', 'fast-T2-band40-80|res10-a-r4.74')


def main():
    import numpy as np
    E.setup(sys.argv[1])
    R, rec = E.ENV['R'], E.ENV['record']
    job, read, first, got = R.job, rec.read, [0], {}
    R.job = lambda *a, **k: dict(job(*a, **k), a=first[0])                          # run 10's job takes the first path

    def keep(*a, **k):
        out = read(*a, **k)
        got['cols'] = out[0]
        return out
    rec.read = keep
    have = {c['cell']: c for c in C.cells()}

    def per_path(name, a, n):
        first[0] = a
        _, _, _, err = E.work((0, dict(have[name], seed=E.SEEDS[0], n=n)))
        assert not err, err
        return {k: np.asarray(v) for k, v in got['cols'].items()}

    def compare(label):
        for name in CELLS:
            whole, lo, hi = per_path(name, 0, 8), per_path(name, 0, 4), per_path(name, 4, 4)
            bad = [k for k in whole if not np.array_equal(whole[k], np.concatenate([lo[k], hi[k]]))]
            print(f'{label}: {name}: {len(bad)} of {len(whole)} per-path columns differ: {" ".join(bad)}', flush=True)

    compare('as run')
    from model_v3.core import council_policy as cpo

    class Held:
        def __getattr__(self, k):
            return getattr(np, k)

        def median(self, v, *a, **k):
            return 0.03 if np.ndim(v) == 1 else np.median(v, *a, **k)
    cpo.np = Held()
    compare('medians held')


if __name__ == '__main__':
    main()
