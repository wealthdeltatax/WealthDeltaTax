"""V3-12 smoke and acceptance wiring (architecture.md 6.4, acceptance.md 2, 057c): --size smoke (N1 50, 3 draws, N2P 20) on the first grid point (minutes). Pins shapes and identities, never a household-arm value."""
import copy, json, shutil, subprocess, sys
from pathlib import Path
import pytest
REPO = Path(__file__).resolve().parents[3]
RUN = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"
NEEDED = ('model-specs/outputs.yml', 'results/cell-baseline/inputs_used.json', 'data/input-register/inputs.json', 'model/tools/validate_outputs.py')

def smoke(root, out): return subprocess.run([sys.executable, '-I', '-c', RUN, '--size', 'smoke', '--out', str(out)], cwd=root, capture_output=True, text=True)

def validate(path, *flags): return subprocess.run([sys.executable, '-I', str(REPO / 'model/tools/validate_outputs.py'), str(path), *flags], capture_output=True, text=True)

def accept_run(*args): return subprocess.run(['bash', str(REPO / 'tests/model/model_v3/accept.sh'), *args], cwd=REPO, capture_output=True, text=True)
def accept(*args): return accept_run(*args).returncode

def tree(tmp):
    """A copy of the tree the run needs, for a seeded breakage."""
    shutil.copytree(REPO / 'model/model_v3', tmp / 'model/model_v3', ignore=shutil.ignore_patterns('__pycache__')); shutil.copytree(REPO / 'data/country-packs', tmp / 'data/country-packs')
    for f in NEEDED:
        (tmp / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(REPO / f, tmp / f)
    return tmp

@pytest.fixture(scope='module')
def good(tmp_path_factory):
    out = tmp_path_factory.mktemp('smoke')
    return smoke(REPO, out), out / 'outputs.json'

def test_smoke_passes(good):
    done, path = good
    assert done.returncode == 0, done.stderr[-600:]
    run = json.loads(path.read_text())['run']
    assert (run['status'], run['paths'], run['seed']) == ('provisional', 50, 20261118) and run['arm']['arm'] == 'household' and run['arm']['central'] is False
    assert validate(path).returncode == 0

def test_renamed_module_copy_fails(tmp_path):
    t = tree(tmp_path)
    (t / 'model/model_v3/core/kernel.py').rename(t / 'model/model_v3/core/kernel_renamed.py')
    done = smoke(t, tmp_path / 'out')
    assert done.returncode != 0 and 'kernel' in done.stderr

def test_broken_import_fails(tmp_path):
    t = tree(tmp_path)
    with open(t / 'model/model_v3/core/schedule.py', 'a') as fh:
        fh.write('\nimport model_v3_no_such_module\n')
    assert smoke(t, tmp_path / 'out').returncode != 0

def cell(lo, mid, hi, form='p10_mean_p90'):
    return dict(zip(('p10', 'mean', 'p90') if form == 'p10_mean_p90' else ('lo', 'point', 'hi'), (lo, mid, hi)), horizon='short', by={'wealth_band': 'D4_5'}, schedule='S_low')

def test_range_rule_has_no_centre_and_marks_no_payer():
    from model_v3 import run
    mk = lambda o2: {'O2': {'summary': 'p10_mean_p90', 'cells': [o2]}, 'O1e': {'summary': 'point_and_range', 'cells': [cell(0, 1, 4, 'point_and_range')]}}
    docs = [mk(cell(1, 2, 3)), {'O2': mk(cell(0, 5, 9))['O2']}]   # O1e is computed at the first point only
    out = run.scenario_range(docs)
    assert out['O2']['cells'][0]['p10'] == 0 and out['O2']['cells'][0]['p90'] == 9 and out['O2']['cells'][0]['mean'] == run.NO_CENTRAL   # envelope of the points
    assert out['O1e']['cells'][0]['point'] == 1                                  # points agree: kept, not marked
    for oid in ('O2', 'OW3'): out[oid] = copy.deepcopy(out['O2']); out[oid]['cells'][0].update(p10=None, mean=None, p90=None)
    out['O1e']['cells'][0].update(point=None); run.mark_no_payer(out)
    assert all({out[o]['cells'][0][k] for k in ('p10', 'mean', 'p90')} == {run.NO_PAYER} for o in ('O2', 'OW3')) and out['O1e']['cells'][0]['point'] is None   # ruled ids marked; O1e never
    assert docs[0]['O2']['cells'][0]['mean'] == 2                                # the inputs are not edited

def test_validator_accepts_markers_only_where_ruled(good, tmp_path):
    d = json.loads(good[1].read_text())
    o2 = next(c for c in d['outputs']['O2']['cells'] if c['by'] == {'wealth_band': 'D4_5'})
    o2.update(p10='no_payer_at_launch', mean='no_payer_at_launch', p90='no_payer_at_launch'); d['outputs']['O1e']['cells'][0].update(point='no_sign_change_0_15', lo='not_run_this_run', hi='not_run_this_run'); d['run']['pack_country'] = 'GBR'   # O1e not run at the other points; the pack code maps to the label
    f = tmp_path / 'a.json'; f.write_text(json.dumps(d))
    assert validate(f).returncode == 0
    for mut in (lambda x: x['outputs']['O1']['cells'][0].update(p10='no_payer_at_launch'), lambda x: x['outputs']['OF1'].update(pending=''), lambda x: x['outputs']['O1']['cells'][0].update(mean='not_run_this_point')):   # a marker outside its cells, an unlabelled pending
        bad = copy.deepcopy(d); mut(bad); f.write_text(json.dumps(bad)); assert validate(f).returncode != 0
    d['run']['arm']['targets'] = [dict(point='median_mid', status='met', shortfalls={}), dict(point='max_mid', status='target_not_met', shortfalls={'income_tax_gains': dict(reached=0.1, target=0.17)})]; f.write_text(json.dumps(d)); assert validate(f).returncode == 0; d['run']['arm']['targets'][1]['shortfalls'] = {}; f.write_text(json.dumps(d)); assert validate(f).returncode != 0   # target_not_met needs the figures
    assert d['outputs']['OF1']['pending'] and d['outputs']['CK1']['pending'] and not d['outputs']['OF1']['cells']

def test_o8_marker_is_accepted_in_o8_only(good, tmp_path):
    from model_v3 import run
    out = {'O8': {'summary': 'p10_mean_p90', 'cells': [dict(cell(None, None, None), by={'reform': 'property'}), cell(1, 2, 3)]}}; run.mark_no_payer(out)
    assert {out['O8']['cells'][0][k] for k in ('p10', 'mean', 'p90')} == {'reform_not_defined'} and out['O8']['cells'][1]['mean'] == 2   # a null cell is marked, a finite one is not
    d = json.loads(good[1].read_text()); c = d['outputs']['O8']['cells'][0]; f = tmp_path / 'o8.json'
    c.update(p10='reform_not_defined', mean='reform_not_defined', p90='reform_not_defined'); d['run']['pack_country'] = 'GBR'; f.write_text(json.dumps(d))
    assert validate(f).returncode == 0
    d['outputs']['O1']['cells'][0].update(mean='reform_not_defined'); f.write_text(json.dumps(d))
    assert validate(f).returncode != 0                                           # the marker is O8's only

def test_unfilled_paths_is_reported_not_failed(good, tmp_path):                  # 370c (G46): the 5% is a reference for a warning line, never a failing check
    d = json.loads(good[1].read_text().replace('null', '1.0')); d['run'].update(paths=1000, level2_paths=50, unfilled_paths=0)
    f = tmp_path / 'u0.json'; f.write_text(json.dumps(d)); r = accept_run('--check', str(f)); assert r.returncode == 0 and 'WARNING' not in r.stdout
    d['run']['unfilled_paths'] = 51; f = tmp_path / 'u51.json'; f.write_text(json.dumps(d)); r = accept_run('--check', str(f)); assert r.returncode == 0 and 'WARNING' in r.stdout and 'unfilled_paths 51 of 1000' in r.stdout
    d['run']['unfilled_paths'] = 50; f = tmp_path / 'u50.json'; f.write_text(json.dumps(d)); assert 'WARNING' not in accept_run('--check', str(f)).stdout   # exactly 5% is at, not above, the reference
    d['run'].update(unfilled_paths=500, seed=1); f = tmp_path / 'u500s.json'; f.write_text(json.dumps(d)); assert accept('--check', str(f)) != 0   # a run-level condition still fails

def test_seeded_breakages_fail_acceptance_steps_5_and_6(good, tmp_path):
    d = json.loads(good[1].read_text().replace('null', '1.0')); d['run'].update(paths=1000, level2_paths=50)   # the smoke file with its nulls filled and made large enough: the baseline for step 5
    f = tmp_path / 'ok.json'; f.write_text(json.dumps(d)); assert accept('--check', str(f)) == 0
    seeds = [lambda x: x['run'].update(seed=1), lambda x: x['outputs'].pop('O1'), lambda x: x['outputs']['O1']['cells'][0].update(mean=None)]   # a changed seed, a missing id, a null cell
    for i, brk in enumerate(seeds):
        e = copy.deepcopy(d); brk(e); g = tmp_path / f'b{i}.json'; g.write_text(json.dumps(e))
        assert accept('--check', str(g)) != 0
    g = tmp_path / 'rerun.json'; g.write_text(json.dumps(d) + ' ')               # a non-identical rerun
    assert accept('--compare', str(f), str(f)) == 0 and accept('--compare', str(f), str(g)) != 0


def partial(d, parts):
    """The smoke file as a run of `parts` would write it: the entries of every part left out become `not_run` (178c)."""
    d = copy.deepcopy(d); d['run']['parts'] = list(parts)
    for oid, e in d['outputs'].items():
        part = 'map' if oid in ('OF1', 'CK1') else {'OT1': 'tornado', 'O1e': 'o1e'}.get(oid, 'level1')
        if part not in parts: d['outputs'][oid] = {'summary': e['summary'], 'cells': [], 'not_run': 'not_run_this_run'}
    return d

def test_partial_file_validates_for_its_parts_and_is_refused_elsewhere(good, tmp_path):
    base, f = json.loads(good[1].read_text()), tmp_path / 'p.json'
    def check(d, *flags): f.write_text(json.dumps(d)); return validate(f, *flags).returncode
    ok = partial(base, ('level1', 'map'))
    assert sum(e.get('not_run') == 'not_run_this_run' for e in ok['outputs'].values()) == 2 and ok['outputs']['OT1']['not_run'] and ok['outputs']['O1e']['not_run']
    assert check(ok) == 0 and check(ok, '--final') != 0                                   # validates; --final refuses any partial file
    bad = copy.deepcopy(ok); bad['outputs']['O1'] = {'summary': bad['outputs']['O1']['summary'], 'cells': [], 'not_run': 'not_run_this_run'}
    assert check(bad) != 0                                                                 # an id of a part that ran cannot carry the marker
    bad = copy.deepcopy(ok); bad['outputs']['OT1'] = base['outputs']['OT1']
    assert check(bad) != 0                                                                 # an id of a part not run cannot carry values
    bad = copy.deepcopy(ok); bad['outputs']['OT1']['not_run'] = 'pending'
    assert check(bad) != 0
    for parts in (['level1'], ['level1', 'bogus', 'map'], []):                             # map is required; names are the four
        bad = copy.deepcopy(ok); bad['run']['parts'] = parts; assert check(bad) != 0, parts
    assert check(partial(base, ('level1', 'map', 'tornado'))) == 0 and check(partial(base, ('map', 'o1e'))) == 0
    d = copy.deepcopy(base); d['outputs']['OT1'] = {'summary': d['outputs']['OT1']['summary'], 'cells': [], 'not_run': 'not_run_this_run'}
    assert check(d) != 0                                                                   # not_run with no run.parts: a full run has none

def test_accept_refuses_a_partial_file(good, tmp_path):
    f = tmp_path / 'p.json'; f.write_text(json.dumps(partial(json.loads(good[1].read_text()), ('level1', 'map'))))
    assert accept('--check', str(f)) != 0

def test_a_rough_file_validates_for_refinement_and_is_refused_as_final_and_by_accept(good, tmp_path):   # 190c
    from model_v3 import run
    base, f = json.loads(good[1].read_text()), tmp_path / 'r.json'
    d = partial(base, ('level1', 'map')); d['run']['size'] = 'rough'
    def check(d, *flags): f.write_text(json.dumps(d)); return validate(f, *flags).returncode
    assert check(d) == 0 and check(d, '--final') != 0 and accept('--check', str(f)) != 0   # validates; refused as final; refused by accept.sh
    full = copy.deepcopy(base); full['run']['size'] = 'rough'
    assert check(full, '--final') != 0 and accept('--check', str(f)) != 0                    # the size alone refuses it, with no run.parts
    full['run']['size'] = 'big'; assert check(full) != 0                                      # only 'rough' is written there
    assert run.SIZES['rough'][0] < run.SIZES['quick'][0] and run.SIZES['rough'][4] == 1
    with pytest.raises(SystemExit) as e: run.main(['--size', 'rough', '--arm', 'legacy', '--out', str(tmp_path)])
    assert 'household arm' in str(e.value)                                                   # the legacy arm reads the path draws: 20 paths would be noise

def test_parts_list_must_include_map_and_use_the_four_names(tmp_path):
    from model_v3 import run
    for bad in ('level1', 'level1,bogus,map', ''):
        with pytest.raises(SystemExit) as e: run.main(['--parts', bad, '--out', str(tmp_path)])
        assert e.value.code == 2, bad
