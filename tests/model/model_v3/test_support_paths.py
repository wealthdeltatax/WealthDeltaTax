"""Brief 193c: level 1 runs the return-path outputs (`support`) at n paths and every other group at one path while no switch reads the paths; with a switch on, every group keeps n paths."""
import json
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import returns as rt
from model_v3.runner import flow_switches as fsw, runner as R
from test_runner import ROOT, ctx, lv, out, tier1  # noqa: F401  (the fixtures)

INP = json.loads((ROOT / 'results' / 'cell-baseline' / 'inputs_used.json').read_text())
HH = dict(arm='household', inputs=INP, saving='median', regime='mid')
SPECS = {'S_a': dict(tau_0=0.04, tau_m=0.5, k_ln=0.5, ratio=1.0), 'S_b': dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)}


def level1(ctx, arm, n=6, chunk=4):
    return R.level1(replace(ctx, arm=arm), SPECS, rt.streams(193)['level1_paths'], n=n, chunk=chunk)[0]


def test_one_path_applies_only_while_no_switch_reads_the_paths():
    assert R.one_path_ok(HH)
    assert not R.one_path_ok({**HH, 'paths': 1}) and not R.one_path_ok({**HH, 'fund_return': 'market'}) and not R.one_path_ok({**HH, 'gdp_paths': next(v for v in fsw.GDP if v != 'off')})
    assert not R.one_path_ok(dict(arm="legacy")) and not R.one_path_ok("legacy")


@pytest.mark.equality
@pytest.mark.slow
def test_the_split_equals_the_unsplit_level_1_support_ids_byte_for_byte_and_the_rest_within_1e_9(ctx, monkeypatch):
    split = level1(ctx, HH)
    monkeypatch.setattr(R, 'one_path_ok', lambda a: False)
    full = level1(ctx, HH)
    owner = {oid: m.NAME for m in R.GROUPS for oid in m.IDS}
    assert split.keys() == full.keys()
    for oid, cells in full.items():
        assert split[oid].keys() == cells.keys(), oid
        for k, v in cells.items():
            s = np.asarray(split[oid][k], float)
            assert s.shape == np.asarray(v).shape, (oid, k)
            if owner.get(oid) == 'support':
                assert s.tobytes() == np.asarray(v, float).tobytes(), (oid, k)
            else:
                assert np.allclose(s, np.asarray(v, float), rtol=0, atol=1e-9, equal_nan=True), (oid, k)


def test_a_run_with_market_paths_on_keeps_n_paths_for_every_group(ctx, monkeypatch):
    seen, real = [], R.evaluate
    monkeypatch.setattr(R, 'evaluate', lambda c, th, sp, g, gd, **kw: seen.append((np.asarray(g).shape[1], kw.get('only'))) or real(c, th, sp, g, gd, **kw))
    R.level1(replace(ctx, arm={**HH, 'paths': 1}), {'S_a': SPECS['S_a']}, rt.streams(193)['level1_paths'], n=3, chunk=3)
    assert seen == [(3, None)]                                                     # one call, every group, three paths
    seen.clear()
    R.level1(replace(ctx, arm=HH), {'S_a': SPECS['S_a']}, rt.streams(193)['level1_paths'], n=3, chunk=3)
    assert [p for p, _ in seen] == [1, 3] and seen[1][1] == ('support',)         # the switch off: the others on one path, support on three
