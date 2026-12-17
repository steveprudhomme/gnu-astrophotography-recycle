# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier le probe limité avec des FITS typés entièrement fictifs.
EN: Check the limited probe against wholly synthetic typed FITS fixtures.

No selected real FITS, private measurement history or H14 reserved image is read.
Two-case IO receipts are declared test doubles, never a fabricated D10 ledger.
Native execution waits for the coordinator's published source freeze.
"""

import builtins
import copy
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import socket
from types import SimpleNamespace
import uuid

from astropy.io import fits
import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/probe_real_stellar_starts.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d15-control/tests')))
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
STARTS = ((0., 0.), (-1., 0.), (1., 0.), (0., -1.), (0., 1.))


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, document):
    Path(path).write_text(json.dumps(document, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base = PRIVATE / uuid.uuid4().hex
    (base / 'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base))

    def forbidden(*args, **kwargs):
        raise AssertionError('No network in synthetic real-start probe tests')

    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.setattr(socket, 'getaddrinfo', forbidden)
    return base


@pytest.fixture
def driver(workspace, monkeypatch):
    spec = importlib.util.spec_from_file_location('_real_start_tests_' + uuid.uuid4().hex, SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def no_demo(*args, **kwargs):
        raise AssertionError('Tests must not use the public demo as their own oracle')

    monkeypatch.setattr(module, 'demo', no_demo)
    return module


def _write_fits(path, array, *, scale=None, zero=None):
    """FR : La déclaration d'orientation ne doit pas transformer les pixels.
    EN: An orientation declaration must not transform the native pixels.
    The test pattern and dimensions differ from both the demo and H14 bank.
    """
    hdu = fits.PrimaryHDU(array)
    hdu.header['GARSYNTH'] = True
    hdu.header['DATE-OBS'] = '2043-07-08T05:06:07'
    hdu.header['EXPTIME'] = 11.
    hdu.header['BAYERPAT'] = 'BGGR'
    hdu.header['ROWORDER'] = 'BOTTOM-UP'
    if scale is not None:
        hdu.header['BSCALE'] = scale
    if zero is not None:
        hdu.header['BZERO'] = zero
    hdu.writeto(path, overwrite=False)


@pytest.mark.parametrize('kind', ['signed', 'scaled', 'unsigned', 'float'])
def test_s1_reader_preserves_typed_pixels_scaling_axes_and_native_parity(driver, workspace, kind):
    y, x = np.indices((70, 78))
    pattern = 7 * x + 109 * y
    scale, zero = 1, 0
    if kind == 'signed':
        raw = (pattern - 3200).astype(np.int16)
        expected = pattern - 3200
    elif kind == 'scaled':
        raw = (pattern - 3200).astype(np.int16)
        scale, zero = 2, 177
        expected = 2 * (pattern - 3200) + 177
    elif kind == 'unsigned':
        raw = (pattern + 35000).astype(np.uint16)
        expected = pattern + 35000
    else:
        raw = (pattern + .625).astype(np.float32)
        expected = pattern + .625
    path = workspace / 'local' / (kind + '.fit')
    _write_fits(path, raw, scale=scale if kind == 'scaled' else None,
                zero=zero if kind == 'scaled' else None)
    before = path.read_bytes()
    reader = driver._load_s1()
    header = reader._read_header(path)
    image, descriptor = reader._read_image(path)
    assert header == descriptor
    assert descriptor['dimensions'] == [70, 78]
    assert descriptor['bscale'] == scale
    assert descriptor['bzero'] == (32768 if kind == 'unsigned' else zero)
    assert image.shape == (70, 78)
    assert image.dtype == np.dtype('float64')
    np.testing.assert_array_equal(image, expected)
    for ym in range(2):
        for xm in range(2):
            np.testing.assert_array_equal(image[ym::2, xm::2], expected[ym::2, xm::2])
    assert path.read_bytes() == before


def test_native_cutout_keeps_odd_global_origin_and_decoded_saturation(driver, workspace):
    raw = np.full((70, 78), 10000, dtype=np.int16)
    raw[37, 35] = 32500
    path = workspace / 'local' / 'odd-origin.fit'
    _write_fits(path, raw, scale=2, zero=177)
    image, _ = driver._load_s1()._read_image(path)
    assert image[37, 35] == 65177.
    engine = driver._h14()._engines()
    values, xx, yy, parity, invalid, complete = engine._cutout(image, np.array([35., 37.]))
    assert complete is True
    assert xx[0, 0] == 11. and yy[0, 0] == 13.
    assert parity[0, 0] == 3  # Native odd/odd, not cutout-local even/even.
    assert xx[24, 24] == 35. and yy[24, 24] == 37.
    assert parity[24, 24] == 3
    assert values[24, 24] == 65177. and bool(invalid[24, 24])
    assert not bool(invalid[24, 23])


def test_version_only_proof_uses_memory_and_does_not_write_or_execute(driver, workspace, monkeypatch):
    old = b'# Test fixture\n__version__ = "0.17.0a15"\nmarker = 42\n'
    current = old.replace(b'0.17.0a15', b'0.17.0a19')
    path = workspace / 'local' / 'module.txt'
    path.write_bytes(current)
    before = path.read_bytes()

    def forbidden(*args, **kwargs):
        raise AssertionError('A version-normalized module must never be written or executed')

    with monkeypatch.context() as patch:
        patch.setattr(builtins, 'exec', forbidden)
        patch.setattr(Path, 'write_bytes', forbidden)
        patch.setattr(Path, 'write_text', forbidden)
        result = driver._version_proof(current, '0.17.0a19', '0.17.0a15', hashlib.sha256(old).hexdigest())
    assert isinstance(result, dict)
    assert path.read_bytes() == before


def test_version_proof_rejects_nonversion_change_and_ambiguous_assignment(driver):
    old = b'__version__ = "0.17.0a15"\nmarker = 42\n'
    current = old.replace(b'0.17.0a15', b'0.17.0a19')
    expected = hashlib.sha256(old).hexdigest()
    bad = [current.replace(b'marker = 42', b'marker = 43'),
           current + b'__version__ = "0.17.0a19"\n',
           b'marker = "0.17.0a19"\n', current.replace(b'0.17.0a19', b'0.17.0a18')]
    for raw in bad:
        with pytest.raises(ValueError):
            driver._version_proof(raw, '0.17.0a19', '0.17.0a15', expected)


def test_effective_gar_module_paths_must_match_this_checkout(driver, workspace):
    relative = {
        'gar': '__init__.py', 'gar.astrometry': 'astrometry.py', 'gar.contracts': 'contracts.py',
        'gar.archive_processing': 'archive_processing.py', 'gar.registration': 'registration.py',
        'gar.workset': 'workset.py', 'gar.astrometry_reports': 'astrometry_reports.py',
        'gar.registration_reports': 'registration_reports.py'}
    modules = {name: SimpleNamespace(__file__=str(ROOT / 'src/gar' / file)) for name, file in relative.items()}
    result = driver._check_module_paths(modules)
    assert set(result) == set(relative)
    modules['gar'] = SimpleNamespace(__file__=str(workspace / 'other-copy' / 'gar/__init__.py'))
    with pytest.raises(ValueError):
        driver._check_module_paths(modules)


def _declared_case(*, refused=True):
    """FR : Résultat déclaré pour vérifier les E/S, sans ajustement revendiqué.
    EN: Declared IO-test endpoint, with no claim that a fit produced it.
    Its full structure makes silent historical-field projection detectable.
    """
    return dict(case_id='primary', status='refused' if refused else 'accepted',
                accepted=not refused,
                refusal_reasons=['weak_valid_pixel_peak_in_parity'] if refused else [],
                centre_native_pixels=[35.125, 37.25], weighted_rss=73.,
                degrees_of_freedom=100, weighted_rss_per_dof=.73,
                nonlinear_success=True, nonlinear_nfev=3, residual_calls=23,
                nonlinear_active_bounds=[0] * 5, linear_active_bounds=[0.] * 4,
                full_parameter_count=9, full_jacobian_rank=9,
                normalised_jacobian_condition=2., conditional_covariance=True,
                shape_fixed_to_primary=False,
                formal_centre_covariance_pixels2=[[.04, 0.], [0., .09]],
                formal_parameter_covariance=[[.04 if i == j else 0. for j in range(9)]
                                             for i in range(9)])


def _io_fixture(driver, workspace):
    """FR : Deux cas explicitement doubles, jamais un faux registre D10.
    EN: Two explicitly doubled cases, never a fabricated D10 ledger.
    A real typed synthetic file supplies bytes, but fitting is separately doubled.
    """
    image = np.full((70, 78), 9123.25, dtype=np.float64)
    copy_path = workspace / 'local' / 'offbank-copy.fit'
    _write_fits(copy_path, image)
    metadata = {name: None for name in ('OBJECT', 'INSTRUME', 'FILTER', 'BAYERPAT', 'EXPTIME',
                'EXPOSURE', 'GAIN', 'EQMODE', 'TIMESYS', 'BITPIX', 'BSCALE', 'BZERO',
                'DATE-OBS', 'NAXIS1', 'NAXIS2')}
    metadata.update(BAYERPAT='BGGR', EXPTIME=11., BITPIX=-64,
                    **{'DATE-OBS': '2043-07-08T05:06:07', 'NAXIS1': 78, 'NAXIS2': 70})
    descriptor = dict(dimensions=[70, 78], bitpix=-64, bscale=1, bzero=0,
                      metadata=metadata, synthetic=True)
    frame = dict(epoch=0, local_copy='local/offbank-copy.fit', sha256=_sha(copy_path),
                 shape_native=[70, 78], guides={'F1': {'x': 35., 'y': 37.}},
                 reader_descriptor=descriptor)
    profile = dict(schema='gar-real-start-current-profile-1',
                   gar_sources={name: _sha(ROOT / name) for name in driver.GAR_FILES},
                   pillow={'version': '13.0.0', 'code_files': 1, 'code_sha256': '9' * 64},
                   current_python_package_version=driver.CURRENT_VERSION,
                   h14_profile={'libraries': {}}, unit_fixture='declared-IO-only')
    problems = [dict(problem_id=pid, epoch=0, label='F1', group_id=group, case_id='primary')
                for pid, group in zip(('A', 'B'), ('parity_01', 'parity_10'))]
    history = dict(schema='gar-real-start-synthetic-receipt-1', input_kind='synthetic',
                   complete=True, execution_complete=True, products_valid=True,
                   sources_unchanged=True, inputs_unchanged=True, exit_code=0,
                   historical_python_version=driver.CURRENT_VERSION,
                   source_profile=copy.deepcopy(profile), frame=copy.deepcopy(frame),
                   cases=[dict(**problem, result=_declared_case()) for problem in problems],
                   fixture_note='Declared test double; not computed measurements')
    history_path = workspace / 'local' / 'declared-two-case-receipt.json'
    _save(history_path, history)
    plan = dict(schema='gar-real-start-probe-plan-1', input_kind='synthetic',
                execution_authorized=True, history={'path': 'local/' + history_path.name,
                                                   'sha256': _sha(history_path)},
                frame={name: frame[name] for name in ('epoch', 'local_copy', 'sha256', 'shape_native')},
                problems=problems, historical_python_version=driver.CURRENT_VERSION,
                scope='Declared IO fixture only; no real observation', known_exploratory_selection=True)
    plan_path = workspace / 'local' / 'plan.json'
    _save(plan_path, plan)
    return SimpleNamespace(image=image, copy=copy_path, descriptor=descriptor, profile=profile,
                           history=history, history_path=history_path, plan=plan, plan_path=plan_path)


def _refresh(fixture):
    _save(fixture.history_path, fixture.history)
    fixture.plan['history']['sha256'] = _sha(fixture.history_path)
    _save(fixture.plan_path, fixture.plan)


def _install_io_doubles(driver, fixture, monkeypatch, *, interruption=None, bad_direct=False, bad_zero=False):
    """FR : Les doubles contrôlent le nombre d'appels, pas le modèle physique.
    EN: Doubles check call counts and preservation, not the physical model.
    Actual native reading is tested separately on typed off-bank FITS files.
    """
    h14 = driver._h14()
    calls = {'headers': 0, 'decodes': 0, 'clones': [], 'direct': [], 'contexts': []}

    def read_header(path):
        assert Path(path) == fixture.copy
        calls['headers'] += 1
        return copy.deepcopy(fixture.descriptor)

    def read_image(path):
        assert Path(path) == fixture.copy
        calls['decodes'] += 1
        return fixture.image.copy(), copy.deepcopy(fixture.descriptor)

    reader = SimpleNamespace(_read_header=read_header, _read_image=read_image,
        estimate_loading=lambda shape: math.prod(shape) * 8 * 8,
        resource_snapshot=lambda path: {'disk_free_bytes': 8 * 1024**3,
                                       'available_memory_bytes': 8 * 1024**3},
        _resource_check=lambda snapshot, estimate: None)
    modules = {}
    for relative in driver.GAR_FILES:
        name = '.'.join(Path(relative).relative_to('src').with_suffix('').parts)
        if name.endswith('.__init__'):
            name = name[:-9]
        modules[name] = SimpleNamespace(__file__=str(ROOT / relative))

    def load_reader():
        driver._check_module_paths(modules)
        return reader

    def direct(*args, **kwargs):
        calls['direct'].append(kwargs['group'])
        result = _declared_case()
        if bad_direct:
            result['weighted_rss'] += 1.
        return result

    engine = SimpleNamespace(PARAMETERS={'unit_fixture': 'declared-IO-only'}, _fit_case=direct,
        _position=object(), _cutout=object(), _background=object(), _empty_case=object(),
        _full_covariance=object(), prf=object())

    def context(parent, image, guide, problems):
        calls['contexts'].append((image.shape, copy.deepcopy(guide)))
        assert image.shape == (70, 78)
        yy, xx = np.indices(image.shape)
        return (image, xx.astype(float), yy.astype(float), 2 * (yy % 2) + xx % 2,
                np.zeros(image.shape, dtype=bool), np.array([guide['x'], guide['y']], dtype=float),
                [{'noise_proxy_adu': 1., 'median_adu': 9123.25} for _ in problems])

    def clone(parent, offset):
        index = STARTS.index(tuple(offset))

        def declared(*args, **kwargs):
            if interruption is not None and len(calls['clones']) >= interruption:
                raise RuntimeError('declared-probe-interruption')
            calls['clones'].append((kwargs['group'], index))
            result = _declared_case()
            if bad_zero and index == 0:
                result['weighted_rss'] += 1.
            return result

        return declared, dict(ast_restored_identical=True, zero_ast_identical=index == 0,
                              only_initial_centre_changed=True, start_offset_pixels=list(offset))

    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(fixture.profile))
    real_module_check = driver._check_module_paths
    monkeypatch.setattr(driver, '_check_module_paths',
                        lambda values=None: real_module_check(modules if values is None else values))
    monkeypatch.setattr(driver, '_load_s1', load_reader)
    monkeypatch.setattr(h14, '_engines', lambda: engine)
    monkeypatch.setattr(driver, '_context', context)
    monkeypatch.setattr(h14, '_clone_fit_case', clone)
    monkeypatch.setattr(h14, '_numeric_environment', lambda: {'unit_fixture': True})
    return calls, reader, modules


def test_two_case_selection_comes_only_from_receipt_and_returns_copies(driver, workspace):
    fixture = _io_fixture(driver, workspace)
    selected = driver._historical_context(fixture.plan, fixture.history)
    assert selected['guide'] == {'x': 35., 'y': 37.}
    assert selected['shape_native'] == [70, 78]
    assert len(selected['source_cases']) == 2
    selected['guide']['x'] = 1.
    selected['source_cases'][0]['accepted'] = True
    assert fixture.history['frame']['guides']['F1']['x'] == 35.
    assert fixture.history['cases'][0]['result']['accepted'] is False


@pytest.mark.parametrize('fault', ['unauthorized', 'third_problem', 'same_group', 'sensitivity',
                                  'supplied_guide', 'changed_history', 'missing_case',
                                  'missing_calculated_metric', 'bad_copy_reference', 'promoted_to_real'])
def test_invalid_plan_or_history_stops_before_any_fits_body_access(driver, workspace, monkeypatch, fault):
    fixture = _io_fixture(driver, workspace)
    _install_io_doubles(driver, fixture, monkeypatch)
    if fault == 'unauthorized': fixture.plan['execution_authorized'] = False
    elif fault == 'third_problem': fixture.plan['problems'].append(copy.deepcopy(fixture.plan['problems'][0]))
    elif fault == 'same_group': fixture.plan['problems'][1]['group_id'] = fixture.plan['problems'][0]['group_id']
    elif fault == 'sensitivity': fixture.plan['problems'][0]['case_id'] = 'radius_10'
    elif fault == 'supplied_guide': fixture.plan['frame']['guide'] = {'x': 1., 'y': 1.}
    elif fault == 'changed_history': fixture.plan['history']['sha256'] = '0' * 64
    elif fault == 'missing_case': fixture.history['cases'].pop()
    elif fault == 'missing_calculated_metric': fixture.history['cases'][0]['result']['weighted_rss'] = None
    elif fault == 'bad_copy_reference': fixture.history['frame']['sha256'] = '0' * 64
    elif fault == 'promoted_to_real': fixture.plan['input_kind'] = 'private_local_copy'
    if fault not in ('changed_history',):
        _refresh(fixture)
    else:
        _save(fixture.plan_path, fixture.plan)
    original = Path.open

    def guard(path, *args, **kwargs):
        assert path != fixture.copy, 'FITS bytes were read before prerequisite validation'
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guard)
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path),
                     output=workspace / 'local' / 'rejected')


def test_wrong_plan_digest_stops_before_history_and_fits(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch)
    original = Path.open

    def guard(path, *args, **kwargs):
        assert path not in (fixture.copy, fixture.history_path)
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guard)
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha='0' * 64, output=workspace / 'local' / 'bad-sha')
    assert calls['decodes'] == 0


def test_wrong_effective_module_copy_stops_before_fits(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    _, _, modules = _install_io_doubles(driver, fixture, monkeypatch)
    modules['gar'].__file__ = str(workspace / 'wrong-copy/gar/__init__.py')
    original = Path.open

    def guard(path, *args, **kwargs):
        assert path != fixture.copy
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guard)
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path),
                     output=workspace / 'local' / 'bad-module')


@pytest.mark.parametrize('fault', ['functional_source', 'pillow', 'version_only_hash'])
def test_provenance_mismatch_stops_before_fits_bytes(driver, workspace, monkeypatch, fault):
    fixture = _io_fixture(driver, workspace)
    _install_io_doubles(driver, fixture, monkeypatch)
    if fault == 'functional_source':
        fixture.history['source_profile']['gar_sources']['src/gar/contracts.py'] = '0' * 64
    elif fault == 'pillow':
        fixture.history['source_profile']['pillow']['code_sha256'] = '0' * 64
    else:
        # FR : Une ancienne version déclarée sans son empreinte ne doit pas passer.
        # EN: Declaring an old version without its matching hash must not pass.
        fixture.plan['historical_python_version'] = '0.17.0a15'
        fixture.history['historical_python_version'] = '0.17.0a15'
    _refresh(fixture)
    original = Path.open

    def guard(path, *args, **kwargs):
        assert path != fixture.copy
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guard)
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path),
                     output=workspace / 'local' / 'bad-provenance')


def test_probe_decodes_once_keeps_twelve_fits_twenty_pairs_and_refusals(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    before = {path: path.read_bytes() for path in (fixture.copy, fixture.history_path, fixture.plan_path)}
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch)
    output = workspace / 'local' / 'probe'
    result = driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path), output=output)
    assert result['complete'] is result['products_valid'] is True
    assert result['exit_code'] == 0
    for name, value in dict(clone_fits=10, direct_parent_controls=2, pairs=20,
                            problems=2, native_pixel_decodes=1).items():
        assert result['counts'][name] == value
    assert calls['decodes'] == 1
    assert calls['direct'] == [1, 2]
    assert calls['clones'] == [(group, start) for group in (1, 2) for start in range(5)]
    assert calls['contexts'] == [((70, 78), {'x': 35., 'y': 37.})]
    assert result['counts']['recorded_statuses'] == {'accepted': 0, 'refused': 10}
    assert result['counts']['pair_categories']['agreement'] == 20
    assert sum(result['counts']['pair_categories'].values()) == 20
    assert result['reproduction']['all_zero_direct_historical_match'] is True
    assert len(result['problems']) == 2
    for problem in result['problems']:
        assert len(problem['rows']) == 5 and len(problem['pairs']) == 10
        control = problem['direct_control']
        for flag in ('matches_zero_clone', 'matches_historical', 'zero_matches_historical'):
            assert control[flag] is True
        assert all(row['result']['accepted'] is False for row in problem['rows'])
    for flag in ('best_start_selected', 'mean_centre_computed', 'historical_decisions_changed',
                 'old_receipts_requalified', 'D10_gates_invoked', 'D10_gates_bypassed',
                 'blind_study', 'absolute_truth_available', 'transform_computed',
                 'physical_cause_inferred', 'instrumental_precision_qualified'):
        assert result[flag] is False
    assert all(path.read_bytes() == data for path, data in before.items())
    assert json.loads((output / 'probe.json').read_text(encoding='utf-8')) == result


@pytest.mark.parametrize('fault', ['direct', 'zero', 'history_extra_field'])
def test_full_zero_direct_history_gate_rejects_without_field_projection(driver, workspace, monkeypatch, fault):
    fixture = _io_fixture(driver, workspace)
    if fault == 'history_extra_field':
        fixture.history['cases'][0]['result']['historical_extra_metric'] = 123.
        _refresh(fixture)
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch,
                                       bad_direct=fault == 'direct', bad_zero=fault == 'zero')
    output = workspace / 'local' / 'reproduction-failed'
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path), output=output)
    assert calls['clones'] == [(1, 0)]
    assert calls['direct'] == [1]
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['complete'] is False and failure['exit_code'] == 2
    assert len(failure['unprocessed_cases']) == 9
    assert len(failure['unprocessed_direct_controls']) == 1
    assert all(row['reason'] for row in failure['unprocessed_cases'])
    progress = [json.loads(line) for line in (output / 'progress.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(progress) == 2 and progress[-1]['kind'] == 'direct_control'
    assert not (output / 'probe.json').exists()


def test_interruption_retains_processed_cases_and_every_pending_reason(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch, interruption=3)
    output = workspace / 'local' / 'interrupted'
    with pytest.raises(RuntimeError, match='declared-probe-interruption'):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path), output=output)
    assert len(calls['clones']) == 3 and calls['direct'] == [1]
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['completed_clone_fits'] == 3
    assert failure['completed_direct_controls'] == 1
    assert failure['native_pixel_decodes'] == 1
    assert len(failure['unprocessed_cases']) == 7
    assert len(failure['unprocessed_direct_controls']) == 1
    assert all(row['reason'] for row in failure['unprocessed_cases'] + failure['unprocessed_direct_controls'])
    assert failure['complete'] is False and failure['exit_code'] == 2


def test_missing_copy_never_triggers_a_replacement_search_or_decode(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch)
    fixture.copy.unlink()

    def no_search(*args, **kwargs):
        raise AssertionError('A missing selected copy must not trigger a filesystem search')

    monkeypatch.setattr(Path, 'glob', no_search)
    monkeypatch.setattr(Path, 'rglob', no_search)
    with pytest.raises((ValueError, OSError)):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path),
                     output=workspace / 'local' / 'missing-copy')
    assert calls['decodes'] == 0 and calls['clones'] == []


@pytest.mark.parametrize('fault', ['descriptor', 'decode_error'])
def test_decoder_incident_prevents_any_fit_and_preserves_pending_cases(driver, workspace, monkeypatch, fault):
    fixture = _io_fixture(driver, workspace)
    calls, reader, _ = _install_io_doubles(driver, fixture, monkeypatch)
    original = reader._read_image

    def changed(path):
        if fault == 'decode_error':
            calls['decodes'] += 1
            raise ValueError('declared-native-decode-error')
        image, descriptor = original(path)
        descriptor['bzero'] = 1
        return image, descriptor

    reader._read_image = changed
    output = workspace / 'local' / 'changed-descriptor'
    with pytest.raises(ValueError):
        driver.probe(fixture.plan_path, expected_plan_sha=_sha(fixture.plan_path), output=output)
    assert calls['decodes'] == 1 and calls['clones'] == []
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['exit_code'] == 2
    assert len(failure['unprocessed_cases']) == 10
    assert len(failure['unprocessed_direct_controls']) == 2
    assert failure['native_pixel_decode_attempts'] == 1
    assert failure['native_pixel_decodes'] == (0 if fault == 'decode_error' else 1)


def test_budget_failure_returns_cli_two_before_pixels(driver, workspace, monkeypatch):
    fixture = _io_fixture(driver, workspace)
    calls, _, _ = _install_io_doubles(driver, fixture, monkeypatch)

    def expired(*args, **kwargs):
        raise RuntimeError('declared-600-second-budget')

    monkeypatch.setattr(driver, '_budget', expired)
    code = driver.main(['probe', str(fixture.plan_path), '--expected-plan-sha', _sha(fixture.plan_path),
                        '--output', str(workspace / 'local' / 'expired')])
    assert code == 2
    assert calls['decodes'] == 0
