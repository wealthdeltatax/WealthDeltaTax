"""Brief 450c (results/450c-fund-gap-cap/design.md): the fund cap that follows the residual replacement gap. numpy only; nothing runs at import.

436c's break-even fund F* = max(D - T, 0) / p is the fund the combined-funding condition T + p F >= D needs. Here it is a live cap: L above (1 + margin) F*_t - S is released the way `fund_cap` releases it (`replacement.cap_hook`).
   T  gross net flow, rec - ref (= M1a + M1b), mean of the last k years        D  the council's own `y.D` (what the fund backs), mean of the last k years, plus with `ahead` h the planned steps
   p  median r - g of the years (or median r), mean of the last k years, less the running-cost rate o/10000, floor RG_MIN: p net of cost, T gross (cost paid follows the fund, so T net of it would make F* grow with the fund)
The ceiling never falls below L* (`y.Lt`), and S is never cut. Switches: `from` (no cap before that year), `ahead` (D plus h planned steps, linear, to the full schedule; needs the council)."""
import numpy as np

RG_MIN = 0.01                                                                                # the floor of fund_size.RG_MIN (core modules do not import each other): tests/model/model_v3/test_fund_gap.py checks they agree

PS = ('r_minus_g', 'r')


def setting(levers):
    """None for `fund_cap_gap` off; dict(margin, p, k, start, ahead) for on: `fund_cap_margin` in [0, 1] (required, no default: the study sweeps it), `fund_cap_p` r_minus_g (default) or r, `fund_cap_k` a whole number from 1 (3),
    `fund_cap_gap_from` a whole number from 0 (0, the cap acts from year 1) or `nine` (456c: from the year after the whole schedule is replaced, per path; F* at the completed plan; never on a path where that does not happen; not with `ahead`), `fund_cap_gap_ahead` a whole number from 0 (0). ValueError otherwise."""
    v = levers.get('fund_cap_gap', 'off')
    if v not in ('off', 'on'):
        raise ValueError(f'fund_cap_gap is off or on: {v!r}')
    if v == 'off':
        return None
    got = lambda k, d: d if levers.get(k, 'off') == 'off' else levers[k]                 # levers.json holds 'off' for a value not set
    m, p, k, s, a = levers.get('fund_cap_margin', 'off'), got('fund_cap_p', 'r_minus_g'), got('fund_cap_k', 3), got('fund_cap_gap_from', 0), got('fund_cap_gap_ahead', 0)
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    whole = lambda x, lo: isinstance(x, int) and not isinstance(x, bool) and x >= lo
    if not (num(m) and 0 <= m <= 1.0):
        raise ValueError(f'fund_cap_gap needs fund_cap_margin, a number from 0 to 1.0 (no default; the study sweeps it): {m!r}')
    nine = s == 'nine'
    if p not in PS or not whole(k, 1) or not (nine or whole(s, 0)) or not whole(a, 0) or (nine and a):
        raise ValueError(f'fund_cap_p is one of {PS}, fund_cap_k a whole number from 1, fund_cap_gap_from a whole number from 0 or nine, fund_cap_gap_ahead a whole number from 0 (0 with nine): {p!r}, {k!r}, {s!r}, {a!r}')
    return dict(margin=float(m), p=p, k=int(k), start=s if nine else int(s), ahead=int(a))


def rates(r, gdp, how):
    """(T,) the year's median return less the median growth of the year itself (nan in year 1, no growth is seen yet), or the median return alone."""
    rm = np.median(np.asarray(r, float), axis=1)
    if how == 'r':
        return rm
    G = np.asarray(gdp, float)
    g = np.full(G.shape[0], np.nan)
    g[1:] = np.median(G[1:] / G[:-1] - 1.0, axis=1)
    return rm - g


