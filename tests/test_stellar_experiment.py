# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Essais hors réserve. EN: Independent fixtures, never reserved scenes."""
import itertools
import math

import numpy as np
import pytest

from gar.registration import detect
from gar.stellar_experiment import extract, generate_scene, guard_reason, match_truth


def plane():
    """FR : Sources indépendantes du protocole. EN: Sources independent of protocol seeds."""
    y, x = np.indices((128, 128))
    a = np.random.default_rng(817).normal(1000, 8, (128, 128))
    for cx, cy in [(25, 25), (70, 25), (100, 70), (30, 90), (75, 95)]:
        a += 300*np.exp(-((x-cx)**2+(y-cy)**2)/6)
    return a


@pytest.mark.parametrize('kind', ['plain', 'cube', 'mask', 'odd'])
def test_historical_exact_parity(kind):
    a = plane()
    if kind == 'cube':
        a = np.stack([a, a, a])
    elif kind == 'mask':
        a[25, 25] = 65000
        a[4, 4] = np.nan
    elif kind == 'odd':
        a = a[:-1, :-1]
    p, s = extract(a, 2)
    old_p, old_s = detect(a)
    assert np.array_equal(p, old_p)
    assert s == old_s


@pytest.mark.parametrize('a', [np.zeros((64, 64)), np.zeros((8, 8)), np.zeros((2, 64, 64))])
def test_historical_refusals(a):
    with pytest.raises(ValueError) as old:
        detect(a)
    with pytest.raises(ValueError) as new:
        extract(a, 2)
    assert str(old.value) == str(new.value)


def test_only_width_changes_detector_arguments(monkeypatch):
    import gar.stellar_experiment as experiment
    real, seen = experiment.DAOStarFinder, []
    def factory(**kwargs):
        seen.append(kwargs)
        return real(**kwargs)
    monkeypatch.setattr(experiment, 'DAOStarFinder', factory)
    extract(plane(), 2)
    extract(plane(), 3)
    assert seen[0].pop('fwhm') == 2
    assert seen[1].pop('fwhm') == 3
    assert seen[0] == seen[1]


def test_cardinality_before_nearest_distance():
    result = match_truth([[0, 0], [2.9, 0]], [[.1, 0], [-2.9, 0]])
    assert result['pairs'] == [[0, 1], [1, 0]]


def test_tie_is_lexicographic_and_no_duplicate_assignment():
    result = match_truth([[0, 0], [0, 0]], [[0, 0], [0, 0]])
    assert result['pairs'] == [[0, 0], [1, 1]]
    result = match_truth([[0, 0], [0, 0]], [[0, 0]])
    assert result['pairs'] == [[0, 0]]


def test_assignment_against_exhaustive_independent_oracle():
    rng = np.random.default_rng(130)
    for _ in range(12):
        truth, measured = rng.uniform(0, 5, (3, 2)), rng.uniform(0, 5, (3, 2))
        choices = []
        for ids in itertools.product(range(4), repeat=3):
            used = [i for i in ids if i < 3]
            if len(set(used)) != len(used):
                continue
            squared = [float(np.sum((truth[i]-measured[j])**2)) for i, j in enumerate(ids) if j < 3]
            if any(d > 9 for d in squared):
                continue
            choices.append((-len(used), math.fsum(squared), ids))
        expected = min(choices)
        assert match_truth(truth, measured)['pairs'] == [[i, j] for i, j in enumerate(expected[2]) if j < 3]


def test_noise_only_and_empty_errors_are_explicit():
    result = match_truth([], [[0, 0], [1, 1]])
    assert result['unmatched_detections'] == 2 and result['recovery_fraction'] is None
    assert match_truth([[0, 0]], [])['error_median_native_pixels'] is None


def test_generation_determinism_without_reserved_seed():
    scene = dict(sources=2, frames=8, native_shape=[512, 512], native_fwhm_pixels=4, design_seed=91)
    recipe = dict(maximum_centre_trials=100000, translations_native_pixels=[[0, 0]]*8,
                  background_adu=1000, independent_gaussian_noise_sigma_adu=8)
    first, truth = generate_scene(scene, 'design', recipe)
    second, truth2 = generate_scene(scene, 'design', recipe)
    assert all(np.array_equal(a, b) for a, b in zip(first, second))
    assert all(np.array_equal(a, b) for a, b in zip(truth, truth2))
    assert all(a.shape == (512, 512) for a in first)


@pytest.mark.parametrize('key,value,reason', [
    ('seconds', 600.1, 'duration_limit'), ('resident', 4*1024**3, 'resident_limit'),
    ('free_ram', 1024**3, 'free_ram_limit'), ('free_disk', 3*1024**3, 'free_disk_limit')])
def test_resource_boundaries(key, value, reason):
    limits = dict(seconds_max=600, resident_bytes_strictly_below=4*1024**3,
                  free_ram_bytes_strictly_above=1024**3, free_disk_bytes_strictly_above=3*1024**3)
    sample = dict(seconds=600, resident=1024**3, free_ram=2*1024**3, free_disk=4*1024**3)
    assert guard_reason(sample, limits) is None
    sample[key] = value
    assert guard_reason(sample, limits) == reason


def test_fits_access_is_never_needed(monkeypatch):
    from gar import registration
    def forbidden(*args, **kwargs):
        raise AssertionError('No FITS access permitted')
    monkeypatch.setattr(registration.fits, 'open', forbidden)
    points, _ = extract(plane(), 3)
    assert match_truth([], points)['truth_count'] == 0


def test_truth_is_evaluated_only_after_all_registration(monkeypatch):
    import gar.stellar_experiment as experiment
    events = []
    image = plane()
    points, stats = extract(image, 2)
    monkeypatch.setattr(experiment, 'generate_scene', lambda *args: ([image]*8, [points]*8))
    def fake_fit(source, reference, shape):
        assert np.array_equal(source, points) and np.array_equal(reference, points)
        events.append('fit')
        return dict(model_usable=False, metrics=dict(training=dict(matches=3), control=dict(
            matches=2, median_pixels=0., p95_pixels=0., grid_cells_occupied=2, quadrants_occupied=2)))
    original = experiment.match_truth
    def checked_truth(*args):
        assert events.count('fit') == 7
        events.append('truth')
        return original(*args)
    monkeypatch.setattr(experiment, 'fit_registration', fake_fit)
    monkeypatch.setattr(experiment, 'match_truth', checked_truth)
    result = experiment.trial(dict(scenes=[dict(id='independent')], scene_recipe={}), 0, 'design', 2)
    assert events == ['fit']*7+['truth']*8
    assert not result['frames'][1]['registration']['gates']['control']
