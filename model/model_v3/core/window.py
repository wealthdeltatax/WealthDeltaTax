"""Brief 446c (model-specs/assessment-windows.md): the assessment window as a cash settlement of each line's yearly payment. numpy only; nothing runs at import.

VAL §3.2: a household elects one window n in {1, 2, 3, 5, 7} for its whole portfolio; formal assessment and settlement come at the window's end. The kernel keeps its annual year (the wealth path, the basis, the rate read each year: ruling W2, the labelled
approximation: the deferral does not feed back into the household's balance sheet); this module takes each line's yearly payment `pt` (+ tax, - refund) and returns the CASH of the year: zero inside a window, the settlement at its end. Every line has a running
unpaid balance b: b <- b (1 + rd) + pt each year (the deferral charge, symmetric: a deferred refund grows by the same rate), settled at the window's end, plus the flexibility levy phi1 x (n - 1) on a positive settlement.
`window_base`: `overlay` settles the balance (the timing of the yearly payments, the equivalence claim); `delta` settles instead the window's net delta at the rate read once, at the window's end (the paper's reading): the balance plus rate_end x (sum of the
window's deltas) less the sum of its yearly assessed L, floored at minus the window's gross flows (a window cannot refund more than moved through it). A line with n = 1 settles every year and is untouched (bit for bit).
A death closes the line's window in its own year and the heir's window starts the year after (the first one ends after the whole length if synchronised, after the line's own stagger phase if staggered, so a death does not re-align the stagger). Route D is not windowed: the kernel settles D at realisation (death_D), not in `pt`."""
import numpy as np

LENGTHS = (1, 2, 3, 5, 7)
MIXES = {'n1': (1, 0, 0, 0, 0), 'n2': (0, 1, 0, 0, 0), 'n3': (0, 0, 1, 0, 0), 'n5': (0, 0, 0, 1, 0), 'n7': (0, 0, 0, 0, 1), 'even': (.2, .2, .2, .2, .2), 'short': (.6, .1, .1, .1, .1), 'long': (.1, .1, .1, .1, .6)}
BASES, STAGGERS, SELECTS = ('overlay', 'delta'), ('sync', 'stagger'), ('even', 'volatile')
TYPES = ((1, False),) + tuple((n, s) for n in LENGTHS[1:] for s in (False, True))     # 483c: (length, staggered); annual first
SHARES = tuple(f"{'stagger' if s else 'sync'}{n}" for n, s in TYPES[1:])                 # 483c: the keys of `window_shares`; annual is the remainder
OBS = 5                                                              # `volatile`: every line is annual for these years, then elects by its own yearly delta / wealth
PHI, PSI = 0.6180339887498949, 0.7548776662466927                    # the golden-ratio sequences that deal lengths and offsets over the lines (uncorrelated with their wealth order)


def setting(levers):
    """None for `assessment_window` off; else dict(mix, shares over TYPES, axes, base, rd, phi1, select). Needed with on, no default (446c: both bases and both staggers are arms, the premium is not calibrated): `window_base`, `window_stagger`, `window_deferral`
    (percent a year, real, at or above 0) and `window_levy` (phi1, percent of the settled tax per year of window beyond the first, at or above 0); `window_select` even (default) or volatile. 483c: `assessment_window` shares takes the mix from
    `window_shares`, a share of the lines for each of SHARES (the rest are annual); it says which lines are staggered, so `window_stagger` stays off."""
    v, sh = levers.get('assessment_window', 'off'), levers.get('window_shares', 'off')
    if sh != 'off' and v != 'shares':
        raise ValueError(f'window_shares needs assessment_window shares: {v!r}')
    if v == 'off':
        return None
    if v != 'shares' and v not in MIXES:
        raise ValueError(f'assessment_window is off, shares or one of {tuple(MIXES)}: {v!r}')
    base, stag, sel = levers.get('window_base', 'off'), levers.get('window_stagger', 'off'), levers.get('window_select', 'even')
    if base not in BASES or stag not in (('off',) if v == 'shares' else STAGGERS) or sel not in SELECTS:
        raise ValueError(f'assessment_window needs window_base {BASES} and window_stagger {STAGGERS} (no default; off with shares), window_select {SELECTS}: {base!r}, {stag!r}, {sel!r}')
    d, f = levers.get('window_deferral', 'off'), levers.get('window_levy', 'off')
    if not all(isinstance(x, (int, float)) and not isinstance(x, bool) and x >= 0 for x in (d, f)):
        raise ValueError(f'assessment_window needs window_deferral and window_levy, numbers at or above 0 (no default; the premium is not calibrated): {d!r}, {f!r}')
    if v == 'shares':
        if not (isinstance(sh, dict) and set(sh) <= set(SHARES) and all(isinstance(x, (int, float)) and not isinstance(x, bool) and x >= 0 for x in sh.values()) and sum(sh.values()) <= 1 + 1e-9):
            raise ValueError(f'window_shares is a map from {SHARES} to shares at or above 0 that sum to at most 1: {sh!r}')
        x = [float(sh.get(k, 0.0)) for k in SHARES]
        shares = (max(0.0, 1.0 - sum(x)), *x)
    else:
        mix = dict(zip(LENGTHS, MIXES[v]))
        shares = tuple(float(mix[n]) if s == (stag == 'stagger' and n > 1) else 0.0 for n, s in TYPES)
    return dict(mix=v, shares=shares, axes=axes(shares), base=base, rd=d / 100.0, phi1=f / 100.0, select=sel)


