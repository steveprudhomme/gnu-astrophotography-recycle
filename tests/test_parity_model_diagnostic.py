# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Vérifier les facteurs fictifs et les preuves, sans ancien réservé.
EN: Check open synthetic factors and evidence, without historical reserved data.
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
PRIVATE = Path(os.environ.get('GAR_TEST_TMP_ROOT', str(ROOT/'local/parity-model-test-evidence')))
VARIANTS = ('primary', 'radius_10', 'radius_14', 'dilated_mask',
            'constant_background', 'parity_00', 'parity_01', 'parity_10', 'parity_11')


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
    spec = importlib.util.spec_from_file_location('_test_parity_model_diagnostic', ROOT/'examples/diagnose_parity_model.py')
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
    origin = 40.+p
    result = np.full((81, 81), 8000., dtype=np.float64)
    for row in range(81):
        for column in range(81):
            parity = 2*(row % 2)+column % 2
            centre_x = origin + (0 if c == 0 else (-1 if parity in (0, 3) else 1))
            sigma = 2. if f == 0 else (1., 2., 3., 2.)[parity]
            def axis(value, centre):
                return .5*(math.erf((value+.5-centre)/(sigma*math.sqrt(2)))
                            - math.erf((value-.5-centre)/(sigma*math.sqrt(2))))
            result[row, column] += 200000.*axis(column, centre_x)*axis(row, origin)
    return result


def test_specification_has_exact_crossing_guides_seeds_and_no_model_import(diagnostic, monkeypatch):
    original = builtins.__import__
    def guarded(name, *args, **kwargs):
        if name.startswith(('photutils', 'scipy')) or name in ('pixel_integrated_prf', 'guided_stellar_prf_wide_start'):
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
        assert case['guide'] == dict(x=40.+case['P'], y=40.+case['P'])
        if case['N']:
            assert case['seed'] == 2026121406+10*case['P']+case['N']
        else:
            assert case['seed'] is None
        origin = 40+case['P']
        offsets = [0]*4 if case['C'] == 0 else [-1, 1, 1, -1]
        assert case['centres_xy'] == [[origin+offset, origin] for offset in offsets]
        assert case['sigmas_pixels'] == ([2]*4 if case['F'] == 0 else [1, 2, 3, 2])
    assert specification['physical_colour_mapping'] is False
    assert specification['minimum_refusal_rate'] is None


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


def _fake_profile(guide, *, refused=False):
    """FR : Réponses explicites pour tester les preuves sans lancer de fit.
    EN: Explicit answers test evidence handling without running a real fit.
    """
    cases = [dict(case_id=name, status='accepted', accepted=True,
                  centre_native_pixels=[guide['x'], guide['y']], refusal_reasons=[]) for name in VARIANTS]
    if refused:
        cases[0].update(status='refused', accepted=False, centre_native_pixels=None,
                        refusal_reasons=['synthetic_primary_refusal'])
        for row in cases[1:]:
            row.update(status='not_run_primary_refused', accepted=False,
                       centre_native_pixels=None, refusal_reasons=['primary_refused'])
    return dict(status='refused' if refused else 'accepted', accepted=not refused,
                guide=dict(guide), cases=cases,
                centre_native_pixels=None if refused else [guide['x'], guide['y']],
                refusal_reasons=['primary_refused'] if refused else [],
                stellar_identity_confirmed=False, physical_model_validated=False)


@pytest.fixture
def light(diagnostic, monkeypatch):
    """FR : Isoler les gardes IO de la quadrature et du fit coûteux.
    EN: Isolate IO guards from quadrature and costly fitting.
    Fixed arrays and explicit answers are test doubles, never scientific results.
    """
    provenance = dict(sources={'synthetic-source.py': 'a'*64},
                      libraries={'synthetic-library': dict(version='test', code_sha256='b'*64)})
    monkeypatch.setattr(diagnostic, '_profile', lambda: copy.deepcopy(provenance))
    monkeypatch.setattr(diagnostic, 'render_case', lambda case: dict(
        image=np.full((81, 81), 8000., dtype=np.float64), max_gl32_gl64_adu=0.))
    engine = SimpleNamespace(PARAMETERS=dict(profile_id='guided_stellar_prf_wide_start_v1',
        initial_sigma_pixels=3.5), VARIANTS=VARIANTS, fit_star=lambda image, guide: _fake_profile(guide))
    monkeypatch.setattr(diagnostic, '_engine', lambda: engine)
    return diagnostic


