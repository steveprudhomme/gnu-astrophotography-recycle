# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Pipeline natif fictif et refus avant pixels.
EN: Fictional native pipeline and pre-pixel refusals. No real data is used.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from astropy.io import fits
from astropy.io.fits.hdu.image import _ImageBaseHDU
import pytest

BASE = Path(__file__).parents[1]


def load(name, path):
    """FR : Charger un exemple local. EN: Load a local example."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


runner = load('bounded_runner', BASE/'examples/run_registration_replay.py')
demo = load('bounded_demo', BASE/'examples/registration_replay_demo.py')


def prepare(tmp_path, monkeypatch):
    """FR : Épingles fictives et véritables tableaux synthétiques.
    EN: Fictional pin files and actual synthetic arrays. Imported scientific
    functions remain the real implementation, not source-pin fixtures.
    """
    monkeypatch.setattr(runner, 'ROOT', tmp_path)
    monkeypatch.setattr(runner.io, 'ROOT', tmp_path)
    pins = {}
    for name in runner.SOURCES:
        p = tmp_path/name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('# source pin fixture\n')
        pins[name] = runner.io.digest(p)
    manifest, truth = demo.fixture(tmp_path/'local/fixture', pins)
    return manifest, tmp_path/'local/run'


def test_actual_native_loader_decodes_eight_once_and_never_searches_mobiles(tmp_path, monkeypatch):
    manifest, out = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    cp = Path(plan['contract_path'])
    original_contract = cp.read_bytes()
    original_decode = _ImageBaseHDU._get_scaled_image_data
    accesses = []
    def counted(hdu, *args, **kwargs):
        accesses.append(id(hdu))
        return original_decode(hdu, *args, **kwargs)
    # FR : Compter les décodages, pas les accès ultérieurs au cache `.data`.
    # EN: Count decoding, not later accesses to the cached `.data` property.
    with patch.object(_ImageBaseHDU, '_get_scaled_image_data', counted), \
            patch.object(fits, 'open', wraps=fits.open) as opens, \
            patch('gar.archive_processing.process_window', side_effect=AssertionError('no moving search')):
        result = runner.run(manifest, runner.io.digest(manifest), out)
    assert len(accesses) == 8 and opens.call_count == 16
    assert result['registration_passed'] and result['eligible_for_next_step']
    assert result['decoded_frames'] == 8 and result['replay']['detector_calls'] == 8
    assert result['replay']['fit_calls'] == 7 and result['copies_unchanged']
    assert result['copy_hashes_before'] == result['copy_hashes_after']
    assert not result['new_candidate_search'] and not result['COM01_executed']
    assert cp.read_bytes() == original_contract
    assert runner.io.digest(out/'replay.json') == result['replay_sha256']
    assert json.loads((out/'progress.json').read_text('utf-8'))['phase'] == 'complete'


@pytest.mark.parametrize('case', ['manifest', 'existing_output', 'source', 'outside_json',
    'contract_hash', 'preparation_hash', 'preparation_manifest_hash', 'historical_hash',
    'criteria', 'operations', 'mission', 'frame_order', 'pixel_budget'])
def test_contract_refusals_happen_before_pixel_loading(tmp_path, monkeypatch, case):
    manifest, out = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    if case == 'existing_output': out.mkdir()
    elif case == 'source': (tmp_path/'src/gar/registration_replay.py').write_text('changed')
    elif case == 'outside_json': plan['contract_path'] = 'X:/USB/do-not-probe.json'
    elif case in ('contract_hash', 'preparation_hash', 'preparation_manifest_hash', 'historical_hash'):
        plan[case[:-5]+'_sha256'] = '0'*64
    elif case == 'mission': plan['mission'] = 'broad-survey'
    elif case in ('criteria', 'operations', 'frame_order', 'pixel_budget'):
        cp = Path(plan['contract_path'])
        c = json.loads(cp.read_text('utf-8'))
        if case == 'criteria': c['criteria']['min_control'] = 9
        elif case == 'operations': c['operations'].append('gar.archive_processing.process_window')
        elif case == 'frame_order': c['frames'].reverse()
        else: c['processing_parameters']['maximum_native_pixels'] += 1
        cp.write_text(json.dumps(c), encoding='utf-8')
        plan['contract_sha256'] = runner.io.digest(cp)
        pp = Path(plan['preparation_path'])
        p = json.loads(pp.read_text('utf-8'))
        p['contract_sha256'] = plan['contract_sha256']
        pp.write_text(json.dumps(p), encoding='utf-8')
        plan['preparation_sha256'] = runner.io.digest(pp)
    manifest.write_text(json.dumps(plan), encoding='utf-8')
    expected = '0'*64 if case == 'manifest' else runner.io.digest(manifest)
    original_stat = Path.stat
    def safe_stat(p, *a, **kw):
        assert not str(p).startswith('X:')
        return original_stat(p, *a, **kw)
    with patch.object(Path, 'stat', safe_stat), \
            patch.object(runner, '_load_images', side_effect=AssertionError('no pixels')):
        with pytest.raises(ValueError): runner.run(manifest, expected, out)
    assert not out.exists() or case == 'existing_output'


def test_changed_copy_refuses_before_decode_and_preserves_progress(tmp_path, monkeypatch):
    manifest, out = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    c = json.loads(Path(plan['contract_path']).read_text('utf-8'))
    p = Path(c['frames'][0]['path'])
    with p.open('r+b') as stream:
        stream.seek(-1, 2)
        stream.write(b'x')
    with patch.object(runner, '_load_images', side_effect=AssertionError('no pixels')):
        with pytest.raises(ValueError): runner.run(manifest, runner.io.digest(manifest), out)
    progress = json.loads((out/'progress.json').read_text('utf-8'))
    assert progress['phase'] == 'checking_copies' and progress['pixels_decoded'] is False
    assert not (out/'result.json').exists()


def test_frozen_results_precede_comparison_and_input_change_blocks_final_report(tmp_path, monkeypatch):
    manifest, out = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text('utf-8'))
    actual = runner.compare_saved
    def changed(frozen, old):
        assert (out/'replay.json').exists()
        saved = json.loads((out/'replay.json').read_text('utf-8'))
        assert saved == frozen
        Path(plan['historical_path']).write_text('{}')
        return actual(frozen, old)
    monkeypatch.setattr(runner, 'compare_saved', changed)
    with pytest.raises(ValueError): runner.run(manifest, runner.io.digest(manifest), out)
    assert (out/'replay.json').exists() and not (out/'result.json').exists()
