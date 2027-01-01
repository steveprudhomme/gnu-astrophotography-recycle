# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vrais FITS fictifs et aucun décodage. EN: Actual fictional FITS, no decoding."""
import hashlib
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from astropy.io import fits
import pytest

BASE = Path(__file__).parents[1]


def load(name, path):
    """FR : Charger un exemple local. EN: Load a local example."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load('prepare_runner', BASE / 'examples/prepare_local_replay.py')
demo = load('contract_demo', BASE / 'examples/replay_contract_demo.py')


def prepare(tmp_path, monkeypatch):
    """FR : Huit jouets sous local et épingles fictives.
    EN: Eight toys under local and fictional pin files. Verification still
    invokes the actual imported implementation, not the pin fixtures.
    """
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    pins = {}
    for name in runner.SOURCES:
        p = tmp_path / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('# pin fixture\n')
        pins[name] = runner.digest(p)
    manifest = demo.fixture(tmp_path / 'local/demo', pins)
    return manifest, tmp_path / 'local/prepared'


def no_data(instance):
    """FR : Toute lecture de pixels échoue. EN: Every pixel-array access fails."""
    raise AssertionError('pixel decoding forbidden during verification')


def test_native_headers_only_readonly_and_source_labels_never_followed(tmp_path, monkeypatch):
    manifest, output = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    copies = {Path(f['path']) for f in plan['frames']}
    before = {p: runner.digest(p) for p in copies}
    original_open = Path.open
    def guarded(p, mode='r', *args, **kwargs):
        assert not str(p).startswith('X:')
        if p in copies:
            assert not any(c in mode for c in ('w', 'a', '+'))
        return original_open(p, mode, *args, **kwargs)
    with patch.object(Path, 'open', guarded), patch.object(fits.PrimaryHDU, 'data', property(no_data)), \
            patch('numpy.linalg.svd', side_effect=AssertionError('no fit')):
        result = runner.run(manifest, runner.digest(manifest), output)
    assert result['status'] == 'ready_for_future_replay' and result['fits_header_opens'] == 8
    assert result['copies_unchanged'] and result['json_inputs_unchanged']
    assert not result['pixels_decoded'] and not result['fit_performed']
    assert before == {p: runner.digest(p) for p in copies}
    sealed = json.loads((output / 'contract.json').read_text('utf-8'))
    assert sealed['status'] == 'sealed_not_executed' and not sealed['clock_qualified']
    assert result['contract_sha256'] == runner.digest(output / 'contract.json')


@pytest.mark.parametrize('case', ['changed', 'missing', 'oversized', 'truncated', 'cached_metadata'])
def test_copy_and_header_failures_preserve_selection_without_contract(tmp_path, monkeypatch, case):
    manifest, output = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    p = Path(plan['frames'][0]['path'])
    if case == 'changed':
        with p.open('r+b') as stream:
            stream.seek(-1, 2)
            stream.write(b'x')
    elif case == 'missing': p.unlink()
    elif case == 'oversized':
        with p.open('wb') as stream:
            stream.seek(runner.MAX_COPY)
            stream.write(b'x')
    elif case == 'truncated':
        # FR : Exercer le contrôleur d'étendue après la porte SHA, sans modifier
        # les entrées de référence. EN: Exercise extent checks after the SHA gate.
        actual = runner.header_snapshot
        def truncated(path):
            if path == p:
                with path.open('r+b') as stream: stream.truncate(2880)
            return actual(path)
        monkeypatch.setattr(runner, 'header_snapshot', truncated)
    else:
        actual = runner.header_snapshot
        def changed_header(path):
            values, size, notes = actual(path)
            if path == p: values['GAIN'] = 999
            return values, size, notes
        monkeypatch.setattr(runner, 'header_snapshot', changed_header)
    result = runner.run(manifest, runner.digest(manifest), output)
    assert result['status'] == 'blocked' and result['blocking_reasons']
    assert result['selection'] == plan['selection'] and not (output / 'contract.json').exists()


def test_actual_truncated_fits_extent_is_rejected(tmp_path):
    p = tmp_path / 'truncated.fit'
    fits.PrimaryHDU([[1, 2], [3, 4]]).writeto(p)
    with p.open('r+b') as stream: stream.truncate(2880)
    with pytest.raises(ValueError, match='tronqu|Truncated'): runner.header_snapshot(p)


@pytest.mark.parametrize('case', ['manifest', 'existing_output', 'source', 'outside_json',
    'readiness_hash', 'checkpoint_hash', 'window_hash', 'workset_hash', 'foreign_copy',
    'selection', 'frame_order', 'workset_count'])
def test_preflight_refuses_before_any_fits_header(tmp_path, monkeypatch, case):
    manifest, output = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    if case == 'existing_output': output.mkdir()
    elif case == 'source': (tmp_path / 'src/gar/replay_contract.py').write_text('changed')
    elif case == 'outside_json': plan['readiness_path'] = 'X:/USB/never-probe.json'
    elif case in ('readiness_hash', 'checkpoint_hash', 'window_hash'): plan[case[:-5] + '_sha256'] = '0'*64
    elif case == 'workset_hash': plan['worksets'][0]['sha256'] = '0'*64
    elif case == 'foreign_copy': plan['frames'][0]['path'] = 'X:/USB/never-open.fit'
    elif case == 'selection': plan['selection']['reference_frame_id'] = plan['selection']['frame_ids'][1]
    elif case == 'frame_order': plan['frames'].reverse()
    elif case == 'workset_count': plan['worksets'].pop()
    manifest.write_text(json.dumps(plan), encoding='utf-8')
    expected = '0'*64 if case == 'manifest' else runner.digest(manifest)
    original_stat = Path.stat
    def guarded(p, *args, **kwargs):
        assert not str(p).startswith('X:')
        return original_stat(p, *args, **kwargs)
    with patch.object(Path, 'stat', guarded), patch.object(runner, 'header_snapshot', side_effect=AssertionError('no header')):
        with pytest.raises(ValueError): runner.run(manifest, expected, output)
    assert not output.exists() or case == 'existing_output'


def test_mutated_json_after_headers_blocks_publication(tmp_path, monkeypatch):
    manifest, output = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    actual = runner.header_snapshot
    def changed(path):
        result = actual(path)
        Path(plan['readiness_path']).write_text('{}')
        return result
    monkeypatch.setattr(runner, 'header_snapshot', changed)
    with pytest.raises(ValueError): runner.run(manifest, runner.digest(manifest), output)
    assert not output.exists()
