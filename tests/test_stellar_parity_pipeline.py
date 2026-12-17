# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Chaîne guidée et gardes E/S sur des exemples ouverts distincts.
EN: Test the guided chain and IO guards on distinct open examples.

The reserved blueprint and renderer are forbidden by default. Explicit IO
doubles prove no pixel recovery. Separate erf images exercise the real parents
with different coordinates, widths, motions and intensities from the reserve.
"""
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
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/s2d9-control/tests')))
GROUPS = ('parity_00', 'parity_01', 'parity_10', 'parity_11')
LABELS = ('F1', 'F2', 'F3', 'C1', 'C2')
TRAINING, CONTROLS = list(LABELS[:3]), list(LABELS[3:])
POINTS = {'F1': [49.3, 50.7], 'F2': [206.7, 60.4], 'F3': [125.9, 209.8],
          'C1': [102.8, 121.2], 'C2': [229.3, 190.2]}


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
        raise AssertionError('Network is forbidden in synthetic pipeline tests')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)


@pytest.fixture(scope='module')
def parents():
    return SimpleNamespace(
        stellar=_module('_test_pipeline_stellar', 'examples/guided_stellar_prf_by_parity.py'),
        registration=_module('_test_pipeline_registration', 'examples/register_stellar_parities.py'),
        stellar_validator=_module('_test_pipeline_stellar_validator', 'examples/validate_stellar_prf_by_parity_open.py'),
        registration_validator=_module('_test_pipeline_registration_validator', 'examples/validate_stellar_parity_registration.py'))


@pytest.fixture
def workspace():
    base = PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


@pytest.fixture
def driver(monkeypatch, workspace):
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(workspace))
    module = _module('_test_synthetic_parity_pipeline', 'examples/validate_stellar_parity_pipeline.py')
    def forbidden(*args, **kwargs):
        raise AssertionError('Reserved rendering/blueprints forbidden in development tests')
    monkeypatch.setattr(module, 'render_case', forbidden)
    monkeypatch.setattr(module, '_case_blueprints', forbidden)
    return module


def _axis_erf(coordinates, centre, sigma):
    """FR : Oracle analytique indépendant, pixels bornés par centre ±0,5.
    EN: Independent analytic oracle for pixels bounded by centre plus/minus 0.5.
    """
    return np.array([.5*(math.erf((float(x)+.5-centre)/(math.sqrt(2)*sigma))
                           - math.erf((float(x)-.5-centre)/(math.sqrt(2)*sigma)))
                     for x in coordinates])


@pytest.mark.parametrize('order', [32, 64])
@pytest.mark.parametrize('centre,sigma', [(4.17, 1.35), (-2.43, 2.65), (7.28, .85)])
def test_generic_quadrature_matches_erf_without_reserved_renderer(driver, order, centre, sigma):
    coordinates = np.linspace(-6., 12., 25)
    actual = driver._integral_axis(coordinates, centre, sigma, order)
    np.testing.assert_allclose(actual, _axis_erf(coordinates, centre, sigma), rtol=0, atol=2e-14)


def _render_open(points_by_group, *, side=288, sigma=2.4):
    """FR : Cinq étoiles par erf ; aucune recette, graine ou image réservée.
    EN: Five erf-integrated stars, without a reserved recipe, seed or image.
    """
    coordinates = np.arange(side, dtype=float)
    image = np.full((side, side), 7500., dtype=np.float64)
    for q, group in enumerate(GROUPS):
        ymod, xmod = divmod(q, 2)
        for centre in points_by_group[group].values():
            x = _axis_erf(coordinates, centre[0], sigma)
            y = _axis_erf(coordinates, centre[1], sigma)
            signal = 180000.*np.outer(y, x)
            image[ymod::2, xmod::2] += signal[ymod::2, xmod::2]
    return image


@pytest.fixture(scope='module')
def open_chain(parents):
    """FR : Deux petites images ouvertes, mouvements propres non réservés.
    EN: Two small open images with distinct nonreserved group motions.
    """
    reference, current, oracle = {}, {}, {}
    for q, group in enumerate(GROUPS):
        angle = math.radians((.07, -.11, .13, -.09)[q])
        rotation = np.array([[math.cos(angle), -math.sin(angle)],
                             [math.sin(angle), math.cos(angle)]])
        shift = np.array([.35+.18*q, -.25+.12*q])
        reference[group] = {label: (np.array(point)+[.18*q, -.14*q]).tolist()
                            for label, point in POINTS.items()}
        current[group] = {label: (rotation@point+shift).tolist()
                          for label, point in reference[group].items()}
        oracle[group] = rotation.T, -rotation.T@shift
    images = [_render_open(reference), _render_open(current)]
    profiles = [{label: parents.stellar.fit_star(image, dict(x=POINTS[label][0], y=POINTS[label][1]))
                 for label in LABELS} for image in images]
    return SimpleNamespace(reference=reference, current=current, oracle=oracle, profiles=profiles)


def test_real_parent_chain_keeps_four_centres_and_four_transforms(parents, open_chain):
    adapted = [parents.registration.adapt_profiles(profiles) for profiles in open_chain.profiles]
    result = parents.registration.register_epoch(adapted[1], adapted[0],
        training_labels=TRAINING, control_labels=CONTROLS)
    assert result['accepted'] is True
    assert not {'R', 'T', 'centre_native_pixels'} & set(result)
    assert result['global_transform_defined'] is result['real_images_authorized'] is False
    for q, group in enumerate(result['groups']):
        group_id = GROUPS[q]
        for label in LABELS:
            source_group = open_chain.profiles[1][label]['groups'][q]
            assert adapted[1][group_id][label] == dict(accepted=source_group['accepted'],
                centre_native_pixels=source_group['centre_native_pixels'])
            predicted = np.asarray(group['R'])@open_chain.current[group_id][label]+group['T']
            np.testing.assert_allclose(predicted, open_chain.reference[group_id][label], rtol=0, atol=.05)
        rotation, translation = open_chain.oracle[group_id]
        np.testing.assert_allclose(group['R'], rotation, rtol=0, atol=1e-4)
        np.testing.assert_allclose(group['T'], translation, rtol=0, atol=.05)
    assert not np.allclose(result['groups'][0]['R'], result['groups'][1]['R'], atol=1e-5)


def test_controls_cannot_refit_the_transform_after_adaptation(parents, open_chain, monkeypatch):
    reference = parents.registration.adapt_profiles(open_chain.profiles[0])
    current = parents.registration.adapt_profiles(open_chain.profiles[1])
    baseline = parents.registration.register_epoch(current, reference,
        training_labels=TRAINING, control_labels=CONTROLS)
    solver, calls = parents.registration.rigid_fit, []
    def traced(source, target):
        assert source.shape == target.shape == (3, 2)
        calls.append((source.copy(), target.copy()))
        return solver(source, target)
    monkeypatch.setattr(parents.registration, 'rigid_fit', traced)
    current['parity_01']['C2']['centre_native_pixels'][0] += 5.
    current['parity_01']['C2']['centre_native_pixels'][1] -= 4.
    result = parents.registration.register_epoch(current, reference,
        training_labels=TRAINING, control_labels=CONTROLS)
    assert len(calls) == 4
    assert [g['accepted'] for g in result['groups']] == [True, False, True, True]
    assert 'control_residual_exceeded' in result['groups'][1]['refusal_reasons']
    for group, expected in zip(result['groups'], baseline['groups']):
        np.testing.assert_array_equal(group['R'], expected['R'])
        np.testing.assert_array_equal(group['T'], expected['T'])


def _mask_oracle(shape, guide, descriptor):
    mask = np.zeros(shape, dtype=bool)
    if descriptor is None:
        return mask
    q = descriptor['group_index']
    for y in range(shape[0]):
        for x in range(shape[1]):
            radius2 = (x-guide['x'])**2+(y-guide['y'])**2
            mask[y, x] = (2*(y % 2)+x % 2 == q and
                descriptor['inner_radius_pixels']**2 <= radius2 <= descriptor['outer_radius_pixels']**2)
    return mask


def test_annulus_mask_matches_an_independent_pixel_oracle(driver, parents):
    guide = dict(x=40.4, y=40.1)
    descriptor = dict(label='open-star', group_index=2, inner_radius_pixels=16, outer_radius_pixels=24)
    actual = driver._expected_nan_mask((81, 81), {'open-star': guide}, descriptor)
    expected = _mask_oracle((81, 81), guide, descriptor)
    np.testing.assert_array_equal(actual, expected)
    assert np.count_nonzero(actual) > 100
    points = {group: {'open-star': [guide['x'], guide['y']]} for group in GROUPS}
    image = _render_open(points, side=81)
    image[actual] = np.nan
    profile = parents.stellar.fit_star(image, guide)
    assert [g['accepted'] for g in profile['groups']] == [True, True, False, True]
    blocked = profile['groups'][2]
    assert 'insufficient_background_parity_2' in blocked['cases'][0]['refusal_reasons']
    assert all(v['status'] == 'not_run_primary_refused' for v in blocked['cases'][1:])
    assert all(g['cases'][3]['accepted'] for i, g in enumerate(profile['groups']) if i != 2)


def _npy(path, image):
    with Path(path).open('wb') as stream:
        np.save(stream, image, allow_pickle=False)


@pytest.mark.parametrize('fault', ['nan', 'inf', 'saturation', 'float32', 'object',
                                  'shape', 'trailing', 'truncated', 'fortran'])
def test_npy_contract_rejects_unexpected_content_before_fitting(driver, workspace, fault):
    path = workspace/'local/untrusted.npy'
    image = np.full((384, 384), 9000., dtype=np.float64)
    if fault == 'nan': image[5, 7] = np.nan
    elif fault == 'inf': image[5, 7] = np.inf
    elif fault == 'saturation': image[5, 7] = 65000.
    elif fault == 'float32': image = image.astype('float32')
    elif fault == 'object': image = np.array([['forbidden object']], dtype=object)
    elif fault == 'shape': image = image[:383]
    elif fault == 'fortran': image = np.asfortranarray(image)
    if fault == 'object':
        with path.open('wb') as stream:
            np.save(stream, image, allow_pickle=True)
    else:
        _npy(path, image)
    if fault == 'trailing':
        with path.open('ab') as stream: stream.write(b'extra')
    elif fault == 'truncated':
        path.write_bytes(path.read_bytes()[:-8])
    row = dict(case_id='A-E0', guides={label: dict(x=100, y=100) for label in LABELS}, nan_mask=None)
    with pytest.raises(ValueError):
        driver._read_array(path, row)


@pytest.mark.parametrize('fault', [None, 'missing_nan', 'extra_nan', 'infinity', 'wrong_parity'])
def test_declared_annulus_is_the_only_permitted_nonfinite_map(driver, workspace, fault):
    path = workspace/'local/annulus.npy'
    guides = {label: dict(x=110+10*i, y=95+15*i) for i, label in enumerate(LABELS)}
    descriptor = dict(label='F2', group_index=2, inner_radius_pixels=16, outer_radius_pixels=24)
    expected = _mask_oracle((384, 384), guides['F2'], descriptor)
    image = np.full((384, 384), 9100., dtype=np.float64)
    image[expected] = np.nan
    y, x = np.argwhere(expected)[0]
    if fault == 'missing_nan': image[y, x] = 9100.
    elif fault == 'extra_nan': image[2, 2] = np.nan
    elif fault == 'infinity': image[y, x] = np.inf
    elif fault == 'wrong_parity':
        image[y, x] = 9100.
        image[y, x+1] = np.nan
    _npy(path, image)
    row = dict(case_id='C-E0', guides=guides, nan_mask=descriptor)
    if fault is None:
        actual = driver._read_array(path, row)
        np.testing.assert_array_equal(np.isnan(actual), expected)
    else:
        with pytest.raises(ValueError): driver._read_array(path, row)


def _fake_profile(image, guide):
    """FR : Double déclaré, sans détection ou estimation à partir des pixels.
    EN: Declared double, with no detection or estimation from image pixels.
    NaNs only select a predeclared refusal; accepted positions come from guides.
    """
    x, y = int(guide['x']), int(guide['y'])
    invalid_here = np.isnan(image[max(0, y-24):y+25, max(0, x-24):x+25]).any()
    groups = []
    for q, group_id in enumerate(GROUPS):
        blocked = q == 2 and invalid_here
        centre = None if blocked else [guide['x']+.125*q, guide['y']-.125*q]
        covariance = None if blocked else [[.01, 0.], [0., .01]]
        cases = []
        for name in ('primary', 'radius_10', 'radius_14', 'dilated_mask', 'constant_background'):
            cases.append(dict(case_id=name, accepted=not blocked,
                status='refused' if blocked and name == 'primary' else 'not_run_primary_refused'
                if blocked else 'accepted',
                refusal_reasons=['insufficient_background_parity_2'] if blocked and name == 'primary'
                else ['primary_refused'] if blocked else [],
                centre_native_pixels=copy.deepcopy(centre),
                formal_centre_covariance_pixels2=copy.deepcopy(covariance),
                centre_max_standard_error_pixels=None if blocked else .1,
                full_parameter_count=7 if name == 'constant_background' else 9,
                shape_fixed_to_primary=False))
        groups.append(dict(group_id=group_id, parity_yx=[q//2, q % 2],
            accepted=not blocked, status='refused' if blocked else 'accepted',
            refusal_reasons=['primary_refused'] if blocked else [], centre_native_pixels=centre,
            formal_centre_covariance_pixels2=covariance,
            centre_max_standard_error_pixels=None if blocked else .1, cases=cases))
    accepted = all(group['accepted'] for group in groups)
    return dict(profile_id='guided_stellar_prf_by_parity_v1', groups=groups, guide=dict(guide),
        accepted=accepted, status='accepted' if accepted else 'refused',
        refusal_reasons=[] if accepted else ['one_or_more_groups_refused'],
        common_centre_defined=False, intergroup_covariance_available=False,
        stellar_identity_confirmed=False, physical_model_validated=False)


@pytest.fixture
def manual_inputs(driver, workspace, parents, monkeypatch):
    """FR : Autre recette E/S, tableaux plats et réponses explicitement simulées.
    EN: Distinct IO recipe with flat arrays and explicitly simulated answers.
    The real blueprint and renderer remain forbidden; no recovery is proved.
    """
    anchors = dict(zip(LABELS, ([60, 64], [252, 70], [150, 268], [125, 146], [282, 220])))
    spec = dict(schema='explicit-nonreserved-io-double', shape=[384, 384],
                seed=2026121697, flat_pixels_are_not_stars=True)
    def blueprints(_):
        result = []
        for scene in 'ABC':
            for k in range(8):
                guides = {label: dict(x=point[0]+2*k, y=point[1]-k) for label, point in anchors.items()}
                groups, stars = {}, {}
                for label in LABELS:
                    stars[label] = dict(centres_xy=[[guides[label]['x']+.125*q, guides[label]['y']-.125*q]
                                                   for q in range(4)], sigmas_pixels=[2.4]*4)
                for q, group_id in enumerate(GROUPS):
                    reference = {label: [anchors[label][0]+.125*q, anchors[label][1]-.125*q] for label in LABELS}
                    current = {label: stars[label]['centres_xy'][q] for label in LABELS}
                    groups[group_id] = dict(reference_true=reference, current_true=current,
                        inverse_R=[[1., 0.], [0., 1.]], inverse_T=[-2.*k, float(k)])
                descriptor = dict(label='F2', group_index=2, inner_radius_pixels=16, outer_radius_pixels=24
                                  ) if scene == 'C' and k == 0 else None
                result.append(dict(case_id=f'{scene}-E{k}', scene=scene, epoch=k, shape=[384, 384],
                    guides=guides, stars=stars, seed=None, nan_mask=descriptor,
                    background_adu=10000, flux_per_group_adu=1,
                    truth=dict(stars={label: dict(centres_xy=entry['centres_xy']) for label, entry in stars.items()},
                               groups=groups)))
        return result
    def renderer(case):
        image = np.full((384, 384), 10000., dtype=np.float64)
        descriptor = case['nan_mask']
        if descriptor is not None:
            image[_mask_oracle(image.shape, case['guides']['F2'], descriptor)] = np.nan
        return dict(image=image, max_gl32_gl64_adu=0.)
    provenance = dict(sources={'explicit-io-double-only': 'b'*64}, libraries={'io-double': dict(version='test')})
    monkeypatch.setattr(driver, 'build_specification', lambda: copy.deepcopy(spec))
    monkeypatch.setattr(driver, '_expected_guides', lambda scene, epoch: {
        label: dict(x=point[0]+2*epoch, y=point[1]-epoch) for label, point in anchors.items()})
    monkeypatch.setattr(driver, '_case_blueprints', blueprints)
    monkeypatch.setattr(driver, 'render_case', renderer)
    monkeypatch.setattr(driver, '_profile', lambda: copy.deepcopy(provenance))
    engines = SimpleNamespace(
        stellar=SimpleNamespace(fit_star=_fake_profile, PARAMETERS=dict(profile_id='guided_stellar_prf_by_parity_v1')),
        registration=parents.registration,
        validate_stellar=parents.stellar_validator._validate_result,
        validate_registration=parents.registration_validator._validate_result)
    monkeypatch.setattr(driver, '_engines', lambda: engines)
    output = workspace/'local/manual-inputs'
    manifest = driver.prepare(output)
    return output/'manifest.json', manifest


@pytest.fixture
def predicted(driver, manual_inputs, workspace):
    path, _ = manual_inputs
    out = workspace/'local/manual-predictions'
    report = driver.predict(path, out)
    assert report['complete'] is True and report['exit_code'] == 0
    return out/'predictions.json', report


def test_predict_links_120_profiles_to_24_registrations_without_truth_or_generation(
        driver, manual_inputs, workspace, monkeypatch):
    path, manifest = manual_inputs
    reader = driver._load
    def guarded(filename):
        assert Path(filename) not in (path.parent/'truth.json', path.parent/'specification.json')
        return reader(filename)
    def forbidden(*args, **kwargs):
        raise AssertionError('Prediction invoked recipe, blueprint or renderer')
    monkeypatch.setattr(driver, '_load', guarded)
    monkeypatch.setattr(driver, 'build_specification', forbidden)
    monkeypatch.setattr(driver, '_case_blueprints', forbidden)
    monkeypatch.setattr(driver, 'render_case', forbidden)
    engines = driver._engines()
    fit, register = engines.stellar.fit_star, engines.registration.register_epoch
    fits, registrations = [], []
    def fitted(image, position):
        fits.append(dict(position))
        return fit(image, position)
    def registered(current, reference, **kwargs):
        registrations.append(kwargs)
        assert kwargs['training_labels'] == TRAINING and kwargs['control_labels'] == CONTROLS
        if kwargs['is_reference']:
            assert current == reference
        return register(current, reference, **kwargs)
    monkeypatch.setattr(engines.stellar, 'fit_star', fitted)
    monkeypatch.setattr(engines.registration, 'register_epoch', registered)
    output = workspace/'local/guarded-prediction'
    report = driver.predict(path, output)
    assert report['complete'] is True and report['exit_code'] == 0
    assert len(fits) == 120 and len(registrations) == 24
    assert sum(kwargs['is_reference'] for kwargs in registrations) == 3
    assert len(list(output.glob('progress-*.json'))) == 24
    assert sum(len(p['groups']) for r in report['results'] for p in r['profiles'].values()) == 480
    assert sum(len(g['cases']) for r in report['results'] for p in r['profiles'].values() for g in p['groups']) == 2400
    seal = _load(output/'prediction-seal.json')
    assert seal['case_ids'] == [row['case_id'] for row in manifest['cases']]
    assert seal['predictions_sha256'] == _sha(output/'predictions.json') and seal['complete'] is True


def test_manual_double_compares_complete_targets_without_qualifying_real_images(driver, manual_inputs, predicted, workspace):
    path, _ = manual_inputs
    prediction, ledger = predicted
    profiles = [p for row in ledger['results'] for p in row['profiles'].values()]
    groups = [group for profile in profiles for group in profile['groups']]
    variants = [variant for group in groups for variant in group['cases']]
    assert len(profiles) == 120 and sum(p['accepted'] for p in profiles) == 119
    assert len(groups) == 480 and sum(g['accepted'] for g in groups) == 479
    assert len(variants) == 2400
    assert sum(v['status'] == 'accepted' for v in variants) == 2395
    assert sum(v['status'] == 'refused' for v in variants) == 1
    assert sum(v['status'] == 'not_run_primary_refused' for v in variants) == 4
    registered = [g for row in ledger['results'] for g in row['registration']['groups']]
    assert sum(g['accepted'] for g in registered) == 88
    assert sum(g['status'] == 'unavailable' for g in registered) == 8
    assert all(row['registration']['pixel_pipeline_qualified'] is False for row in ledger['results'])
    report = driver.compare(path, prediction, workspace/'local/manual-comparison')
    assert report['complete'] is True and report['exit_code'] == 0
    assert report['synthetic_image_pipeline_targets_passed'] is True
    assert report['synthetic_image_pipeline_qualified'] is True
    assert report['fits_reader_qualified'] is report['real_images_authorized'] is False
    assert not {'R', 'T', 'centre_native_pixels'} & set(report)


def test_complete_target_failure_keeps_the_report_and_returns_two(driver, manual_inputs, workspace, monkeypatch):
    path, _ = manual_inputs
    original = driver._engines().registration.register_epoch
    def wrong(*args, **kwargs):
        result = original(*args, **kwargs)
        if not kwargs['is_reference']:
            for group in result['groups']:
                if group['T'] is not None:
                    group['T'][0] += 2.
        return result
    monkeypatch.setattr(driver._engines().registration, 'register_epoch', wrong)
    output = workspace/'local/wrong-transform'
    prediction = driver.predict(path, output)
    assert prediction['complete'] is True and prediction['exit_code'] == 0
    report = driver.compare(path, output/'predictions.json', workspace/'local/failed-target')
    assert report['complete'] is True and report['exit_code'] == 2
    assert report['synthetic_image_pipeline_targets_passed'] is False
    assert report['synthetic_image_pipeline_qualified'] is False
    assert report['fits_reader_qualified'] is report['real_images_authorized'] is False
    assert _load(workspace/'local/failed-target/comparison.json') == report


def test_bias_must_be_checked_per_scene_and_group_not_hidden_by_pooling(driver, manual_inputs, workspace, monkeypatch):
    """FR : Un biais local sous 0,5 pixel ne doit pas disparaître au regroupement.
    EN: A local bias below 0.5 pixel must not disappear in a pooled median.
    This explicit false response checks verdict logic, not measured precision.
    """
    path, _ = manual_inputs
    original, calls = driver._engines().stellar.fit_star, []
    def biased(image, guide):
        profile = original(image, guide)
        calls.append(1)
        # FR : Ordre public A puis B puis C ; seuls les 40 profils B changent.
        # EN: Public scene order A, B, C; change only B's 40 explicit profiles.
        if 41 <= len(calls) <= 80:
            group = profile['groups'][2]
            for centre in [group['centre_native_pixels']] + [v['centre_native_pixels'] for v in group['cases']]:
                centre[0] += .22
                centre[1] += .18
        return profile
    monkeypatch.setattr(driver._engines().stellar, 'fit_star', biased)
    output = workspace/'local/local-bias'
    assert driver.predict(path, output)['complete'] is True
    report = driver.compare(path, output/'predictions.json', workspace/'local/bias-comparison')
    assert report['complete'] is True and report['exit_code'] == 2
    assert report['synthetic_image_pipeline_targets_passed'] is False
    assert report['synthetic_image_pipeline_qualified'] is False
    assert report['target_checks']['AB_centres_stratified'] is False
    assert report['target_checks']['AB_measurements'] is True
    assert report['centre_metrics']['B']['parity_10']['median_bias_norm_pixels'] == pytest.approx(
        math.hypot(.22, .18), abs=1e-12)


@pytest.mark.parametrize('fault', ['array', 'manifest', 'source', 'short_ledger', 'guide', 'mask'])
def test_changed_or_incomplete_preflight_cannot_reach_any_fitter(driver, manual_inputs, workspace, monkeypatch, fault):
    path, manifest = manual_inputs
    if fault == 'source':
        monkeypatch.setattr(driver, '_profile', lambda: dict(sources={}, libraries={}))
    elif fault == 'array':
        with (path.parent/manifest['cases'][0]['path']).open('ab') as stream:
            stream.write(b'changed')
    elif fault == 'manifest':
        manifest['labels'] = ['wrong']; _save(path, manifest)
    elif fault == 'short_ledger':
        manifest['cases'].pop(); _save(path, manifest)
    elif fault == 'guide':
        manifest['cases'][0]['guides']['F1']['x'] = '60'; _save(path, manifest)
    elif fault == 'mask':
        manifest['cases'][0]['nan_mask'] = dict(label='F2', group_index=2,
            inner_radius_pixels=16, outer_radius_pixels=24)
        _save(path, manifest)
    def forbidden(*args, **kwargs):
        raise AssertionError('Changed evidence reached pixel fitting')
    monkeypatch.setattr(driver._engines().stellar, 'fit_star', forbidden)
    output = workspace/'local/rejected'
    with pytest.raises(ValueError): driver.predict(path, output)
    assert not output.exists()


@pytest.mark.parametrize('fault', ['exception', 'source', 'array', 'manifest', 'missing_group', 'global_centre'])
def test_interrupted_predictions_keep_a_failed_seal(driver, manual_inputs, workspace, monkeypatch, fault):
    path, manifest = manual_inputs
    original, calls = driver._engines().stellar.fit_star, []
    def fitted(image, guide):
        calls.append(1)
        profile = original(image, guide)
        if len(calls) == 3:
            if fault == 'exception': raise RuntimeError('Explicit IO test interruption')
            if fault == 'source': monkeypatch.setattr(driver, '_profile', lambda: dict(sources={}, libraries={}))
            elif fault in ('array', 'manifest'):
                changed = path if fault == 'manifest' else path.parent/manifest['cases'][0]['path']
                with changed.open('ab') as stream: stream.write(b'changed')
            elif fault == 'missing_group': profile['groups'].pop()
            elif fault == 'global_centre': profile['centre_native_pixels'] = [0., 0.]
        return profile
    monkeypatch.setattr(driver._engines().stellar, 'fit_star', fitted)
    output = workspace/'local/interrupted'
    report = driver.predict(path, output)
    assert report['complete'] is False and report['exit_code'] == 2
    assert _load(output/'prediction-seal.json')['complete'] is False
    with pytest.raises(ValueError): driver.compare(path, output/'predictions.json', workspace/'local/incomplete-comparison')


@pytest.mark.parametrize('fault', ['prediction', 'seal', 'truth', 'short_resigned'])
def test_comparison_rejects_changed_evidence_or_resigned_partial_ledger(driver, manual_inputs, predicted, workspace, fault):
    path, manifest = manual_inputs
    prediction, report = predicted
    seal_path = prediction.parent/'prediction-seal.json'
    if fault == 'prediction':
        with prediction.open('ab') as stream: stream.write(b'changed')
    elif fault == 'seal':
        seal = _load(seal_path); seal['complete'] = False; _save(seal_path, seal)
    elif fault == 'truth':
        with (path.parent/manifest['truth']['path']).open('ab') as stream: stream.write(b'changed')
    else:
        report['results'].pop(); _save(prediction, report)
        seal = _load(seal_path); seal['predictions_sha256'] = _sha(prediction); _save(seal_path, seal)
    with pytest.raises(ValueError): driver.compare(path, prediction, workspace/'local/refused-comparison')


@pytest.mark.parametrize('fault', ['manifest', 'seal'])
def test_final_comparison_rehashes_manifest_and_seal(driver, manual_inputs, predicted, workspace, monkeypatch, fault):
    path, _ = manual_inputs
    prediction, _ = predicted
    original, calls = driver._profile, []
    def changed():
        calls.append(1)
        if len(calls) == 2:
            target = path if fault == 'manifest' else prediction.parent/'prediction-seal.json'
            with target.open('ab') as stream: stream.write(b' ')
        return original()
    monkeypatch.setattr(driver, '_profile', changed)
    with pytest.raises(ValueError): driver.compare(path, prediction, workspace/'local/final-change')


def test_outputs_cannot_overwrite_or_escape_local_base(driver, manual_inputs, predicted, workspace):
    path, _ = manual_inputs
    prediction, _ = predicted
    existing = workspace/'local/already-present'
    existing.mkdir()
    with pytest.raises(ValueError): driver.predict(path, existing)
    with pytest.raises(ValueError): driver.compare(path, prediction, existing)
    with pytest.raises(ValueError): driver.predict(path, workspace/'outside-local')


def test_array_symlink_is_rejected_when_platform_can_create_one(driver, workspace):
    original = workspace/'local/original.npy'
    link = workspace/'local/linked.npy'
    _npy(original, np.full((384, 384), 9500., dtype=np.float64))
    try:
        link.symlink_to(original)
    except (OSError, NotImplementedError):
        pytest.skip('Platform cannot create a symlink for this guard test')
    row = dict(case_id='A-E0', guides={label: dict(x=100, y=100) for label in LABELS}, nan_mask=None)
    with pytest.raises(ValueError): driver._read_array(link, row)


def test_changed_parent_pin_stops_before_loading_any_fitter(driver, monkeypatch):
    original = driver._sha
    changed = ROOT/next(iter(driver.PARENT_PINS))
    monkeypatch.setattr(driver, '_sha', lambda path: '0'*64 if Path(path) == changed else original(path))
    def forbidden(*args, **kwargs):
        raise AssertionError('Changed parent reached module import')
    monkeypatch.setattr(driver.importlib.util, 'spec_from_file_location', forbidden)
    with pytest.raises(ValueError): driver._engines()


def test_incomplete_preparation_preserves_failure_without_rendering(driver, manual_inputs, workspace, monkeypatch):
    original = driver._case_blueprints
    monkeypatch.setattr(driver, '_case_blueprints', lambda spec: original(spec)[:-1])
    def forbidden(*args, **kwargs):
        raise AssertionError('Incomplete input ledger reached rendering')
    monkeypatch.setattr(driver, 'render_case', forbidden)
    output = workspace/'local/incomplete-preparation'
    with pytest.raises(ValueError): driver.prepare(output)
    failure = _load(output/'failure.json')
    assert failure['complete'] is False and failure['exit_code'] == 2
    assert failure['completed_case_ids'] == []
    assert not (output/'manifest.json').exists()
