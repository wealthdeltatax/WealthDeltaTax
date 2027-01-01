"""543c S2: the check in the household model, paired with 508c's cells. ANALYSIS ONLY: the lever `declaration_check` is off by default; this driver sets it.
508c's two new arms (area, end-point) on the two centrals, plus 554c's two lien levers (the brief's baseline), 3 seeds of 1,000 paths. Variants: `off` (no check, everyone true); `honest` (the check, everyone true);
and a declared ratio near a boundary of S1c's envelope, three ways: `entry` (the holder at entry only, `persist first`), `later` (from year 1, `open honest`) and `both`.
Sigma is one figure for all of Route D (the model has no asset types): 0.10 (property) and 0.30 (private company). Ratios are S1c's best over and under (report-ext.md).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/543c-declaration-envelope/model.py --groups 9 --group K --workers 2 --fresh --out out      (--plan; --paths, --horizon, --only: smoke)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s508', HERE.parent / '508c-new-design' / 'run.py')
M = importlib.util.module_from_spec(spec)
sys.modules['s508'] = M
spec.loader.exec_module(M)
S, C, E = M.S, M.C, M.E

LIEN = dict(lien_falls_pension='on', lien_rate_fund='on')                                     # 554c
RATIOS = {0.10: (1.15,), 0.30: (0.85, 1.5)}                                                   # sigma: ratios
MODES = {'entry': dict(persist='first'), 'later': dict(open='honest'), 'both': {}}


def variants():
    """name: the levers beside the arm's and the lien levers."""
    out = {'off': {}}
    for s, ratios in RATIOS.items():
        check = dict(route_d_auctions='on', auction_fall='on', declaration_check=dict(sigma=s))
        tag = f's{int(round(100 * s))}'
        out[f'{tag}-honest'] = check
        for a in ratios:
            for mode, more in MODES.items():
                out[f'{tag}-r{int(round(100 * a))}-{mode}'] = dict(check, declaration=dict(alpha=[a], share=[1.0], **more))
    return out


def cells():
    have = {c['cell']: c for c in C.cells()}
    for name, lever in variants().items():
        M.ONE[name] = ({**LIEN, **lever}, (), {})
    return [M.one(have[f'{S.T.POLICY}|{s}'], arm, name, E.SEEDS) for arm in ('area', 'endpoint') for s in S.CENTRALS for name in variants()]


def watch_check():
    """508c's correction columns assume the flat hazard: with the check on, its wrapper is given a hazard of zero (the kernel replaces it anyway) and the flows are recorded at the check itself."""
    import numpy as np
    from model_v3.core import check as ck, kernel as K
    if getattr(K, 'c543', False):
        return
    K.c543 = True
    declare, look = K.declare, ck.Check.__call__

    def declared(book, alpha_C, alpha_D, lam_D=0.0, reset_D=False):
        return declare(book, alpha_C, alpha_D, 0.0 if book.looks is not None else lam_D, reset_D)

    def looked(self, book, x, reset):
        q = look(self, book, x, reset)
        rec = M.REC['now']
        if rec is not None:
            up = q * np.maximum(x['V'] - x['bp'], 0.0)
            fall = q * np.maximum(x['bp'] - x['V'], 0.0)
            book.c508_up = x['f'] * up
            for key, v in (('corr_up', x['f'] * up), ('corr_down', x['f'] * fall)):
                v = (np.broadcast_to(v, book.n).reshape(-1, rec['P'], len(rec['adults_k'])) * rec['adults_k']).sum(axis=(0, 2))
                rec.setdefault(key, np.zeros((rec['T'], rec['P'])))[int(book.t) - 1] += v / rec['phases']
        return q
    K.declare, ck.Check.__call__ = declared, looked


SETUP = E.setup                                                                               # 508c's


def setup(*a, **k):
    R = SETUP(*a, **k)
    watch_check()
    return R


E.setup = setup
E.KEYS.update(variant=('str', 'key', '-', '543c variant'))

if __name__ == '__main__':
    C.M.selftest()
    a = E.args_parser().parse_args()
    cs = cells()
    assert len({c['cell'] for c in cs}) == len(cs)
    E.main('543c', cs, a, lambda j: 870.0)
