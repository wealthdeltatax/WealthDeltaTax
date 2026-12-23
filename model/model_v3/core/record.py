"""
record.py -- what the council design records of a run: the failures and the action paths (brief 480c, gaps G1 and G11 of `results/479c-council-design/gaps.md`)
========================================================================================================================================================
Layer L1.25 (architecture.md 5.1): numpy and core/threshold.py. A pure reader of a finished run: it changes no number and no run calls it; a study driver calls `read` on the run's result.

Failures, kept apart (design.md section 1). Tier 1: L paid a refund and nothing was left unpaid. Tier 2: S and L could not pay: a refund unpaid, or (under the backstop) a draw on government, or (under the capped promise) a claim
deferred or lost. The replacement shortfall is the replaced revenue not raised, percent of GDP, read at five thresholds. Unfinished: the whole schedule never retired within the horizon.
Coverage (493c): a year is covered when T + p L >= D. T is receipts less refunds, less the cash from the year's receipts put into S beyond the refunds paid from S that year (495c: a refund is counted once; 494c: not the top-up from L, which has left L) and any repayment of the government backstop (`T_net`); L the long reserve at the end of the year (S is for refunds only);
p that path's mean of the fund return less GDP growth over the last 3 years up to the year, less the running cost, floor RG_MIN; D the replaced revenue of the year (`cover`), or the completed-plan D (`cover_full`). A year with D 0 is covered.
Actions: per instrument, the years its setting changed once the cuts had started, the mean size of a change, and the reversals (a change in the direction opposite to the change before).
`COLUMNS`, `SERIES` and `CELL` are the manifest: every exported column with its type, kind, unit and meaning.
"""

from __future__ import annotations

import numpy as np

from model_v3.core import threshold as ths

TOL = 1e-9
RG_MIN = 0.01                                                                # as fund_gap.RG_MIN (a test checks they agree)
MEAN_YEARS = 3
COVER_YEARS = (30, 100, 200, 300)
COVER = {'cover': ('D', 'the replaced revenue of the year'), 'cover_full': ('D_full', 'the completed-plan replaced revenue')}
THRESHOLDS = {'0p01': 0.01, '0p1': 0.1, '0p5': 0.5, '1': 1.0, '2': 2.0}      # percent of GDP
PERCENTILES = (10, 50, 90)
INSTRUMENTS = {'pace': 'share of the cap x', 'threshold': 'multiple of the end threshold', 'rate': 'multiple of the schedule rate', 'levy': 'rate points (share) added to tau_h', 'reinstate': 'percent of GDP brought back', 'release': 'percent of GDP released'}

COLUMNS = {   # name: (type, kind, unit, meaning); one value a path
    'tier1': ('bool', 'failure', '-', 'some year L paid a refund with nothing left unpaid'),
    'tier1_years': ('int32', 'failure', 'years', 'years of tier 1'),
    'tier2': ('bool', 'failure', '-', 'some year S and L could not pay (unpaid refund, government draw, claim deferred or lost)'),
    'tier2_years': ('int32', 'failure', 'years', 'years of tier 2'),
    'shortfall_peak_pct_gdp': ('float64', 'shortfall', '% GDP', 'the largest yearly replaced revenue not raised'),
    **{f'shortfall_years_gt_{k}': ('int32', 'shortfall', 'years', f'years the shortfall exceeded {v}% of GDP') for k, v in THRESHOLDS.items()},
    'retired_year': ('int32', 'completion', 'year', 'first year the whole schedule was retired; 0 never (print as over the horizon)'),
    'unfinished': ('bool', 'completion', '-', 'never retired within the horizon'),
    **{f'{n}_{q}': ({'changes': 'int32', 'mean_size': 'float64', 'reversals': 'int32'}[q], 'action', {'changes': 'years', 'mean_size': u, 'reversals': 'count'}[q],
                    {'changes': f'years the {n} setting changed', 'mean_size': f'mean size of a {n} change (0 with none)', 'reversals': f'{n} changes against the direction of the one before'}[q])
       for n, u in INSTRUMENTS.items() for q in ('changes', 'mean_size', 'reversals')},
}
SERIES = {    # name: (type, kind, unit, meaning); one value a year and percentile: the key is name_p10, name_p50, name_p90
    'rate_multiplier': ('float64', 'path', 'x', 'the multiple on the schedule rate'),
    'threshold_multiple': ('float64', 'path', 'x', 'the threshold as a multiple of its end value'),
    'levy_pct_gdp': ('float64', 'path', '% GDP', 'the corporate levy receipts (M1b), top-up included'),
    'levy_topup_points': ('float64', 'path', 'share', 'the top-up added to tau_h'),
}
CELL = {      # name: (type, kind, unit, meaning); one value a cell (the paths of one run)
    'paths': ('int32', 'size', 'paths', 'paths in the cell'),
    'tier1_paths_pct': ('float64', 'failure', '% of paths', 'paths with tier 1'),
    'tier2_paths_pct': ('float64', 'failure', '% of paths', 'paths with tier 2'),
    **{f'shortfall_paths_pct_gt_{k}': ('float64', 'shortfall', '% of paths', f'paths whose peak shortfall exceeded {v}% of GDP') for k, v in THRESHOLDS.items()},
    **{f'shortfall_mean_years_gt_{k}': ('float64', 'shortfall', 'years', f'years above {v}% of GDP, mean over all paths') for k, v in THRESHOLDS.items()},
    'unfinished_paths_pct': ('float64', 'completion', '% of paths', 'paths never retired within the horizon'),
    **{f'{m}_{n}_y{y}': ('float64', 'coverage', u, f'{text}, year {y} (NaN past the horizon or without the record)') for m, (_, d) in COVER.items() for y in COVER_YEARS
       for n, u, text in (('paths_pct', '% of paths', f'paths covered, D {d}'), ('ratio_p50', 'x', f'median of (T + p L) / D over paths with D above 0, D {d}'), ('d_zero_pct', '% of paths', f'paths with D 0 (counted as covered), D {d}'),
                          ('d_pct_gdp_p50', '% GDP', f'median D, {d}'))},
    **{f'cover_{n}_pct_gdp_p50_y{y}': ('float64', 'coverage', '% GDP', f'median {t}, year {y} (NaN past the horizon or without the record)') for y in COVER_YEARS for n, t in (('t', 'T'), ('pl', 'p L'))},
}


