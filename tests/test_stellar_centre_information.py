# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester le centre fixé avec des fixtures distinctes des quatre bases H14.
EN: Test fixed-centre profiling on fixtures distinct from the four H14 bases.

No reserved NPY, generator truth, real image or FITS is opened. Declared IO
ledgers check gates and accounting; they make no pixel-recovery claim.
"""

import builtins
import copy
import hashlib
import importlib.util
import io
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
SCRIPT = ROOT / 'examples/profile_stellar_centre_information.py'
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT / 'local/s2d16-control/tests')))
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
GRID = (-.5, -.25, 0., .25, .5)


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _save(path, document):
    Path(path).write_text(json.dumps(document, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base = PRIVATE / uuid.uuid4().hex
    (base / 'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(base))
    for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
        monkeypatch.setenv(name, '1')

    def forbidden(*args, **kwargs):
        raise AssertionError('No network in synthetic centre-information tests')

    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.setattr(socket, 'getaddrinfo', forbidden)
    originals = builtins.open, io.open

    def local_data_only(original):
        def guarded(path, *args, **kwargs):
            if not isinstance(path, int):
                target = Path(os.path.abspath(os.fsdecode(path)))
                assert target.name != 'truth.json', 'Generator truth access is forbidden in these tests'
                if target.suffix.lower() in ('.npy', '.fit', '.fits', '.fts'):
                    assert base.absolute() in target.parents, 'Data outside this new synthetic fixture is forbidden'
            return original(path, *args, **kwargs)
        return guarded

    monkeypatch.setattr(builtins, 'open', local_data_only(originals[0]))
    monkeypatch.setattr(io, 'open', local_data_only(originals[1]))
    return base


@pytest.fixture
def driver(workspace):
    spec = importlib.util.spec_from_file_location('_centre_info_' + uuid.uuid4().hex, SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _baseline(*, count=109, objective=200., covariance=None):
    """FR : Baseline déclarée, sans nouvel ajustement libre du centre.
    EN: Declare a baseline without a new free-centre fit.
    A recorded scientific refusal does not erase valid numerical fields.
    """
    return dict(case_id='primary', accepted=False, status='refused',
                refusal_reasons=['weak_valid_pixel_peak_in_parity'],
                centre_native_pixels=[35.27, 37.43], shape={'sigma_x': 2.35, 'sigma_y': 2.35, 'rho': 0.},
                coefficients=[134567., 0., 2., -3.], weighted_rss=objective,
                degrees_of_freedom=count - 9, valid_pixel_count_by_parity={'0': count},
                full_parameter_count=9, full_jacobian_rank=9, normalised_jacobian_condition=3.,
                nonlinear_success=True, nonlinear_active_bounds=[0] * 5,
                linear_active_bounds=[0.] * 4, conditional_covariance=True,
                formal_centre_covariance_pixels2=copy.deepcopy(
                    [[4., 0.], [0., 9.]] if covariance is None else covariance))


def test_gauss_newton_uses_n_minus_nine_and_residual_inflation(driver):
    baseline = _baseline(count=109, objective=200.)
    prediction = driver._quadratic(baseline, (.5, .25))
    assert prediction['available'] is True
    assert prediction['historical_degrees_of_freedom'] == 100
    assert prediction['I'] == 2.
    assert prediction['predicted_delta_Q'] == pytest.approx(2. * (.25 / 4. + .0625 / 9.), abs=1e-15)
    assert baseline['accepted'] is False
    baseline['weighted_rss'] = 25.
    prediction = driver._quadratic(baseline, (.5, .25))
    assert prediction['I'] == 1.
    assert prediction['predicted_delta_Q'] == pytest.approx(.25 / 4. + .0625 / 9., abs=1e-15)


@pytest.mark.parametrize('covariance', [None, [[1., 1.], [1., 1.]],
                                      [[1., 2.], [2., 1.]], [[-1., 0.], [0., 1.]],
                                      [[1., .1], [.2, 1.]]])
def test_invalid_or_absent_centre_covariance_makes_prediction_unknown(driver, covariance):
    baseline = _baseline()
    baseline['formal_centre_covariance_pixels2'] = covariance
    result = driver._quadratic(baseline, (.25, 0.))
    assert result['available'] is False
    assert result['predicted_delta_Q'] is None
    assert result['reason']


def test_coupled_and_uncoupled_quadratics_have_distinct_profile_information(driver):
    coupled = _baseline(count=10, objective=1., covariance=[[101., 0.], [0., 1.]])
    uncoupled = _baseline(count=10, objective=1., covariance=[[1., 0.], [0., 1.]])
    for dx, dy in ((.5, .25), (-.25, .5), (0., 0.)):
        expected_coupled = dx * dx / 101. + dy * dy
        expected_uncoupled = dx * dx + dy * dy
        assert driver._quadratic(coupled, (dx, dy))['predicted_delta_Q'] == pytest.approx(expected_coupled)
        assert driver._quadratic(uncoupled, (dx, dy))['predicted_delta_Q'] == pytest.approx(expected_uncoupled)
        optimum_u = dx / 1.01
        direct_profile = (dx - optimum_u) ** 2 + dy ** 2 + .01 * optimum_u ** 2
        assert direct_profile == pytest.approx(expected_coupled, abs=1e-15)


@pytest.mark.parametrize('fault', ['rank', 'active_bound', 'wrong_dof'])
def test_quadratic_does_not_invent_missing_regular_prerequisites(driver, fault):
    baseline = _baseline(count=109, objective=200.)
    if fault == 'rank': baseline['full_jacobian_rank'] = 8
    elif fault == 'active_bound': baseline['nonlinear_active_bounds'][0] = 1
    else: baseline['degrees_of_freedom'] = 102  # N-7 is not the historical N-9.
    prediction = driver._quadratic(baseline, (.25, 0.))
    assert prediction['available'] is False
    assert prediction['predicted_delta_Q'] is None


def _off_selection_context(engine):
    """FR : Image analytique de test, masque et bruit déclarés hors sélection.
    EN: Analytic test image, mask and scalar proxy outside the selection.
    Global coordinates and group-zero samples are independently enumerated below.
    """
    guide = np.array([35., 37.])
    xx, yy = np.meshgrid(np.arange(11, 60, dtype=float), np.arange(13, 62, dtype=float))
    centre = (35.27, 37.43)
    width, flux, background = 2.35, 134567., 6123.

    def pixel_axis(values, origin):
        return np.array([.5 * (math.erf((v + .5 - origin) / (width * math.sqrt(2.)))
                              - math.erf((v - .5 - origin) / (width * math.sqrt(2.)))) for v in values])

    px, py = pixel_axis(xx[0], centre[0]), pixel_axis(yy[:, 0], centre[1])
    image = background + flux * np.outer(py, px) + 2. * (xx - guide[0]) - 3. * (yy - guide[1])
    parity = 2 * (yy.astype(int) % 2) + xx.astype(int) % 2
    invalid = np.zeros(image.shape, dtype=bool)
    invalid[23, 23] = True
    backgrounds = [{'median_adu': background, 'noise_proxy_adu': float(7 + 2 * q)} for q in range(4)]
    context = (image, xx, yy, parity, invalid, guide, backgrounds)
    selected = [(r, c) for r in range(49) for c in range(49)
                if (xx[r, c] - guide[0]) ** 2 + (yy[r, c] - guide[1]) ** 2 <= 144.
                and not invalid[r, c] and int(parity[r, c]) == 0]
    baseline = _baseline(count=len(selected), objective=0.)
    return context, baseline, selected


def test_fixed_centre_solver_preserves_mask_weights_columns_and_baseline_starts(driver):
    parent = driver._h14()._engines()
    engine = SimpleNamespace(**parent.__dict__)
    context, baseline, selected = _off_selection_context(engine)
    before_context = [array.tobytes() for array in context[:6]]
    before_baseline = copy.deepcopy(baseline)
    before_parameters = copy.deepcopy(parent.PARAMETERS)
    calls, evaluations, linears = [], [], []
    original_kernel, original_linear = parent.prf.evaluate_prf, parent.lsq_linear

    def kernel(x, y, **kwargs):
        evaluations.append((x.copy(), y.copy(), copy.deepcopy(kwargs)))
        return original_kernel(x, y, **kwargs)

    def linear(matrix, target, **kwargs):
        linears.append((matrix.copy(), target.copy(), copy.deepcopy(kwargs)))
        return original_linear(matrix, target, **kwargs)

    def solve(residual, initial, **kwargs):
        calls.append((initial.copy(), copy.deepcopy(kwargs)))
        residual(initial)
        final = initial + np.array([.08, -.06, .03])
        residual(final)
        residual(final + np.array([.02, 0., 0.]))  # A stale Jacobian cache must not survive.
        return SimpleNamespace(x=final, success=True, active_mask=np.zeros(3, dtype=int), nfev=2)

    engine.prf = SimpleNamespace(evaluate_prf=kernel)
    engine.lsq_linear = linear
    engine.least_squares = solve
    for delta in ((.25, 0.), (-.25, 0.)):
        evaluations.clear()
        result = driver._fit_profile_cell(engine, context, baseline, delta, group=0)
        held = np.asarray(baseline['centre_native_pixels']) + delta
        assert result['held_centre_native_pixels'] == pytest.approx(held)
        assert evaluations[-1][2]['x_0'] == held[0] and evaluations[-1][2]['y_0'] == held[1]
        assert all(v[2]['x_0'] == held[0] and v[2]['y_0'] == held[1] for v in evaluations
                   if v[2].get('x_0') != baseline['centre_native_pixels'][0]
                   or v[2].get('y_0') != baseline['centre_native_pixels'][1])
        assert len(calls[-1][0]) == 3
        assert np.array_equal(calls[-1][0], [math.log(2.35), math.log(2.35), 0.])
        assert np.array_equal(calls[-1][1]['bounds'][0], [math.log(.5), math.log(.5), -.8])
        assert np.array_equal(calls[-1][1]['bounds'][1], [math.log(4.), math.log(4.), .8])
        assert calls[-1][1]['jac'] == '3-point'
        assert calls[-1][1]['diff_step'] == 1e-4
        assert calls[-1][1]['x_scale'] == 'jac'
        assert calls[-1][1]['loss'] == 'linear'
        assert calls[-1][1]['max_nfev'] == 300
        expected_shape = [math.exp(calls[-1][0][0] + .08), math.exp(calls[-1][0][1] - .06), .03]
        assert [result['final_shape'][n] for n in ('sigma_x', 'sigma_y', 'rho')] == pytest.approx(expected_shape)
        assert result['historical_degrees_of_freedom'] == len(selected) - 9
        assert result['baseline_coefficients'] == before_baseline['coefficients']
        assert evaluations[-1][2]['sigma_x'] == pytest.approx(expected_shape[0])
        assert evaluations[-1][2]['sigma_y'] == pytest.approx(expected_shape[1])
        last_kernel = original_kernel(evaluations[-1][0], evaluations[-1][1], **evaluations[-1][2])
        design = np.column_stack([last_kernel, np.ones(len(selected)),
                                  evaluations[-1][0] - 35., evaluations[-1][1] - 37.])
        data = np.array([context[0][r, c] for r, c in selected])
        residual = (design @ np.asarray(result['final_coefficients']) + 6123. - data) / 7.
        assert result['Q_final'] == pytest.approx(float(residual @ residual), rel=1e-12, abs=1e-12)
    expected_x = np.array([context[1][r, c] for r, c in selected])
    expected_y = np.array([context[2][r, c] for r, c in selected])
    expected_data = np.array([context[0][r, c] for r, c in selected])
    for x, y, _ in evaluations:
        np.testing.assert_array_equal(x, expected_x)
        np.testing.assert_array_equal(y, expected_y)
    for matrix, target, settings in linears:
        assert matrix.shape == (len(selected), 4)
        np.testing.assert_allclose(target, (expected_data - 6123.) / 7., rtol=0, atol=1e-12)
        for column, expected in zip((1, 2, 3), (np.ones(len(selected)), expected_x - 35., expected_y - 37.)):
            np.testing.assert_allclose(matrix[:, column], expected / np.linalg.norm(expected), rtol=1e-14, atol=1e-14)
        assert settings['method'] == 'bvls' and settings['lsq_solver'] == 'exact'
        assert settings['tol'] == 1e-10 and settings['max_iter'] == 100
    assert np.array_equal(calls[0][0], calls[1][0])
    assert baseline == before_baseline
    assert [array.tobytes() for array in context[:6]] == before_context
    assert parent.PARAMETERS == before_parameters
    assert parent.least_squares is not solve and parent.lsq_linear is not linear


def test_actual_off_selection_zero_reconstructs_saved_analytic_model(driver):
    engine = driver._h14()._engines()
    context, baseline, selected = _off_selection_context(engine)
    before = copy.deepcopy(baseline)
    reconstructed = driver._baseline_reconstruction(engine, context, baseline, group=0)
    assert reconstructed <= 1e-6
    result = driver._fit_profile_cell(engine, context, baseline, (0., 0.), group=0)
    assert result['status'] == 'computed'
    assert result['nonlinear_success'] is True
    assert result['Q_final'] <= 1e-6
    assert result['held_centre_native_pixels'] == baseline['centre_native_pixels']
    assert result['valid_pixel_count'] == len(selected)
    assert result['historical_degrees_of_freedom'] == len(selected) - 9
    assert baseline == before


def test_objective_worsening_is_retained_as_failed_with_final_values(driver):
    parent = driver._h14()._engines()
    engine = SimpleNamespace(**parent.__dict__)
    context, baseline, _ = _off_selection_context(engine)

    def worsening(residual, initial, **kwargs):
        residual(initial)
        final = np.array([math.log(3.8), math.log(3.8), .6])
        residual(final)
        return SimpleNamespace(x=final, success=True, active_mask=np.zeros(3, dtype=int), nfev=2)

    engine.least_squares = worsening
    result = driver._fit_profile_cell(engine, context, baseline, (0., 0.), group=0)
    assert result['status'] == 'failed'
    assert result['reason'] == 'objective_increased_from_initial_projection'
    assert result['Q_final'] > result['Q_initial_projection']
    assert result['final_coefficients'] is not None
    assert result['final_shape']['sigma_x'] == pytest.approx(3.8)


@pytest.mark.parametrize('reference,profiled,accepted', [(0., 1e-6, True), (1e-6, 0., True),
                                                       (.001, 0., False), (1., 2., False)])
def test_zero_gate_is_two_sided_with_exact_boundary_included(driver, reference, profiled, accepted):
    assert driver._gate(reference, profiled) is accepted


def test_out_of_bounds_cell_is_retained_without_clipping_or_solver_call(driver):
    parent = driver._h14()._engines()
    engine = SimpleNamespace(**parent.__dict__)
    context, baseline, _ = _off_selection_context(engine)
    baseline['centre_native_pixels'] = [float(context[5][0] + 5.9), float(context[5][1])]

    def forbidden(*args, **kwargs):
        raise AssertionError('Out-of-bounds cell must not evaluate a model or solver')

    engine.prf = SimpleNamespace(evaluate_prf=forbidden)
    engine.least_squares = engine.lsq_linear = forbidden
    result = driver._fit_profile_cell(engine, context, baseline, (.5, 0.), group=0)
    assert result['status'] == 'not_executable'
    assert result['held_centre_native_pixels'][0] == pytest.approx(context[5][0] + 6.4)
    assert result['reason']


def _io_history(driver, workspace, monkeypatch, *, huge_header=False):
    """FR : Métadonnées H14 déclarées et quatre plans constants hors sélection.
    EN: Declare H14 metadata and four constant planes outside the selection.
    Fixed IDs are schema labels only. No H14 Gaussian, reserved noise or truth is used.
    """
    root = workspace / 'local' / ('history-' + uuid.uuid4().hex)
    bank = root / 'bank'
    (bank / 'images').mkdir(parents=True)
    h14_profile = {'unit_fixture': 'declared-offselection-history'}
    current = {'unit_fixture': 'declared-IO-only', 'h14_profile': h14_profile}
    selected_ids = ('c0-r0', 'c0-noiseless', 'c7-r0', 'c7-noiseless')
    descriptors = []
    for condition in range(8):
        for realisation in (*range(8), 'noiseless'):
            image_id = f'c{condition}-' + ('noiseless' if realisation == 'noiseless' else f'r{realisation}')
            row = dict(image_id=image_id, condition=condition, realisation=realisation,
                       path='images/' + image_id + '.npy', sha256='a' * 64,
                       guide={'x': 40 if condition < 4 else 41, 'y': 41 if condition < 4 else 40})
            if image_id in selected_ids:
                path = bank / row['path']
                with path.open('wb') as stream:
                    if huge_header and image_id == 'c0-r0':
                        np.lib.format.write_array_header_1_0(stream, {
                            'descr': '<f8', 'fortran_order': False, 'shape': (10**12, 10**12)})
                    else:
                        np.save(stream, np.full((81, 81), 9147. + selected_ids.index(image_id)), allow_pickle=False)
                row['sha256'] = _sha(path)
            descriptors.append(row)
    manifest = dict(schema='gar-stellar-start-bank-1', complete=True, products_valid=True, exit_code=0,
                    blind_study=False, source_profile=h14_profile, images=descriptors, truth_sha256='b' * 64)
    _save(bank / 'manifest.json', manifest)
    manifest_sha = _sha(bank / 'manifest.json')
    directories = []
    starts = ((0., 0.), (-1., 0.), (1., 0.), (0., -1.), (0., 1.))
    for condition in (0, 7):
        directory = root / ('p' + str(condition))
        directory.mkdir()
        chosen = [d for d in descriptors if d['condition'] == condition]
        rows, controls = [], []
        for descriptor in chosen:
            for q, group in enumerate(GROUPS):
                case = _baseline(objective=20.)
                case['valid_pixel_count_by_parity'] = {str(q): 109}
                case['centre_native_pixels'] = [descriptor['guide']['x'] + .17 + .03 * q,
                                                descriptor['guide']['y'] - .23 + .01 * q]
                for start_id, offset in enumerate(starts):
                    rows.append(dict(image_id=descriptor['image_id'], condition=condition,
                        realisation=descriptor['realisation'], group_id=group, start_id=start_id,
                        start_offset_pixels=list(offset), result=copy.deepcopy(case)))
                if descriptor['realisation'] in (0, 'noiseless'):
                    controls.append(dict(image_id=descriptor['image_id'], group_id=group,
                                         result=copy.deepcopy(case), matches_zero_clone=True))
        prediction = dict(schema='gar-stellar-start-prediction-1', complete=True, products_valid=True,
            sources_unchanged=True, inputs_unchanged=True, parent_application_unchanged=True,
            exit_code=0, condition=condition, source_profile_before=h14_profile,
            source_profile_after=h14_profile, manifest_sha256=manifest_sha,
            declared_truth_sha256=manifest['truth_sha256'], truth_opened=False, truth_hashed=False,
            blind_study=False, best_start_selected=False, mean_centre_computed=False,
            historical_decisions_changed=False, counts={'clone_fits': 180, 'direct_parent_controls': 8},
            clone_proofs=[dict(ast_restored_identical=True, zero_ast_identical=i == 0,
                              only_initial_centre_changed=True, start_offset_pixels=list(offset))
                          for i, offset in enumerate(starts)], rows=rows, direct_controls=controls)
        _save(directory / 'predictions.json', prediction)
        _save(directory / 'prediction-seal.json', dict(schema='gar-stellar-start-prediction-seal-1',
            complete=True, condition=condition, image_ids=[d['image_id'] for d in chosen],
            manifest_sha256=manifest_sha, predictions_sha256=_sha(directory / 'predictions.json')))
        directories.append(directory)
    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(current))
    original_open = Path.open
    original_sha = driver._h14()._parent()._sha

    def guard_open(path, *args, **kwargs):
        assert path.name != 'truth.json', 'The generator truth must never be opened'
        return original_open(path, *args, **kwargs)

    def guard_sha(path):
        assert Path(path).name != 'truth.json', 'The generator truth must never be hashed'
        return original_sha(path)

    monkeypatch.setattr(Path, 'open', guard_open)
    monkeypatch.setattr(driver._h14()._parent(), '_sha', guard_sha)
    return SimpleNamespace(root=root, bank=bank, predictions=directories, profile=current, selected_ids=selected_ids)


def _prepare_io(driver, fixture):
    out = fixture.root / 'prepared'
    plan = driver.prepare(fixture.bank, predictions=fixture.predictions, output=out)
    return plan, out / 'plan.json'


def _declared_cell(driver, context, baseline, delta, *, group):
    """FR : Cellule de registre déclarée, sans prétendre ajuster des pixels.
    EN: Declare a ledger cell without pretending to fit pixels.
    Signed decreases deliberately test preservation rather than clipping.
    """
    q0 = baseline['weighted_rss']
    zero = tuple(delta) == (0., 0.)
    final = q0 if zero else q0 + delta[0] + 2. * delta[1]
    return dict(delta_pixels=list(delta), held_centre_native_pixels=[
        baseline['centre_native_pixels'][i] + delta[i] for i in range(2)],
        status='computed', reason=None,
        initial_nuisance=[math.log(baseline['shape']['sigma_x']), math.log(baseline['shape']['sigma_y']),
                          float(baseline['shape']['rho'])],
        baseline_coefficients=copy.deepcopy(baseline['coefficients']),
        Q_fixed_nuisance=q0 if zero else q0 + abs(delta[0]) + abs(delta[1]) + 3.,
        Q_initial_projection=q0 if zero else q0 + abs(delta[0]) + abs(delta[1]) + 2.,
        Q_final=final, delta_Q=final - q0, final_coefficients=copy.deepcopy(baseline['coefficients']),
        final_shape=copy.deepcopy(baseline['shape']), nonlinear_success=True,
        nonlinear_active_bounds=[0] * 3, linear_active_bounds=[0.] * 4,
        nonlinear_nfev=1, residual_calls=2, valid_pixel_count=109,
        historical_degrees_of_freedom=100, nuisance_parameter_count=7, fixed_centre_parameter_count=2,
        centre_on_original_bound=False, quadratic=driver._cell_quadratic(baseline, delta, context[5]),
        global_nuisance_minimum_verified=False)


def _install_io_solver(driver, monkeypatch, *, zero_final=None):
    calls = []
    h14 = driver._h14()
    engine = SimpleNamespace(PARAMETERS={'unit_fixture': True}, _fit_case=object(), _position=object(),
                             _cutout=object(), _background=object(), _empty_case=object(),
                             _full_covariance=object(), prf=object())

    def context(parent, image, guide):
        yy, xx = np.indices(image.shape)
        return (image, xx.astype(float), yy.astype(float), 2 * (yy % 2) + xx % 2,
                np.zeros(image.shape, dtype=bool), np.array([guide['x'], guide['y']], dtype=float),
                [{'median_adu': 9147., 'noise_proxy_adu': 7.} for _ in range(4)])

    def cell(parent, context, baseline, delta, *, group):
        before = copy.deepcopy(baseline)
        calls.append((group, tuple(delta), copy.deepcopy(baseline['shape'])))
        row = _declared_cell(driver, context, baseline, delta, group=group)
        if zero_final is not None and tuple(delta) == (0., 0.):
            row['Q_final'] = zero_final
            row['delta_Q'] = zero_final - baseline['weighted_rss']
        assert baseline == before
        return row

    monkeypatch.setattr(h14, '_engines', lambda: engine)
    monkeypatch.setattr(h14, '_context', context)
    monkeypatch.setattr(h14, '_numeric_environment', lambda: {'unit_fixture': True})
    monkeypatch.setattr(driver, '_baseline_reconstruction', lambda engine, context, baseline, group: baseline['weighted_rss'])
    monkeypatch.setattr(driver, '_fit_profile_cell', cell)
    return calls


def test_prepare_selects_only_fixed_four_zero_results_without_pixels_or_truth(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch)
    original = Path.open

    def no_pixels(path, *args, **kwargs):
        assert path.suffix.lower() != '.npy'
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, 'open', no_pixels)
    plan, _ = _prepare_io(driver, fixture)
    assert [row['descriptor']['image_id'] for row in plan['images']] == list(fixture.selected_ids)
    assert all(len(image['baselines']) == 4 for image in plan['images'])
    assert plan['counts'] == dict(images=4, problems=16, zero_cells=16, nonzero_cells=384, total_cells=400)
    assert plan['pixels_read'] is plan['truth_opened'] is plan['truth_hashed'] is False
    assert len(plan['metadata_pins']) == 5
    assert len(plan['nonzero_order']) == 24 and [0., 0.] not in plan['nonzero_order']


def test_complete_io_pipeline_keeps_all_400_cells_signed_values_and_original_starts(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch)
    plan, plan_path = _prepare_io(driver, fixture)
    calls = _install_io_solver(driver, monkeypatch)
    zero = fixture.root / 'zeros'
    result = driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=zero)
    assert len(result['cells']) == 16
    assert len(calls) == 16 and all(delta == (0., 0.) for _, delta, _ in calls)
    profiles = []
    for index in range(4):
        out = fixture.root / ('profile-' + str(index))
        product = driver.profile(plan_path, expected_plan_sha=_sha(plan_path), zero_path=zero,
                                 image_index=index, output=out)
        assert len(product['cells']) == 96
        profiles.append(out)
    original_import = builtins.__import__

    def no_native_import(name, *args, **kwargs):
        assert name.split('.')[0] not in ('numpy', 'scipy', 'astropy', 'photutils', 'PIL')
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, '__import__', no_native_import)
    compared = driver.compare(plan_path, expected_plan_sha=_sha(plan_path), zero_path=zero,
                              profiles=profiles, output=fixture.root / 'comparison')
    assert len(calls) == 400
    assert all(shape == {'sigma_x': 2.35, 'sigma_y': 2.35, 'rho': 0.} for _, _, shape in calls)
    assert compared['counts']['cells'] == 400
    assert compared['counts']['zero_cells'] == 16
    assert compared['counts']['nonzero_cells'] == 384
    assert compared['counts']['free_centre_fits'] == 0
    assert compared['truth_opened'] is compared['truth_hashed'] is False
    assert compared['best_cell_selected'] is compared['warm_starts_used'] is False
    assert compared['new_covariance_computed'] is compared['historical_decisions_changed'] is False
    cells = [row for problem in compared['problems'] for row in problem['cells']]
    assert len({row['cell_id'] for row in cells}) == 400
    assert any(row['result']['delta_Q'] < 0 for row in cells)


def test_too_good_zero_failure_blocks_and_explains_all_384_nonzero_cells(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch)
    _, plan_path = _prepare_io(driver, fixture)
    calls = _install_io_solver(driver, monkeypatch, zero_final=0.)
    out = fixture.root / 'bad-zeros'
    with pytest.raises(ValueError):
        driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=out)
    assert len(calls) == 1
    failure = json.loads((out / 'failure.json').read_text(encoding='utf-8'))
    assert failure['complete'] is False and failure['exit_code'] == 2
    assert len(failure['blocked_nonzero_cells']) == 384
    assert len({row['cell_id'] for row in failure['blocked_nonzero_cells']}) == 384
    assert all(row['reason'] == 'zero_gate_not_passed' for row in failure['blocked_nonzero_cells'])
    assert len(failure['unprocessed_cells']) == 15
    with pytest.raises(ValueError):
        driver.profile(plan_path, expected_plan_sha=_sha(plan_path), zero_path=out,
                       image_index=0, output=fixture.root / 'must-not-profile')
    assert len(calls) == 1


@pytest.mark.parametrize('fault', ['Q_final', 'baseline_reconstructed_Q', 'centre', 'dof', 'success'])
def test_resealed_false_zero_flags_are_recomputed_before_native_image_access(driver, workspace, monkeypatch, fault):
    fixture = _io_history(driver, workspace, monkeypatch)
    _, plan_path = _prepare_io(driver, fixture)
    _install_io_solver(driver, monkeypatch)
    zero = fixture.root / 'zeros'
    driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=zero)
    product = json.loads((zero / 'zero.json').read_text(encoding='utf-8'))
    row = product['cells'][0]
    if fault == 'Q_final':
        row['result']['Q_final'] = 0.
        row['result']['delta_Q'] = -20.
    elif fault == 'baseline_reconstructed_Q': row['baseline_reconstructed_Q'] = 0.
    elif fault == 'centre': row['result']['held_centre_native_pixels'][0] += .1
    elif fault == 'dof': row['result']['historical_degrees_of_freedom'] = 102
    else: row['result']['nonlinear_success'] = False
    row['baseline_reconstruction_passed'] = row['zero_reproduction_passed'] = True
    _save(zero / 'zero.json', product)
    seal = json.loads((zero / 'zero-seal.json').read_text(encoding='utf-8'))
    seal['product_sha256'] = _sha(zero / 'zero.json')
    _save(zero / 'zero-seal.json', seal)

    def forbidden(*args, **kwargs):
        raise AssertionError('A resealed false zero must fail before engine/image access')

    monkeypatch.setattr(driver._h14(), '_engines', forbidden)
    monkeypatch.setattr(driver._h14(), '_read_image', forbidden)
    with pytest.raises(ValueError):
        driver.profile(plan_path, expected_plan_sha=_sha(plan_path), zero_path=zero,
                       image_index=0, output=fixture.root / 'must-not-profile')


def test_huge_npy_header_stops_before_allocation_and_records_blocked_cells(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch, huge_header=True)
    _, plan_path = _prepare_io(driver, fixture)
    _install_io_solver(driver, monkeypatch)

    def forbidden_load(*args, **kwargs):
        raise AssertionError('np.load cannot allocate an unvalidated huge NPY shape')

    monkeypatch.setattr(np, 'load', forbidden_load)
    out = fixture.root / 'invalid-header-zero'
    with pytest.raises(ValueError):
        driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=out)
    failure = json.loads((out / 'failure.json').read_text(encoding='utf-8'))
    assert failure['completed_cells'] == 0
    assert len(failure['unprocessed_cells']) == 16
    assert len(failure['blocked_nonzero_cells']) == 384


def test_changed_metadata_or_subset_plan_stops_before_pixels(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch)
    plan, plan_path = _prepare_io(driver, fixture)
    plan['images'][0], plan['images'][1] = plan['images'][1], plan['images'][0]
    _save(plan_path, plan)

    def forbidden(*args, **kwargs):
        raise AssertionError('Changed fixed selection must fail before pixels')

    monkeypatch.setattr(driver._h14(), '_read_image', forbidden)
    with pytest.raises(ValueError):
        driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=fixture.root / 'bad-selection')


def test_late_source_change_invalidates_completed_zero_products(driver, workspace, monkeypatch):
    fixture = _io_history(driver, workspace, monkeypatch)
    _, plan_path = _prepare_io(driver, fixture)
    _install_io_solver(driver, monkeypatch)
    parent = driver._h14()._parent()
    original_write = parent._write
    changed = []

    def write_then_change(path, *args, **kwargs):
        result = original_write(path, *args, **kwargs)
        if Path(path).name == 'zero-seal.json':
            changed.append(True)
            monkeypatch.setattr(driver, '_profile', lambda: {'changed_source': True})
        return result

    monkeypatch.setattr(parent, '_write', write_then_change)
    out = fixture.root / 'invalidated-zero'
    with pytest.raises(ValueError):
        driver.zero(plan_path, expected_plan_sha=_sha(plan_path), output=out)
    assert changed == [True]
    for name in ('zero.json', 'zero-seal.json', 'failure.json'):
        product = json.loads((out / name).read_text(encoding='utf-8'))
        assert product['complete'] is False
        assert product['exit_code'] == 2
