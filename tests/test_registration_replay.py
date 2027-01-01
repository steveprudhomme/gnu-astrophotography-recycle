# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Géométrie connue, appels bornés et cache exclu.
EN: Known geometry, bounded calls and cache exclusion. All images are synthetic.
"""
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pytest

from gar import registration_replay as replay
from gar.registration import PARAMETERS, CRITERIA

spec = importlib.util.spec_from_file_location('replay_demo', Path(__file__).parents[1]/'examples/registration_replay_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


@pytest.fixture(scope='module')
def measured():
    """FR : Exécuter les vraies fonctions une fois. EN: Run actual functions once."""
    images, truth = demo.render()
    ids = [f'fictional-{i}' for i in range(8)]
    before = [hashlib.sha256(a.tobytes()).hexdigest() for a in images]
    constants = deepcopy((PARAMETERS, CRITERIA))
    with patch.object(replay, 'detect', wraps=replay.detect) as detector, \
            patch.object(replay, 'fit_registration', wraps=replay.fit_registration) as fitter, \
            patch('gar.archive_processing.process_window', side_effect=AssertionError('no mobile search')):
        result = replay.replay(images, ids)
    assert detector.call_count == 8 and fitter.call_count == 7
    assert before == [hashlib.sha256(a.tobytes()).hexdigest() for a in images]
    assert constants == (PARAMETERS, CRITERIA)
    return result, truth


def test_native_replay_recovers_known_synthetic_transforms(measured):
    result, truth = measured
    assert result['registration_passed'] and result['status'] == 'registration_complete'
    assert result['frames'][0]['model_status'] == 'reference_identity'
    assert not result['reference_is_a_control'] and not result['clock_qualified']
    for row, known in zip(result['frames'][1:], truth[1:]):
        assert row['model_status'] == 'accepted'
        assert all(g['status'] == 'pass' for g in row['criteria_check']['gates'].values())
        points = np.asarray(known['source_centres'])
        predicted = points@np.asarray(row['model']['rotation_matrix']).T+row['model']['translation_pixels']
        # FR : Oracle fictif indépendant des six seuils d'admission.
        # EN: Fictional oracle independent of the six admission thresholds.
        assert np.linalg.norm(predicted-known['reference_centres'], axis=1).max() < .5
    assert not result['new_candidate_search'] and not result['COM01_executed']


def test_cached_models_are_comparison_only_and_frozen_result_unchanged(measured):
    result, _ = measured
    historical = dict(frame_ids=result['frame_ids'], frames_models={
        r['frame_id']: deepcopy(r['model']) for r in result['frames']})
    before = json.dumps(result, sort_keys=True)
    exact = replay.compare_saved(result, historical)
    assert all(r['exact_model_equal'] for r in exact['frames'])
    historical['frames_models'][result['frame_ids'][1]]['metrics']['control']['p95_pixels'] += 100
    with patch.object(replay, 'detect', side_effect=AssertionError('no detection')), \
            patch.object(replay, 'fit_registration', side_effect=AssertionError('no fit')):
        changed = replay.compare_saved(result, historical)
    assert changed['frames'][1]['maximum_numeric_difference'] == pytest.approx(100)
    assert not changed['frames'][1]['exact_model_equal']
    assert before == json.dumps(result, sort_keys=True)
    assert not changed['historical_models_used_for_fitting']


def test_boolean_and_numeric_types_are_not_exactly_equal(measured):
    result, _ = measured
    historical = dict(frame_ids=result['frame_ids'], frames_models={r['frame_id']: deepcopy(r['model']) for r in result['frames']})
    historical['frames_models'][result['frame_ids'][1]]['model_usable'] = 1
    assert not replay.compare_saved(result, historical)['frames'][1]['exact_model_equal']


def test_detection_refusal_blocks_all_fits_and_preserves_other_detections():
    images = [np.zeros((64, 64)) for _ in range(8)]
    answers = [(np.array([[20., 20.], [40., 40.], [20., 40.]]), {}) for _ in range(8)]
    answers[2] = ValueError('fictional detection refusal')
    with patch.object(replay, 'detect', side_effect=answers) as detector, \
            patch.object(replay, 'fit_registration', side_effect=AssertionError('no fit')):
        result = replay.replay(images, [str(i) for i in range(8)])
    assert detector.call_count == 8 and result['fit_calls'] == 0
    assert result['status'] == 'blocked_detection' and result['fit_performed'] is False
    assert result['frames'][2]['detection_status'] == 'refused'
    assert all(r['model_status'] == 'not_run_detection_incomplete' for r in result['frames'])


def test_fit_exceptions_are_seven_predeclared_trials_without_retry(measured):
    good, _ = measured
    detections = [(np.array(r['native_centres']), r['statistics']) for r in good['frames']]
    models = [deepcopy(r['model']) for r in good['frames'][1:]]
    models[1] = ValueError('fictional fit refusal')
    models[4]['model_usable'] = models[4]['strict_criteria_passed'] = False
    with patch.object(replay, 'detect', side_effect=detections), \
            patch.object(replay, 'fit_registration', side_effect=models) as fitter:
        result = replay.replay([np.zeros((512, 512))]*8, good['frame_ids'])
    assert fitter.call_count == 7 and not result['registration_passed']
    assert result['frames'][2]['model_status'] == 'refused_exception'
    assert result['frames'][5]['model_status'] == 'refused'
    assert result['frames'][7]['model_status'] == 'accepted'


def test_resource_failure_propagates_with_in_progress_state(measured):
    good, _ = measured
    detections = [(np.array(r['native_centres']), r['statistics']) for r in good['frames']]
    progress = []
    with patch.object(replay, 'detect', side_effect=detections), \
            patch.object(replay, 'fit_registration', side_effect=MemoryError('budget')) as fitter:
        with pytest.raises(MemoryError):
            replay.replay([np.zeros((512, 512))]*8, good['frame_ids'], progress.append)
    assert fitter.call_count == 1 and progress[-1]['frames'][1]['model_status'] == 'fitting'
    assert progress[-1]['fit_calls'] == 1 and progress[-1]['frames'][2]['model_status'] == 'not_run'


@pytest.mark.parametrize('case', ['count', 'duplicate', 'shape', 'nonstring'])
def test_invalid_native_window_refused_before_detection(case):
    images, ids = [np.zeros((64, 64))]*8, [str(i) for i in range(8)]
    if case == 'count': images.pop()
    elif case == 'duplicate': ids[1] = ids[0]
    elif case == 'shape': images[1] = np.zeros((65, 64))
    else: ids[1] = []
    with patch.object(replay, 'detect', side_effect=AssertionError('no detection')):
        with pytest.raises(ValueError): replay.replay(images, ids)
