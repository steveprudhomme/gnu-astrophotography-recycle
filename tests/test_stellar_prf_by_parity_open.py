# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier le nouvel exercice ouvert et ses preuves, sans ancien tableau.
EN: Check the new open exercise and its evidence, without historical arrays.
The erf oracle below does not call a PRF, fitter or production integrator.
IO tests replace fitting with explicit responses; they do not prove recovery.
"""
import builtins
import copy
import hashlib
import importlib.util
import itertools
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
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/stellar-by-parity-open-test-evidence')))
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask',
            'constant_background')


@pytest.fixture
def workspace():
    """FR : Garder les preuves temporaires dans une base locale dédiée.
    EN: Retain temporary evidence in a dedicated local benchmark base.
    """
    base = PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


@pytest.fixture
def diagnostic(monkeypatch, workspace):
    def forbidden(*args, **kwargs):
        raise AssertionError('Network is forbidden in this synthetic test')
    monkeypatch.setattr(socket.socket, 'connect', forbidden)
    monkeypatch.setattr(socket, 'create_connection', forbidden)
    monkeypatch.setenv('GAR_BENCHMARK_BASE', str(workspace))
    spec = importlib.util.spec_from_file_location('_test_stellar_prf_by_parity_open', ROOT/'examples/validate_stellar_prf_by_parity_open.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def _write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2)+'\n', encoding='utf-8')


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _factors(case):
    return tuple(case[name] for name in ('C', 'F', 'P', 'N'))


def _analytic_image(case):
    """FR : Intégrer chaque pixel par erf, avec les facteurs fixés au plan.
    EN: Integrate pixels with erf using planned factors, not generated answers.
    Pixel coordinates are (x,y); parity order is (y modulo 2,x modulo 2).
    The 200000 ADU coefficient multiplies a unit-integral Gaussian per parity.
    """
    c, f, p, _ = _factors(case)
    origin_x, origin_y = [(40.25, 40.75), (41.60, 41.10)][p]
    result = np.full((81, 81), 8000., dtype=np.float64)
    for row in range(81):
        for column in range(81):
            parity = 2*(row % 2)+column % 2
            centre_x = origin_x + (0 if c == 0 else (-1 if parity in (0, 3) else 1))
            sigma = 2. if f == 0 else (1., 2., 3., 2.)[parity]
            def axis(value, centre):
                return .5*(math.erf((value+.5-centre)/(sigma*math.sqrt(2)))
                            - math.erf((value-.5-centre)/(sigma*math.sqrt(2))))
            result[row, column] += 200000.*axis(column, centre_x)*axis(row, origin_y)
    return result


def test_specification_has_exact_crossing_guides_seeds_and_no_model_import(diagnostic, monkeypatch):
    original = builtins.__import__
    def guarded(name, *args, **kwargs):
        if name.startswith(('photutils', 'scipy')) or name in ('pixel_integrated_prf', 'guided_stellar_prf_wide_start', 'guided_stellar_prf_by_parity'):
            raise AssertionError('Specification imported fitting machinery')
        return original(name, *args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', guarded)
    specification = diagnostic.build_specification()
    assert specification == diagnostic.build_specification()
    cases = specification['cases']
    assert len(cases) == len({case['case_id'] for case in cases}) == 32
    assert [case['case_id'] for case in cases] == [f'C{c}-F{f}-P{p}-N{n}'
        for p, c, f, n in itertools.product(range(2), range(2), range(2), range(4))]
    assert {_factors(case) for case in cases} == set(itertools.product(range(2), range(2), range(2), range(4)))
    assert sum(case['N'] == 0 for case in cases) == 8
    for case in cases:
        assert all(type(case[name]) is int for name in ('C', 'F', 'P', 'N'))
        assert case['guide'] == dict(zip(('x', 'y'), [(40.25, 40.75), (41.60, 41.10)][case['P']]))
        if case['N']:
            assert case['seed'] == 2026121507+10*case['P']+case['N']
        else:
            assert case['seed'] is None
        origin_x, origin_y = [(40.25, 40.75), (41.60, 41.10)][case['P']]
        offsets = [0]*4 if case['C'] == 0 else [-1, 1, 1, -1]
        assert case['centres_xy'] == [[origin_x+offset, origin_y] for offset in offsets]
        assert case['sigmas_pixels'] == ([2]*4 if case['F'] == 0 else [1, 2, 3, 2])
    assert specification['physical_colour_mapping'] is False
    assert specification['common_centre_defined'] is False
    assert specification['criteria'] == dict(profiles_expected=32, centres_expected=128, maximum_centre_error_pixels=.5, maximum_median_bias_norm_pixels=.15)


@pytest.mark.parametrize('factors', list(itertools.product(range(2), range(2), range(2))))
def test_noiseless_integral_matches_independent_erf_per_pixel(diagnostic, factors):
    case = next(row for row in diagnostic.build_specification()['cases'] if _factors(row) == (*factors, 0))
    rendered = diagnostic.render_case(case)
    actual = rendered['image']
    assert actual.shape == (81, 81) and actual.dtype == np.dtype('float64')
    assert np.isfinite(actual).all()
    assert rendered['max_gl32_gl64_adu'] <= .0001
    np.testing.assert_allclose(actual, _analytic_image(case), rtol=0, atol=1e-7)


def test_noise_is_paired_across_factors_and_independent_between_seeds(diagnostic):
    """FR : Le bruit est identique à P/N fixés, malgré C/F différents.
    EN: Noise is paired at fixed P/N, independent across the six seeded groups.
    Subtraction uses a rounding allowance because scene intensities differ.
    """
    cases = diagnostic.build_specification()['cases']
    rendered = {_factors(case): diagnostic.render_case(case)['image'] for case in cases}
    representatives = []
    for p, n in itertools.product(range(2), range(1, 4)):
        reference = rendered[0, 0, p, n]-rendered[0, 0, p, 0]
        assert 230 < float(reference.std()) < 270
        assert abs(float(reference.mean())) < 15
        for c, f in itertools.product(range(2), range(2)):
            np.testing.assert_allclose(rendered[c, f, p, n]-rendered[c, f, p, 0], reference, rtol=0, atol=1e-10)
        representatives.append(reference)
    for left, right in itertools.combinations(representatives, 2):
        assert not np.array_equal(left, right)
        assert abs(float(np.corrcoef(left.ravel(), right.ravel())[0, 1])) < .06


def _fake_profile(guide, *, c=0, refused_group=None, error=0.):
    """FR : Faux profils pour les gardes IO, pas une preuve de récupération.
    EN: Fake profiles test IO guards, never actual numerical recovery.
    """
    groups = []
    for index in range(4):
        refused = index == refused_group
        offset = 0 if c == 0 else (-1 if index in (0, 3) else 1)
        centre = [guide['x']+offset+error, guide['y']]
        covariance = [[.01, 0.], [0., .01]]
        cases = [dict(case_id=name, status='accepted', accepted=True, centre_native_pixels=list(centre),
            formal_centre_covariance_pixels2=copy.deepcopy(covariance),
            centre_max_standard_error_pixels=.1, refusal_reasons=[]) for name in VARIANTS]
        if refused:
            for i, row in enumerate(cases):
                row.update(accepted=False, status='refused' if i == 0 else 'not_run_primary_refused',
                    centre_native_pixels=None, formal_centre_covariance_pixels2=None,
                    centre_max_standard_error_pixels=None, refusal_reasons=['primary_refused'])
        groups.append(dict(group_id=f'parity_{index//2}{index%2}', parity_yx=[index//2, index%2],
            accepted=not refused, status='refused' if refused else 'accepted',
            centre_native_pixels=None if refused else list(centre),
            formal_centre_covariance_pixels2=None if refused else covariance,
            centre_max_standard_error_pixels=None if refused else .1, cases=cases,
            refusal_reasons=['primary_refused'] if refused else []))
    accepted = all(g['accepted'] for g in groups)
    return dict(profile_id='guided_stellar_prf_by_parity_v1', guide=dict(guide), groups=groups,
        accepted=accepted, status='accepted' if accepted else 'refused',
        refusal_reasons=[] if accepted else ['one_or_more_groups_refused'],
        common_centre_defined=False, intergroup_covariance_available=False)


@pytest.fixture
def light(diagnostic, monkeypatch):
    provenance = dict(sources={'synthetic-source.py': 'a'*64}, libraries={'synthetic': dict(version='test')})
    monkeypatch.setattr(diagnostic, '_profile', lambda: copy.deepcopy(provenance))
    def render(case):
        # FR : Marqueur de test hors vignette ; aucune donnée scientifique.
        # EN: Test-only marker outside the cutout; this is not scientific data.
        image = np.full((81, 81), 8000., dtype=np.float64)
        image[0, 0] += case['C']
        return dict(image=image, max_gl32_gl64_adu=0.)
    monkeypatch.setattr(diagnostic, 'render_case', render)
    engine = SimpleNamespace(PARAMETERS=dict(profile_id='guided_stellar_prf_by_parity_v1',
        initial_sigma_pixels=3.5), fit_star=lambda image, guide: _fake_profile(guide, c=int(image[0, 0]-8000)))
    monkeypatch.setattr(diagnostic, '_engine', lambda: engine)
    return diagnostic


@pytest.fixture
def prepared(light, workspace):
    output = workspace/'local/prepared'
    manifest = light.prepare(output)
    return output/'manifest.json', manifest


@pytest.fixture
def predicted(light, prepared, workspace):
    path, _ = prepared
    output = workspace/'local/predicted'
    report = light.predict(path, output)
    assert report['complete'] is True and report['exit_code'] == 0
    return output/'predictions.json', report


def test_prepare_pins_new_sources_and_32_separate_answers(light, prepared):
    path, manifest = prepared
    assert manifest['complete'] is True and manifest['exit_code'] == 0
    assert len(manifest['cases']) == len(list((path.parent/'arrays').glob('*.npy'))) == 32
    for key in ('specification', 'truth'):
        assert manifest[key]['sha256'] == _sha(path.parent/manifest[key]['path'])
    for row in manifest['cases']:
        assert row['sha256'] == _sha(path.parent/row['path'])
        assert 'centres_xy' not in row
    assert len(_json(path.parent/'truth.json')['cases']) == 32


def test_one_fit_and_decode_per_image_retains_640_states_without_reading_answers(light, prepared, workspace, monkeypatch):
    path, manifest = prepared
    reader, calls, decodes = light._load, [], []
    def guarded(filename):
        assert Path(filename) != path.parent/'truth.json', 'Prediction read the answer JSON'
        return reader(filename)
    monkeypatch.setattr(light, '_load', guarded)
    array_reader = light._read_array
    def decoded(filename):
        decodes.append(str(filename))
        return array_reader(filename)
    monkeypatch.setattr(light, '_read_array', decoded)
    def fitted(image, guide):
        calls.append(dict(guide))
        return _fake_profile(guide, c=int(image[0, 0]-8000), refused_group=1 if len(calls) == 1 else None)
    light._engine().fit_star = fitted
    output = workspace/'local/single-read'
    report = light.predict(path, output)
    assert report['complete'] is True and report['exit_code'] == 0
    assert calls == [r['guide'] for r in manifest['cases']]
    assert len(decodes) == len(set(decodes)) == 32
    assert sum(len(g['cases']) for r in report['results'] for g in r['profile']['groups']) == 640
    assert [g['accepted'] for g in report['results'][0]['profile']['groups']] == [True, False, True, True]
    assert len(list(output.glob('progress-*.json'))) == 32
    seal = _json(output/'prediction-seal.json')
    assert seal['complete'] is True and seal['predictions_sha256'] == _sha(output/'predictions.json')


def test_compare_uses_own_group_truth_and_declared_open_targets(light, prepared, predicted, workspace):
    path, _ = prepared
    prediction, _ = predicted
    report = light.compare(path, prediction, workspace/'local/comparison')
    assert report['complete'] is report['open_targets_passed'] is True and report['exit_code'] == 0
    assert (report['case_count'], report['group_count'], report['variant_state_count']) == (32, 128, 640)
    assert report['accepted'] == 32 and report['accepted_centres'] == 128
    assert report['maximum_accepted_centre_error_pixels'] == report['median_accepted_centre_bias_norm_pixels'] == 0
    assert report['common_centre_defined'] is report['intergroup_covariance_available'] is False
    assert report['reserved_validation'] is report['real_images_authorized'] is report['real_physical_cause_demonstrated'] is False
    for row in report['results']:
        assert all(group['centre_error_pixels'] == [0., 0.] for group in row['groups'])
        assert len(row['intergroup_separations']) == 6
        assert all(value['descriptive_only'] is True for value in row['intergroup_separations'])
        assert 'centre_native_pixels' not in row


@pytest.mark.parametrize('kind', ['refusal', 'error'])
def test_open_target_failure_keeps_complete_report_and_returns_two(light, prepared, workspace, kind):
    path, _ = prepared
    light._engine().fit_star = lambda image, guide: _fake_profile(guide,
        c=int(image[0, 0]-8000), refused_group=0 if kind == 'refusal' else None,
        error=1. if kind == 'error' else 0.)
    output = workspace/'local/target-failure-prediction'
    assert light.predict(path, output)['complete'] is True
    report = light.compare(path, output/'predictions.json', workspace/'local/target-failure-comparison')
    assert report['complete'] is True and report['open_targets_passed'] is False and report['exit_code'] == 2
    assert _json(workspace/'local/target-failure-comparison/comparison.json') == report
    assert report['target_checks']['centres' if kind == 'refusal' else 'maximum_error'] is False


@pytest.mark.parametrize('artifact', ['array', 'specification', 'source'])
def test_changed_preflight_evidence_stops_before_decode(light, prepared, workspace, monkeypatch, artifact):
    path, manifest = prepared
    if artifact == 'source':
        monkeypatch.setattr(light, '_profile', lambda: dict(sources={}, libraries={}))
    else:
        target = path.parent/(manifest['cases'][0]['path'] if artifact == 'array' else 'specification.json')
        with target.open('ab') as stream:
            stream.write(b'changed')
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded changed evidence')
    monkeypatch.setattr(light, '_read_array', forbidden)
    output = workspace/'local/rejected-preflight'
    with pytest.raises(ValueError):
        light.predict(path, output)
    assert not output.exists()


@pytest.mark.parametrize('fault', ['missing_case', 'duplicate_case', 'boolean_factor'])
def test_changed_manifest_ledger_is_refused_before_decode(light, prepared, workspace, monkeypatch, fault):
    path, manifest = prepared
    if fault == 'missing_case':
        manifest['cases'].pop()
    elif fault == 'duplicate_case':
        manifest['cases'][1] = copy.deepcopy(manifest['cases'][0])
    else:
        manifest['cases'][0]['factors']['C'] = False
    _write(path, manifest)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded an invalid ledger')
    monkeypatch.setattr(light, '_read_array', forbidden)
    with pytest.raises(ValueError):
        light.predict(path, workspace/'local/invalid-ledger')


def test_generation_failure_preserves_partial_arrays_without_publishing_manifest(light, workspace, monkeypatch):
    renderer, calls = light.render_case, []
    def failing(case):
        calls.append(1)
        if len(calls) == 3:
            raise RuntimeError('Synthetic generation interruption')
        return renderer(case)
    monkeypatch.setattr(light, 'render_case', failing)
    output = workspace/'local/partial-generation'
    with pytest.raises(RuntimeError):
        light.prepare(output)
    assert not (output/'manifest.json').exists()
    failure = _json(output/'failure.json')
    assert failure['complete'] is False and failure['exit_code'] == 2
    assert len(failure['completed_case_ids']) == len(list((output/'arrays').glob('*.npy'))) == 2


def test_existing_prediction_and_comparison_outputs_are_never_overwritten(light, prepared, predicted, workspace):
    path, _ = prepared
    prediction, _ = predicted
    before = _sha(prediction)
    with pytest.raises(ValueError):
        light.predict(path, prediction.parent)
    assert _sha(prediction) == before
    output = workspace/'local/existing-comparison'
    output.mkdir()
    sentinel = output/'keep.txt'
    sentinel.write_text('preserve this evidence', encoding='utf-8')
    with pytest.raises(ValueError):
        light.compare(path, prediction, output)
    assert sentinel.read_text(encoding='utf-8') == 'preserve this evidence'
    assert not (output/'comparison.json').exists()


@pytest.mark.parametrize('fault', ['missing_group', 'global_centre', 'missing_case', 'bad_covariance', 'inconsistent_state'])
def test_invalid_group_contract_keeps_incomplete_ledger(light, prepared, workspace, fault):
    path, _ = prepared
    def fitted(image, guide):
        profile = _fake_profile(guide)
        if fault == 'missing_group':
            profile['groups'].pop()
        elif fault == 'global_centre':
            profile['centre_native_pixels'] = [guide['x'], guide['y']]
        elif fault == 'missing_case':
            profile['groups'][0]['cases'].pop()
        elif fault == 'bad_covariance':
            profile['groups'][0]['cases'][0]['formal_centre_covariance_pixels2'] = [[1., 2.], [2., 1.]]
        else:
            profile['groups'][0]['cases'][0]['status'] = 'refused'
        return profile
    light._engine().fit_star = fitted
    output = workspace/'local/incomplete'
    result = light.predict(path, output)
    assert result['complete'] is False and result['exit_code'] == 2 and result['results'] == []
    assert _json(output/'prediction-seal.json')['complete'] is False
    with pytest.raises(ValueError):
        light.compare(path, output/'predictions.json', workspace/'local/incomplete-comparison')


@pytest.mark.parametrize('fault', ['exception', 'source', 'array', 'manifest'])
def test_interruption_or_late_input_mutation_is_never_normal(light, prepared, workspace, monkeypatch, fault):
    path, manifest = prepared
    calls = []
    def fitted(image, guide):
        calls.append(1)
        if len(calls) == 3:
            if fault == 'exception':
                raise RuntimeError('Synthetic interrupted fit')
            if fault == 'source':
                monkeypatch.setattr(light, '_profile', lambda: dict(sources={}, libraries={}))
            else:
                target = path if fault == 'manifest' else path.parent/manifest['cases'][0]['path']
                with target.open('ab') as stream:
                    stream.write(b' ')
        return _fake_profile(guide, c=int(image[0, 0]-8000))
    light._engine().fit_star = fitted
    output = workspace/'local/interrupted'
    report = light.predict(path, output)
    assert report['complete'] is False and report['exit_code'] == 2
    assert len(report['results']) == (2 if fault == 'exception' else 32)
    assert _json(output/'prediction-seal.json')['complete'] is False
    assert len(list(output.glob('progress-*.json'))) == len(report['results'])


@pytest.mark.parametrize('fault', ['prediction', 'seal', 'truth', 'short_ledger', 'source'])
def test_comparison_checks_modified_or_resigned_incomplete_artifacts(light, prepared, predicted, workspace, monkeypatch, fault):
    path, _ = prepared
    prediction, report = predicted
    seal_path = prediction.parent/'prediction-seal.json'
    seal = _json(seal_path)
    if fault in ('prediction', 'truth'):
        target = prediction if fault == 'prediction' else path.parent/'truth.json'
        with target.open('ab') as stream:
            stream.write(b' ')
    elif fault == 'seal':
        seal['case_ids'][0] = 'not-in-manifest'
        _write(seal_path, seal)
    elif fault == 'short_ledger':
        report['results'].pop()
        _write(prediction, report)
        seal['predictions_sha256'] = _sha(prediction)
        _write(seal_path, seal)
    else:
        monkeypatch.setattr(light, '_profile', lambda: dict(sources={}, libraries={}))
    output = workspace/'local/rejected-comparison'
    with pytest.raises(ValueError):
        light.compare(path, prediction, output)
    assert not output.exists()


@pytest.mark.parametrize('artifact', ['manifest', 'seal', 'truth', 'array'])
def test_comparison_rechecks_late_mutations_after_final_profile(light, prepared, predicted, workspace, monkeypatch, artifact):
    path, manifest = prepared
    prediction, _ = predicted
    previous, calls = light._profile, []
    def profile():
        calls.append(1)
        if len(calls) == 2:
            target = {'manifest': path, 'seal': prediction.parent/'prediction-seal.json',
                      'truth': path.parent/'truth.json', 'array': path.parent/manifest['cases'][0]['path']}[artifact]
            with target.open('ab') as stream:
                stream.write(b' ')
        return previous()
    monkeypatch.setattr(light, '_profile', profile)
    output = workspace/'local/late-comparison'
    with pytest.raises(ValueError):
        light.compare(path, prediction, output)
    assert not (output/'comparison.json').exists()


@pytest.mark.parametrize('kind', ['outside', 'not_local', 'existing', 'traversal'])
def test_output_must_be_new_and_inside_declared_local_base(light, workspace, kind):
    output = {'outside': workspace.parent/'outside', 'not_local': workspace/'other',
              'existing': workspace/'local', 'traversal': workspace/'local/../escape'}[kind]
    with pytest.raises(ValueError):
        light.prepare(output)


@pytest.mark.parametrize('method', ['is_symlink', 'is_junction'])
def test_link_predicate_is_refused_without_creating_actual_windows_junction(light, workspace, monkeypatch, method):
    """FR : Prédicats simulés seulement ; pas un test d'intégration Windows.
    EN: Simulated predicates only, not an actual Windows integration test.
    """
    parent = workspace/'local/linked'
    original = getattr(Path, method, lambda path: False)
    monkeypatch.setattr(Path, method, lambda path: path == parent or original(path), raising=False)
    with pytest.raises(ValueError):
        light.prepare(parent/'output')
    assert not parent.exists()


@pytest.mark.parametrize('raw', ['{"case":1,"case":2}', '{"case":NaN}'])
def test_duplicate_and_nonfinite_json_are_refused(light, workspace, raw):
    path = workspace/'local/invalid.json'
    path.write_text(raw, encoding='utf-8')
    with pytest.raises(ValueError):
        light._load(path)
