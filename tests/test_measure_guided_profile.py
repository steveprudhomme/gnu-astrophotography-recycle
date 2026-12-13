# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier la chaîne guidée avec huit FITS entièrement inventés.

Les preuves privées simulées et les gardes testées ne sont pas des observations.
Les tests conservent leurs dossiers Windows pour ne pas masquer un essai refusé.
EN: Check the guided pipeline with eight wholly invented FITS images. Simulated
private evidence and guard tests are not observations. Retain Windows fixture
folders instead of deleting evidence from a refused attempt.
"""
import copy
from datetime import datetime, timedelta
import hashlib
import importlib.util
import json
from pathlib import Path
import socket
import uuid

from astropy.io import fits
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = ROOT/'local/t1-s2b-verification/unit-io'
GIB = 1024**3


def _sha(path):
    """FR : Hacher sans modifier. EN: Hash without changing the input."""
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, data):
    """FR : JSON strict UTF-8. EN: Strict UTF-8 JSON without nonfinite constants."""
    Path(path).write_text(json.dumps(data, ensure_ascii=False, allow_nan=False,
                                   indent=2)+'\n', encoding='utf-8', newline='\n')


@pytest.fixture
def workspace():
    """FR : Dossier de preuve neuf. EN: New private evidence folder."""
    base = PRIVATE/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


@pytest.fixture
def recipe(monkeypatch):
    """FR : Bloquer le réseau et fournir des ressources testables.
    EN: Block networking and supply controlled resource observations.
    These mocked resources test decision logic, not actual peak memory.
    """
    def forbidden(*args, **kwargs):
        raise AssertionError('Aucun réseau / No network')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.syspath_prepend(str(ROOT/'examples'))
    spec = importlib.util.spec_from_file_location('_test_guided_pipeline', ROOT/'examples/measure_guided_profile.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    monkeypatch.setattr(module, 'resource_snapshot', lambda path: dict(
        disk_free_bytes=20*GIB, available_memory_bytes=12*GIB))
    return module


def _inputs(base):
    """FR : Scènes testables sans réponse de mouvement transmise à l'outil.
    EN: Make test scenes without passing motion answers to the processing tool.
    Stellar labels are coarse guided inputs; actual coordinates come from detect.
    """
    yy, xx = np.mgrid[:512, :512]
    stars = [(72., 68.), (424., 76.), (398., 427.), (84., 399.),
             (251., 67.), (439., 260.), (64., 255.), (236., 448.)]
    rng = np.random.default_rng(31337)
    frames, guidance = [], []
    for epoch in range(8):
        values = 2000.+.02*(xx-256)-.01*(yy-256)
        for index, (x, y) in enumerate(stars):
            values += (7000.+index*500)*np.exp(-.5*(((xx-x)/1.6)**2+((yy-y)/1.8)**2))
        values += 16000.*np.exp(-.5*(((xx-256-.5*epoch)/7)**2+((yy-256)/10)**2))
        values += rng.normal(0, 7, values.shape)
        data = np.rint(np.clip(values, 0, 65535)).astype(np.uint16)
        date = (datetime(2026, 1, 1)+timedelta(seconds=epoch*60)).isoformat()
        filename = f'local/invented-{epoch}.fits'
        header = fits.Header(dict(GARSYNTH=True, OBJECT='FICTIONAL PROFILE',
                                  INSTRUME='Synthetic camera', EXPTIME=10., **{'DATE-OBS':date}))
        fits.writeto(base/filename, data, header)
        frames.append(dict(epoch=epoch, record_id=100+epoch, local_copy=filename,
                           sha256=_sha(base/filename), declared_time=date))
        guidance.append(dict(epoch=epoch, training_seeds=[list(p) for p in stars[:3]],
            control_seeds=[list(p) for p in stars[3:5]],
            region=dict(x=256., y=256., search_radius_pixels=160)))
    plan = dict(guided_preparation_plan_schema_version='1.0', input_kind='synthetic', frames=frames)
    _save(base/'local/prepare-plan.json', plan)
    _save(base/'local/guidance.json', dict(guided_demo_guidance_schema_version='1.0',
        input_kind='synthetic', coordinate_unit='native_zero_based_pixels', frames=guidance))
    return plan


def _prepared(recipe, base):
    plan = _inputs(base)
    recipe.prepare_session(base/'local/prepare-plan.json', base/'local/prepared', base=base)
    return plan


def _measurement(recipe, base):
    plan = _prepared(recipe, base)
    recipe.make_measurement_plan(base/'local/prepared/preparation.json', base/'local/guidance.json',
                                 base/'local/measure-plan.json', base=base)
    return plan, json.loads((base/'local/measure-plan.json').read_text(encoding='utf-8'))


def _private_inputs(recipe, base):
    """FR : Simuler aussi les preuves privées, sans aucune observation réelle.
    EN: Simulate private-kind evidence too; every image remains invented.
    Changing the synthetic marker exercises validation, not physical authenticity.
    """
    plan = _inputs(base)
    plan['input_kind'] = 'private_local_copy'
    for row in plan['frames']:
        fits.setval(base/row['local_copy'], 'GARSYNTH', value=False)
        row['sha256'] = _sha(base/row['local_copy'])
    epochs = [dict(epoch=r['epoch'], record_id=r['record_id'], declared_time=r['declared_time'],
                   pixels_decoded=True, status='reference_identity' if not r['epoch'] else 'strict_model_refused')
              for r in plan['frames']]
    ledger = [dict(record_id=r['record_id'], expected_sha256=r['sha256'], before_sha256=r['sha256'],
                   after_sha256=r['sha256'], integrity='unchanged') for r in plan['frames']]
    s1 = dict(observation_schema_version='1.0', record_kind='session_observation',
              all_inputs_unchanged=True, inspection_complete=True, epochs=epochs, inputs=ledger)
    points, _ = recipe.detect(fits.getdata(base/plan['frames'][0]['local_copy']))
    expected = [(72., 68.), (424., 76.), (398., 427.), (84., 399.), (251., 67.)]
    identifiers = [int(np.argmin(np.linalg.norm(points-np.array(p), axis=1))) for p in expected]
    s2 = dict(reference_assessment_schema_version='1.0', record_kind='guided_reference_diagnostic',
              record_id=plan['frames'][0]['record_id'], expected_sha256=plan['frames'][0]['sha256'],
              diagnostic_complete=True, all_inputs_unchanged=True,
              analysis=dict(geometry=dict(fit_detection_indices=identifiers[:3],
                                         control_detection_indices=identifiers[3:]),
                            stars=[dict(x=float(x), y=float(y)) for x,y in points]))
    for key, value in [('s1_evidence', s1), ('s2a_evidence', s2)]:
        filename = 'local/'+key+'.json'; _save(base/filename, value)
        plan[key] = dict(path=filename, sha256=_sha(base/filename))
    _save(base/'local/prepare-plan.json', plan)
    return plan, s1, s2


def test_preparation_uses_eight_copies_without_profile_fitting(recipe, workspace, monkeypatch):
    plan = _inputs(workspace)
    before = {_sha(workspace/f['local_copy']) for f in plan['frames']}
    def forbidden(*args, **kwargs):
        raise AssertionError('Preparation must not fit profiles')
    monkeypatch.setattr(recipe.maths, 'fit_profile', forbidden)
    result = recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)
    report = json.loads((workspace/'local/prepared/preparation.json').read_text(encoding='utf-8'))
    assert len(report['frames']) == 8
    assert report['all_inputs_unchanged'] is True
    assert {_sha(workspace/f['local_copy']) for f in plan['frames']} == before


@pytest.mark.parametrize('kind', ['missing_last', 'duplicate_epoch', 'duplicate_record',
                                 'bad_last_hash', 'source_path', 'unknown_field', 'private_without_proof'])
def test_invalid_preparation_plan_is_refused_before_pixels(recipe, workspace, monkeypatch, kind):
    plan = _inputs(workspace)
    if kind == 'missing_last': plan['frames'].pop()
    elif kind == 'duplicate_epoch': plan['frames'][-1]['epoch'] = 0
    elif kind == 'duplicate_record': plan['frames'][-1]['record_id'] = plan['frames'][0]['record_id']
    elif kind == 'bad_last_hash': plan['frames'][-1]['sha256'] = '0'*64
    elif kind == 'source_path': plan['frames'][-1]['local_copy'] = str(workspace.parent/'outside-base-fictional.fits')
    elif kind == 'unknown_field': plan['unknown'] = True
    elif kind == 'private_without_proof': plan['input_kind'] = 'private_local_copy'
    _save(workspace/'local/prepare-plan.json', plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded pixels before complete plan checks')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises((ValueError, OSError)):
        recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)


@pytest.mark.parametrize('snapshot', [dict(disk_free_bytes=3*GIB, available_memory_bytes=12*GIB),
    dict(disk_free_bytes=None, available_memory_bytes=12*GIB),
    dict(disk_free_bytes=20*GIB, available_memory_bytes=None),
    dict(disk_free_bytes=20*GIB, available_memory_bytes=100)])
def test_resource_refusal_precedes_decoding(recipe, workspace, monkeypatch, snapshot):
    _inputs(workspace)
    monkeypatch.setattr(recipe, 'resource_snapshot', lambda path: snapshot)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded without known sufficient reserves')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    result = recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)
    assert result['status'] == 'partial' and result['preparation_complete'] is False
    assert len(result['frames']) == 8
    assert all(row['pixels_decoded'] is False and row['error'] for row in result['frames'])


def test_existing_output_is_not_changed(recipe, workspace):
    _inputs(workspace)
    output = workspace/'local/preserved'
    output.mkdir(); (output/'evidence.txt').write_bytes(b'keep-this-evidence')
    before = _sha(output/'evidence.txt')
    with pytest.raises(ValueError):
        recipe.prepare_session(workspace/'local/prepare-plan.json', output, base=workspace)
    assert _sha(output/'evidence.txt') == before


def test_output_outside_local_is_refused(recipe, workspace):
    _inputs(workspace)
    with pytest.raises(ValueError):
        recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'outside', base=workspace)
    assert not (workspace/'outside').exists()


def test_json_duplicate_keys_and_nonfinite_constants_are_refused(recipe, workspace):
    path = workspace/'local/bad.json'
    for text in ['{"input_kind":"synthetic","input_kind":"private_local_copy"}', '{"value":NaN}']:
        path.write_text(text, encoding='utf-8')
        with pytest.raises(ValueError):
            recipe.prepare_session(path, workspace/'local/prepared', base=workspace)


def test_guidance_helper_selects_five_disjoint_roles_without_model_fit(recipe, workspace, monkeypatch):
    _prepared(recipe, workspace)
    def forbidden(*args, **kwargs):
        raise AssertionError('Guidance helper must not fit a model')
    monkeypatch.setattr(recipe.maths, 'fit_profile', forbidden)
    monkeypatch.setattr(recipe.maths, 'fit_guided_registration', forbidden)
    recipe.make_measurement_plan(workspace/'local/prepared/preparation.json', workspace/'local/guidance.json',
                                 workspace/'local/measure-plan.json', base=workspace)
    result = json.loads((workspace/'local/measure-plan.json').read_text(encoding='utf-8'))
    assert len(result['choices']) == 8
    for row in result['choices']:
        assert len(row['training_indices']) == 3
        assert len(row['control_indices']) == 2
        assert len(set(row['training_indices']+row['control_indices'])) == 5
    assert result['selection_provenance']['models_used'] is False


def test_ambiguous_or_missing_guidance_is_not_silently_ranked(recipe, workspace):
    _prepared(recipe, workspace)
    guidance = json.loads((workspace/'local/guidance.json').read_text(encoding='utf-8'))
    guidance['frames'][0]['training_seeds'][0] = [20., 20.]
    _save(workspace/'local/guidance.json', guidance)
    with pytest.raises(ValueError):
        recipe.make_measurement_plan(workspace/'local/prepared/preparation.json', workspace/'local/guidance.json',
                                     workspace/'local/measure-plan.json', base=workspace)
    assert not (workspace/'local/measure-plan.json').exists()


def test_two_catalogue_points_within_guided_radius_are_ambiguous(recipe, workspace):
    _prepared(recipe, workspace)
    path = workspace/'local/prepared/preparation.json'
    document = json.loads(path.read_text(encoding='utf-8'))
    document['frames'][0]['points'].append([74., 69.])
    _save(path, document)
    with pytest.raises(ValueError):
        recipe.make_measurement_plan(path, workspace/'local/guidance.json',
                                     workspace/'local/measure-plan.json', base=workspace)
    assert not (workspace/'local/measure-plan.json').exists()


def test_measurement_keeps_unmodified_inputs_and_exploratory_qualifications(recipe, workspace):
    frames, plan = _measurement(recipe, workspace)
    before = [_sha(workspace/f['local_copy']) for f in frames['frames']]
    recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)
    result = json.loads((workspace/'local/measured/measurement.json').read_text(encoding='utf-8'))
    assert len(result['frames']) == 8
    assert result['measurement_complete'] is True and result['status'] == 'complete'
    assert result['all_inputs_unchanged'] is True
    assert result['all_generated_products_invalidated'] is False
    assert result['product_interpretation_warning'] is None
    assert before == [_sha(workspace/f['local_copy']) for f in frames['frames']]
    assert result['relative_profile_displacement_available'] is True
    assert all(row['profile']['status'] == 'accepted' and row['registration']['accepted']
               for row in result['frames'])
    for epoch, row in enumerate(result['frames']):
        np.testing.assert_allclose(row['profile']['centre_native_pixels'], [256.+.5*epoch, 256.], atol=.5)
    np.testing.assert_allclose(result['summary']['trend']['slope_pixels_per_declared_second'], [.5/60, 0.], atol=.005)
    for field in ('physical_nucleus_measured', 'motion_validated', 'natural_positive_validated',
                  'clock_qualified', 'astrometry_qualified', 'identities_confirmed'):
        assert result[field] is False


@pytest.mark.parametrize('kind', ['preparation_hash', 'overlap', 'bool_index', 'missing_epoch', 'new_radius'])
def test_bad_measurement_choices_refused_before_pixels(recipe, workspace, monkeypatch, kind):
    _, plan = _measurement(recipe, workspace)
    if kind == 'preparation_hash': plan['preparation']['sha256'] = '0'*64
    elif kind == 'overlap': plan['choices'][0]['control_indices'][0] = plan['choices'][0]['training_indices'][0]
    elif kind == 'bool_index': plan['choices'][0]['training_indices'][0] = False
    elif kind == 'missing_epoch': plan['choices'].pop()
    elif kind == 'new_radius': plan['choices'][0]['region']['search_radius_pixels'] = 159
    _save(workspace/'local/measure-plan.json', plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before measurement plan validation')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises((ValueError, OSError)):
        recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)


def test_input_change_after_preparation_is_detected_before_measurement_pixels(recipe, workspace, monkeypatch):
    frames, _ = _measurement(recipe, workspace)
    last = workspace/frames['frames'][-1]['local_copy']
    with last.open('ab') as stream:
        stream.write(b'changed-after-preparation')
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded changed pixels')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)


def test_cli_existing_output_returns_nonzero_without_changing_evidence(recipe, workspace):
    _inputs(workspace)
    out = workspace/'local/preserved'; out.mkdir()
    (out/'keep.txt').write_bytes(b'original')
    # FR : main utilise le dossier courant, comme la commande publique.
    # EN: main uses the current directory, like the public command.
    import os
    previous = Path.cwd()
    try:
        os.chdir(workspace)
        code = recipe.main(['--prepare', 'local/prepare-plan.json', '--output', 'local/preserved'])
    finally:
        os.chdir(previous)
    assert code == 1 and (out/'keep.txt').read_bytes() == b'original'


@pytest.mark.parametrize('kind', ['s1_epoch_record', 's1_after_hash', 's1_missing_epoch',
                                 's2_record', 's2_hash', 's2_role_overlap'])
def test_private_kind_evidence_must_bind_all_eight_inputs_before_pixels(recipe, workspace, monkeypatch, kind):
    plan, s1, s2 = _private_inputs(recipe, workspace)
    if kind == 's1_epoch_record': s1['epochs'][-1]['record_id'] += 999
    elif kind == 's1_after_hash': s1['inputs'][-1]['after_sha256'] = '0'*64
    elif kind == 's1_missing_epoch': s1['epochs'].pop()
    elif kind == 's2_record': s2['record_id'] += 999
    elif kind == 's2_hash': s2['expected_sha256'] = '0'*64
    elif kind == 's2_role_overlap':
        s2['analysis']['geometry']['control_detection_indices'][0] = s2['analysis']['geometry']['fit_detection_indices'][0]
    for key, value in [('s1_evidence', s1), ('s2a_evidence', s2)]:
        _save(workspace/plan[key]['path'], value)
        plan[key]['sha256'] = _sha(workspace/plan[key]['path'])
    _save(workspace/'local/prepare-plan.json', plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before private evidence checks')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)


def test_private_reference_catalogue_is_reproduced_before_completing_preparation(recipe, workspace):
    plan, s1, s2 = _private_inputs(recipe, workspace)
    result = recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)
    assert result['preparation_complete'] is True
    assert result['reference_roles']['training_indices'] == s2['analysis']['geometry']['fit_detection_indices']
    assert result['reference_roles']['control_indices'] == s2['analysis']['geometry']['control_detection_indices']
    np.testing.assert_array_equal(result['reference_roles']['reference_points'], result['frames'][0]['points'])


def test_changed_private_reference_catalogue_leaves_a_partial_preparation(recipe, workspace):
    plan, s1, s2 = _private_inputs(recipe, workspace)
    s2['analysis']['stars'][0]['x'] += 1.
    _save(workspace/plan['s2a_evidence']['path'], s2)
    plan['s2a_evidence']['sha256'] = _sha(workspace/plan['s2a_evidence']['path'])
    _save(workspace/'local/prepare-plan.json', plan)
    result = recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)
    assert result['preparation_complete'] is False
    assert result['frames'][0]['pixels_decoded'] is True and result['frames'][0]['error']


@pytest.mark.parametrize('kind', ['initial_plan_changed', 'source_profile_changed', 'choices_disagree_with_guidance'])
def test_two_phase_provenance_is_rechecked_before_measurement_pixels(recipe, workspace, monkeypatch, kind):
    frames, plan = _measurement(recipe, workspace)
    if kind == 'initial_plan_changed':
        with (workspace/'local/prepare-plan.json').open('ab') as stream:
            stream.write(b'\n')
    elif kind == 'source_profile_changed':
        path = workspace/'local/prepared/preparation.json'
        prepared = json.loads(path.read_text(encoding='utf-8'))
        prepared['source_profile']['forged_field'] = True
        _save(path, prepared)
        plan['preparation']['sha256'] = _sha(path)
        _save(workspace/'local/measure-plan.json', plan)
    else:
        path = workspace/'local/prepared/preparation.json'
        prepared = json.loads(path.read_text(encoding='utf-8'))
        choice = plan['choices'][1]
        unused = set(range(len(prepared['frames'][1]['points'])))-set(choice['training_indices']+choice['control_indices'])
        choice['control_indices'][0] = min(unused)
        _save(workspace/'local/measure-plan.json', plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before checking two-phase provenance')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)


def test_late_input_mutation_suppresses_every_offset(recipe, workspace, monkeypatch):
    frames, _ = _measurement(recipe, workspace)
    original = recipe._read_image
    mutated = False
    def changed_after_decode(path):
        nonlocal mutated
        result = original(path)
        if not mutated:
            with Path(path).open('ab') as stream:
                stream.write(b'changed-after-decoding')
            mutated = True
        return result
    monkeypatch.setattr(recipe, '_read_image', changed_after_decode)
    result = recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)
    assert result['all_inputs_unchanged'] is False
    assert result['all_generated_products_invalidated'] is True
    assert 'ne pas interpréter' in result['product_interpretation_warning']
    assert 'do not interpret' in result['product_interpretation_warning']
    assert result['measurement_complete'] is False and result['status'] == 'partial'
    assert result['relative_profile_displacement_available'] is False
    assert result['summary']['trend'] is None
    assert all(row['relative_xy_pixels'] is None for row in result['summary']['per_epoch'])


def test_numerical_refusal_can_be_a_complete_diagnostic_without_displacement(recipe, workspace, monkeypatch):
    _measurement(recipe, workspace)
    original = recipe.maths.fit_profile
    def refused(image, region):
        result = original(image, region)
        result['status'] = 'refused'
        result['refusal_reasons'].append('injected_numerical_refusal')
        return result
    monkeypatch.setattr(recipe.maths, 'fit_profile', refused)
    result = recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)
    assert result['measurement_complete'] is True and result['status'] == 'complete'
    assert result['relative_profile_displacement_available'] is False
    assert result['summary']['trend'] is None
    assert all(row['profile']['status'] == 'refused' for row in result['frames'])


def test_linked_input_is_refused_without_reading_through_it(recipe, workspace):
    _inputs(workspace)
    link = workspace/'local/linked-input.fits'
    try:
        link.symlink_to(workspace/'local/invented-0.fits')
    except OSError as exc:
        pytest.skip('Symlink capability unavailable: '+str(exc))
    plan = json.loads((workspace/'local/prepare-plan.json').read_text(encoding='utf-8'))
    plan['frames'][0]['local_copy'] = 'local/linked-input.fits'
    _save(workspace/'local/prepare-plan.json', plan)
    with pytest.raises(ValueError):
        recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)


@pytest.mark.parametrize('kind', ['s1_unchanged_string', 's1_complete_string', 's2_complete_string',
    's2_unchanged_string', 's1_epoch_bool', 's1_record_bool', 's1_ledger_bool', 's2_record_bool'])
def test_private_evidence_flags_and_identifiers_are_strict_json_types(recipe, workspace, monkeypatch, kind):
    plan, s1, s2 = _private_inputs(recipe, workspace)
    for index, row in enumerate(plan['frames']):
        row['record_id'] = index
        s1['epochs'][index]['record_id'] = index
        s1['inputs'][index]['record_id'] = index
    s2['record_id'] = 0
    if kind == 's1_unchanged_string': s1['all_inputs_unchanged'] = 'false'
    elif kind == 's1_complete_string': s1['inspection_complete'] = 'false'
    elif kind == 's2_complete_string': s2['diagnostic_complete'] = 'false'
    elif kind == 's2_unchanged_string': s2['all_inputs_unchanged'] = 'false'
    elif kind == 's1_epoch_bool': s1['epochs'][1]['epoch'] = True
    elif kind == 's1_record_bool': s1['epochs'][0]['record_id'] = False
    elif kind == 's1_ledger_bool': s1['inputs'][0]['record_id'] = False
    elif kind == 's2_record_bool': s2['record_id'] = False
    for key, value in [('s1_evidence', s1), ('s2a_evidence', s2)]:
        _save(workspace/plan[key]['path'], value)
        plan[key]['sha256'] = _sha(workspace/plan[key]['path'])
    _save(workspace/'local/prepare-plan.json', plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded before rejecting nonstrict evidence types')
    monkeypatch.setattr(recipe, '_read_image', forbidden)
    with pytest.raises(ValueError):
        recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)


def test_mutation_during_output_writing_is_not_reported_as_unchanged(recipe, workspace, monkeypatch):
    frames, _ = _measurement(recipe, workspace)
    original = recipe._csv
    changed = False
    def mutating_csv(path, rows, fields):
        nonlocal changed
        result = original(path, rows, fields)
        if not changed:
            with (workspace/frames['frames'][0]['local_copy']).open('ab') as stream:
                stream.write(b'changed-during-output-write')
            changed = True
        return result
    monkeypatch.setattr(recipe, '_csv', mutating_csv)
    result = recipe.measure_session(workspace/'local/measure-plan.json', workspace/'local/measured', base=workspace)
    assert result['status'] == 'partial' and result['measurement_complete'] is False
    assert result['all_inputs_unchanged'] is False
    assert result['all_generated_products_invalidated'] is True
    assert 'CSV' in result['product_interpretation_warning'] and 'GIF' in result['product_interpretation_warning']
    assert result['relative_profile_displacement_available'] is False
    assert result['summary']['trend'] is None
    assert all(row['relative_xy_pixels'] is None for row in result['summary']['per_epoch'])
    import csv
    with (workspace/'local/measured/displacements.csv').open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    assert all(row['status'] == 'unavailable' for row in rows)


def test_preparation_output_integrity_invalidates_all_retained_products(recipe, workspace, monkeypatch):
    plan = _inputs(workspace)
    original = recipe._csv
    def mutating_csv(path, rows, fields):
        result = original(path, rows, fields)
        with (workspace/plan['frames'][0]['local_copy']).open('ab') as stream:
            stream.write(b'changed-during-preparation-output')
        return result
    monkeypatch.setattr(recipe, '_csv', mutating_csv)
    result = recipe.prepare_session(workspace/'local/prepare-plan.json', workspace/'local/prepared', base=workspace)
    assert result['preparation_complete'] is False and result['status'] == 'partial'
    assert result['all_inputs_unchanged'] is False
    assert result['all_generated_products_invalidated'] is True
    assert 'ne pas interpréter' in result['product_interpretation_warning']
    assert 'do not interpret' in result['product_interpretation_warning']
