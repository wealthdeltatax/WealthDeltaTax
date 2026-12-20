"""Brief 431c: the refund and replacement architecture, three switches and no default choice. numpy only; nothing runs at import.

   ringfence   a floor K on L, the joint-stress capital of 426c's term c with no replacement share: K = shock x GDP + lam x T0, T0 = (a + b + shock x GDP) / (1 - lam).
               Replacement and planned draws may not take L below K; refunds may take all of it. b uses last year's planned draw (this year's is not yet decided).
   repay       the government backstop's recovery rule: the share of the surplus above S* + L* that repays the claim (today 1; 0 is no repayment) and real interest on it (today 0).
   gate        a step opens only if the commitment a year after it (D + Delta; `completion`: every planned tax at its full size) is at most `tol` x the sustainable envelope:
               E = mean of the last 5 years of (receipts, levy included, less refund claims and operating cost) + (1 - m)(r - g) x (S + L), not below 0; r the stated mean return less the
               running cost, g the median GDP growth of the run. With D above E for `years` years in a row, one council step a year comes back.
The stress of K is read from the paths' own draws (foresight), as in 426c. A backstop covers refunds only: replaced revenue the fund cannot pay stays unmet in every arm."""
import numpy as np

from model_v3.core import fund_gap as fg, fund_size as fz

WINDOW, TOL = 5, 1e-9
NAMES = ('ringfence', 'ringfence_confidence', 'ringfence_horizon', 'repay_share', 'repay_rate_pct', 'sustain_gate', 'gate_tolerance', 'gate_retention', 'gate_years', 'gate_commitment', 'gate_return_pct', 'gate_basis', 'gate_cover', 'gate_k')


def setting(levers):
    """None when every switch is off, so a run and its record are as before; else dict with any of `fence` (n, h), `repay` (share, rate), `gate` (tol, keep, years, completion, ret). ValueError outside the options."""
    got = lambda k, d: d if levers.get(k, 'off') == 'off' else levers[k]                 # levers.json holds 'off' for a value not set
    num = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    whole = lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= 1
    out = {}
    for k in ('ringfence', 'sustain_gate'):
        if got(k, 'off') not in ('off', 'on'):
            raise ValueError(f'{k} is off or on: {levers[k]!r}')
    if got('ringfence', 'off') == 'on':
        n, h = got('ringfence_confidence', 20), got('ringfence_horizon', 1)
        if not (num(n) and n > 1 and whole(h)):
            raise ValueError(f'ringfence_confidence is above 1, ringfence_horizon a whole number from 1: {n!r}, {h!r}')
        out['fence'] = dict(n=float(n), h=int(h))
    share, rate = got('repay_share', None), got('repay_rate_pct', None)
    if share is not None or rate is not None:
        share, rate = 1.0 if share is None else share, 0.0 if rate is None else rate
        if not (num(share) and 0 <= share <= 1 and num(rate) and rate >= 0):
            raise ValueError(f'repay_share is in [0, 1], repay_rate_pct not negative: {share!r}, {rate!r}')
        if levers.get('promise_regime', 'rule') != 'backstop':
            raise ValueError('repay_share and repay_rate_pct are the backstop claim\'s recovery rule: they need promise_regime backstop')
        out['repay'] = dict(share=float(share), rate=float(rate) / 100.0)
    if got('sustain_gate', 'off') == 'on':
        tol, m, years = got('gate_tolerance', 1.0), got('gate_retention', 0.25), got('gate_years', WINDOW)
        what, ret = got('gate_commitment', 'step'), got('gate_return_pct', 4.74)
        if not (num(tol) and tol > 0 and num(m) and 0 <= m <= 1 and whole(years) and what in ('step', 'completion') and num(ret)):
            raise ValueError(f'gate_tolerance above 0, gate_retention in [0, 1], gate_years a whole number from 1, gate_commitment step or completion: {tol!r}, {m!r}, {years!r}, {what!r}, {ret!r}')
        out['gate'] = dict(tol=float(tol), keep=float(m), years=int(years), completion=what == 'completion', ret=float(ret) / 100.0)
        be = fg.gate_setting(got)                                                         # 456c: the break-even envelope (core/fund_gap.py); off adds no key
        out['gate'].update(be=be) if be else None
    return out or None


class Waterfall:
    """The part of the switches the waterfall holds, one instance a run: the fence's stress, the receipts window of the envelope and the records. `a`: `setting`'s dict; `r`, `ref`, `gdp` (T, P); `o` the running cost, basis points."""

    def __init__(self, a, r, ref, gdp, o):
        if gdp is None:
            raise ValueError('ringfence and sustain_gate need gdp')
        T, P = ref.shape
        self.fence, self.gate, self.ref, self.gdp = a.get('fence'), a.get('gate'), ref, np.asarray(gdp, float)
        self.share, self.rate = (a['repay']['share'], a['repay']['rate']) if 'repay' in a else (1.0, 0.0)
        self.planned, self.take, self.rec = np.zeros(P), [], {}
        z = lambda: np.zeros((T, P))
        if self.fence:
            self.lam, self.shock, _ = fz.stress(r, ref, self.gdp, self.fence['n'], self.fence['h'])
            self.rec.update(ringfence=z(), ringfence_held=z())
        if self.gate:
            g = float(np.median(self.gdp[1:] / self.gdp[:-1]) - 1.0) if T > 1 else 0.0
            self.spread = max(self.gate['ret'] - o / 10000.0 - g, 0.0)
            self.rec.update(gate_envelope=z(), gate_shut=np.zeros((T, P), bool), gate_over=np.zeros((T, P), int))
            self.be = fg.BreakEven(self.gate['be'], r, self.gdp, o, self.rec, z) if self.gate.get('be') else None                  # 456c
        if self.rate:
            self.rec['gov_interest'] = z()

    def interest(self, t, GD):
        """The claim after year t's interest."""
        if not self.rate:
            return GD
        self.rec['gov_interest'][t] = GD * self.rate
        return GD + self.rec['gov_interest'][t]

    def floor(self, t, unpaid, cost):
        """K of year t (P,), or None with no ring-fence."""
        if not self.fence:
            return None
        tm = fz.terms(self.ref[t], unpaid, cost, self.planned, 0.0, 0.0, self.gdp[t], self.lam[t], self.shock[t], fz.RG_MIN, 0.0)
        self.rec['ringfence'][t] = tm['c']
        return tm['c']

    def held(self, t, x):
        if self.fence:
            self.rec['ringfence_held'][t] += x

    def open_gate(self, t, hook, net, assets, gross=None, L=None):
        """Year t's envelope, handed to the hook before it reads its demand; `net` (P,) receipts less refund claims and operating cost, `assets` S + L; 456c break_even: `gross` (P,) rec - ref and `L` (P,), `core/fund_gap.BreakEven`."""
        if not self.gate:
            return
        self.take = (self.take + [net])[-WINDOW:]
        E = self.be.envelope(t, gross, L, assets) if self.be else np.maximum(sum(self.take) / len(self.take) + (1.0 - self.gate['keep']) * self.spread * assets, 0.0)
        self.rec['gate_envelope'][t], hook.gate = E, (E, self.gate)

    def judge(self, t, hook):
        if self.gate and hasattr(hook, 'judge'):
            hook.judge(t)

    def close(self, t, hook, planned):
        self.planned = planned
        if self.gate:
            self.rec['gate_shut'][t], self.rec['gate_over'][t] = getattr(hook, 'shut', False), getattr(hook, 'over', 0)