def hook(fcap, r, gdp, T, P):
    """Release phase before the fund cap: (t, y) -> dict(ceil), the L the year may keep, which `replacement.cap_hook` releases above. None unless `fcap` carries `gap` (cap_setting). `y` holds rec, ref, S, Lt, D, o (basis points) and `council`.
    `.out()` records gap_F (F*, pounds), gap_D and gap_T (the smoothed D and T the cap read), gap_p (the rate), (T, P)."""
    if not fcap or not fcap.get('gap'):
        return None
    if gdp is None:
        raise ValueError('fund_cap_gap needs gdp')
    s = fcap['gap']
    rg, Dh, was = rates(r, gdp, s['p']), [], np.zeros(P, bool)                               # 456c: `was`, the paths whose nine were done before this year
    rec = {k: np.zeros((T, P)) for k in ('gap_F', 'gap_D', 'gap_T', 'gap_p')}

    def year(t, y):
        Dh.append(np.asarray(y.D, float) + np.zeros(P))
        lo = max(0, t - s['k'] + 1)
        Tm = np.mean(y.rec[lo:t + 1] - y.ref[lo:t + 1], axis=0)
        Dm = np.mean(Dh[lo:t + 1], axis=0)
        nine = s['start'] == 'nine'
        if nine:
            Dm = np.asarray(y.council.full_demand(t), float) + np.zeros(P)                  # 456c: F* at the completed plan
        if s['ahead']:
            full, delta = getattr(y.council, 'full_demand', None), getattr(y.council, 'delta', None)
            if full is None or delta is None:
                raise ValueError('fund_cap_gap_ahead reads the council\'s planned steps: it needs the replacement (--replacement)')
            Dm = Dm + np.minimum(s['ahead'] * np.maximum(delta, 0.0), np.maximum(full(t) - y.D, 0.0))
        w = rg[lo:t + 1]
        p = RG_MIN if np.isnan(w).all() else max(float(np.nanmean(w)) - getattr(y, 'o', 0.0) / 1e4, RG_MIN)
        F = np.maximum(Dm - Tm, 0.0) / p
        for k, v in zip(rec, (F, Dm, Tm, np.full(P, p))):
            rec[k][t] = v
        if nine:                                                                             # 456c: the cap acts from the year after the nine were done, on those paths only
            on = was.copy()
            was[:] = was | y.council.nine_done
            return dict(ceil=np.where(on, np.maximum((1.0 + s['margin']) * F - y.S, y.Lt), np.inf))
        if t + 1 < s['start']:
            return dict(ceil=np.full(P, np.inf))                                             # the cap is off before year `from`
        return dict(ceil=np.maximum((1.0 + s['margin']) * F - y.S, y.Lt))                    # never below L*, S never cut
    year.name, year.at, year.out = 'fund_gap', 'release', lambda: rec
    return year


def gate_setting(got):
    """456c: the gate's break-even envelope, None for `gate_basis` runway (today): dict(cover, k). `got(key, default)` reads a lever with 'off' as the default. `gate_cover` c a number above 0 (1), `gate_k` a whole number from 1 (3). ValueError otherwise."""
    basis, c, k = got('gate_basis', 'runway'), got('gate_cover', 1.0), got('gate_k', 3)
    if basis not in ('runway', 'break_even') or isinstance(c, bool) or not isinstance(c, (int, float)) or not c > 0 or isinstance(k, bool) or not isinstance(k, int) or k < 1:
        raise ValueError(f'gate_basis is runway or break_even, gate_cover a number above 0, gate_k a whole number from 1: {basis!r}, {c!r}, {k!r}')
    return dict(cover=float(c), k=k) if basis == 'break_even' else None


class BreakEven:
    """456c: the gate's envelope on the break-even fund, E = max(T_k + p L / c, 0): a step opens only if L covers c times F* = max(D' - T_k, 0) / p. T_k the mean of the last k years of the gross flow rec - ref, p as `hook`'s (the window's median return
    less median growth, less the running-cost rate, floor RG_MIN: causal). `rec` gets `gate_envelope_sl`, the same with S + L (`z` makes a (T, P) array)."""

    def __init__(self, be, r, gdp, o, rec, z):
        self.be, self.rg, self.o, self.gross = be, rates(r, gdp, 'r_minus_g'), o, []
        self.sl = rec['gate_envelope_sl'] = z()

    def envelope(self, t, gross, L, assets):
        c, k = self.be['cover'], self.be['k']
        self.gross = (self.gross + [gross])[-k:]
        w = self.rg[max(0, t - k + 1):t + 1]
        p = RG_MIN if np.isnan(w).all() else max(float(np.nanmean(w)) - self.o / 1e4, RG_MIN)
        Tk = sum(self.gross) / len(self.gross)
        self.sl[t] = np.maximum(Tk + p * assets / c, 0.0)
        return np.maximum(Tk + p * L / c, 0.0)