@pytest.fixture
def prepared(light, workspace):
    output = workspace/'local/prepared'
    document = light.prepare(output)
    return output/'manifest.json', document


@pytest.fixture
def predicted(light, prepared, workspace):
    path, _ = prepared
    output = workspace/'local/predicted'
    report = light.predict(path, output)
    assert report['complete'] is True and report['exit_code'] == 0
    return output/'predictions.json', report


def test_prepare_separates_answers_and_pins_all_32_arrays(light, prepared):
    path, manifest = prepared
    assert manifest['complete'] is True and manifest['exit_code'] == 0
    assert len(manifest['cases']) == len(list((path.parent/'arrays').glob('*.npy'))) == 32
    assert _json(path) == manifest
    for key in ('specification', 'truth'):
        pin = manifest[key]
        assert pin['sha256'] == _sha(path.parent/pin['path'])
    for row in manifest['cases']:
        assert row['sha256'] == _sha(path.parent/row['path'])
        assert 'centres_xy' not in row and 'sigmas_pixels' not in row
    answers = _json(path.parent/'truth.json')['cases']
    assert len(answers) == 32
    assert sum(row['common_centre_exists'] for row in answers) == 16


def test_prediction_never_opens_answers_and_records_exactly_one_fit_per_image(light, prepared, workspace, monkeypatch):
    path, manifest = prepared
    reader, calls, decodes = light._load, [], []
    def guarded_reader(filename):
        assert Path(filename) != path.parent/'truth.json', 'Prediction opened the answer JSON'
        return reader(filename)
    monkeypatch.setattr(light, '_load', guarded_reader)
    original_array_reader = light._read_array
    def counted_array(filename):
        decodes.append(str(filename))
        return original_array_reader(filename)
    monkeypatch.setattr(light, '_read_array', counted_array)
    engine = light._engine()
    def fitted(image, guide):
        calls.append(dict(guide))
        assert image.shape == (81, 81)
        return _fake_profile(guide, refused=len(calls) == 1)
    engine.fit_star = fitted
    output = workspace/'local/single-read'
    report = light.predict(path, output)
    assert report['complete'] is True and report['exit_code'] == 0
    assert calls == [row['guide'] for row in manifest['cases']]
    assert len(decodes) == len(set(decodes)) == 32
    assert report['inputs_unchanged'] is report['sources_unchanged'] is True
    assert len(report['results']) == len(list(output.glob('progress-*.json'))) == 32
    refused = report['results'][0]['profile']
    assert refused['accepted'] is False
    assert [row['status'] for row in refused['cases']] == ['refused']+['not_run_primary_refused']*8
    seal = _json(output/'prediction-seal.json')
    assert seal['complete'] is True and seal['predictions_sha256'] == _sha(output/'predictions.json')
    assert seal['case_ids'] == [row['case_id'] for row in manifest['cases']]


def test_compare_distinguishes_common_truth_from_conventional_anchor(light, prepared, predicted, workspace):
    path, _ = prepared
    prediction, _ = predicted
    report = light.compare(path, prediction, workspace/'local/comparison')
    assert report['complete'] is True and report['exit_code'] == 0
    assert report['case_count'] == report['accepted'] == 32
    assert report['minimum_refusal_rate'] is None
    assert report['reserved_validation'] is report['real_physical_cause_demonstrated'] is False
    controls = report['aligned_noiseless_controls']
    assert [row['case_id'] for row in controls] == ['C0-F0-P0-N0', 'C0-F0-P1-N0']
    assert report['controls_require_generation_review'] is False
    for row in report['results']:
        assert row['conventional_anchor_delta_pixels'] == [0., 0.]
        if row['factors']['C'] == 0:
            assert row['common_centre_exists'] is True
            assert row['common_centre_error_pixels'] == [0., 0.]
        else:
            assert row['common_centre_exists'] is False
            assert row['common_centre_error_pixels'] is None
            assert [value['conditional_delta_from_group_truth_pixels']
                    for value in row['parity_diagnostics']] == [[1., 0.], [-1., 0.], [-1., 0.], [1., 0.]]
    assert {key: value['count'] for key, value in report['factors'].items()} == {
        'C0': 16, 'C1': 16, 'F0': 16, 'F1': 16, 'P0': 16, 'P1': 16,
        'N0': 8, 'N1': 8, 'N2': 8, 'N3': 8}


