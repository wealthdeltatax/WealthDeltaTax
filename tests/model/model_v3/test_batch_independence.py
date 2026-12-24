"""Brief 279c: a household-arm path does not depend on the other paths of its batch. The 268c council (situation a, x 15, scenario none) on paths 40 to 79 of the 200-path draw: the 40 equal 2 x 20 and five of them run alone, byte for byte.

What "collected" means here: the 268c driver's `collect` stores float32, so M2, M2b and its other fields are compared as stored. Receipts, refunds and yearly L are compared at full precision.

One known exception, named here and not hidden: run alone (one path), some full-precision outputs differ in their last bits, yearly L among them. numpy adds the nine taxes of `(phi * base).sum(axis=0)` pairwise when there is one path and row by row when there are more
(`core/replacement.py` demand, and its copy in `results/253c-council-two/council_two.py`); a path run as a batch of two copies of itself is byte identical. So alone, yearly L is held to a relative 1e-9, and byte for byte as two copies (`results/278c-batch-dependence/note-279c.md`).

The council is a results driver that patches the model's modules for the whole process, so the checks run in a child process (this file run as a script)."""
import importlib.util
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
LO, MID, HI = 40, 60, 80
CHOSEN = (40, 47, 59, 66, 79)                                          # 59 has a lien of its own where others have none; the rest have none where another path has one (asserted below)


def test_a_path_does_not_depend_on_its_batch():
    r = subprocess.run([sys.executable, '-I', str(Path(__file__).resolve())], cwd=REPO, capture_output=True, text=True, timeout=600)
    assert r.returncode == 0, r.stdout + r.stderr


def child():
    sys.path.insert(0, 'model')
    sys.argv = ['x', 'checks']                                          # the driver reads its stage at import
    s = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
    m = importlib.util.module_from_spec(s)
    sys.modules['run268'] = m
    s.loader.exec_module(m)
    import numpy as np
    from model_v3.runner import arm

    def go(cols):
        ctx, th, gr, gd = m.context(20261118, 200)
        m.set_sit('a', ctx)
        raw = m.ct.core(ctx, {**th, 'I-D7a': m.LEVY}, gr[:, cols], gd[:, cols], 15, council=dict(m.COUNCIL), adv=None)
        return {**m.collect(raw, m.ct.HOOK[0], None), 'receipts': np.asarray(raw.r['M1a']), 'refunds': np.asarray(raw.run['refund']), 'L': np.asarray(raw.r['fund']['L'])}

    def same(a, b, what):
        assert a.shape == b.shape and a.dtype == b.dtype, (what, a.shape, b.shape)
        nan = np.isnan(a) & np.isnan(b) if a.dtype.kind == 'f' else False
        eq = (a == b) | nan
        assert eq.all(), (what, 'entries that differ', int((~eq).sum()))

    orig, mixed = arm.HouseholdHook.settle, np.zeros(HI - LO, bool)

    def watch(self, book):
        has = (np.broadcast_to(self.PL, book.n) != 0).reshape(-1, HI - LO, len(self.st['income'])).any(axis=2)
        mixed[:] |= (~has[has.any(axis=1)]).any(axis=0)                 # paths with no lien of their own in a call where another path has one
        orig(self, book)

    arm.HouseholdHook.settle = watch
    whole = go(slice(LO, HI))
    arm.HouseholdHook.settle = orig
    assert any(mixed[p - LO] for p in CHOSEN), 'no chosen path is without a lien while another has one: the test would prove nothing'
    halves = [go(slice(LO, MID)), go(slice(MID, HI))]
    for k, v in whole.items():
        same(v, np.concatenate([h[k] for h in halves], axis=-1), f'40 against 2 x 20: {k}')
    for p in CHOSEN:
        one, two = go([p]), go([p, p])
        for k, v in whole.items():
            col = v[..., p - LO:p - LO + 1]
            same(col, two[k][..., :1], f'path {p} as two copies: {k}')
            if k == 'L':
                rel = np.abs(one[k] - col) / np.maximum(np.abs(col), 1.0)
                assert rel.max() < 1e-9, (p, 'L alone', float(rel.max()))
            else:
                same(col, one[k], f'path {p} alone: {k}')


if __name__ == '__main__':
    child()