def changes(level, live):
    """(count, mean size, reversals), each (P,), of the yearly setting `level` (T, P) over the years `live` (T, P, bool): a change is a year-on-year difference in a live year."""
    d = np.where(live[1:], np.diff(np.asarray(level, float), axis=0), 0.0)
    moved = np.abs(d) > TOL
    n = moved.sum(axis=0)
    last, rev = np.zeros(d.shape[1]), np.zeros(d.shape[1], int)
    for row, m in zip(d, moved):
        rev += m & (np.sign(row) * last < 0)
        last = np.where(m, np.sign(row), last)
    return n, np.where(n > 0, np.abs(np.where(moved, d, 0.0)).sum(axis=0) / np.maximum(n, 1), 0.0), rev


def tiers(f):
    """(tier 1, tier 2), each (T, P) bool, from the waterfall's result."""
    two = np.array(f['refund_unpaid_flag'], bool)
    for k in ('gov_draw', 'deferred', 'claim_lost'):
        if k in f:
            two = two | (np.asarray(f[k]) > TOL)
    return np.asarray(f['l_backstop_flag'], bool) & ~two, two


def rate(rr, gdp, o):
    """(T, P) the coverage rate p: the mean over the last MEAN_YEARS years up to the year (no later one) of the return less GDP growth, per path, less the running cost `o` (basis points), floor RG_MIN. Year 1 sees no growth: the floor."""
    rr, gdp = np.asarray(rr, float), np.asarray(gdp, float)
    gap = np.full(gdp.shape, np.nan)
    gap[1:] = rr[1:] - (gdp[1:] / gdp[:-1] - 1.0)
    out = np.full(gdp.shape, -np.inf)
    for t in range(1, len(gap)):
        out[t] = gap[max(1, t - MEAN_YEARS + 1):t + 1].mean(axis=0)
    return np.maximum(out - o / 1e4, RG_MIN)


def coverage(f, gdp):
    """The coverage entries of `CELL`: NaN for a year past the horizon, and for a measure whose flows the waterfall result does not hold."""
    out = {n: np.nan for n in CELL if n.startswith('cover_')}
    if 'T_net' not in f:
        return out
    net, pl = np.asarray(f['T_net'], float), rate(f['rr'], gdp, f['o']) * np.asarray(f['L'], float)
    for y in (y for y in COVER_YEARS if y <= len(gdp)):
        t = y - 1
        pct = lambda v: float(np.median(100.0 * v / gdp[t]))
        out.update({f'cover_t_pct_gdp_p50_y{y}': pct(net[t]), f'cover_pl_pct_gdp_p50_y{y}': pct(pl[t])})
        for m, (key, _) in COVER.items():
            if key not in f:
                continue
            D = np.asarray(f[key], float)[t] + np.zeros(net.shape[1])
            none, have = D <= TOL, net[t] + pl[t]
            out.update({f'{m}_paths_pct_y{y}': float(100.0 * (none | (have >= D - TOL)).mean()), f'{m}_d_zero_pct_y{y}': float(100.0 * none.mean()), f'{m}_d_pct_gdp_p50_y{y}': pct(D),
                        f'{m}_ratio_p50_y{y}': float(np.median(have[~none] / D[~none])) if (~none).any() else np.nan})
    return out