def test_all_refusals_are_complete_results_with_controls_flagged_for_review(light, prepared, workspace):
    """FR : Un refus complet est conservé ; aucun taux arbitraire n'est exigé.
    EN: Complete refusals are retained; no arbitrary refusal rate is required.
    Fake controls test reporting only, not recovery by the actual estimator.
    """
    path, _ = prepared
    light._engine().fit_star = lambda image, guide: _fake_profile(guide, refused=True)
    output = workspace/'local/refused'
    prediction = light.predict(path, output)
    assert prediction['complete'] is True and prediction['exit_code'] == 0
    comparison = light.compare(path, output/'predictions.json', workspace/'local/refused-comparison')
    assert comparison['complete'] is True and comparison['accepted'] == 0
    assert comparison['controls_require_generation_review'] is True
    assert len(comparison['aligned_noiseless_controls']) == 2


@pytest.mark.parametrize('artifact', ['specification', 'array'])
def test_changed_input_is_refused_before_first_decode(light, prepared, workspace, monkeypatch, artifact):
    path, manifest = prepared
    target = path.parent/(manifest['cases'][0]['path'] if artifact == 'array' else 'specification.json')
    with target.open('ab') as stream:
        stream.write(b'changed')
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded a changed input')
    monkeypatch.setattr(light, '_read_array', forbidden)
    output = workspace/'local/rejected-input'
    with pytest.raises(ValueError):
        light.predict(path, output)
    assert not output.exists()


@pytest.mark.parametrize('fault', ['missing_case', 'duplicate_case', 'factor_type', 'guide', 'incomplete'])
def test_manifest_mutation_is_refused_before_any_fit(light, prepared, workspace, monkeypatch, fault):
    path, manifest = prepared
    if fault == 'missing_case':
        manifest['cases'].pop()
    elif fault == 'duplicate_case':
        manifest['cases'][1] = copy.deepcopy(manifest['cases'][0])
    elif fault == 'factor_type':
        manifest['cases'][0]['factors']['C'] = False
    elif fault == 'guide':
        manifest['cases'][0]['guide']['x'] += .25
    else:
        manifest['complete'] = False
    _write(path, manifest)
    def forbidden(*args, **kwargs):
        raise AssertionError('Decoded an invalid manifest')
    monkeypatch.setattr(light, '_read_array', forbidden)
    output = workspace/'local/rejected-manifest'
    with pytest.raises(ValueError):
        light.predict(path, output)
    assert not output.exists()


def test_changed_source_profile_is_refused_before_output(light, prepared, workspace, monkeypatch):
    path, _ = prepared
    monkeypatch.setattr(light, '_profile', lambda: dict(sources={'changed.py': 'c'*64}, libraries={}))
    output = workspace/'local/rejected-source'
    with pytest.raises(ValueError):
        light.predict(path, output)
    assert not output.exists()