def axes(shares):
    """483c: the sweep axes of a share vector over TYPES: the mean window length over all lines, the synchronised share and the staggered share (annual lines are in neither)."""
    return dict(mean=sum(x * n for x, (n, _) in zip(shares, TYPES)), sync=sum(x for x, (n, s) in zip(shares, TYPES) if n > 1 and not s), stagger=sum(x for x, (_, s) in zip(shares, TYPES) if s))


def deal(L, shares):
    """The window length, the stagger flag and the offset of each of L lines: types by the shares in line order along the golden sequence (so the lengths do not move with the sync and stagger split), the offsets of the staggered lines spread
    over the length, the others zero."""
    k, cum = np.arange(1, L + 1), np.cumsum(shares)
    pick = np.minimum(np.searchsorted(cum, (0.5 + k * PHI) % 1.0, side='right'), len(TYPES) - 1)
    n, s = np.array([a for a, _ in TYPES])[pick], np.array([b for _, b in TYPES])[pick]
    return n, s, np.where(s, np.floor(((0.5 + k * PSI) % 1.0) * n).astype(int), 0)


class Window:
    def __init__(self, spec, L, N):
        """The window of N lines, L lines to a block (the walk's blocks are phases and paths: line i is of type i % L)."""
        self.s, self.L, self.N, self.k = spec, L, N, np.arange(N) % L
        n, stg, off = deal(L, spec['shares'])
        self.vol = spec['select'] == 'volatile'
        self.nl, self.off = (np.ones(N, int), np.zeros(N, int)) if self.vol else (n[self.k], off[self.k])
        self.k0 = self.nl if self.vol else np.where(stg[self.k], self.off + 1, self.nl)              # an heir's first window ends k0 years after the death: the whole length (sync) or the line's own stagger phase
        self.b, self.dacc, self.dsum, self.lsum, self.agr, self.s1, self.s2 = (np.zeros(N) for _ in range(7))

    def _elect(self, t):
        """`volatile`: after OBS annual years the most volatile lines (the sample std of delta / wealth, within each block) take the longest windows of the mix."""
        sd = np.sqrt(np.maximum(self.s2 / OBS - (self.s1 / OBS) ** 2, 0.0)).reshape(-1, self.L)
        rank = np.argsort(np.argsort(-sd, axis=1, kind='stable'), axis=1, kind='stable')              # 0 = the most volatile
        u = (rank + 0.5) / self.L
        pick = np.minimum(np.searchsorted(np.cumsum(self.s['shares'][::-1]), u, side='right'), len(TYPES) - 1)
        self.nl = np.array([n for n, _ in TYPES[::-1]])[pick].reshape(-1)
        stg = np.array([s for _, s in TYPES[::-1]])[pick].reshape(-1)
        self.k0 = np.where(stg, np.floor(((0.5 + self.k * PSI) % 1.0) * self.nl).astype(int) + 1, self.nl)
        self.off = (self.nl - (t + self.k0) % self.nl) % self.nl

    def year(self, t, pt, dl, rl, ll, w0, flush=False):
        """Year t (from 1): pt the line's payment, dl its assessed delta, rl the rate read, ll its assessed L (all (N,)), w0 its opening wealth, `flush` a bool or (N,) mask of the lines whose holder dies this year.
        Returns the cash of the year (N,) and the memo lines: prem (the premium paid this year, signed: + a receipt, - a refund adjustment), due (unpaid positive balances after the year), owed (unpaid refunds, as a positive number)."""
        s = self.s
        if self.vol and t <= OBS:
            x = np.where(w0 > 0, dl / np.where(w0 > 0, w0, 1.0), 0.0)
            self.s1, self.s2 = self.s1 + x, self.s2 + x * x
        acc = self.b * s['rd']
        self.dacc, self.b = self.dacc + acc, self.b + acc + pt
        self.dsum, self.lsum, self.agr = self.dsum + dl, self.lsum + ll, self.agr + np.abs(pt)
        cl = ((t + self.off) % self.nl == 0) | flush
        end = self.b
        if s['base'] == 'delta':
            use = cl & (self.nl > 1)
            end = np.where(use, np.maximum(self.b + rl * self.dsum - self.lsum, -self.agr), self.b)
        lev = np.where(cl & (self.nl > 1) & (end > 0), end * s['phi1'] * (self.nl - 1), 0.0)
        cash, prem = np.where(cl, end + lev, 0.0), np.where(cl, self.dacc + lev, 0.0)
        for a in ('b', 'dacc', 'dsum', 'lsum', 'agr'):
            setattr(self, a, np.where(cl, 0.0, getattr(self, a)))
        due, owed = np.where(self.b > 0, self.b, 0.0), np.where(self.b < 0, -self.b, 0.0)
        self.off = np.where(flush, (self.nl - (t + self.k0) % self.nl) % self.nl, self.off)
        if self.vol and t == OBS:
            self._elect(t)
        return cash, dict(prem=prem, due=due, owed=owed)