def read(r, thr=None, path=None, levy=None):
    """(columns, series, cell) of a run with the waterfall and the replacement rule. `r`: revenue.py's result; `thr`: the run's walk-side levels (`Raw.thr`); `path`: its threshold setting (`Ctx.thr`); `levy`: its levy setting (`Ctx.levy`)."""
    if 'fund' not in r or 'repl' not in r:
        raise ValueError('record.read needs a run with the waterfall fund and the replacement rule')
    f, rp, gdp = r['fund'], r['repl'], np.asarray(r['gdp'], float)
    T, P = gdp.shape
    one, two = tiers(f)
    short = 100.0 * np.asarray(f['unmet'], float) / gdp
    done = np.asarray(rp['T'][('all', 1.0)])
    cols = dict(tier1=one.any(axis=0), tier1_years=one.sum(axis=0), tier2=two.any(axis=0), tier2_years=two.sum(axis=0), shortfall_peak_pct_gdp=short.max(axis=0), retired_year=done, unfinished=done == 0,
                **{f'shortfall_years_gt_{k}': (short > v).sum(axis=0) for k, v in THRESHOLDS.items()})
    zero = np.zeros((T, P))
    k = None if not thr else thr.get('k')
    w = np.asarray(ths.ladder(path)[k] if k is not None else np.broadcast_to(ths.phase(T, path).reshape(T, -1), (T, P)), float)
    mu = np.asarray(thr['mu'], float) if thr and thr.get('mu') is not None else zero + 1.0
    top = np.asarray(r['levy_topup_level'], float) * levy['topup']['step'] if 'levy_topup_level' in r else zero
    started = np.asarray(rp['started'], bool)
    cut = zero + 100.0 * sum(np.asarray(f[k], float) for k in ('cap_cut', 'rebate', 'release_cut') if k in f) / gdp              # the fund cap's (336c) and the council's release (481c, 493c)
    back = 100.0 * np.asarray(rp.get('reinstated', zero), float) / gdp
    # a level is a setting that stays; a reinstatement and a release are yearly amounts, so a "change" is a year they act and its size the amount
    settings = dict(pace=rp.get('pace', zero), threshold=w, rate=mu, levy=top)
    for n, v in settings.items():
        cols[f'{n}_changes'], cols[f'{n}_mean_size'], cols[f'{n}_reversals'] = changes(v, started)
    for n, v in dict(reinstate=back, release=cut).items():
        acts = v > TOL
        count = acts.sum(axis=0)
        cols[f'{n}_changes'], cols[f'{n}_mean_size'], cols[f'{n}_reversals'] = count, np.where(count > 0, v.sum(axis=0) / np.maximum(count, 1), 0.0), np.zeros(P, int)
    cols = {n: np.asarray(cols[n]).astype(COLUMNS[n][0]) for n in COLUMNS}
    by_year = dict(rate_multiplier=mu, threshold_multiple=w, levy_pct_gdp=np.broadcast_to(np.asarray(r['M1b'], float), (T, P)), levy_topup_points=top)
    series = {f'{n}_p{q}': np.percentile(v, q, axis=1) for n, v in by_year.items() for q in PERCENTILES}
    cell = dict(paths=P, tier1_paths_pct=100.0 * cols['tier1'].mean(), tier2_paths_pct=100.0 * cols['tier2'].mean(), unfinished_paths_pct=100.0 * cols['unfinished'].mean(),
                **{f'shortfall_paths_pct_gt_{k}': 100.0 * (short.max(axis=0) > v).mean() for k, v in THRESHOLDS.items()},
                **{f'shortfall_mean_years_gt_{k}': cols[f'shortfall_years_gt_{k}'].mean() for k in THRESHOLDS},
                **coverage(f, gdp))
    return cols, series, {n: (int if CELL[n][0] == 'int32' else float)(cell[n]) for n in CELL}
