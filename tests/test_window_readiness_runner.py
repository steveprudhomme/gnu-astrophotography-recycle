# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Lecture native, budgets et chemins interdits.
EN: Native reads, budgets and forbidden paths. All fixtures are fictional.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

import pytest

BASE = Path(__file__).parents[1]


def load(name, path):
    """FR : Charger un exemple. EN: Load an example."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load('window_runner', BASE / 'examples/run_window_readiness.py')
fixture = load('window_fixture', BASE / 'tests/test_window_readiness.py')


def prepare(tmp_path, monkeypatch):
    """FR : Chaîne fictive complète. EN: Complete fictional provenance chain."""
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    local = tmp_path / 'local'
    local.mkdir()
    pins = {}
    for name in runner.SOURCES:
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('# source pin fixture\n')
        pins[name] = runner.digest(p)
    report, manifest = fixture.catalogue_fixture()
    manifest['source_pins'] = {k: pins[k] for k in ('src/gar/local_star_selection.py', 'src/gar/registration.py')}
    provenance = local / 'catalogue-manifest.json'
    provenance.write_text(json.dumps(manifest), encoding='utf-8')
    report['manifest_sha256'] = runner.digest(provenance)
    catalogues = local / 'catalogues.json'
    catalogues.write_text(json.dumps(report), encoding='utf-8')
    windows_dir = local / 'archive/windows'
    windows_dir.mkdir(parents=True)
    windows, references, completed = [], [], {}
    for w in fixture.demo.fixture():
        p = windows_dir / (w['window_id'] + '.json')
        p.write_text(json.dumps(w), encoding='utf-8')
        sha = runner.digest(p)
        completed[w['window_id']] = dict(path='windows/' + p.name, sha256=sha)
        references.append(dict(window_id=w['window_id'], path=str(p), sha256=sha))
        windows.append(p)
    checkpoint = local / 'archive/checkpoint.json'
    checkpoint.write_text(json.dumps(dict(survey_version='1.0', status='running', completed_windows=completed)), encoding='utf-8')
    plan = dict(schema='gar-reg08-input-1', source_pins=pins,
        catalogues_path=str(catalogues), catalogues_sha256=runner.digest(catalogues),
        catalogue_manifest_path=str(provenance), catalogue_manifest_sha256=runner.digest(provenance),
        contexts=[dict(context='fictional', checkpoint_path=str(checkpoint),
                       checkpoint_sha256=runner.digest(checkpoint), windows=references)])
    sealed = local / 'sealed.json'
    sealed.write_text(json.dumps(plan), encoding='utf-8')
    return sealed, local / 'out', plan, windows, checkpoint


def test_native_chain_retains_every_window_and_never_opens_observation(tmp_path, monkeypatch):
    sealed, out, plan, windows, checkpoint = prepare(tmp_path, monkeypatch)
    original_open = Path.open
    def guarded(p, *args, **kwargs):
        assert p.suffix.lower() not in ('.fit', '.fits', '.fts')
        assert not str(p).startswith('X:')
        return original_open(p, *args, **kwargs)
    with patch.object(Path, 'open', guarded), patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result = runner.run(sealed, runner.digest(sealed), out)
    assert result['status'] == 'preparatory_selection'
    assert result['proposed_selection']['window_id'] == 'W-rich'
    assert result['records_accounted_for'] == 3 and result['unread_reports'] == 0
    assert result['read_inputs_unchanged'] and result['no_observation_path_followed']
    assert not result['fit_performed'] and not result['observations_requalified']
    assert json.loads((out / 'result.json').read_text('utf-8')) == result


@pytest.mark.parametrize('case', ['missing', 'oversized', 'total_budget'])
def test_unread_reports_remain_explicit_unknowns(tmp_path, monkeypatch, case):
    sealed, out, plan, windows, checkpoint = prepare(tmp_path, monkeypatch)
    rich = next(p for p in windows if p.name == 'W-rich.json')
    if case == 'missing':
        rich.unlink()
    elif case == 'oversized':
        with rich.open('wb') as stream:
            stream.seek(runner.MAX_REPORT)
            stream.write(b' ')
    else:
        monkeypatch.setattr(runner, 'MAX_TOTAL', sum(Path(p).stat().st_size for p in
            [plan['catalogues_path'], plan['catalogue_manifest_path'], str(checkpoint)]))
    original_read = Path.read_bytes
    def guarded(p):
        if p == rich:
            raise AssertionError('unread body must not be opened')
        return original_read(p)
    with patch.object(Path, 'read_bytes', guarded):
        result = runner.run(sealed, runner.digest(sealed), out)
    assert result['status'] == 'no_selection'
    record = next(w for w in result['windows'] if w['window_id'] == 'W-rich')
    assert record['status'] == {'missing': 'not_read_missing_report', 'oversized': 'not_read_size_limit',
                                'total_budget': 'not_read_total_budget'}[case]
    assert not record['file_read'] and not record['digest_verified']
    assert not result['unread_contents_verified']


@pytest.mark.parametrize('case', ['manifest', 'existing_output', 'outside', 'observation_suffix',
    'source', 'checkpoint_hash', 'catalogues_hash', 'catalogue_manifest_hash',
    'window_hash', 'missing_entry', 'repeated_context', 'linked_path', 'window_id'])
def test_integrity_or_contract_refused_without_output(tmp_path, monkeypatch, case):
    sealed, out, plan, windows, checkpoint = prepare(tmp_path, monkeypatch)
    ctx = plan['contexts'][0]
    if case == 'existing_output': out.mkdir()
    elif case == 'outside': plan['catalogues_path'] = 'X:/USB/do-not-inspect.json'
    elif case == 'observation_suffix': plan['catalogues_path'] = 'X:/USB/do-not-inspect.fit'
    elif case == 'source': (tmp_path / 'src/gar/window_readiness.py').write_text('changed')
    elif case == 'checkpoint_hash': ctx['checkpoint_sha256'] = '0' * 64
    elif case == 'catalogues_hash': plan['catalogues_sha256'] = '0' * 64
    elif case == 'catalogue_manifest_hash': plan['catalogue_manifest_sha256'] = '0' * 64
    elif case == 'window_hash': windows[0].write_text('{}')
    elif case == 'missing_entry': ctx['windows'].pop()
    elif case == 'repeated_context': plan['contexts'].append(ctx.copy())
    elif case == 'linked_path': ctx['windows'][0]['path'] = str(tmp_path / 'local/other.json')
    elif case == 'window_id':
        w = json.loads(windows[0].read_text('utf-8'))
        w['window_id'] = 'wrong'
        windows[0].write_text(json.dumps(w), encoding='utf-8')
        ctx['windows'][0]['sha256'] = runner.digest(windows[0])
        ck = json.loads(checkpoint.read_text('utf-8'))
        ck['completed_windows'][ctx['windows'][0]['window_id']]['sha256'] = ctx['windows'][0]['sha256']
        checkpoint.write_text(json.dumps(ck), encoding='utf-8')
        ctx['checkpoint_sha256'] = runner.digest(checkpoint)
    sealed.write_text(json.dumps(plan), encoding='utf-8')
    expected = '0' * 64 if case == 'manifest' else runner.digest(sealed)
    original_stat = Path.stat
    def guarded(p, *args, **kwargs):
        assert not str(p).startswith('X:')
        return original_stat(p, *args, **kwargs)
    with patch.object(Path, 'stat', guarded):
        with pytest.raises(ValueError): runner.run(sealed, expected, out)
    assert not out.exists() or case == 'existing_output'


def test_input_mutation_during_assessment_blocks_output(tmp_path, monkeypatch):
    sealed, out, plan, windows, checkpoint = prepare(tmp_path, monkeypatch)
    actual = runner.assess_window
    def changed(*args):
        result = actual(*args)
        Path(plan['catalogues_path']).write_text('{}')
        return result
    monkeypatch.setattr(runner, 'assess_window', changed)
    with pytest.raises(ValueError): runner.run(sealed, runner.digest(sealed), out)
    assert not out.exists()
