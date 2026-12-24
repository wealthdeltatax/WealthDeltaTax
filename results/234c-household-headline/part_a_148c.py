"""221c part A: the two failures of the 148c entry in project/brief-suggestions.md, reproduced and traced at the commit that recorded them. A diagnostic: it changes no model file.

The code must be the one at commit 99170cf4 (old folder layout), so run it from a worktree of that commit:
    git worktree add <dir> 99170cf4
    cd <dir>
    python <this file> i1        median_high, market paths, `indep` GDP paths: the I1 stop. Seen only with NPY_DISABLE_CPU_FEATURES unset, on a processor with AVX-512
    python <this file> residual  min_mid, the same settings: the account residual. Run with NPY_DISABLE_CPU_FEATURES=X86_V4
Each runs 200 paths and takes several minutes at most.
"""
import sys
from pathlib import Path

ROOT = Path.cwd()
if not (ROOT / 'docs/model-v3/household-arm-run/run_grid.py').exists():
    sys.exit('run this from the root of a worktree at commit 99170cf4')
sys.path[:0] = [str(ROOT), str(ROOT / 'docs/model-v3/household-arm-run'), str(ROOT / 'docs/model-v3/household-arm-account')]
import run_grid as G                  # noqa: E402
import numpy as np                    # noqa: E402
import yaml                           # noqa: E402
from model_v3.runner import arm as ab  # noqa: E402

H = ab.HouseholdHook
LINES = 14


def go(point):
    ctx, inp = G.A.setup()
    manifest = yaml.safe_load((ROOT / 'docs/model-v3/outputs.yml').read_text())
    c = G.point_ctx(ctx, inp, point, True, 'safe', {'gdp_paths': 'indep'})
    return G.run_point(c, inp, point, manifest, 200, 100, G.SEED)[1]


def net(h):
    return h._n(h.q) - (h.PL - h.PK)


def i1():
    """The failing line at its last `pre`: the opening total and family value are both rounding remainders, and the year's flow is applied as a ratio of them."""
    pre, check, seen = H.pre, H._check, {}

    def pre_(h, book, t, g):
        before = (book is h.book, net(h).copy() if book is h.book else None, book.family_true().copy() if book is h.book else None)
        out = pre(h, book, t, g)
        if before[0]:
            seen[id(book)] = (before[1], before[2], h._n(h.q1) - (h.PL - h.PK))
        return out

    def check_(h, book):
        try:
            check(h, book)
        except ValueError:
            n, fam = net(h), book.family_true()
            tol = np.maximum(1e-7, 1e-9 * np.abs(n))
            i = int(np.argmax(np.abs(fam - n) / tol))
            n0, fam0, n1 = (float(a[i]) for a in seen[id(book)])
            print(f'I1 fails: path {i // LINES} line index {i % LINES} year {len(h.gh)}: family {fam[i]:.8g}, class total {n[i]:.8g}, gap {abs(fam[i] - n[i]):.3g} against tolerance {tol[i]:.1g}')
            print(f'  opening total {n0:.6g}, opening family value {fam0:.6g}, their gap {n0 - fam0:.2g}; family / total {fam0 / n0:.6g}')
            print(f'  closing total {n1:.8g} x (family / total) = {n1 * fam0 / n0:.8g}')
            raise

    H.pre, H._check = pre_, check_
    chk = go('median_high')
    print(chk['error'][:300] if chk.get('error') else 'held: no I1 stop (expected unless NPY_DISABLE_CPU_FEATURES is unset on an AVX-512 processor)')


def residual():
    """The first line whose account residual passes 1e-6: the residual against the lien written off that year."""
    post, done = H.post, []

    def post_(h, book, fl):
        post(h, book, fl)
        r = h.account()['residual']
        i = int(np.argmax(np.abs(r)))
        if not done and abs(r[i]) > 1e-6:
            done.append(1)
            wo, accr = (float(np.broadcast_to(a, book.n)[i]) for a in (h.wo, h.accr))
            print(f'path {i // LINES} line index {i % LINES} year {len(h.gh)}: account residual {r[i]:.16g}, lien written off {wo:.16g}, difference {r[i] - wo:.2g} (lien accrued this year {accr:.3g}, rate {book.r_def})')

    H.post = post_
    chk = go('min_mid')
    print('largest account residual of the run', chk.get('account_residual_max'), chk.get('error') or '')


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    dict(i1=i1, residual=residual).get(mode, lambda: sys.exit(__doc__))()
