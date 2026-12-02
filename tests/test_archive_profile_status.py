# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester les états de profils avec des images entièrement fictives.

Les doubles de test imposent les branches, sans régler les moteurs ou seuils.
EN: Test profile status with fully synthetic images.
Test doubles select branches without changing detector engines or thresholds.
"""
import copy
import json

import numpy as np
import pytest

from gar import archive_detection as detection
from gar import archive_processing as processing


NOT_REQUESTED = dict(status='not_requested',
                    reason='Recherche profonde séparée, activation explicite requise.')
TIME_REASON = 'Au moins trois temps déclarés utilisables sont requis.'
EARLY_CASES = ['no_times', 'one_frame', 'two_frames', 'registration_refused',
               'registration_error', 'star_detection_error']


def configure(monkeypatch, scenario='normal', *, streaks_available=True):
    """FR : Créer des tableaux petits et des réponses déterministes.

    EN: Create small arrays and deterministic responses; no observations used.
    """
    count = {'one_frame': 1, 'two_frames': 2}.get(scenario, 3)
    images = [np.full((64, 64), 100., dtype=float) for _ in range(count)]
    ids = [f'F{index}' for index in range(count)]
    times = None if scenario == 'no_times' else [10.*i for i in range(count)]
    calls = dict(streaks=0, stars=0, registration=0, deep_search=0)

    def fake_streaks(plane):
        calls['streaks'] += 1
        if not streaks_available:
            raise ValueError('Synthetic streak refusal / Refus fictif de traînée')
        return [dict(endpoints=[[8., 8.], [20., 8.]])], dict(search_complete=True)

    def fake_stars(image):
        calls['stars'] += 1
        if scenario == 'star_detection_error':
            raise ValueError('Synthetic star detection error')
        return np.array([[20., 20.], [40., 20.], [20., 40.]]), None, None

    def fake_registration(points, reference, shape):
        calls['registration'] += 1
        if scenario == 'registration_error':
            failure = ValueError('Synthetic registration error')
            failure.details = dict(synthetic_limit='preserved')
            raise failure
        usable = scenario != 'registration_refused'
        return dict(rotation_matrix=[[1., 0.], [0., 1.]], translation_pixels=[0., 0.],
            model_usable=usable, strict_criteria_passed=usable, units='native_pixels',
            metrics=dict(training=dict(matches=20), control=dict(matches=10 if usable else 9,
                median_pixels=.25, p95_pixels=.5, max_pixels=.75,
                grid_cells_occupied=6, quadrants_occupied=4)))

    def fake_deep(residuals, declared_times, grid):
        calls['deep_search'] += 1
        return [], dict(search_complete=True)

    # FR : Les moteurs sont remplacés par des doubles ; aucun solveur ne tourne.
    # EN: Test doubles replace engines; no registration solver is executed.
    monkeypatch.setattr(detection, 'detect_streaks', fake_streaks)
    monkeypatch.setattr(processing, 'detect', fake_stars)
    monkeypatch.setattr(processing, 'fit_registration', fake_registration)
    monkeypatch.setattr(detection, 'detect_features',
                        lambda plane, profile: (np.empty((0, 2)), dict(synthetic=True)))
    monkeypatch.setattr(detection, 'associate_tracks',
                        lambda catalogues, declared_times, profile: ([], dict(search_complete=True)))
    monkeypatch.setattr(detection, 'shift_stack', fake_deep)
    monkeypatch.setattr(processing, '_aligned_plane', lambda plane, model: plane.copy())
    return images, times, ids, calls


def expected_reason(scenario):
    """FR : Fixer les raisons indépendamment du code. EN: Specify reasons independently."""
    if scenario in ['no_times', 'one_frame', 'two_frames']:
        return TIME_REASON
    return {'registration_refused': 'Recalage refusé pour F1, F2',
            'registration_error': 'Synthetic registration error',
            'star_detection_error': 'Synthetic star detection error'}[scenario]


@pytest.mark.parametrize('scenario', EARLY_CASES)
@pytest.mark.parametrize('enabled', [False, True])
@pytest.mark.parametrize('streaks_available', [False, True])
def test_early_return_distinguishes_not_requested_from_unavailable(monkeypatch, scenario, enabled,
                                                                streaks_available):
    """FR : Une recherche non demandée n'a pas échoué. EN: Unrequested is not failed."""
    images, times, ids, calls = configure(monkeypatch, scenario, streaks_available=streaks_available)
    originals = [image.copy() for image in images]
    result = processing.process_window(images, times, ids, enable_shift_stack=enabled)
    deep = result['diagnostics']['shift_stack']
    if enabled:
        assert deep['status'] == 'unavailable'
        assert deep['reason'] == expected_reason(scenario)
        if scenario == 'registration_error':
            assert deep['limit_details'] == dict(synthetic_limit='preserved')
    else:
        assert deep == NOT_REQUESTED
    assert calls['deep_search'] == 0
    assert result['status'] == ('partial' if streaks_available else 'refused')
    for profile in ['point', 'diffuse']:
        assert result['diagnostics'][profile]['status'] == 'unavailable'
        assert result['diagnostics'][profile]['reason'] == expected_reason(scenario)
    assert len(result['candidates']) == (len(images) if streaks_available else 0)
    assert all(np.array_equal(before, after) for before, after in zip(originals, images))


