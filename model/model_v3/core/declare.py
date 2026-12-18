"""428c: the lever `declaration`: how payers declare their self-declared assets (Routes C and D) in the household arm. Layer L1; numpy only.
off (default): everyone declares at the true value, every number as before. A dict turns it on:
  alpha  one declared / true ratio, or a list of K (one per declaration type)
  share  K shares of each line's adults, one per type, each a number (every line) or a list by line; sum to 1 on every line. Not needed when K is 1
  open   'alpha' (default: the opening basis is declared at alpha and grandfathered untaxed) or 'honest' (the opening basis is the true value, alpha from year 1)
  years  the years whose closing wealth by type is kept (default 30, 60, 100, 300; those inside the run)
  persist 'all' (default: every generation declares at alpha) or 'first' (the holder at entry only; honest from the year after the first death)
With the lever on, each line's wealth after its first death's settlement and the net tax it paid up to then are kept too.
A type is carried as its own blocks of the walk, beside the death phases, so lines do not see each other's declaration and a mix is the weighted sum of the uniform runs.
The ratio is fixed for life and, unless persist is 'first', passes to the heir: a strategy, not a choice. Nothing is detected or penalised."""
import numpy as np

YEARS = (30, 60, 100, 300)
KEYS = ('alpha', 'share', 'open', 'years', 'persist')


def setting(levers):
    """None (off), or {'alpha': (K,), 'share': list of K (numbers or by-line arrays), 'open': str, 'years': tuple}."""
    v = levers.get('declaration', 'off')
    if v == 'off':
        return None
    if not isinstance(v, dict) or 'alpha' not in v or set(v) - set(KEYS):
        raise ValueError(f"declaration must be 'off' or a dict with 'alpha' and optionally {KEYS[1:]}, not {v!r}")
    alpha = np.atleast_1d(np.asarray(v['alpha'], float))
    if alpha.ndim != 1 or not np.all(np.isfinite(alpha) & (alpha > 0)):
        raise ValueError(f'declaration alpha must be above 0: {v["alpha"]!r}')
    share = v.get('share', [1.0] if len(alpha) == 1 else None)
    if not isinstance(share, list) or len(share) != len(alpha):
        raise ValueError(f'declaration share must be a list of {len(alpha)}, one per alpha: {share!r}')
    how = v.get('open', 'alpha')
    if how not in ('alpha', 'honest'):
        raise ValueError(f"declaration open must be 'alpha' or 'honest', not {how!r}")
    years = tuple(v.get('years', YEARS))
    if not all(isinstance(y, int) and y >= 1 for y in years):
        raise ValueError(f'declaration years must be whole numbers from 1: {years!r}')
    persist = v.get('persist', 'all')
    if persist not in ('all', 'first'):
        raise ValueError(f"declaration persist must be 'all' or 'first', not {persist!r}")
    return dict(alpha=alpha, share=share, open=how, years=years, persist=persist)


def blocks(d, n_phase, L):
    """The walk's blocks, type by type and inside a type phase by phase: (alpha_open, alpha, share) as (V,), (V,), (V, L) with V = K x n_phase."""
    K = len(d['alpha'])
    share = np.array([np.broadcast_to(np.asarray(s, float), (L,)) for s in d['share']])
    if np.any(share < 0) or np.any(np.abs(share.sum(axis=0) - 1.0) > 1e-9):
        raise ValueError('declaration shares must be at least 0 and sum to 1 on every line')
    alpha = np.repeat(d['alpha'], n_phase)
    return alpha if d['open'] == 'alpha' else np.ones(K * n_phase), alpha, np.repeat(share, n_phase, axis=0)


def weights(d, base_weights, n_phase):
    """Each block's line weights, (V, L): the burden's `wt`."""
    return blocks(d, n_phase, len(base_weights))[2] * base_weights / n_phase


def label(d):
    return dict(alpha=[float(a) for a in d['alpha']], open=d['open'], persist=d['persist'], note="428c: a fixed declaration ratio on Routes C and D for life (heirs by persist); no detection, penalty or response")