@pytest.mark.parametrize('fault', ['exception', 'source', 'array', 'manifest', 'incomplete_profile'])
def test_interruption_or_late_change_preserves_incomplete_prediction(light, prepared, workspace, monkeypatch, fault):
    path, manifest = prepared
    engine, calls = light._engine(), []
    previous_profile = light._profile
    def fitted(image, guide):
        calls.append(1)
        if len(calls) == 3:
            if fault == 'exception':
                raise RuntimeError('Synthetic interrupted fit')
            if fault == 'source':
                monkeypatch.setattr(light, '_profile', lambda: dict(sources={}, libraries={}))
            elif fault == 'array':
                with (path.parent/manifest['cases'][0]['path']).open('ab') as stream:
                    stream.write(b'changed after use')
            elif fault == 'manifest':
                with path.open('a', encoding='utf-8') as stream:
                    stream.write('\n')
            elif fault == 'incomplete_profile':
                answer = _fake_profile(guide)
                answer['cases'].pop()
                return answer
        return _fake_profile(guide)
    engine.fit_star = fitted
    output = workspace/'local/interrupted'
    result = light.predict(path, output)
    assert result['exit_code'] == 2 and result['complete'] is False
    seal = _json(output/'prediction-seal.json')
    assert seal['complete'] is False
    assert seal['predictions_sha256'] == _sha(output/'predictions.json')
    assert len(result['results']) == (2 if fault in ('exception', 'incomplete_profile') else 32)
    assert len(list(output.glob('progress-*.json'))) == len(result['results'])
    monkeypatch.setattr(light, '_profile', previous_profile)
    with pytest.raises(ValueError):
        light.compare(path, output/'predictions.json', workspace/'local/incomplete-comparison')


@pytest.mark.parametrize('fault', ['prediction_bytes', 'seal', 'truth', 'short_ledger', 'source'])
def test_comparison_refuses_modified_seal_answers_or_resigned_incomplete_ledger(light, prepared, predicted, workspace, monkeypatch, fault):
    path, _ = prepared
    prediction, report = predicted
    seal_path = prediction.parent/'prediction-seal.json'
    seal = _json(seal_path)
    if fault == 'prediction_bytes':
        with prediction.open('a', encoding='utf-8') as stream:
            stream.write('\n')
    elif fault == 'seal':
        seal['case_ids'][0] = 'unlisted-case'
        _write(seal_path, seal)
    elif fault == 'truth':
        truth = _json(path.parent/'truth.json')
        truth['cases'][0]['centres_xy'][0][0] += 1
        _write(path.parent/'truth.json', truth)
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


@pytest.mark.parametrize('artifact', ['manifest', 'seal'])
def test_comparison_rechecks_manifest_and_seal_at_final_boundary(light, prepared, predicted, workspace, monkeypatch, artifact):
    """FR : Modifier après lecture ne doit pas produire un bilan normal.
    EN: A change after evidence loading must not produce a normal report.
    """
    path, _ = prepared
    prediction, _ = predicted
    previous, calls = light._profile, []
    def profile():
        calls.append(1)
        if len(calls) == 2:
            target = path if artifact == 'manifest' else prediction.parent/'prediction-seal.json'
            with target.open('a', encoding='utf-8') as stream:
                stream.write('\n')
        return previous()
    monkeypatch.setattr(light, '_profile', profile)
    output = workspace/'local/late-change'
    with pytest.raises(ValueError):
        light.compare(path, prediction, output)
    assert not (output/'comparison.json').exists()


@pytest.mark.parametrize('kind', ['outside', 'not_local', 'existing', 'traversal'])
def test_prepare_refuses_unsafe_or_existing_output(light, workspace, kind):
    outputs = dict(outside=workspace.parent/'outside', not_local=workspace/'other',
                   existing=workspace/'local', traversal=workspace/'local/../escape')
    with pytest.raises(ValueError):
        light.prepare(outputs[kind])


@pytest.mark.parametrize('method', ['is_symlink', 'is_junction'])
def test_path_guard_refuses_linked_parent_without_creating_a_link(light, workspace, monkeypatch, method):
    """FR : Simuler la réponse du système ; aucun vrai lien n'est créé.
    EN: Simulate the filesystem predicate; no real link or junction is created.
    This checks the explicit refusal branch, not Windows junction integration.
    """
    parent = workspace/'local/linked'
    original = getattr(Path, method, lambda path: False)
    monkeypatch.setattr(Path, method, lambda path: path == parent or original(path), raising=False)
    with pytest.raises(ValueError):
        light.prepare(parent/'output')
    assert not parent.exists()


@pytest.mark.parametrize('raw', ['{"case":1,"case":2}', '{"case":NaN}', '{"case":Infinity}'])
def test_ambiguous_or_nonfinite_json_is_refused(light, workspace, raw):
    path = workspace/'local/ambiguous.json'
    path.write_text(raw, encoding='utf-8')
    with pytest.raises(ValueError):
        light._load(path)
