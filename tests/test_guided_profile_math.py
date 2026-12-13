# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier le profil et les contrôles avec des tableaux inventés.

Ces tests ne sont pas le banc distinct scellé et ne lisent aucune photographie.
Une récupération gaussienne vérifie un estimateur conditionnel, pas un noyau.
EN: Check profiles and controls using invented arrays. These tests are not the
separate sealed benchmark and read no photographs. Gaussian recovery checks a
conditional estimator, never a physical nucleus or independent validation.
"""
import copy
from datetime import datetime, timedelta
import importlib.util
from pathlib import Path
import socket
from types import SimpleNamespace

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def maths(monkeypatch):
    """FR : Interdire le réseau. EN: Disable networking before importing maths."""
    def forbidden(*args, **kwargs):
        raise AssertionError('Aucun réseau / No network')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    spec = importlib.util.spec_from_file_location('_test_guided_math', ROOT/'examples/guided_profile_math.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _scene(*, centre=(255.35, 254.7), amplitude=16000., widths=(7., 10.),
           gradient=(.02, -.01), bayer=False, seed=2718):
    """FR : Gaussienne testable, avec bruit fixé. EN: Test Gaussian with fixed noise.
    This unit fixture deliberately differs from the integrated benchmark generator.
    """
    yy, xx = np.mgrid[:512, :512]
    values = 2000.+gradient[0]*(xx-256)+gradient[1]*(yy-256)
    values += amplitude*np.exp(-.5*(((xx-centre[0])/widths[0])**2+((yy-centre[1])/widths[1])**2))
    if bayer:
        values *= np.tile(np.array([[1.2, .9], [1.1, .8]]), (256, 256))
    values += np.random.default_rng(seed).normal(0, 7., values.shape)
    return np.clip(values, 0, 65535)


def _region(x=256., y=256.):
    return dict(x=x, y=y, search_radius_pixels=160)


def _reference():
    return np.array([[60., 70.], [430., 85.], [390., 430.],
                     [90., 390.], [250., 65.], [440., 260.]])


def _rotation(degrees=7.):
    angle = np.deg2rad(degrees)
    return np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])


def _registration(maths, current=None, reference=None, **kwargs):
    reference = _reference() if reference is None else reference
    current = reference.copy() if current is None else current
    return maths.fit_guided_registration(current, reference, [0, 1, 2], [0, 1, 2],
                                         [3, 4], [3, 4], **kwargs)


def _summary_rows(count=8):
    """FR : Déplacement exact dans le repère. EN: Exact displacement in reference pixels."""
    rows = []
    for epoch in range(count):
        rows.append(dict(epoch=epoch,
            declared_time=(datetime(2026, 1, 1)+timedelta(seconds=60*epoch)).isoformat(),
            profile=dict(status='accepted', centre_native_pixels=[100.+epoch, 80.-.5*epoch],
                         formal_centre_covariance_pixels2=[[.04, 0], [0, .09]]),
            registration=dict(accepted=True, rotation_matrix=np.eye(2).tolist(),
                translation_pixels=[0., 0.], formal_registration_centre_covariance_pixels2=[[.01, 0], [0, .01]],
                extrapolated=False)))
    return rows


@pytest.mark.parametrize('origin', [(0, 0), (1, 0), (0, 1), (1, 1)])
def test_blocks_keep_native_coordinates_and_do_not_mutate(maths, origin):
    values = np.arange(100, dtype=float).reshape(10, 10)
    before = values.copy()
    reduced, valid, xx, yy = maths._blocks(values, origin)
    oy, ox = origin
    assert reduced[0, 0] == values[oy:oy+2, ox:ox+2].mean()
    assert xx[0, 0] == .5+ox and yy[0, 0] == .5+oy
    assert valid.all()
    np.testing.assert_array_equal(values, before)


@pytest.mark.parametrize('bad', [65000., 65535., np.nan, np.inf, -np.inf])
def test_one_invalid_native_pixel_masks_the_entire_block(maths, bad):
    image = np.ones((8, 8))*100.
    image[2, 3] = bad
    _, valid, _, _ = maths._blocks(image)
    assert not valid[1, 1]
    assert valid.sum() == 15


def test_just_below_saturation_is_admissible(maths):
    _, valid, _, _ = maths._blocks(np.full((8, 8), 64999.))
    assert valid.all()


@pytest.mark.parametrize('change', [dict(x=True), dict(y=np.nan), dict(x=-1),
                                   dict(search_radius_pixels=159), dict(extra=1)])
def test_bad_region_is_rejected_before_optimisation(maths, monkeypatch, change):
    region = _region(); region.update(change)
    def forbidden(*args, **kwargs):
        raise AssertionError('optimiser called before region validation')
    monkeypatch.setattr(maths, 'least_squares', forbidden)
    with pytest.raises(ValueError):
        maths.fit_profile(np.zeros((512, 512)), region)


@pytest.mark.parametrize('shape', [(64,), (32, 512), (3, 512, 512)])
def test_non_native_image_shapes_refused(maths, shape):
    with pytest.raises(ValueError):
        maths.fit_profile(np.zeros(shape), _region())


def test_profile_recovers_subpixel_centre_and_reports_all_fixed_cases(maths):
    result = maths.fit_profile(_scene(), _region())
    assert result['status'] == 'accepted', result
    np.testing.assert_allclose(result['centre_native_pixels'], [255.35, 254.7], atol=.5)
    assert len(result['cases']) == 7
    assert [(c['radius_native_pixels'], c['block_origin_yx'], c['background_mode']) for c in result['cases']] == [
        (32, [0, 0], 'plane'), (24, [0, 0], 'plane'), (48, [0, 0], 'plane'),
        (32, [1, 0], 'plane'), (32, [0, 1], 'plane'), (32, [1, 1], 'plane'), (32, [0, 0], 'median')]
    points = np.array([c['centre_native_pixels'] for c in result['cases']])
    assert result['sensitivity_max_pixels'] == pytest.approx(np.linalg.norm(points-points[0], axis=1).max())
    assert result['physical_nucleus_measured'] is False
    assert result['physical_uncertainty_complete'] is False
    assert result['motion_validated'] is False


def test_full_valid_profile_has_unit_coverage(maths):
    result = maths.fit_profile(_scene(), _region())
    for case in result['cases']:
        assert case['full_profile_support']
        assert case['excluded_samples'] == 0
        assert case['valid_coverage'] == pytest.approx(1.)


@pytest.mark.parametrize('origin', [(0, 0), (1, 0), (0, 1), (1, 1)])
@pytest.mark.parametrize('seed', [[255.35, 254.7], [5.35, 20.7]])
def test_coverage_counts_the_actual_infinite_block_lattice(maths, monkeypatch, origin, seed):
    image = 2000.+np.random.default_rng(72).normal(0, 7, (512, 512))
    image[20, 4] = 65000.
    def stop(*args, **kwargs):
        raise ValueError('stop after coverage measurement')
    monkeypatch.setattr(maths, 'least_squares', stop)
    result = maths._fit_case(image, np.array(seed), 32, origin, 'plane')
    oy, ox = origin
    yy, xx = np.meshgrid(np.arange(-100, 400), np.arange(-100, 400), indexing='ij')
    xx, yy = 2*xx+.5+ox, 2*yy+.5+oy
    footprint = (xx-seed[0])**2+(yy-seed[1])**2 <= 32**2
    nominal = int(footprint.sum())
    values, valid, bx, by = maths._blocks(image, origin)
    observed = int((valid & ((bx-seed[0])**2+(by-seed[1])**2 <= 32**2)).sum())
    assert result['samples'] == observed
    assert result['valid_coverage'] == pytest.approx(observed/nominal)


def test_covariance_retains_a_nuisance_parameter_with_different_units(maths, monkeypatch):
    recorded = []
    def synthetic_fitter(fun, initial, *args, **kwargs):
        count = len(fun(initial))
        matrix = np.random.default_rng(count).normal(size=(count, 6))
        matrix[:, 1] += .8*matrix[:, 0]
        matrix[:, 0] *= 1e-14
        residual = np.ones(count)
        norms = np.linalg.norm(matrix, axis=0)
        normalised = matrix/norms
        expected = np.linalg.inv(normalised.T@normalised)/norms[:, None]/norms[None, :]
        expected *= count/(count-6)
        recorded.append(expected[1:3, 1:3])
        return SimpleNamespace(x=np.array(initial), fun=residual, jac=matrix,
                               success=True, nfev=1, active_mask=np.zeros(6, dtype=int))
    monkeypatch.setattr(maths, 'least_squares', synthetic_fitter)
    result = maths._fit_case(_scene(), np.array([255.5, 254.5]), 32, (0, 0), 'plane')
    assert result['jacobian_rank'] == 6
    np.testing.assert_allclose(result['formal_centre_covariance_pixels2'], recorded[0], rtol=1e-10)


def test_circular_source_does_not_make_centre_covariance_singular(maths):
    result = maths.fit_profile(_scene(widths=(8., 8.)), _region())
    assert result['status'] == 'accepted', result['refusal_reasons']
    covariance = np.array(result['formal_centre_covariance_pixels2'])
    assert covariance.shape == (2, 2) and np.isfinite(covariance).all()
    assert np.linalg.eigvalsh(covariance).min() > 0


def test_saturated_core_recovery_does_not_replace_masked_values_by_signal(maths):
    image = _scene(amplitude=110000.)
    before = image.copy()
    assert (image >= 65000).any()
    result = maths.fit_profile(image, _region())
    assert result['status'] == 'accepted', result['refusal_reasons']
    np.testing.assert_allclose(result['centre_native_pixels'], [255.35, 254.7], atol=.5)
    assert result['cases'][0]['excluded_samples'] > 0
    np.testing.assert_array_equal(image, before)


def test_bayer_modulation_remains_a_mean_of_blocks_not_photometry(maths):
    result = maths.fit_profile(_scene(bayer=True), _region())
    assert result['status'] == 'accepted', result['refusal_reasons']
    np.testing.assert_allclose(result['centre_native_pixels'], [255.35, 254.7], atol=.5)
    assert result['physical_uncertainty_complete'] is False


@pytest.mark.parametrize('image', [np.full((512, 512), 65000.), np.full((512, 512), np.nan),
                                  np.full((512, 512), 1234.)])
def test_no_usable_signal_is_a_refusal_not_zero_centre(maths, image):
    result = maths.fit_profile(image, _region())
    assert result['status'] == 'refused'
    assert result['refusal_reasons']


def test_off_edge_search_region_is_invalid(maths):
    with pytest.raises(ValueError):
        maths.fit_profile(_scene(), _region(x=512))


def test_too_little_background_is_retained_as_refused_case(maths):
    image = np.full((64, 64), 100.)
    result = maths.fit_profile(image, _region(x=32, y=32))
    assert result['status'] == 'refused'
    assert len(result['cases']) == 7
    assert all(c['status'] == 'refused' and c['refusal_reasons'] for c in result['cases'])


def test_nonconverged_fits_are_never_accepted(maths, monkeypatch):
    actual = maths.least_squares
    def stopped(*args, **kwargs):
        fit = actual(*args, **kwargs)
        fit.success = False
        return fit
    monkeypatch.setattr(maths, 'least_squares', stopped)
    result = maths.fit_profile(_scene(), _region())
    assert result['status'] == 'refused'
    assert all('optimiser_not_converged' in c['refusal_reasons'] for c in result['cases'])


@pytest.mark.parametrize('failure', ['one_refusal', 'two_pixel_disagreement'])
def test_one_unfavourable_sensitivity_cannot_be_discarded(maths, monkeypatch, failure):
    def case(image, seed, radius, origin, background):
        bad = radius == 24
        return dict(status='refused' if bad and failure == 'one_refusal' else 'accepted',
                    centre_native_pixels=[258. if bad and failure == 'two_pixel_disagreement' else 256., 256.],
                    formal_centre_covariance_pixels2=[[.1, 0], [0, .1]],
                    optimiser_converged=True, refusal_reasons=['fixture_refusal'] if bad else [])
    monkeypatch.setattr(maths, '_fit_case', case)
    result = maths.fit_profile(_scene(), _region())
    assert result['status'] == 'refused'
    assert len(result['cases']) == 7
    assert result['centre_native_pixels'] == [256., 256.]
    if failure == 'two_pixel_disagreement':
        assert result['sensitivity_max_pixels'] == 2.
        assert 'sensitivity_disagreement_at_least_2_native_pixels' in result['refusal_reasons']


def test_current_to_reference_direction_is_correct(maths):
    reference = _reference(); rotation = _rotation(); translation = np.array([15., -3.])
    current = (reference-translation) @ rotation
    result = _registration(maths, current, reference, centre=[250., 250.])
    assert result['accepted']
    np.testing.assert_allclose(result['rotation_matrix'], rotation, atol=1e-12)
    np.testing.assert_allclose(result['translation_pixels'], translation, atol=1e-10)
    assert result['training_rms_pixels'] < 1e-10
    assert result['controls_used_to_fit'] is False
    assert result['historical_model_usable'] is False
    assert result['independent_physical_validation'] is False


def test_bad_control_cannot_change_the_fit_or_be_reintroduced(maths):
    reference = _reference(); altered = reference.copy(); altered[4] += [8., -5.]
    good = _registration(maths, centre=[250., 250.])
    bad = _registration(maths, altered, reference, centre=[250., 250.])
    assert good['accepted'] and not bad['accepted']
    np.testing.assert_allclose(bad['rotation_matrix'], good['rotation_matrix'])
    np.testing.assert_allclose(bad['translation_pixels'], good['translation_pixels'])
    assert any(not c['passed'] for c in bad['controls'])
    assert any('control_' in reason for reason in bad['refusal_reasons'])


@pytest.mark.parametrize('training,controls', [([0, 1, 1], [3, 4]), ([0, 1, 2], [2, 4]),
    ([False, 1, 2], [3, 4]), ([0, 1, 99], [3, 4]), ([0, 1], [3, 4]), ([0, 1, 2], [3, 3])])
def test_invalid_roles_fail_before_stellar_fit(maths, monkeypatch, training, controls):
    def forbidden(*args, **kwargs):
        raise AssertionError('fit called on invalid role selection')
    monkeypatch.setattr(maths, 'rigid_fit', forbidden)
    with pytest.raises(ValueError):
        maths.fit_guided_registration(_reference(), _reference(), training, [0, 1, 2], controls, [3, 4])


def test_collinear_triangle_refused_without_fitting(maths, monkeypatch):
    points = _reference(); points[:3] = [[20., 20.], [100., 100.], [200., 200.]]
    def forbidden(*args, **kwargs):
        raise AssertionError('fit called for a degenerate triangle')
    monkeypatch.setattr(maths, 'rigid_fit', forbidden)
    result = _registration(maths, points, points)
    assert not result['accepted']
    assert 'triangle_minimum_height_below_20_pixels' in result['refusal_reasons']


def test_extrapolation_is_not_hidden_by_zero_control_residuals(maths):
    result = _registration(maths, centre=[10., 490.])
    assert result['accepted'] and result['extrapolated'] is True
    assert result['reference_geometry']['centre_inside_triangle'] is False
    assert result['motion_validated'] is False


def test_summary_uses_mapped_positions_and_requires_four_epochs_for_a_trend(maths):
    rows = _summary_rows()
    result = maths.summarise_displacements(rows)
    np.testing.assert_allclose(result['per_epoch'][-1]['relative_xy_pixels'], [7., -3.5])
    np.testing.assert_allclose(result['trend']['slope_pixels_per_declared_second'], [1/60, -.5/60], atol=1e-14)
    assert result['trend']['epochs'] == 8
    assert result['trend']['shared_covariance_accounted'] is False
    assert result['trend']['physical_velocity_validated'] is False
    assert result['shared_reference_covariance_included_in_trend'] is False
    assert maths.summarise_displacements(rows[:3])['trend'] is None
    for field in ('motion_validated', 'natural_positive_validated', 'clock_qualified', 'astrometry_qualified', 'identities_confirmed'):
        assert result[field] is False


def test_refused_profile_and_control_leave_unavailable_rows(maths):
    rows = _summary_rows()
    rows[1]['profile']['status'] = 'refused'
    rows[2]['registration']['accepted'] = False
    result = maths.summarise_displacements(rows)
    for index in (1, 2):
        assert result['per_epoch'][index]['status'] == 'unavailable'
        assert result['per_epoch'][index]['relative_xy_pixels'] is None
    assert result['trend']['epochs'] == 6


def test_refused_reference_does_not_create_offsets(maths):
    rows = _summary_rows(); rows[0]['profile']['status'] = 'refused'
    result = maths.summarise_displacements(rows)
    assert result['relative_profile_displacement_available'] is False
    assert result['trend'] is None
    assert all(row['status'] == 'unavailable' for row in result['per_epoch'])


def test_refused_reference_controls_do_not_authorise_later_offsets(maths):
    rows = _summary_rows(); rows[0]['registration']['accepted'] = False
    result = maths.summarise_displacements(rows)
    assert result['relative_profile_displacement_available'] is False
    assert result['trend'] is None
    assert all(row['status'] == 'unavailable' and row['relative_xy_pixels'] is None
               for row in result['per_epoch'])


@pytest.mark.parametrize('dates', [['2026-01-01', '2026-01-01'], ['2026-01-02', '2026-01-01']])
def test_nonincreasing_declared_dates_refused(maths, dates):
    rows = _summary_rows(2)
    for row, date in zip(rows, dates):
        row['declared_time'] = date
    with pytest.raises(ValueError):
        maths.summarise_displacements(rows)


def test_reference_offset_covariance_is_zero_without_claiming_independent_errors(maths):
    result = maths.summarise_displacements(_summary_rows())
    np.testing.assert_array_equal(result['per_epoch'][0]['formal_displacement_covariance_pixels2'], np.zeros((2, 2)))
    assert np.trace(result['per_epoch'][1]['formal_displacement_covariance_pixels2']) > 0
    assert result['shared_reference_covariance_included_in_trend'] is False
