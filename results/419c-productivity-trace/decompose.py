"""419c: the fund's stock identity, term by term (numpy only; results/419c-productivity-trace/run.py and tests/model/model_v3/test_productivity_trace.py use it).
Year 1 opens with the reserve `seed` (percent of year-1 GDP: 0.5 in the headline); stock_0 = seed GDP_1 / 100. Per year, in pounds: stock_t = stock_{t-1} (1 + rr_t) + wdt_t + levy_t + (due_t - paidS_t - paidL_t - carried_paid_t) - cost_paid_t - repl_paid_t - (dL_plan_t + dC_plan_t) - (release_t + extra_used_t) - gov_repaid_t,
wdt and levy the net lines M1a and M1b (percent of GDP) times GDP. Summed over years 1 to T it gives stock_T, so the terms are an exact decomposition of the year-T fund."""
import numpy as np

TERMS = ('seed', 'return', 'wdt', 'levy', 'refund_gap', 'cost', 'replaced', 'planned', 'released', 'gov_repaid')


def terms(f, m1a, m1b, gdp, seed=0.0):
    """{term: (T, P) pounds a year}, signed as they enter the stock; `f` the fund's result (the view's `S` is the whole stock, `stock` the same), `m1a`, `m1b`, `gdp` (T, P); `seed` the opening reserve, percent of year-1 GDP (a one-off term in year 1)."""
    g = lambda k: np.asarray(f.get(k, 0.0), float) * np.ones_like(gdp)
    st = np.asarray(f['stock'], float)
    op = np.vstack([np.zeros((1, st.shape[1])), st[:-1]])
    op[0] = seed / 100.0 * gdp[0]
    opening = np.zeros_like(st)
    opening[0] = op[0]
    return dict(**{'seed': opening, 'return': op * np.asarray(f['rr'], float), 'wdt': np.asarray(m1a, float) / 100.0 * gdp, 'levy': np.asarray(m1b, float) / 100.0 * gdp,
                   'refund_gap': g('due') - g('paidS') - g('paidL') - g('carried_paid'), 'cost': -g('cost_paid'), 'replaced': -g('repl_paid'), 'planned': -(g('dL_plan') + g('dC_plan')),
                   'released': -(g('release') + g('extra_used')), 'gov_repaid': -g('gov_repaid')})


def residual(f, m1a, m1b, gdp, seed=0.0):
    """(T, P): the stock less the running sum of the terms; zero to rounding when the identity closes."""
    t = terms(f, m1a, m1b, gdp, seed)
    return np.asarray(f['stock'], float) - sum(t.values()).cumsum(axis=0)
