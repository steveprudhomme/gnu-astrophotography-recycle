# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Chaîne synthétique, chargement borné et refus avant pixels.
EN: Synthetic provenance chain, bounded loading and pre-pixel refusals.
"""
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

from astropy.io import fits
from astropy.io.fits.hdu.image import _ImageBaseHDU
import numpy as np
import pytest

spec = importlib.util.spec_from_file_location('passage_runner_test_demo', Path(__file__).parents[1]/'examples/passage_search_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)
runner = demo.runner


def prepare(tmp_path, monkeypatch):
    """FR : Épingles fictives ; les fonctions numériques restent réelles.
    EN: Fictional source-pin files; numerical implementations remain real.
    The generated previous replay fits actual synthetic image centres.
    """
    for module in (runner, runner.io, demo.stellar_demo.runner, demo.stellar_demo.runner.io):
        monkeypatch.setattr(module, 'ROOT', tmp_path)
    pins = {}
    for name in runner.SOURCES:
        path = tmp_path/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('# declared source-pin fixture\n')
        pins[name] = runner.io.digest(path)
    manifest, truth = demo.fixture(tmp_path/'local/fixture', pins)
    return manifest, tmp_path/'local/search', truth


def test_actual_search_decodes_eight_once_without_refitting_and_keeps_evidence(tmp_path, monkeypatch):
    manifest, out, truth = prepare(tmp_path, monkeypatch)
    raw_manifest = manifest.read_bytes()
    original = _ImageBaseHDU._get_scaled_image_data
    decodes = []
    def counted(hdu, *args, **kwargs):
        decodes.append(id(hdu))
        return original(hdu, *args, **kwargs)
    with (patch.object(_ImageBaseHDU, '_get_scaled_image_data', counted),
          patch.object(fits, 'open', wraps=fits.open) as opens,
          patch('gar.archive_processing.fit_registration', side_effect=AssertionError('No refit')),
          patch('gar.registration.detect', side_effect=AssertionError('No stellar detection'))):
        result = runner.run(manifest, runner.io.digest(manifest), out)
    assert len(decodes) == 8 and opens.call_count == 16
    assert result['decoded_frames'] == 8 and result['copies_unchanged'] and result['search_complete']
    assert result['copy_hashes_before'] == result['copy_hashes_after'] and manifest.read_bytes() == raw_manifest
    assert result['search']['proposal_count'] == 1 and result['search']['candidates'][0]['kind'] == 'point'
    for point in result['search']['candidates'][0]['points']:
        epoch = result['selection']['frame_ids'].index(point['frame_id'])
        assert np.linalg.norm(np.array([point['x'], point['y']])-truth[epoch]['native_position']) < 1
    assert runner.io.digest(out/'search.json') == result['search_sha256']
    assert json.loads((out/'progress.json').read_text())['phase'] == 'complete'
    assert not result['COM01_executed'] and not result['absolute_astrometry_qualified']


@pytest.mark.parametrize('case', ['manifest', 'mission', 'output', 'source', 'outside', 'result_hash',
    'replay_hash', 'old_manifest_hash', 'contract_hash', 'profile', 'cap', 'frames', 'reference', 'gate', 'copy'])
def test_invalid_provenance_or_parameters_block_pixels(tmp_path, monkeypatch, case):
    manifest, out, _ = prepare(tmp_path, monkeypatch)
    plan = json.loads(manifest.read_text())
    def read(kind): return json.loads(Path(plan[kind+'_path']).read_text())
    def write(kind, data):
        path = Path(plan[kind+'_path'])
        runner.save(path, data)
        plan[kind+'_sha256'] = runner.io.digest(path)
    if case == 'mission': plan['mission'] = 'not-authorized'
    if case == 'output': out.mkdir()
    if case == 'source': (tmp_path/'src/gar/passage_search.py').write_text('changed')
    if case == 'outside': plan['contract_path'] = str(tmp_path/'foreign.json')
    if case.endswith('_hash'):
        key = {'result_hash':'registration_result', 'replay_hash':'registration_replay',
               'old_manifest_hash':'registration_manifest', 'contract_hash':'contract'}[case]
        plan[key+'_sha256'] = '0'*64
    if case == 'profile': plan['profile_parameters']['point']['threshold_sigma'] = 4.
    if case == 'cap': plan['profile_parameters']['point']['maximum_hypotheses'] += 1
    if case in ('frames', 'reference', 'gate'):
        replay = read('registration_replay')
        if case == 'frames': replay['frame_ids'].reverse()
        if case == 'reference': replay['reference_frame_id'] = replay['frame_ids'][1]
        if case == 'gate': replay['frames'][1]['model']['metrics']['control']['matches'] = 9
        write('registration_replay', replay)
        result = read('registration_result')
        result['replay'] = replay
        result['replay_sha256'] = plan['registration_replay_sha256']
        write('registration_result', result)
    if case == 'copy':
        copy = Path(read('contract')['frames'][0]['path'])
        with copy.open('ab') as stream: stream.write(b'changed')
    runner.save(manifest, plan)
    expected = '0'*64 if case == 'manifest' else runner.io.digest(manifest)
    monkeypatch.setattr(runner, '_load_images', lambda *a: pytest.fail('Must refuse before pixels'))
    with pytest.raises((ValueError, FileNotFoundError)):
        runner.run(manifest, expected, out)


def test_resource_interruption_keeps_progress_without_final_success(tmp_path, monkeypatch):
    manifest, out, _ = prepare(tmp_path, monkeypatch)
    def interrupted(images, times, ids, models, progress):
        progress({'status':'interrupted_fixture', 'candidates':[]})
        raise MemoryError('declared interruption')
    monkeypatch.setattr(runner, 'search', interrupted)
    with pytest.raises(MemoryError):
        runner.run(manifest, runner.io.digest(manifest), out)
    assert not (out/'result.json').exists() and not (out/'search.json').exists()
    progress = json.loads((out/'progress.json').read_text())
    assert progress['latest_search']['status'] == 'interrupted_fixture'
    assert progress['decoded_frames'] == 8