def without_deep_diagnostic(result):
    """FR : Comparer tout sauf le diagnostic ciblé. EN: Remove only the targeted diagnostic."""
    result = copy.deepcopy(result)
    del result['diagnostics']['shift_stack']
    return result


@pytest.mark.parametrize('scenario', EARLY_CASES)
@pytest.mark.parametrize('streaks_available', [False, True])
def test_early_toggle_changes_no_other_status_candidate_or_model(monkeypatch, scenario, streaks_available):
    """FR : Conserver tous les autres champs. EN: Preserve all other fields."""
    images, times, ids, calls = configure(monkeypatch, scenario, streaks_available=streaks_available)
    disabled = processing.process_window(images, times, ids, enable_shift_stack=False)
    enabled = processing.process_window(images, times, ids, enable_shift_stack=True)
    assert without_deep_diagnostic(disabled) == without_deep_diagnostic(enabled)
    expected_models = (3 if scenario == 'registration_refused' else
                       1 if scenario == 'registration_error' else 0)
    assert len(disabled['frames_models']) == expected_models
    assert calls['deep_search'] == 0


@pytest.mark.parametrize('enabled', [False, True])
@pytest.mark.parametrize('streaks_available', [False, True])
def test_normal_path_keeps_its_existing_requested_profile_behaviour(monkeypatch, enabled, streaks_available):
    """FR : Le parcours normal garde son contrat. EN: Preserve normal-path behaviour."""
    images, times, ids, calls = configure(monkeypatch, streaks_available=streaks_available)
    result = processing.process_window(images, times, ids, enable_shift_stack=enabled)
    assert result['diagnostics']['shift_stack']['status'] == ('complete' if enabled else 'not_requested')
    if not enabled:
        assert result['diagnostics']['shift_stack'] == NOT_REQUESTED
        assert result['shift_stack_requested'] is False
    assert calls['deep_search'] == (1 if enabled else 0)
    assert result['status'] == ('analysed' if streaks_available else 'partial')
    assert all(result['diagnostics'][profile]['status'] == 'complete' for profile in ['point', 'diffuse'])
    assert len(result['frames_models']) == 3


def test_default_is_disabled_even_when_no_times_are_available(monkeypatch):
    """FR : L'option absente reste désactivée. EN: Omitting the option keeps it disabled."""
    images, times, ids, calls = configure(monkeypatch, 'no_times')
    result = processing.process_window(images, times, ids)
    assert result['diagnostics']['shift_stack'] == NOT_REQUESTED
    assert calls['deep_search'] == 0


@pytest.mark.parametrize('enabled', [False, True])
def test_profile_state_propagation_from_small_synthetic_fits_keeps_window_partial(tmp_path, monkeypatch, enabled):
    """FR : Propager les états, pas une réussite inventée. EN: Propagate honest coverage.

    FR : Ces trois FITS sont fabriqués ici ; aucune observation n'est ouverte.
    EN: These three FITS are generated here; no observation is opened.
    """
    from astropy.io import fits
    from gar.archive_survey import run_archive_survey
    from gar.workset import digest

    base = tmp_path/'local'
    inputs = base/'synthetic'
    inputs.mkdir(parents=True)
    records, copies = [], []
    for index in range(3):
        path = inputs/f'fiction-{index}.fit'
        fits.writeto(path, np.full((64, 64), 100+index, dtype=np.int16),
                     fits.Header({'GARSYNTH': True, 'EXPTIME': 5, 'OBJECT': 'fiction'}))
        source = f'Z:/never-open-source/fiction-{index}.fit'
        records.append(dict(path=source, source_identifier=source, hdu=0,
                            kind='individual_candidate', status='header_read'))
        copies.append(dict(source=source, local_copy=path.name, sha256_copy=digest(path)))
    inventory = inputs/'inventory.json'
    workset = inputs/'workset.json'
    inventory.write_text(json.dumps(records), encoding='utf-8')
    workset.write_text(json.dumps(dict(workset_schema_version='1.0', success=True, files=copies)), encoding='utf-8')
    configure(monkeypatch, 'no_times')
    detector = processing.process_window_deep if enabled else processing.process_window
    result = run_archive_survey(inventory, [workset], base/'survey', base,
                                detector=detector, window_size=3, overlap=1)
    assert len(result['windows']) == 3
    assert all(window['status'] == 'partial' for window in result['windows'])
    assert result['summary']['partial_unique_frames'] == 3
    assert not result['summary']['archive_fully_analysed']
    for window in result['windows']:
        assert window['diagnostics']['shift_stack']['status'] == ('unavailable' if enabled else 'not_requested')
    if enabled:
        assert result['summary']['profile_frame_states']['shift_stack'] == dict(unavailable=3)
    else:
        assert 'shift_stack' not in result['summary']['profile_frame_states']
