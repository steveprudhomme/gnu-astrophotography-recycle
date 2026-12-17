# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier H1 hors banque réservée, sans choisir de réglage sur ses images.
EN: Check H1 off the reserved bank without choosing settings from its images.

Independent quadrature checks the erf generator. Declared five-endpoint fixtures
exercise all ten comparisons. IO doubles test bookkeeping, not pixel recovery.
The published 72-image bank is never prepared or used by this test module.
"""

import ast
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

import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'examples/probe_stellar_start_points.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d14-control/tests')))
D7_SHA = '7a8105d4df1f438c45ce4383f6d203ad1dd043655b83edbf702b9fecddcf98d4'
PRF_SHA = '10793acd9970237c3cc703d0eb1f9d722b8fcd38ca9a4afb726d425bd2e5c31a'
STARTS = ((0., 0.), (-1., 0.), (1., 0.), (0., -1.), (0., 1.))
# FR : Aucun de ces paramètres ne reprend une condition ou graine de la réserve.
# EN: None of these parameters reproduces a reserved condition or noise seed.
OFFBANK = dict(shape=(73, 75), phase=(35.2, 36.4), sigma=2.3, flux=123456.,
               offsets=((-0.15, 0.05), (0.12, -0.08), (0.04, 0.20), (-0.11, -0.03)),
               noise_sigma=0., seed=None)


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _array_sha(array):
    return hashlib.sha256(array.dtype.str.encode() + str(array.shape).encode() + array.tobytes()).hexdigest()


def _save(path, document):
    Path(path).write_text(json.dumps(document, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base = PRIVATE / uuid.uuid4().hex
    (base / 'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base))

    def no_network(*args, **kwargs):
        raise AssertionError('Network forbidden in synthetic H1 tests')

    monkeypatch.setattr(socket.socket, 'connect', no_network)
    monkeypatch.setattr(socket, 'create_connection', no_network)
    monkeypatch.setattr(socket, 'getaddrinfo', no_network)
    return base


@pytest.fixture
def driver(workspace, monkeypatch):
    spec = importlib.util.spec_from_file_location('_h1_tests_' + uuid.uuid4().hex, SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    def forbid_reserve(*args, **kwargs):
        raise AssertionError('Reserved prepare must never run in unit tests')

    monkeypatch.setattr(module, 'prepare', forbid_reserve)
    return module


def _declared_case(centre=(0., 0.), objective=1., *, accepted=True):
    """FR : Déclarer un résultat sans image, solveur ou covariance calculée.
    EN: Declare an endpoint without an image, solver or computed covariance.
    A scientific refusal remains independent of numerical endpoint comparisons.
    """
    return dict(case_id='primary', status='accepted' if accepted else 'refused',
                accepted=accepted, refusal_reasons=[] if accepted else ['declared_scientific_refusal'],
                centre_native_pixels=list(centre), weighted_rss=objective,
                weighted_rss_per_dof=objective / 31., nonlinear_success=True,
                nonlinear_active_bounds=[0] * 5, linear_active_bounds=[0.] * 4,
                full_parameter_count=9, full_jacobian_rank=9,
                formal_centre_covariance_pixels2=[[.04, 0.], [0., .09]],
                formal_parameter_covariance=[[.04 if i == j else 0. for j in range(9)]
                                             for i in range(9)])


def _pairs_with_first(pairs):
    first = pairs[0]['left_start_id']
    return [row for row in pairs if row['left_start_id'] == first or row['right_start_id'] == first]


def test_erf_generator_matches_independent_quadrature_and_native_parity(driver):
    image = driver._render_image(**OFFBANK)
    assert image.dtype == np.dtype('float64')
    assert image.shape == OFFBANK['shape']
    nodes, weights = np.polynomial.legendre.leggauss(32)
    # FR : Quadrature de la densité, distincte de toute différence de erf.
    # EN: Integrate the density by quadrature, independently of erf differences.
    for x, y in ((34, 34), (35, 34), (34, 35), (35, 35)):
        group = 2 * (y % 2) + x % 2
        centre = np.asarray(OFFBANK['phase']) + OFFBANK['offsets'][group]
        axes = []
        for coordinate, origin in zip((x, y), centre):
            locations = coordinate + .5 * nodes
            axes.append(.5 * np.sum(weights * np.exp(-.5 * ((locations - origin) / OFFBANK['sigma']) ** 2)))
        signal = OFFBANK['flux'] * axes[0] * axes[1] / (2. * math.pi * OFFBANK['sigma'] ** 2)
        assert image[y, x] == pytest.approx(8000. + signal, abs=1e-8)
    assert image[0, 0] == pytest.approx(8000., abs=1e-10)


def test_offbank_noise_is_reproducible_without_changing_signal(driver):
    parameters = dict(OFFBANK, noise_sigma=17., seed=1030514)
    first = driver._render_image(**parameters)
    repeated = driver._render_image(**parameters)
    changed = driver._render_image(**dict(parameters, seed=1030515))
    assert np.array_equal(first, repeated)
    assert not np.array_equal(first, changed)
    noiseless = driver._render_image(**OFFBANK)
    expected_noise = np.random.Generator(np.random.PCG64(1030514)).normal(0., 17., OFFBANK['shape'])
    assert np.array_equal(first, noiseless + expected_noise)


def test_clone_intervention_changes_only_initial_centre_and_not_parent_inputs(driver):
    parent = driver._engines()
    image = driver._render_image(**OFFBANK)
    context = driver._context(parent, image, {'x': 35., 'y': 36.})
    values, xx, yy, parity, invalid, guide, backgrounds = context
    arrays = [image, values, xx, yy, parity, invalid, guide]
    before_arrays = [_array_sha(a) for a in arrays]
    before_parameters = copy.deepcopy(parent.PARAMETERS)
    before_backgrounds = copy.deepcopy(backgrounds)
    parent_function = parent._fit_case
    parent_globals = dict(parent_function.__globals__)
    parent_code = parent_function.__code__
    clones = []
    for offset in STARTS:
        clone, proof = driver._clone_fit_case(parent, offset)
        clones.append(clone)
        assert proof['ast_restored_identical'] is True
        assert proof['only_initial_centre_changed'] is True
        assert proof['zero_ast_identical'] is (offset == (0., 0.))
        assert tuple(proof['start_offset_pixels']) == offset
        assert clone.__globals__ is not parent_function.__globals__
        captured = []

        def capture(residual, initial, **kwargs):
            captured.append((initial.copy(), copy.deepcopy(kwargs)))
            raise ValueError('declared_solver_stop_before_residual')

        clone.__globals__['least_squares'] = capture
        result = clone(values, xx, yy, parity, invalid, guide, backgrounds[0], group=0, name='primary')
        assert 'declared_solver_stop_before_residual' in result['refusal_reasons']
        assert len(captured) == 1
        assert np.array_equal(captured[0][0], np.array([*offset, math.log(3.5), math.log(3.5), 0.]))
        assert np.array_equal(captured[0][1]['bounds'][0], [-6., -6., math.log(.5), math.log(.5), -.8])
        assert np.array_equal(captured[0][1]['bounds'][1], [6., 6., math.log(4.), math.log(4.), .8])
    assert len({id(clone.__globals__) for clone in clones}) == 5
    assert parent._fit_case is parent_function
    assert parent._fit_case.__code__ is parent_code
    assert parent.PARAMETERS == before_parameters
    assert backgrounds == before_backgrounds
    assert all(parent_function.__globals__[key] is value for key, value in parent_globals.items())
    assert [_array_sha(a) for a in arrays] == before_arrays
    assert _sha(ROOT / 'examples/guided_stellar_prf_by_parity.py') == D7_SHA
    assert _sha(ROOT / 'examples/pixel_integrated_prf.py') == PRF_SHA


def test_zero_clone_matches_direct_parent_on_one_offbank_problem(driver):
    parent = driver._engines()
    image = driver._render_image(**OFFBANK)
    values, xx, yy, parity, invalid, guide, backgrounds = driver._context(
        parent, image, {'x': 35., 'y': 36.})
    clone, proof = driver._clone_fit_case(parent, (0., 0.))
    original = parent._fit_case(values, xx, yy, parity, invalid, guide, backgrounds[2],
                                group=2, name='primary')
    copied = clone(values, xx, yy, parity, invalid, guide, backgrounds[2], group=2, name='primary')
    assert proof['zero_ast_identical'] is True
    # FR : Toute la structure utile est comparée, pas seulement le centre.
    # EN: Compare the complete useful result, not just its centre.
    assert copied == original
    assert copied['nonlinear_success'] is True
    assert len(copied['centre_native_pixels']) == 2
    assert math.isfinite(copied['weighted_rss'])


def test_actual_compiled_ast_restores_exactly_to_pinned_function(driver, monkeypatch):
    parent = driver._engines()
    original = next(node for node in ast.parse((ROOT / 'examples/guided_stellar_prf_by_parity.py').read_bytes()).body
                    if isinstance(node, ast.FunctionDef) and node.name == '_fit_case')
    captured = []
    real_compile = builtins.compile

    def traced(source, *args, **kwargs):
        if isinstance(source, ast.Module):
            captured.append(copy.deepcopy(source))
        return real_compile(source, *args, **kwargs)

    monkeypatch.setattr(builtins, 'compile', traced)
    driver._clone_fit_case(parent, (-1., 0.))
    assert len(captured) == 1
    assert len(captured[0].body) == 1
    compiled = captured[0].body[0]
    before_assignment = next(n for n in ast.walk(original) if isinstance(n, ast.Assign)
                             and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
                             and n.targets[0].id == 'initial')
    actual_assignment = next(n for n in ast.walk(compiled) if isinstance(n, ast.Assign)
                             and len(n.targets) == 1 and isinstance(n.targets[0], ast.Name)
                             and n.targets[0].id == 'initial')
    assert [n.value for n in actual_assignment.value.args[0].elts[:2]] == [-1., 0.]
    actual_assignment.value.args[0].elts[:2] = copy.deepcopy(before_assignment.value.args[0].elts[:2])
    assert ast.dump(compiled, include_attributes=False) == ast.dump(original, include_attributes=False)


def test_full_negative_comparator_keeps_all_ten_pairs_and_inputs(driver):
    cases = [_declared_case() for _ in STARTS]
    before = copy.deepcopy(cases)
    pairs = driver._compare_endpoints(cases)
    assert len(pairs) == 10
    assert len({(p['left_start_id'], p['right_start_id']) for p in pairs}) == 10
    assert all(p['centre_agreement'] is True and p['objective_agreement'] is True for p in pairs)
    assert all(p['centre_distance_pixels'] == 0. and p['objective_relative_difference'] == 0. for p in pairs)
    assert cases == before


def test_full_positive_comparator_retains_four_disagreements_and_six_agreements(driver):
    cases = [_declared_case() for _ in STARTS]
    cases[4] = _declared_case((.01, 0.), 2.)
    pairs = driver._compare_endpoints(cases)
    assert len(pairs) == 10
    disagree = [p for p in pairs if p['centre_agreement'] is False and p['objective_agreement'] is False]
    agree = [p for p in pairs if p['centre_agreement'] is True and p['objective_agreement'] is True]
    assert len(disagree) == 4
    assert len(agree) == 6
    assert all(p['centre_distance_pixels'] == .01 for p in disagree)
    assert all(p['objective_relative_difference'] == .5 for p in disagree)


def test_comparator_exact_limits_remain_agreement_and_larger_values_do_not(driver):
    cases = [_declared_case(objective=0.) for _ in STARTS]
    cases[1] = _declared_case((.001, 0.), 1e-6)
    pairs = driver._compare_endpoints(cases)
    first_pair = pairs[0]
    assert first_pair['centre_distance_pixels'] == .001
    assert first_pair['objective_relative_difference'] == 1e-6
    assert first_pair['centre_agreement'] is True
    assert first_pair['objective_agreement'] is True
    cases[1] = _declared_case((.001001, 0.), 1.000001e-6)
    first_pair = driver._compare_endpoints(cases)[0]
    assert first_pair['centre_agreement'] is False
    assert first_pair['objective_agreement'] is False


def test_equivalent_objective_and_different_centres_remain_distinct(driver):
    cases = [_declared_case() for _ in STARTS]
    cases[0]['centre_native_pixels'] = [.02, 0.]
    pairs = driver._compare_endpoints(cases)
    selected = _pairs_with_first(pairs)
    assert len(selected) == 4
    assert all(p['centre_agreement'] is False and p['objective_agreement'] is True for p in selected)
    assert all(p['category'] == 'equivalent_objective_different_centres' for p in selected)


def test_equivalent_centres_and_different_objective_remain_distinct(driver):
    cases = [_declared_case() for _ in STARTS]
    cases[0]['weighted_rss'] = 2.
    selected = _pairs_with_first(driver._compare_endpoints(cases))
    assert len(selected) == 4
    assert all(p['centre_agreement'] is True and p['objective_agreement'] is False for p in selected)
    assert all(p['category'] == 'centre_equivalent_objective_disagreement' for p in selected)


def test_converged_scientific_refusals_remain_comparable_without_readmission(driver):
    cases = [_declared_case(accepted=False) for _ in STARTS]
    pairs = driver._compare_endpoints(cases)
    assert len(pairs) == 10
    assert all(p['centre_agreement'] is True and p['objective_agreement'] is True for p in pairs)
    assert all(case['accepted'] is False and case['status'] == 'refused' for case in cases)


def test_active_bounds_and_nonconvergence_limit_inference_but_keep_pairs(driver):
    cases = [_declared_case() for _ in STARTS]
    cases[0]['nonlinear_active_bounds'][0] = 1
    cases[1]['nonlinear_success'] = False
    pairs = driver._compare_endpoints(cases)
    assert len(pairs) == 10
    assert len([p for p in pairs if p['active_bounds_present']]) == 4
    assert len([p for p in pairs if p['convergence_left'] is False or p['convergence_right'] is False]) == 4
    assert all(p['interpretation_limited'] for p in pairs
               if p['active_bounds_present'] or p['convergence_left'] is False or p['convergence_right'] is False)
    cases[0]['nonlinear_success'] = False
    repeated = driver._compare_endpoints(cases)
    assert sum(p['category'] == 'both_failed' for p in repeated) == 1
    assert sum(p['category'] == 'start_dependent_failure' for p in repeated) == 6


def test_missing_endpoint_fields_are_not_zero_or_silently_dropped(driver):
    cases = [_declared_case() for _ in STARTS]
    cases[0].pop('weighted_rss')
    cases[1]['centre_native_pixels'] = None
    pairs = driver._compare_endpoints(cases)
    assert len(pairs) == 10
    assert pairs[0]['centre_distance_pixels'] is None
    assert pairs[0]['objective_relative_difference'] is None
    assert pairs[0]['centre_agreement'] is None
    assert pairs[0]['objective_agreement'] is None
    assert pairs[0]['interpretation_limited'] is True


def test_comparator_rejects_missing_or_extra_starts_and_invalid_present_values(driver):
    for count in (4, 6):
        with pytest.raises((ValueError, TypeError)):
            driver._compare_endpoints([_declared_case() for _ in range(count)])
    for field, value in [('weighted_rss', True), ('weighted_rss', -1.),
                         ('weighted_rss', float('inf')), ('centre_native_pixels', ['0', 0.]),
                         ('linear_active_bounds', []), ('nonlinear_active_bounds', [0] * 4)]:
        cases = [_declared_case() for _ in STARTS]
        cases[0][field] = value
        with pytest.raises((ValueError, TypeError)):
            driver._compare_endpoints(cases)


def _npy_fixture(workspace, array, *, pickle=False):
    """FR : Écrire un témoin de format, sans image du banc réservé.
    EN: Write a format fixture rather than any reserved-bank image.
    A constant plane tests IO only; no source position is recovered from it.
    """
    bank = workspace / 'local' / ('format-' + uuid.uuid4().hex)
    (bank / 'images').mkdir(parents=True)
    path = bank / 'images/c0-r0.npy'
    with path.open('wb') as stream:
        np.save(stream, array, allow_pickle=pickle)
    row = dict(image_id='c0-r0', condition=0, realisation=0,
               guide={'x': 40., 'y': 40.}, path='images/c0-r0.npy', sha256=_sha(path))
    return bank, path, row


def test_selected_npy_reads_only_named_plane_without_pickle_or_memmap(driver, workspace, monkeypatch):
    image = np.full((81, 81), 9123., dtype=np.float64)
    image[13, 27] = 9124.5
    bank, path, row = _npy_fixture(workspace, image)
    original = np.load
    calls = []

    def guarded(*args, **kwargs):
        assert kwargs.get('allow_pickle') is False
        assert kwargs.get('mmap_mode') is None
        calls.append(True)
        return original(*args, **kwargs)

    monkeypatch.setattr(np, 'load', guarded)
    result = driver._read_image(bank, row)
    assert np.array_equal(result, image)
    assert calls
    assert _sha(path) == row['sha256']


@pytest.mark.parametrize('fault', ['object', 'float32', 'shape', 'nonfinite', 'truncated'])
def test_npy_invalid_content_is_rejected_without_fitting(driver, workspace, monkeypatch, fault):
    image = np.full((81, 81), 9123., dtype=np.float64)
    if fault == 'object':
        image = np.full((81, 81), 'forbidden-object', dtype=object)
    elif fault == 'float32':
        image = image.astype('float32')
    elif fault == 'shape':
        image = image[:79]
    elif fault == 'nonfinite':
        image[11, 19] = np.nan
    bank, path, row = _npy_fixture(workspace, image, pickle=fault == 'object')
    if fault == 'truncated':
        path.write_bytes(path.read_bytes()[:-8])
        row['sha256'] = _sha(path)

    def no_fit(*args, **kwargs):
        raise AssertionError('A malformed input must not load a fitting engine')

    monkeypatch.setattr(driver, '_engines', no_fit)
    with pytest.raises((ValueError, OSError)):
        driver._read_image(bank, row)


def test_npy_unlisted_path_is_rejected_before_open(driver, workspace, monkeypatch):
    image = np.full((81, 81), 9123., dtype=np.float64)
    bank, _, row = _npy_fixture(workspace, image)
    bait = bank / 'unlisted.npy'
    with bait.open('wb') as stream:
        np.save(stream, image, allow_pickle=False)
    row.update(path='unlisted.npy', sha256=_sha(bait))
    original = Path.open

    def guarded(path, *args, **kwargs):
        assert path != bait, 'An unlisted image path was opened'
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', guarded)
    with pytest.raises(ValueError):
        driver._read_image(bank, row)


def test_huge_declared_npy_shape_is_rejected_before_numpy_load(driver, workspace, monkeypatch):
    bank, path, row = _npy_fixture(workspace, np.full((81, 81), 9123., dtype=np.float64))
    # FR : Le petit en-tête prétend une taille énorme ; aucune allocation associée.
    # EN: A small header claims a huge shape; no matching array is allocated.
    with path.open('wb') as stream:
        np.lib.format.write_array_header_1_0(stream, {
            'descr': '<f8', 'fortran_order': False, 'shape': (10**12, 10**12)})
    row['sha256'] = _sha(path)

    def forbidden_load(*args, **kwargs):
        raise AssertionError('np.load was reached before rejecting the impossible header')

    monkeypatch.setattr(np, 'load', forbidden_load)
    with pytest.raises(ValueError):
        driver._read_image(bank, row)


def _io_bank(workspace, selected_condition=1):
    """FR : Déclarer les métadonnées, avec neuf plans constants hors réserve.
    EN: Declare metadata with nine constant, non-reserved image planes.
    Only metadata follows fixed IDs; no reserved Gaussian or noise is generated.
    Unselected files and truth are absent, so accidental reads cannot pass.
    """
    bank = workspace / 'local' / ('io-bank-' + uuid.uuid4().hex)
    (bank / 'images').mkdir(parents=True)
    profile = dict(unit_fixture='offbank-bookkeeping-only', sources={
        'examples/guided_stellar_prf_by_parity.py': D7_SHA,
        'examples/pixel_integrated_prf.py': PRF_SHA})
    rows = []
    for condition in range(8):
        for realisation in (*range(8), 'noiseless'):
            image_id = f'c{condition}-' + ('noiseless' if realisation == 'noiseless' else f'r{realisation}')
            row = dict(image_id=image_id, condition=condition, realisation=realisation,
                       path='images/' + image_id + '.npy',
                       guide={'x': 40 if condition < 4 else 41, 'y': 41 if condition < 4 else 40},
                       sha256='a' * 64)
            if condition == selected_condition:
                plane = np.full((81, 81), 9123. + len(rows), dtype=np.float64)
                with (bank / row['path']).open('wb') as stream:
                    np.save(stream, plane, allow_pickle=False)
                row['sha256'] = _sha(bank / row['path'])
            rows.append(row)
    document = dict(schema='gar-stellar-start-bank-1', complete=True, products_valid=True,
                    exit_code=0, blind_study=False, source_profile=profile,
                    images=rows, truth_sha256='b' * 64)
    _save(bank / 'manifest.json', document)
    return bank, document, profile


def _install_io_doubles(driver, monkeypatch, profile, *, fail_after=None):
    """FR : Doubler le calcul seulement pour vérifier le registre et les portes.
    EN: Double computation only to check ledger and access gates.
    These deliberately declared endpoints prove no fitting or recovery behaviour.
    """
    calls = []

    def direct(*args, **kwargs):
        return _declared_case((35., 36.))

    engine = SimpleNamespace(PARAMETERS={'unit_fixture': 'not-a-production-engine'}, _fit_case=direct,
                             _position=object(), _cutout=object(), _background=object(),
                             _empty_case=object(), _full_covariance=object(), prf=object())

    def context(parent, image, guide):
        yy, xx = np.indices(image.shape)
        return (image, xx.astype(float), yy.astype(float), 2 * (yy % 2) + xx % 2,
                np.zeros(image.shape, dtype=bool), np.array([guide['x'], guide['y']], dtype=float),
                [{'noise_proxy_adu': 8., 'median_adu': 9123.} for _ in range(4)])

    def clone(parent, offset):
        start_id = STARTS.index(tuple(offset))

        def declared(*args, **kwargs):
            if fail_after is not None and len(calls) >= fail_after:
                raise RuntimeError('declared_interruption_after_three_cases')
            calls.append(start_id)
            return _declared_case((35. + .002 * start_id, 36.))

        proof = dict(ast_restored_identical=True, zero_ast_identical=start_id == 0,
                     only_initial_centre_changed=True, start_offset_pixels=list(offset))
        return declared, proof

    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(profile))
    monkeypatch.setattr(driver, '_numeric_environment', lambda: {'unit_fixture': True})
    monkeypatch.setattr(driver, '_engines', lambda: engine)
    monkeypatch.setattr(driver, '_context', context)
    monkeypatch.setattr(driver, '_clone_fit_case', clone)
    return engine, calls


def test_prediction_keeps_180_states_and_never_opens_or_hashes_truth(driver, workspace, monkeypatch):
    bank, manifest, profile = _io_bank(workspace)
    _, calls = _install_io_doubles(driver, monkeypatch, profile)
    truth = bank / 'truth.json'
    original_open = Path.open
    parent = driver._parent()
    original_sha = parent._sha

    def guarded_open(path, *args, **kwargs):
        assert path != truth, 'Prediction opened its answer file'
        return original_open(path, *args, **kwargs)

    def guarded_sha(path):
        assert Path(path) != truth, 'Prediction hashed its answer file'
        return original_sha(path)

    monkeypatch.setattr(Path, 'open', guarded_open)
    monkeypatch.setattr(parent, '_sha', guarded_sha)
    output = workspace / 'local' / 'prediction'
    result = driver.predict(bank, condition=1, output=output)
    assert len(calls) == len(result['rows']) == 180
    assert calls == list(range(5)) * 36
    assert result['counts'] == dict(clone_fits=180, direct_parent_controls=0)
    assert result['truth_opened'] is result['truth_hashed'] is False
    assert result['best_start_selected'] is result['mean_centre_computed'] is False
    assert result['historical_decisions_changed'] is False
    assert len({(r['image_id'], r['group_id'], r['start_id']) for r in result['rows']}) == 180
    assert result['complete'] is True
    assert (output / 'prediction-seal.json').is_file()
    assert not truth.exists()


def test_prediction_interruption_retains_progress_and_explicit_incomplete_reason(driver, workspace, monkeypatch):
    bank, _, profile = _io_bank(workspace)
    _install_io_doubles(driver, monkeypatch, profile, fail_after=3)
    output = workspace / 'local' / 'interrupted'
    with pytest.raises(RuntimeError, match='declared_interruption'):
        driver.predict(bank, condition=1, output=output)
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['complete'] is False
    assert failure['products_valid'] is False
    assert failure['exit_code'] == 2
    assert 'declared_interruption_after_three_cases' in failure['error']
    progress = [json.loads(line) for line in (output / 'progress.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(progress) == 3
    assert [row['start_id'] for row in progress] == [0, 1, 2]
    assert failure['completed_clone_fits'] == 3
    assert len(failure['unprocessed_cases']) == 177
    assert all(row['reason'] for row in failure['unprocessed_cases'])
    assert failure['unprocessed_direct_controls'] == []
    assert not (output / 'prediction-seal.json').exists()
    assert not (output / 'predictions.json').exists()


def test_direct_controls_reuse_stored_zero_starts_without_extra_clone_calls(driver, workspace, monkeypatch):
    bank, _, profile = _io_bank(workspace, selected_condition=0)
    engine, clone_calls = _install_io_doubles(driver, monkeypatch, profile)
    direct = engine._fit_case
    direct_calls = []

    def counted(*args, **kwargs):
        direct_calls.append(kwargs['group'])
        return direct(*args, **kwargs)

    engine._fit_case = counted
    result = driver.predict(bank, condition=0, output=workspace / 'local' / 'direct-controls')
    assert len(clone_calls) == 180
    assert direct_calls == list(range(4)) * 2
    assert len(result['direct_controls']) == 8
    assert all(control['matches_zero_clone'] is True for control in result['direct_controls'])


def test_direct_control_mismatch_retains_failure_and_blocks_seal(driver, workspace, monkeypatch):
    bank, _, profile = _io_bank(workspace, selected_condition=0)
    engine, clone_calls = _install_io_doubles(driver, monkeypatch, profile)
    engine._fit_case = lambda *args, **kwargs: _declared_case((35., 36.), 1.1)
    output = workspace / 'local' / 'failed-direct-control'
    with pytest.raises(ValueError):
        driver.predict(bank, condition=0, output=output)
    assert clone_calls == list(range(5))
    progress = [json.loads(line) for line in (output / 'progress.jsonl').read_text(encoding='utf-8').splitlines()]
    assert len(progress) == 6
    assert progress[-1]['kind'] == 'direct_control'
    assert progress[-1]['matches_zero_clone'] is False
    assert not (output / 'prediction-seal.json').exists()
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['exit_code'] == 2
    assert len(failure['unprocessed_cases']) == 175
    assert len(failure['unprocessed_direct_controls']) == 7
    assert all(row['reason'] for row in failure['unprocessed_direct_controls'])


def test_source_change_prevents_a_completed_prediction(driver, workspace, monkeypatch):
    bank, _, profile = _io_bank(workspace)
    _install_io_doubles(driver, monkeypatch, profile)
    reads = []

    def changing_profile():
        reads.append(True)
        return copy.deepcopy(profile) if len(reads) == 1 else {'changed_source_fixture': True}

    monkeypatch.setattr(driver, '_profile', changing_profile)
    output = workspace / 'local' / 'changed-source'
    with pytest.raises(ValueError):
        driver.predict(bank, condition=1, output=output)
    assert not (output / 'prediction-seal.json').exists()
    failure = json.loads((output / 'failure.json').read_text(encoding='utf-8'))
    assert failure['complete'] is False
    assert failure['exit_code'] == 2


def test_changed_parent_source_pins_prevent_engine_import(driver, monkeypatch):
    assert driver._D7 is None
    for constant in ('D7_SHA', 'PRF_SHA'):
        with monkeypatch.context() as patch:
            patch.setattr(driver, constant, '0' * 64)
            with pytest.raises(ValueError):
                driver._engines()
            assert driver._D7 is None


def _sealed_declared_predictions(workspace):
    """FR : Fabriquer huit registres déclarés, sans images ni ajustements.
    EN: Fabricate eight declared ledgers without images or fitting.
    IDs match the contract; endpoint numbers are independent bookkeeping fixtures.
    """
    bank, manifest, profile = _io_bank(workspace, selected_condition=-1)
    truth = dict(schema='gar-stellar-start-truth-1', known_public_design=True,
                 images=[dict(image_id=row['image_id'], centres_native_pixels={
                     group: [35., 36.] for group in ('parity_00', 'parity_01', 'parity_10', 'parity_11')})
                         for row in manifest['images']])
    _save(bank / 'truth.json', truth)
    manifest['truth_sha256'] = _sha(bank / 'truth.json')
    _save(bank / 'manifest.json', manifest)
    manifest_sha = _sha(bank / 'manifest.json')
    directories = []
    for condition in range(8):
        directory = workspace / 'local' / f'declared-p{condition}'
        directory.mkdir()
        selected = [row for row in manifest['images'] if row['condition'] == condition]
        rows, controls = [], []
        for descriptor in selected:
            for group in ('parity_00', 'parity_01', 'parity_10', 'parity_11'):
                for start_id, offset in enumerate(STARTS):
                    result = _declared_case((35.01, 36.), 2.) if start_id == 4 else _declared_case((35., 36.))
                    rows.append(dict(image_id=descriptor['image_id'], condition=condition,
                                     realisation=descriptor['realisation'], group_id=group,
                                     start_id=start_id, start_offset_pixels=list(offset), result=result))
                if condition in (0, 7) and descriptor['realisation'] in (0, 'noiseless'):
                    controls.append(dict(image_id=descriptor['image_id'], group_id=group,
                                         result=_declared_case((35., 36.)), matches_zero_clone=True))
        document = dict(schema='gar-stellar-start-prediction-1', complete=True, products_valid=True,
            sources_unchanged=True, inputs_unchanged=True, parent_application_unchanged=True,
            exit_code=0, condition=condition, source_profile_before=profile, source_profile_after=profile,
            manifest_sha256=manifest_sha, declared_truth_sha256=manifest['truth_sha256'],
            truth_opened=False, truth_hashed=False, blind_study=False, best_start_selected=False,
            mean_centre_computed=False, historical_decisions_changed=False,
            counts=dict(clone_fits=180, direct_parent_controls=len(controls)),
            clone_proofs=[dict(ast_restored_identical=True, zero_ast_identical=i == 0,
                              only_initial_centre_changed=True, start_offset_pixels=list(offset))
                          for i, offset in enumerate(STARTS)], rows=rows, direct_controls=controls)
        _save(directory / 'predictions.json', document)
        _save(directory / 'prediction-seal.json', dict(
            schema='gar-stellar-start-prediction-seal-1', complete=True, condition=condition,
            image_ids=[row['image_id'] for row in selected], manifest_sha256=manifest_sha,
            predictions_sha256=_sha(directory / 'predictions.json')))
        directories.append(directory)
    return bank, directories, profile


def _truth_gate(driver, bank, profile, monkeypatch):
    """FR : Interdire aussi le hachage des réponses avant les huit validations.
    EN: Also forbid hashing answers before all eight successful validations.
    """
    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(profile))
    verified = []
    original_prediction = driver._prediction
    parent = driver._parent()
    original_open, original_sha = Path.open, parent._sha
    truth = bank / 'truth.json'

    def checked_prediction(*args, **kwargs):
        result = original_prediction(*args, **kwargs)
        verified.append(args[3])
        return result

    def checked_open(path, *args, **kwargs):
        if path == truth:
            assert verified == list(range(8)), 'Truth opened before eight valid seals'
        return original_open(path, *args, **kwargs)

    def checked_sha(path):
        if Path(path) == truth:
            assert verified == list(range(8)), 'Truth hashed before eight valid seals'
        return original_sha(path)

    monkeypatch.setattr(driver, '_prediction', checked_prediction)
    monkeypatch.setattr(Path, 'open', checked_open)
    monkeypatch.setattr(parent, '_sha', checked_sha)
    return verified


def test_comparison_validates_all_eight_seals_before_truth_and_keeps_all_pairs(driver, workspace, monkeypatch):
    bank, predictions, profile = _sealed_declared_predictions(workspace)
    verified = _truth_gate(driver, bank, profile, monkeypatch)
    original_import = builtins.__import__

    def no_numerical_import(name, *args, **kwargs):
        assert name.split('.')[0] not in ('numpy', 'scipy', 'astropy', 'photutils', 'PIL')
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, '__import__', no_numerical_import)
    result = driver.compare(bank, predictions=predictions, output=workspace / 'local' / 'comparison')
    assert verified == list(range(8))
    assert result['complete'] is True
    assert result['truth_opened_after_eight_verified_seals'] is True
    assert result['counts']['clone_fits'] == 1440
    assert result['counts']['direct_parent_controls'] == 16
    assert result['counts']['problems'] == 288
    assert result['counts']['pairs'] == 2880
    assert result['counts']['pair_categories'] == dict(
        agreement=1728, centre_and_objective_disagreement=1152,
        equivalent_objective_different_centres=0, centre_equivalent_objective_disagreement=0,
        start_dependent_failure=0, both_failed=0, missing_fields=0)
    assert result['best_start_selected'] is result['mean_centre_computed'] is False
    assert result['historical_decisions_changed'] is result['instrumental_precision_qualified'] is False
    assert all(len(problem['truth_distances_pixels']) == 5 for problem in result['problems'])


@pytest.mark.parametrize('fault', ['last_seal', 'failed_batch', 'missing_case'])
def test_incomplete_or_failed_batch_never_allows_truth_access(driver, workspace, monkeypatch, fault):
    bank, predictions, profile = _sealed_declared_predictions(workspace)
    last = predictions[-1]
    if fault == 'last_seal':
        seal = json.loads((last / 'prediction-seal.json').read_text(encoding='utf-8'))
        seal['predictions_sha256'] = '0' * 64
        _save(last / 'prediction-seal.json', seal)
    elif fault == 'failed_batch':
        _save(last / 'failure.json', dict(complete=False, products_valid=False, exit_code=2,
                                         error='declared-late-failure'))
        assert (last / 'predictions.json').exists() and (last / 'prediction-seal.json').exists()
    else:
        document = json.loads((last / 'predictions.json').read_text(encoding='utf-8'))
        document['rows'].pop()
        _save(last / 'predictions.json', document)
        seal = json.loads((last / 'prediction-seal.json').read_text(encoding='utf-8'))
        seal['predictions_sha256'] = _sha(last / 'predictions.json')
        _save(last / 'prediction-seal.json', seal)
    verified = _truth_gate(driver, bank, profile, monkeypatch)
    with pytest.raises((ValueError, OSError)):
        driver.compare(bank, predictions=predictions, output=workspace / 'local' / 'rejected-comparison')
    assert verified == list(range(7))
