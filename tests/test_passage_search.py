# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Oracles fictifs, refus et absence de réglage.
EN: Synthetic oracles, refusals and no tuning. No observation is used.
"""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pytest

from gar import passage_search as engine
from gar.archive_detection import SearchLimitError, PROFILES, STREAK_PARAMETERS

spec = importlib.util.spec_from_file_location('passage_test_demo', Path(__file__).parents[1]/'examples/passage_search_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def declared_models(ids, transforms=None):
    """FR : Modèles d'entrée déclarés, pas mesures réelles.
    EN: Declared test input models, not real measurements. When supplied,
    transformations come from the synthetic generator, outside search.
    """
    result = {}
    for i, fid in enumerate(ids):
        t = transforms[i] if transforms else {}
        result[fid] = dict(rotation_matrix=t.get('source_to_reference_rotation', np.eye(2).tolist()),
            translation_pixels=t.get('source_to_reference_translation', [0., 0.]),
            reference_frame_id=ids[0], units='native_pixels', model_usable=True)
        if i == 0:
            result[fid]['reference_identity'] = True
        else:
            result[fid].update(strict_criteria_passed=True, training_indices=list(range(20)),
                control_indices=list(range(20, 30)), metrics=dict(training=dict(matches=20),
                control=dict(matches=10, median_pixels=.5, p95_pixels=1., grid_cells_occupied=6, quadrants_occupied=4)))
    return result


def test_known_mover_native_coordinates_unchanged_inputs_and_no_stellar_refit():
    images, transforms, truth = demo.render()
    ids = [str(i) for i in range(8)]
    models = declared_models(ids, transforms)
    before, old_models = [a.copy() for a in images], deepcopy(models)
    parameters = deepcopy((PROFILES, STREAK_PARAMETERS, engine.PROCESSING_PARAMETERS))
    events = []
    with (patch('gar.registration.detect', side_effect=AssertionError('No stellar detection')),
            patch('gar.archive_processing.fit_registration', side_effect=AssertionError('No fit')),
            patch('gar.archive_processing._aligned_plane', side_effect=AssertionError('No interpolation'))):
        result = engine.search(images, np.arange(8)*11, ids, models, events.append)
    assert result['search_complete'] and result['proposal_count'] == 1
    candidate = result['candidates'][0]
    assert candidate['kind'] == 'point' and len(candidate['points']) == 8
    for p in candidate['points']:
        i = ids.index(p['frame_id'])
        assert np.linalg.norm(np.array([p['x'], p['y']])-truth[i]['native_position']) < 1
        assert np.linalg.norm(np.array([p['aligned_x'], p['aligned_y']])-truth[i]['common_native_position']) < 1
    assert np.allclose(candidate['velocity_pixels_per_declared_second'], np.array([2, 1])/11, atol=.01)
    assert all(np.array_equal(a, b) for a, b in zip(images, before)) and models == old_models
    assert parameters == (PROFILES, STREAK_PARAMETERS, engine.PROCESSING_PARAMETERS)
    assert not result['physical_identity_established'] and not result['clock_qualified']
    assert events[0]['status'] == 'searching' and events[-1]['status'] == 'complete'
    assert events[0]['candidates'] == []


def test_known_geometric_area_and_disjoint_fields_keep_streak_search(monkeypatch):
    ids = list('abcdefgh')
    models = declared_models(ids)
    # Analytic oracle: 64x64 native => centres16.5,...46.5 on each axis.
    assert engine.common_field((64, 64), list(models.values()))['reference_reduced_pixels'] == 16*16
    models['b']['translation_pixels'] = [200., 0.]
    calls = []
    monkeypatch.setattr(engine, 'detect_streaks', lambda a: (calls.append(a.shape) or ([], {})))
    monkeypatch.setattr(engine, 'detect_features', lambda *a: pytest.fail('No common field'))
    result = engine.search([np.ones((64, 64))]*8, np.arange(8), ids, models)
    assert len(calls) == 8 and result['common_field']['reference_reduced_pixels'] == 0
    assert result['profiles']['point']['reason'] == 'empty_geometric_common_field'
    assert result['profiles']['diffuse']['status'] == 'unavailable'
    assert result['profiles']['streak']['status'] == 'complete' and not result['search_complete']


def test_common_field_uses_all_inverse_transforms_before_association(monkeypatch):
    ids = list('abcdefgh')
    models = declared_models(ids)
    models['b']['translation_pixels'] = [20., 0.]
    monkeypatch.setattr(engine, 'detect_features', lambda *a: (np.array([[10., 15.], [20., 15.]]), {}))
    catalogues = []
    monkeypatch.setattr(engine, 'associate_tracks', lambda cats, *a: (catalogues.append(cats) or ([], {})))
    monkeypatch.setattr(engine, 'detect_streaks', lambda a: ([], {}))
    result = engine.search([np.ones((100, 100))]*8, np.arange(8), ids, models)
    assert result['search_complete']
    # Reference centre20.5 is outside source-b's field;40.5 is inside.
    assert np.array_equal(catalogues[0][0], [[20., 15.]])
    assert result['profiles']['point']['frames'][0]['selected_detection_indices'] == [1]


def test_hypothesis_cap_remains_incomplete_and_other_profiles_continue(monkeypatch):
    ids = list('abcdefgh')
    monkeypatch.setattr(engine, 'detect_features', lambda *a: (np.empty((0, 2)), {}))
    def capped(cats, times, profile):
        if profile == 'point':
            raise SearchLimitError('declared test cap', hypotheses=100001, maximum_hypotheses=100000)
        return [], {'search_complete': True}
    monkeypatch.setattr(engine, 'associate_tracks', capped)
    monkeypatch.setattr(engine, 'detect_streaks', lambda a: ([], {}))
    result = engine.search([np.ones((64, 64))]*8, np.arange(8), ids, declared_models(ids))
    assert result['status'] == 'partial' and result['proposal_count'] == 0
    assert result['profiles']['point']['limit_details']['maximum_hypotheses'] == 100000
    assert result['profiles']['point']['status'] == 'unavailable'
    assert result['profiles']['diffuse']['status'] == result['profiles']['streak']['status'] == 'complete'


@pytest.mark.parametrize('case', ['order', 'identity', 'threshold', 'count'])
def test_bad_contract_rejected_before_search(monkeypatch, case):
    ids = list('abcdefgh')
    models = declared_models(ids)
    times = np.arange(8)
    if case == 'order': times[3] = times[2]
    if case == 'identity': models['a']['reference_identity'] = False
    if case == 'threshold': models['b']['metrics']['control']['matches'] = 9
    if case == 'count': ids[-1] = ids[0]
    monkeypatch.setattr(engine, 'intensity', lambda a: pytest.fail('Must reject before plane conversion'))
    with pytest.raises(ValueError):
        engine.search([np.ones((64, 64))]*8, times, ids, models)


def test_detection_refusal_retains_all_epochs_and_no_partial_track_association(monkeypatch):
    ids = list('abcdefgh')
    calls = []
    def detect(a, profile):
        calls.append(profile)
        if profile == 'point' and calls.count(profile) == 2:
            raise ValueError('unmeasurable_noise')
        return np.empty((0, 2)), {}
    monkeypatch.setattr(engine, 'detect_features', detect)
    monkeypatch.setattr(engine, 'associate_tracks', lambda cats, times, profile: ([], {'profile': profile}))
    monkeypatch.setattr(engine, 'detect_streaks', lambda a: ([], {}))
    result = engine.search([np.ones((64, 64))]*8, np.arange(8), ids, declared_models(ids))
    assert len(calls) == 16 and len(result['profiles']['point']['frames']) == 8
    assert result['profiles']['point']['reason'] == 'incomplete_detection_catalogues'
    assert 'association' not in result['profiles']['point'] and result['status'] == 'partial'


def test_resource_failure_propagates_with_last_progress(monkeypatch):
    ids = list('abcdefgh')
    events = []
    def fail(*a): raise MemoryError('test resource interruption')
    monkeypatch.setattr(engine, 'detect_features', fail)
    with pytest.raises(MemoryError):
        engine.search([np.ones((64, 64))]*8, np.arange(8), ids, declared_models(ids), events.append)
    assert events[-1]['profiles']['point']['frames'][0]['status'] == 'running'


def test_frozen_model_search_matches_historical_pipeline_on_synthetic_images():
    """FR : Contrôler la compatibilité, sans remplacer le moteur historique.
    EN: Check compatibility without replacing the historical engine. The old
    pipeline fits its own models; the new wrapper receives those frozen models.
    """
    from gar.archive_processing import process_window
    images, _, _ = demo.render()
    ids, times = list('abcdefgh'), (np.arange(8)*11).tolist()
    historical = process_window(images, times, ids)
    current = engine.search(images, times, ids, historical['frames_models'])
    assert historical['status'] == 'analysed' and current['search_complete']
    assert [c['kind'] for c in current['candidates']] == [c['kind'] for c in historical['candidates']]
    for profile in ('point', 'diffuse'):
        assert current['profiles'][profile]['association'] == historical['diagnostics'][profile]['association']
    for old, new in zip(historical['candidates'], current['candidates']):
        assert old['detection'] == new['detection']
        assert np.allclose([[p['x'], p['y']] for p in old['points']], [[p['x'], p['y']] for p in new['points']], atol=1e-10)
