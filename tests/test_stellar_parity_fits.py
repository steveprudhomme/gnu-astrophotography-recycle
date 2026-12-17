# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Lecteur FITS natif et gardes, sur fichiers fabriqués pour ces essais.
EN: Test native FITS reading and guards using files fabricated for these tests.

No real FITS, archived report, D9 reserve or demonstration generator is used.
Asymmetric formulas are independent of qualify-reader's published fixtures.
Explicit IO doubles test report structure, not stellar recovery or precision.
"""
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import socket
from types import SimpleNamespace
import uuid

from astropy.io import fits
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/s2d10-control/tests')))
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
LABELS = ('F1', 'F2', 'F3', 'C1', 'C2')
TRAINING, CONTROLS = list(LABELS[:3]), list(LABELS[3:])
ALIASES = dict(F1='U3', F2='F2', F3='C2', C1='U1', C2='C1')
OPEN_GUIDES = {'F1': dict(x=32, y=34), 'F2': dict(x=116, y=38),
               'F3': dict(x=73, y=118), 'C1': dict(x=69, y=70), 'C2': dict(x=126, y=104)}


def _module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT/relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _save(path, value):
    Path(path).write_text(json.dumps(value, indent=2, allow_nan=False)+'\n', encoding='utf-8')


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError('Network is forbidden in synthetic FITS tests')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)


@pytest.fixture
def workspace():
    base = PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


@pytest.fixture
def driver(monkeypatch, workspace):
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(workspace))
    module = _module('_test_stellar_parity_fits', 'examples/measure_stellar_parity_fits.py')
    def forbidden(*args, **kwargs):
        raise AssertionError('Real demo or D9 reserved generator forbidden in development tests')
    monkeypatch.setattr(module, 'demo', forbidden)
    d9 = module._d9()
    monkeypatch.setattr(d9, '_case_blueprints', forbidden)
    monkeypatch.setattr(d9, 'render_case', forbidden)
    monkeypatch.setattr(module, '_d9', lambda: d9)
    return module


@pytest.fixture(scope='module')
def parents():
    return SimpleNamespace(
        stellar=_module('_test_fits_stellar', 'examples/guided_stellar_prf_by_parity.py'),
        registration=_module('_test_fits_registration', 'examples/register_stellar_parities.py'),
        stellar_validator=_module('_test_fits_stellar_validator', 'examples/validate_stellar_prf_by_parity_open.py'),
        registration_validator=_module('_test_fits_registration_validator', 'examples/validate_stellar_parity_registration.py'))


def _write_fits(path, data, *, bscale=None, bzero=None, declared_time='2031-06-12T01:02:03', synthetic=True):
    """FR : Écrire uniquement dans la fixture neuve, jamais une archive.
    EN: Write only into a new test fixture, never into an archive.
    Orientation declarations deliberately do not change the native array.
    """
    hdu = fits.PrimaryHDU(data)
    hdu.header['GARSYNTH'] = synthetic
    hdu.header['DATE-OBS'] = declared_time
    hdu.header['EXPTIME'] = 7.
    hdu.header['BAYERPAT'] = 'RGGB'
    hdu.header['ROWORDER'] = 'BOTTOM-UP'
    if bscale is not None: hdu.header['BSCALE'] = bscale
    if bzero is not None: hdu.header['BZERO'] = bzero
    hdu.writeto(path, overwrite=False)


@pytest.mark.parametrize('kind', ['signed', 'scaled', 'unsigned', 'float'])
def test_native_reader_preserves_asymmetric_axes_parities_and_scaling(driver, workspace, kind):
    """FR : Les quatre oracles diffèrent des formules de qualify-reader.
    EN: All four oracles differ from qualify-reader's own pattern formulas.
    """
    y, x = np.indices((64, 80))
    pattern = 5*x+137*y
    path = workspace/'local'/f'{kind}.fit'
    scale, zero = 1, 0
    if kind == 'signed':
        raw = (pattern-4200).astype(np.int16)
        _write_fits(path, raw)
        expected = pattern-4200
    elif kind == 'scaled':
        raw = (pattern-4200).astype(np.int16)
        scale, zero = 3, 250
        _write_fits(path, raw, bscale=scale, bzero=zero)
        expected = 3*(pattern-4200)+250
    elif kind == 'unsigned':
        raw = (pattern+34000).astype(np.uint16)
        _write_fits(path, raw)
        zero = 32768
        expected = pattern+34000
    else:
        raw = (pattern+.375).astype(np.float32)
        _write_fits(path, raw)
        expected = pattern+.375
    before_sha = _sha(path)
    reader = driver._reader()
    header = reader._read_header(path)
    image, descriptor = reader._read_image(path)
    assert descriptor == header
    assert descriptor['dimensions'] == [64, 80]
    assert descriptor['bscale'] == scale and descriptor['bzero'] == zero
    assert image.shape == (64, 80) and image.dtype == np.dtype('float64')
    np.testing.assert_array_equal(image, expected)
    for ym in range(2):
        for xm in range(2):
            np.testing.assert_array_equal(image[ym::2, xm::2], expected[ym::2, xm::2])
    assert image[0, 0] != image[-1, 0] and image[0, 1] != image[1, 0]
    assert _sha(path) == before_sha


def test_saturation_mask_uses_decoded_adu_and_global_native_parity(driver, parents, workspace):
    raw = np.full((64, 80), 10000, dtype=np.int16)
    raw[33, 41] = 21650
    path = workspace/'local/scaled-saturation.fit'
    _write_fits(path, raw, bscale=3, bzero=100)
    image, _ = driver._reader()._read_image(path)
    assert image[33, 41] == 65050. and image[32, 40] == 30100.
    guide = np.array([40.2, 32.3])
    values, xx, yy, parity, invalid, complete = parents.stellar._cutout(image, guide)
    assert complete is True
    assert values[25, 25] == 65050. and invalid[25, 25]
    assert xx[25, 25] == 41. and yy[25, 25] == 33. and parity[25, 25] == 3
    assert not invalid[24, 24]


def test_incomplete_native_support_is_a_scientific_group_refusal_not_an_axis_fix(driver, parents, workspace):
    path = workspace/'local/border.fit'
    _write_fits(path, np.full((64, 80), 8500., dtype=np.float64))
    image, _ = driver._reader()._read_image(path)
    profile = parents.stellar.fit_star(image, dict(x=3., y=31.))
    assert profile['accepted'] is False and len(profile['groups']) == 4
    for group in profile['groups']:
        assert group['centre_native_pixels'] is None
        assert 'incomplete_native_window' in group['cases'][0]['refusal_reasons']
        assert all(row['status'] == 'not_run_primary_refused' for row in group['cases'][1:])


def _fake_profile(image, guide, *, blocked=False):
    """FR : Positions explicitement simulées ; aucun centre estimé sur les pixels.
    EN: Explicitly simulated positions; no centre is estimated from pixels.
    This double tests bookkeeping and reference propagation, never recovery.
    """
    groups = []
    for q, gid in enumerate(GROUPS):
        refused = blocked and q == 2
        centre = None if refused else [float(guide['x'])+.1*q, float(guide['y'])-.1*q]
        covariance = None if refused else [[.01, 0.], [0., .01]]
        cases = []
        for name in ('primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background'):
            cases.append(dict(case_id=name, accepted=not refused,
                status='refused' if refused and name == 'primary' else
                'not_run_primary_refused' if refused else 'accepted',
                refusal_reasons=['explicit_test_reference_refusal'] if refused and name == 'primary'
                else ['primary_refused'] if refused else [],
                centre_native_pixels=copy.deepcopy(centre),
                formal_centre_covariance_pixels2=copy.deepcopy(covariance),
                centre_max_standard_error_pixels=None if refused else .1))
        groups.append(dict(group_id=gid, parity_yx=[q//2, q % 2], cases=cases,
            accepted=not refused, status='refused' if refused else 'accepted',
            refusal_reasons=['primary_refused'] if refused else [], centre_native_pixels=centre,
            formal_centre_covariance_pixels2=covariance,
            centre_max_standard_error_pixels=None if refused else .1))
    accepted = all(g['accepted'] for g in groups)
    return dict(profile_id='guided_stellar_prf_by_parity_v1', guide=dict(guide), groups=groups,
        accepted=accepted, status='accepted' if accepted else 'refused',
        refusal_reasons=[] if accepted else ['one_or_more_groups_refused'],
        common_centre_defined=False, intergroup_covariance_available=False,
        stellar_identity_confirmed=False, physical_model_validated=False)


@pytest.fixture
def manual_inputs(driver, workspace, parents, monkeypatch):
    """FR : Huit FITS plats fabriqués ici, et preuves E/S explicitement doubles.
    EN: Eight flat FITS files fabricated here, with explicit IO evidence doubles.
    The private-shaped plan is not a real archive or a scientific qualification.
    No demonstration renderer or D9 reserve is called or read.
    """
    d9 = driver._d9()
    pipeline = dict(sources={**d9.PARENT_PINS,
        'examples/validate_stellar_parity_pipeline.py': _sha(ROOT/'examples/validate_stellar_parity_pipeline.py')},
        libraries={name: dict(version='explicit-IO-double', code_files=1, code_sha256='c'*64)
                   for name in ('numpy', 'scipy', 'astropy', 'photutils')})
    provenance = dict(pipeline_profile=pipeline,
        reader_sha256=_sha(ROOT/'examples/inspect_natural_session.py'),
        driver_sha256=_sha(ROOT/'examples/measure_stellar_parity_fits.py'),
        s1_dependencies={'explicit-IO-double': 'd'*64})
    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(provenance))
    reader = driver._reader()
    monkeypatch.setattr(driver, '_reader', lambda: reader)
    engines = SimpleNamespace(stellar=SimpleNamespace(fit_star=_fake_profile,
        PARAMETERS=dict(profile_id='guided_stellar_prf_by_parity_v1')),
        registration=parents.registration, validate_stellar=parents.stellar_validator._validate_result,
        validate_registration=parents.registration_validator._validate_result)
    monkeypatch.setattr(driver, '_engines', lambda: engines)
    monkeypatch.setattr(driver, '_figures', lambda *args, **kwargs: [])
    reader_output = workspace/'local/current-reader'
    driver.qualify_reader(reader_output)
    reader_report = reader_output/'reader-report.json'
    gate_path = workspace/'local/explicit-d9-gate-double.json'
    _save(gate_path, dict(schema='gar-stellar-parity-pipeline-comparison-1', complete=True, exit_code=0,
        synthetic_image_pipeline_targets_passed=True, synthetic_image_pipeline_qualified=True,
        qualification_scope='only this fixed guided synthetic NPY domain; no FITS, detector, real image or motion',
        fits_reader_qualified=False, real_images_authorized=False, source_profile=copy.deepcopy(pipeline),
        criteria=copy.deepcopy(d9.CRITERIA), target_checks={'explicit_IO_double_only': True},
        global_transform_defined=False, intergroup_covariance_available=False,
        identities_confirmed=False, motion_validated=False))
    inputs = workspace/'local/manual-fits-inputs'
    inputs.mkdir()
    frames = []
    for epoch in range(8):
        path = inputs/f'open-{epoch}.fit'
        declared = f'2031-07-18T02:{epoch:02d}:00'
        # FR : Le marqueur privé est exercé sur des fichiers toujours fabriqués.
        # EN: Exercise the private-input branch with files still fabricated here.
        _write_fits(path, np.full((144, 160), 9100., dtype=np.float64),
                    declared_time=declared, synthetic=False)
        frames.append(dict(epoch=epoch, record_id=1700+epoch,
            local_copy=path.relative_to(workspace).as_posix(), sha256=_sha(path), declared_time=declared,
            shape_native=[144, 160], guides={label: dict(x=g['x']+epoch, y=g['y'])
                                           for label, g in OPEN_GUIDES.items()}))
    plan = dict(schema='gar-stellar-parity-fits-plan-1', input_kind='private_local_copy',
        reference_epoch=0, training_labels=TRAINING, control_labels=CONTROLS,
        alias_map=dict(ALIASES), execution_scope='limited_guided_local_fits_trial',
        execution_authorized=True, frames=frames,
        reader_report=dict(path=reader_report.relative_to(workspace).as_posix(), sha256=_sha(reader_report)),
        qualification=dict(path=gate_path.relative_to(workspace).as_posix(), sha256=_sha(gate_path)))
    plan_path = workspace/'local/manual-plan.json'
    _save(plan_path, plan)
    return SimpleNamespace(path=plan_path, plan=plan, reader=reader, engines=engines,
                           reader_report=reader_report, qualification=gate_path, workspace=workspace)


def _measure(driver, fixture, output):
    return driver.measure(fixture.path, output, reader_report_path=fixture.reader_report,
                          qualification_path=fixture.qualification)


def test_current_reader_report_verifies_its_fixtures_without_authorizing_science(driver, workspace):
    output = workspace/'local/qualify'
    report = driver.qualify_reader(output)
    assert report['complete'] is True and report['reader_contract_passed'] is True
    assert report['exit_code'] == 0 and report['sources_unchanged'] is True
    assert len(report['fixtures']) == 4
    assert _load(output/'reader-report.json') == report
    with pytest.raises(ValueError): driver.qualify_reader(output)


def test_eight_fabricated_frames_chain_once_and_keep_aliases(manual_inputs, driver, workspace, monkeypatch):
    fixture = manual_inputs
    original_read = fixture.reader._read_image
    original_header = fixture.reader._read_header
    read_paths, fits_called, registrations, preflighted = [], [], [], set()
    expected_paths = {workspace/frame['local_copy'] for frame in fixture.plan['frames']}
    original_fit = fixture.engines.stellar.fit_star
    original_register = fixture.engines.registration.register_epoch
    def header(path):
        descriptor = original_header(path)
        if Path(path) in expected_paths:
            preflighted.add(Path(path))
        return descriptor
    def decoded(path):
        # FR : Les huit en-têtes passent avant le premier accès aux pixels.
        # EN: All eight headers must pass before the first pixel access.
        assert preflighted == expected_paths
        read_paths.append(Path(path))
        return original_read(path)
    def fitted(image, guide):
        fits_called.append(dict(guide))
        return original_fit(image, guide)
    def registered(current, reference, **kwargs):
        registrations.append(kwargs)
        assert kwargs['training_labels'] == TRAINING and kwargs['control_labels'] == CONTROLS
        if kwargs['is_reference']: assert current == reference
        return original_register(current, reference, **kwargs)
    monkeypatch.setattr(fixture.reader, '_read_header', header)
    monkeypatch.setattr(fixture.reader, '_read_image', decoded)
    monkeypatch.setattr(fixture.engines.stellar, 'fit_star', fitted)
    monkeypatch.setattr(fixture.engines.registration, 'register_epoch', registered)
    result = _measure(driver, fixture, workspace/'local/complete')
    assert result['complete'] is result['execution_complete'] is result['products_valid'] is True
    assert result['exit_code'] == 0 and result['alias_map'] == ALIASES
    assert len(read_paths) == len(set(read_paths)) == 8 and len(fits_called) == 40
    assert len(registrations) == 8 and sum(r['is_reference'] for r in registrations) == 1
    assert len(result['frames']) == 8
    assert all(frame['status'] == 'processed' and len(frame['profiles']) == 5 for frame in result['frames'])
    assert all(not {'centre_native_pixels', 'R', 'T'} & set(frame) for frame in result['frames'])
    assert result['inputs_unchanged'] is result['sources_unchanged'] is result['evidence_unchanged'] is True


def test_refused_reference_group_is_preserved_without_erasing_healthy_groups(
        manual_inputs, driver, workspace, monkeypatch):
    fixture, calls = manual_inputs, []
    def fitted(image, guide):
        calls.append(1)
        return _fake_profile(image, guide, blocked=len(calls) == 2)
    monkeypatch.setattr(fixture.engines.stellar, 'fit_star', fitted)
    result = _measure(driver, fixture, workspace/'local/refused-reference')
    assert result['complete'] is result['products_valid'] is True and result['exit_code'] == 0
    first = result['frames'][0]['profiles']['F2']
    assert first['accepted'] is False
    assert [g['accepted'] for g in first['groups']] == [True, True, False, True]
    assert all(v['status'] == 'not_run_primary_refused' for v in first['groups'][2]['cases'][1:])
    for frame in result['frames']:
        groups = frame['registration']['groups']
        assert [g['accepted'] for g in groups] == [True, True, False, True]
        assert groups[2]['R'] is groups[2]['T'] is None
        assert 'reference_stellar_profiles_not_accepted' in groups[2]['refusal_reasons']


@pytest.mark.parametrize('fault', ['short_plan', 'alias', 'role', 'reference', 'duplicate_epoch',
                                  'duplicate_identity', 'missing_guide', 'shape', 'guide', 'copy',
                                  'authorization', 'reader_hash', 'reader_stale', 'reader_failed',
                                  'd9_hash', 'd9_failed', 'd9_incomplete', 'd9_exit', 'd9_sources'])
def test_bad_preflight_or_gate_stops_before_any_pixel_decode(
        driver, manual_inputs, workspace, monkeypatch, fault):
    fixture = manual_inputs
    plan = copy.deepcopy(fixture.plan)
    if fault == 'short_plan': plan['frames'].pop()
    elif fault == 'alias': plan['alias_map']['F1'] = 'U1'
    elif fault == 'role': plan['control_labels'] = ['F1', 'C2']
    elif fault == 'reference': plan['reference_epoch'] = 1
    elif fault == 'duplicate_epoch': plan['frames'][1]['epoch'] = 0
    elif fault == 'duplicate_identity': plan['frames'][1]['record_id'] = plan['frames'][0]['record_id']
    elif fault == 'missing_guide': del plan['frames'][0]['guides']['C2']
    elif fault == 'shape': plan['frames'][0]['shape_native'] = [160, 144]
    elif fault == 'guide': plan['frames'][0]['guides']['F1']['x'] = -1
    elif fault == 'copy':
        with (workspace/plan['frames'][0]['local_copy']).open('ab') as stream: stream.write(b'changed')
    elif fault == 'authorization': plan['execution_authorized'] = False
    elif fault in ('reader_hash', 'd9_hash'):
        path = fixture.reader_report if fault == 'reader_hash' else fixture.qualification
        with path.open('ab') as stream: stream.write(b'changed')
    elif fault in ('reader_stale', 'reader_failed'):
        report = _load(fixture.reader_report)
        if fault == 'reader_stale': report['source_profile']['driver_sha256'] = '0'*64
        else: report['reader_contract_passed'] = False
        _save(fixture.reader_report, report)
        plan['reader_report']['sha256'] = _sha(fixture.reader_report)
    else:
        report = _load(fixture.qualification)
        if fault == 'd9_failed': report['synthetic_image_pipeline_targets_passed'] = False
        elif fault == 'd9_incomplete': report['complete'] = False
        elif fault == 'd9_exit': report['exit_code'] = 2
        else: report['source_profile']['libraries'] = {'changed': {'version': 'bad'}}
        _save(fixture.qualification, report)
        plan['qualification']['sha256'] = _sha(fixture.qualification)
    _save(fixture.path, plan)
    def forbidden(*args, **kwargs):
        raise AssertionError('Changed evidence reached pixel decoding')
    monkeypatch.setattr(fixture.reader, '_read_image', forbidden)
    with pytest.raises(ValueError): _measure(driver, fixture, workspace/'local/rejected')


def test_decode_error_is_technical_and_leaves_no_fabricated_profiles(
        driver, manual_inputs, workspace, monkeypatch):
    fixture = manual_inputs
    original, calls = fixture.reader._read_image, []
    def broken(path):
        calls.append(Path(path))
        if len(calls) == 2: raise OSError('Explicit synthetic decode failure')
        return original(path)
    monkeypatch.setattr(fixture.reader, '_read_image', broken)
    result = _measure(driver, fixture, workspace/'local/decode-incident')
    assert result['complete'] is result['execution_complete'] is result['products_valid'] is False
    assert result['exit_code'] == 2 and len(calls) == 2
    frames = result['frames']
    assert len(frames) == 8 and frames[0]['status'] == 'processed'
    assert frames[1]['status'] == 'technical_failure' and frames[1]['reason']
    assert frames[1]['pixel_read_attempted'] is True and frames[1]['pixel_read_successful'] is False
    assert frames[1]['profiles'] == {} and frames[1]['adapted'] is frames[1]['registration'] is None
    for frame in frames[2:]:
        assert frame['status'] == 'not_processed' and frame['reason'] == 'previous_technical_failure'
        assert frame['profiles'] == {} and frame['adapted'] is frame['registration'] is None
        assert frame['pixel_read_attempted'] is False and frame['pixel_read_successful'] is False


def test_unexpected_engine_exception_invalidates_run_without_scientific_refusal(
        driver, manual_inputs, workspace, monkeypatch):
    """FR : Une panne de calcul ne devient pas un profil scientifique refusé.
    EN: An unexpected computation failure must not become a refused profile.
    No success or refusal is invented for stars which were never measured.
    """
    fixture, calls = manual_inputs, []
    def broken(image, guide):
        calls.append(dict(guide))
        raise RuntimeError('Explicit synthetic computation failure')
    monkeypatch.setattr(fixture.engines.stellar, 'fit_star', broken)
    result = _measure(driver, fixture, workspace/'local/engine-incident')
    assert result['complete'] is result['execution_complete'] is result['products_valid'] is False
    assert result['exit_code'] == 2 and len(calls) == 1
    first, *remaining = result['frames']
    assert first['status'] == 'technical_failure' and first['reason']
    assert first['pixel_read_attempted'] is first['pixel_read_successful'] is True
    assert first['profiles'] == {} and first['adapted'] is first['registration'] is None
    for frame in remaining:
        assert frame['status'] == 'not_processed' and frame['reason'] == 'previous_technical_failure'
        assert frame['profiles'] == {} and frame['adapted'] is frame['registration'] is None
        assert frame['pixel_read_attempted'] is frame['pixel_read_successful'] is False


@pytest.mark.parametrize('fault', ['source', 'copy', 'plan', 'reader_report', 'qualification'])
def test_late_integrity_change_invalidates_products(driver, manual_inputs, workspace, monkeypatch, fault):
    fixture, calls = manual_inputs, []
    original = fixture.engines.stellar.fit_star
    before_profile = driver._profile()
    def fitted(image, guide):
        calls.append(1)
        if len(calls) == 3:
            if fault == 'source':
                changed = copy.deepcopy(before_profile)
                changed['driver_sha256'] = '0'*64
                monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(changed))
            else:
                path = {'copy': workspace/fixture.plan['frames'][0]['local_copy'],
                        'plan': fixture.path, 'reader_report': fixture.reader_report,
                        'qualification': fixture.qualification}[fault]
                with path.open('ab') as stream: stream.write(b' ')
        return original(image, guide)
    monkeypatch.setattr(fixture.engines.stellar, 'fit_star', fitted)
    result = _measure(driver, fixture, workspace/'local/changed-after-decode')
    assert result['complete'] is result['execution_complete'] is result['products_valid'] is False
    assert result['exit_code'] == 2
    assert not (result['inputs_unchanged'] and result['sources_unchanged'] and result['evidence_unchanged'])


def test_outputs_cannot_overwrite_or_escape_the_local_base(driver, manual_inputs, workspace):
    fixture = manual_inputs
    existing = workspace/'local/existing'
    existing.mkdir()
    with pytest.raises(ValueError): _measure(driver, fixture, existing)
    with pytest.raises(ValueError): _measure(driver, fixture, workspace/'outside-local')
