# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Oracles fictifs indépendants pour quatre centres et formes propres.
EN: Independent synthetic oracles for four separate centres and shapes.
No historical reserved scene, real image or production PRF generates pixels.
Conditional 1D integration handles correlated Gaussian unit-square pixels.
"""
import importlib.util
import math
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def model():
    spec = importlib.util.spec_from_file_location('_test_stellar_by_parity', ROOT/'examples/guided_stellar_prf_by_parity.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _erf(values):
    return np.fromiter((math.erf(v) for v in values.ravel()), dtype=float).reshape(values.shape)


def _conditional_integral(x, y, centre, widths, rho, *, order=64):
    """FR : Intégrer sur x ; la probabilité conditionnelle sur y vient de erf.
    EN: Integrate x; the conditional y probability uses erf independently.
    This is not a production PRF or its two-dimensional integration scheme.
    """
    nodes, weights = np.polynomial.legendre.leggauss(order)
    locations = x[..., None]+nodes*.5
    standardized = (locations-centre[0])/widths[0]
    density = np.exp(-.5*standardized**2)/(math.sqrt(2*math.pi)*widths[0])
    mean = centre[1]+rho*widths[1]*standardized
    scale = widths[1]*math.sqrt(1-rho*rho)*math.sqrt(2)
    conditional = .5*(_erf((y[..., None]+.5-mean)/scale)-_erf((y[..., None]-.5-mean)/scale))
    return np.sum(density*conditional*(weights*.5), axis=-1)


def _image(*, rho=0., noise=2., centre=(40.31, 40.69)):
    """FR : Quatre réponses, fonds, centres et formes connus par construction.
    EN: Four known responses, backgrounds, centres and shapes by construction.
    Each group's flux coefficient describes a full Gaussian, not sampled sum.
    """
    y, x = np.indices((81, 81), dtype=float)
    parity = 2*(y.astype(int)%2)+x.astype(int)%2
    centres = [(centre[0]-.8, centre[1]+.2), (centre[0]+.7, centre[1]-.5),
               (centre[0]+.3, centre[1]+.8), (centre[0]-1.1, centre[1]-.7)]
    widths = [(1.5, 1.8), (2., 2.3), (2.8, 2.4), (2.1, 1.6)]
    backgrounds = [6500., 8800., 12000., 7600.]
    fluxes = [200000., 240000., 180000., 220000.]
    image = np.asarray(backgrounds)[parity]+.15*(x-40)-.1*(y-40)
    for group in range(4):
        integral = _conditional_integral(x, y, centres[group], widths[group], rho)
        image[parity == group] += fluxes[group]*integral[parity == group]
    image += np.random.default_rng(2026121508).normal(0., noise, image.shape)
    return image, centres


def test_conditional_reference_matches_erf_when_uncorrelated():
    y, x = np.meshgrid(np.array([39., 40., 41.]), np.array([39., 40., 41.]), indexing='ij')
    centre, widths = (40.27, 40.63), (1.3, 2.2)
    actual = _conditional_integral(x, y, centre, widths, 0.)
    expected = np.ones(x.shape)
    for axis, origin, sigma in [(x, centre[0], widths[0]), (y, centre[1], widths[1])]:
        expected *= .5*(_erf((axis+.5-origin)/(sigma*math.sqrt(2)))-_erf((axis-.5-origin)/(sigma*math.sqrt(2))))
    np.testing.assert_allclose(actual, expected, rtol=0, atol=2e-16)


@pytest.mark.parametrize('rho', [-.45, .35])
def test_correlated_conditional_reference_is_stable_at_double_order(rho):
    y, x = np.indices((5, 7), dtype=float)
    x, y = x+37, y+38
    low = _conditional_integral(x, y, (40.27, 40.63), (1.3, 2.2), rho, order=64)
    high = _conditional_integral(x, y, (40.27, 40.63), (1.3, 2.2), rho, order=128)
    np.testing.assert_allclose(low, high, rtol=0, atol=3e-16)


@pytest.mark.parametrize('rho', [0., -.45, .35])
def test_independent_centres_and_correlated_shapes_recover_without_global_position(model, rho):
    image, centres = _image(rho=rho)
    before = image.copy()
    result = model.fit_star(image, dict(x=40.31, y=40.69))
    assert result['accepted'] is True, result
    assert result['common_centre_defined'] is result['intergroup_covariance_available'] is False
    assert not {'centre_native_pixels', 'formal_centre_covariance_pixels2'} & set(result)
    assert [g['group_id'] for g in result['groups']] == ['parity_00', 'parity_01', 'parity_10', 'parity_11']
    assert [g['parity_yx'] for g in result['groups']] == [[0, 0], [0, 1], [1, 0], [1, 1]]
    for group, target in zip(result['groups'], centres):
        np.testing.assert_allclose(group['centre_native_pixels'], target, rtol=0, atol=.02)
        assert [r['full_parameter_count'] for r in group['cases']] == [9, 9, 9, 9, 7]
        for row in group['cases']:
            assert row['shape_fixed_to_primary'] is False
            assert row['full_jacobian_rank'] == row['full_parameter_count']
            assert np.asarray(row['formal_parameter_covariance']).shape == (row['full_parameter_count'],)*2
            assert row['residual_calls'] <= 4000 and row['nonlinear_nfev'] <= 300
            assert row['weighted_rss_per_dof'] <= 5 and row['centre_max_standard_error_pixels'] <= .5
        np.testing.assert_array_equal(group['formal_centre_covariance_pixels2'], group['cases'][0]['formal_centre_covariance_pixels2'])
    np.testing.assert_array_equal(image, before)


def test_every_group_and_variant_starts_once_at_original_guide(model, monkeypatch):
    image, _ = _image()
    starts, solver = [], model.least_squares
    backgrounds, background_reader = [], model._background
    def background(*args, **kwargs):
        value = background_reader(*args, **kwargs)
        backgrounds.append(value)
        return value
    monkeypatch.setattr(model, '_background', background)
    def traced(residual, initial, **kwargs):
        starts.append(np.array(initial))
        assert kwargs['method'] == 'trf' and kwargs['jac'] == '3-point'
        assert kwargs['max_nfev'] == 300 and kwargs['loss'] == 'linear'
        return solver(residual, initial, **kwargs)
    monkeypatch.setattr(model, 'least_squares', traced)
    result = model.fit_star(image, dict(x=40.31, y=40.69))
    assert result['accepted'] is True
    assert len(starts) == 20
    assert len(backgrounds) == 4
    assert [g['background_proxy'] for g in result['groups']] == backgrounds
    for initial in starts:
        np.testing.assert_array_equal(initial, [0., 0., math.log(3.5), math.log(3.5), 0.])


@pytest.mark.parametrize('count', [7, 9])
def test_complete_covariance_retains_units_and_noise_inflation(model, count):
    orthogonal, _ = np.linalg.qr(np.random.default_rng(2026121509).normal(size=(70, count)))
    scales = np.geomspace(1e-6, 1e6, count)
    covariance, rank, condition = model._full_covariance(orthogonal*scales, 110., 55)
    assert rank == count and abs(condition-1) < 1e-10
    np.testing.assert_allclose(covariance, np.diag(2/scales**2), rtol=1e-10, atol=5e-4)


@pytest.mark.parametrize('count', [7, 9])
def test_rank_deficiency_and_nonpositive_dof_refuse_covariance(model, count):
    jacobian = np.random.default_rng(2026121510).normal(size=(40, count))
    jacobian[:, -1] = jacobian[:, 0]
    covariance, rank, _ = model._full_covariance(jacobian, 1., 31)
    assert covariance is None and rank < count
    covariance, _, _ = model._full_covariance(np.eye(count), 1., 0)
    assert covariance is None


def test_primary_refusal_blocks_only_its_four_sensitivities(model, monkeypatch):
    """FR : Faux ajustements : vérifier seulement l'orchestration des états.
    EN: Fake fits test state orchestration only, never numerical recovery.
    """
    calls = []
    def fitted(*args, group, name, constant=False, **kwargs):
        calls.append((group, name))
        result = model._empty_case(name, constant=constant)
        if group == 1:
            result['refusal_reasons'] = ['synthetic_primary_refusal']
        else:
            result.update(status='accepted', accepted=True, centre_native_pixels=[40., 40.],
                          formal_centre_covariance_pixels2=[[.01, 0.], [0., .01]], centre_max_standard_error_pixels=.1)
        return result
    monkeypatch.setattr(model, '_fit_case', fitted)
    result = model.fit_star(np.full((81, 81), 8000.), dict(x=40., y=40.))
    assert result['accepted'] is False
    assert [g['accepted'] for g in result['groups']] == [True, False, True, True]
    assert len(calls) == 16 and calls.count((1, 'primary')) == 1
    assert [r['status'] for r in result['groups'][1]['cases']] == ['refused']+['not_run_primary_refused']*4
    assert sum(len(g['cases']) for g in result['groups']) == 20


def test_dilation_uses_combined_mask_once_and_background_is_shared_within_group(model, monkeypatch):
    """FR : Faux fits pour contrôler masque et poids, sans mesurer un centre.
    EN: Fake fits check masks and shared weights, without measuring a centre.
    """
    image = np.full((81, 81), 8000.)
    image[40, 40] = np.nan
    calls = []
    def fitted(values, x, y, parity, invalid, guide, background, *, group, name, constant=False, **kwargs):
        calls.append((group, name, int(invalid.sum()), id(background), background['noise_proxy_adu']))
        result = model._empty_case(name, constant=constant)
        result.update(status='accepted', accepted=True, centre_native_pixels=[40., 40.],
                      formal_centre_covariance_pixels2=[[.01, 0.], [0., .01]], centre_max_standard_error_pixels=.1)
        return result
    monkeypatch.setattr(model, '_fit_case', fitted)
    result = model.fit_star(image, dict(x=40., y=40.))
    assert result['accepted'] is True
    for group in range(4):
        rows = [row for row in calls if row[0] == group]
        assert len(rows) == 5 and len({row[3] for row in rows}) == 1
        assert [row[2] for row in rows] == [1, 1, 1, 9, 1]
        assert {row[4] for row in rows} == {1.}


def test_missing_one_group_annulus_does_not_block_other_groups(model, monkeypatch):
    image, _ = _image()
    y, x = np.indices(image.shape)
    radius = (x-40.31)**2+(y-40.69)**2
    image[(2*(y%2)+x%2 == 0) & (radius >= 16**2) & (radius <= 24**2)] = np.nan
    result = model.fit_star(image, dict(x=40.31, y=40.69))
    assert result['groups'][0]['cases'][0]['accepted'] is False
    assert result['groups'][0]['background_proxy'] is None
    assert all(g['background_proxy'] is not None for g in result['groups'][1:])
    assert all(g['cases'][0]['status'] != 'not_run_primary_refused' for g in result['groups'][1:])


def test_cutout_keeps_global_parity_and_combines_nonfinite_saturation_masks(model):
    raw = np.arange(81*81, dtype=float).reshape(81, 81)
    raw[40, 40], raw[41, 40] = 65000., np.nan
    original = raw.copy()
    values, x, y, parity, invalid, complete = model._cutout(raw, np.array([40.25, 40.75]))
    assert complete is True
    np.testing.assert_array_equal(parity, 2*(y.astype(int)%2)+x.astype(int)%2)
    assert invalid[(x == 40) & (y == 40)].item()
    assert invalid[(x == 40) & (y == 41)].item()
    np.testing.assert_array_equal(raw, original)


@pytest.mark.parametrize('guide', [{'x': True, 'y': 40}, {'x': '40', 'y': 40}, {'x': 40, 'y': float('nan')}])
def test_ambiguous_or_nonfinite_guide_is_refused(model, guide):
    with pytest.raises(ValueError):
        model.fit_star(np.full((81, 81), 8000.), guide)


def test_incomplete_native_window_retains_all_twenty_states(model):
    result = model.fit_star(np.full((81, 81), 8000.), dict(x=10., y=10.))
    assert result['accepted'] is False
    for group in result['groups']:
        assert group['cases'][0]['refusal_reasons'] == ['incomplete_native_window']
        assert [r['status'] for r in group['cases']] == ['refused']+['not_run_primary_refused']*4
