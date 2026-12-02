# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""Synthetic development cases for the separate archive-search profiles."""
from copy import deepcopy
import json

import numpy as np
import pytest

from gar import archive_detection as search


def plane(seed=1409, shape=(128, 128), noise=2.):
    return 100.+np.random.default_rng(seed).normal(0, noise, shape)


def gaussian(image, x, y, peak=100., sigma=1.3):
    yy, xx = np.indices(image.shape)
    return image+peak*np.exp(-((xx-x)**2+(yy-y)**2)/(2*sigma**2))


def catalogues(speed=(.04, .02), present=range(6)):
    times = np.array([0., 7., 19., 33., 55., 110.])
    stars = np.array([[15., 15.], [100., 100.], [100., 15.]])
    cats = [np.vstack([stars, [40., 35.]+t*np.array(speed)]) if k in present else stars.copy()
            for k, t in enumerate(times)]
    return cats, times


def test_point_detector_recovers_unblended_source_without_mutating_input():
    image = gaussian(plane(), 63.2, 64.4)
    before = image.copy()
    xy, stats = search.detect_features(image, 'point')
    assert len(xy) == 1 and np.linalg.norm(xy[0]-[63.2, 64.4]) < .15
    assert np.array_equal(image, before)
    assert stats['parameters']['threshold_sigma'] == 5
    assert stats['detector_signature']['minimum_separation_reduced'] == 3
    assert stats['search_complete']
    json.dumps(stats, allow_nan=False)


def test_diffuse_detector_recovers_extended_center_and_distinguishes_metric():
    image = gaussian(plane(seed=1423), 65.1, 61.6, peak=30., sigma=4.)
    xy, stats = search.detect_features(image, 'diffuse')
    assert len(xy) == 1 and np.linalg.norm(xy[0]-[65.1, 61.6]) < .4
    assert stats['moments'][0]['moment_sigma_pixels'][0] >= 1.8
    assert stats['parameters']['threshold_sigma'] == 5
    assert 'not_same_point_statistic' in stats['parameters']['detection_metric']
    json.dumps(stats, allow_nan=False)


def test_bright_narrow_point_is_rejected_by_diffuse_morphology():
    xy, stats = search.detect_features(gaussian(plane(seed=1427), 64., 64., peak=300., sigma=1.1), 'diffuse')
    assert len(xy) == 0 and stats['morphology_rejected'] >= 1


@pytest.mark.parametrize('profile', ['point', 'diffuse'])
def test_noise_controls_do_not_produce_sources_for_development_seeds(profile):
    xy, stats = search.detect_features(plane(seed=1433), profile)
    assert len(xy) == 0 and stats['selected'] == 0


@pytest.mark.parametrize('bad', [np.zeros((32, 32)), np.zeros((31, 40)), np.zeros((3, 64, 64)),
                               np.full((64, 64), np.nan), np.full((64, 64), 65001.)])
@pytest.mark.parametrize('profile', ['point', 'diffuse'])
def test_bad_or_unmeasurable_planes_are_explicitly_refused(bad, profile):
    with pytest.raises(ValueError):
        search.detect_features(bad, profile)


def test_invalid_profile_is_refused():
    with pytest.raises(ValueError, match='point ou diffuse'):
        search.detect_features(plane(), 'unlimited')


@pytest.mark.parametrize('profile', ['point', 'diffuse'])
def test_variable_cadence_association_recovers_one_motion_among_fixed_stars(profile):
    cats, times = catalogues()
    before = [c.copy() for c in cats]
    tracks, stats = search.associate_tracks(cats, times, profile)
    assert len(tracks) == 1 and len(tracks[0]['points']) == 6
    assert tracks[0]['velocity_pixels_per_declared_second'] == pytest.approx([.04, .02])
    assert tracks[0]['rms_pixels'] < 1e-10
    assert tracks[0]['review_status'] == 'unreviewed_not_a_discovery'
    assert 0 < stats['hypotheses'] <= 100000
    assert all(np.array_equal(a, b) for a, b in zip(cats, before))
    json.dumps([tracks, stats], allow_nan=False)


def test_missing_poses_allow_three_well_separated_positions():
    cats, times = catalogues(present=[0, 3, 5])
    tracks, _ = search.associate_tracks(cats, times)
    assert len(tracks) == 1 and len(tracks[0]['points']) == 3


def test_static_control_has_no_motion_and_empty_catalogues_are_completed():
    cats, times = catalogues(speed=(0., 0.))
    assert search.associate_tracks(cats, times)[0] == []
    tracks, stats = search.associate_tracks([np.empty((0, 2)) for _ in times], times)
    assert tracks == [] and stats['hypotheses'] == 0 and stats['search_complete']


@pytest.mark.parametrize('profile',['point','diffuse'])
def test_c4_short_support_remains_missed_and_its_seed_domain_is_explicit(profile):
    times=[0,10,20,30,40,100]
    cats=[np.array([[40.+k,40.]]) for k in range(3)]+[np.empty((0,2)) for _ in range(3)]
    tracks,stats=search.associate_tracks(cats,times,profile)
    assert tracks==[] and stats['hypotheses']==0 and stats['search_complete']
    domain=stats['temporal_seed_domain']
    assert domain['minimum_seed_span_seconds']==50
    assert domain['admissible_seed_frame_pairs']==[]
    assert domain['temporally_excluded_pairs']==3
    assert domain['scope']=='temporal_seed_conditions_only_not_detection_sensitivity'


@pytest.mark.parametrize('profile',['point','diffuse'])
@pytest.mark.parametrize('offset',[0,2000])
def test_c4_exact_boundary_keeps_existing_recovery(profile,offset):
    times=[offset+t for t in [0,25,50,60,80,100]]
    cats=[np.array([[40.+.1*t,40.]]) for t in [0,25,50]]+[np.empty((0,2)) for _ in range(3)]
    tracks,stats=search.associate_tracks(cats,times,profile)
    assert len(tracks)==1 and len(tracks[0]['points'])==3
    assert tracks[0]['velocity_pixels_per_declared_second']==pytest.approx([.1,0])
    assert stats['temporal_seed_domain']['admissible_seed_frame_pairs']==[[0,2]]


@pytest.mark.parametrize('speed', [(.00001, 0), (.4, .3)])
def test_motion_below_displacement_or_above_speed_domain_is_not_recovered(speed):
    cats, times = catalogues(speed=speed)
    assert search.associate_tracks(cats, times)[0] == []


def test_incoherent_centroid_jitter_is_not_a_linear_mobile():
    cats, times = catalogues(speed=(0., 0.))
    for i, cat in enumerate(cats):
        cat[-1] += [(-1)**i*.3, (-1)**(i+1)*.4]
    assert search.associate_tracks(cats, times)[0] == []


def test_large_declared_epoch_does_not_change_relative_fit():
    cats, times = catalogues()
    normal, _ = search.associate_tracks(cats, times)
    shifted, _ = search.associate_tracks(cats, times+1e9)
    assert normal == shifted


@pytest.mark.parametrize('bad_times', [[0., 1.], [0., 1., 1., 2., 3., 4.],
    [0., 1., 2., 3., 4., float('nan')], [5., 4., 3., 2., 1., 0.]])
def test_wrong_short_or_nonincreasing_times_cannot_become_zero_candidates(bad_times):
    cats, _ = catalogues()
    with pytest.raises(ValueError):
        search.associate_tracks(cats, bad_times)


def test_nonfinite_catalogue_is_refused():
    cats, times = catalogues()
    cats[0][0, 0] = float('inf')
    with pytest.raises(ValueError):
        search.associate_tracks(cats, times)


def test_catalogue_limit_has_incomplete_diagnostics():
    cats, times = catalogues()
    cats[0] = np.tile([[20., 20.]], (501, 1))
    with pytest.raises(search.SearchLimitError) as caught:
        search.associate_tracks(cats, times)
    assert caught.value.details['search_complete'] is False
    assert caught.value.details['detections_per_frame'][0] == 501


def test_hypothesis_budget_cannot_silently_truncate(monkeypatch):
    limited = deepcopy(search.PROFILES['point'])
    limited['maximum_hypotheses'] = 1
    monkeypatch.setitem(search.PROFILES, 'point', limited)
    cats, times = catalogues()
    with pytest.raises(search.SearchLimitError, match='hypothèses') as caught:
        search.associate_tracks(cats, times)
    assert caught.value.details['hypotheses'] == 2
    assert not caught.value.details['search_complete']


def test_positive_streak_has_measured_endpoints_and_uncertain_status():
    image = plane(seed=1451)
    yy, xx = np.indices(image.shape)
    signed_distance = (yy-(45.+.4*(xx-30.)))/np.sqrt(1+.4**2)
    image += 70*np.exp(-signed_distance**2/(2*.8**2))*((xx >= 30) & (xx <= 95))
    before = image.copy()
    segments, stats = search.detect_streaks(image)
    assert len(segments) == 1
    segment = segments[0]
    assert segment['length_pixels'] > 60 and segment['axis_ratio'] >= 5
    assert segment['angle_degrees'] == pytest.approx(np.degrees(np.arctan(.4)), abs=1.)
    assert segment['endpoints_pixels'][0][0] < segment['endpoints_pixels'][1][0]
    assert segment['review_status'] == 'isolated_trace_unidentified'
    assert np.array_equal(image, before) and stats['search_complete']
    json.dumps([segments, stats], allow_nan=False)


def test_stars_noise_and_single_hot_pixel_are_not_trails():
    image = gaussian(plane(seed=1453), 50., 50., peak=100., sigma=1.3)
    image[80, 90] = 5000
    segments, stats = search.detect_streaks(image)
    assert segments == [] and stats['search_complete']


def test_shift_stack_grid_detects_a_synthetic_moving_source_and_is_pure():
    times = np.arange(8)*10.
    velocity = np.array([.1, 0.])
    images = [gaussian(plane(seed=1501+k), 50.+velocity[0]*t, 64., peak=7., sigma=1.3)
              for k, t in enumerate(times)]
    before = [i.copy() for i in images]
    peaks, stats = search.shift_stack(images, times, [[0., 0.], velocity.tolist()])
    matching = [p for p in peaks if p['velocity_index'] == 1
                and np.linalg.norm(np.asarray(p['position_at_epoch_pixels'])-[50., 64.]) < .5]
    assert matching and stats['search_complete']
    assert matching[0]['minimum_frame_support'] == 6
    assert matching[0]['review_status'] == 'stack_peak_to_review_not_individual_track'
    assert stats['grid_pixels_per_declared_second'] == [[0., 0.], [.1, 0.]]
    assert all(np.array_equal(a, b) for a, b in zip(images, before))
    json.dumps([peaks, stats], allow_nan=False)


def test_shift_stack_noise_control_and_grid_budget():
    images = [plane(seed=1601+k) for k in range(6)]
    peaks, stats = search.shift_stack(images, np.arange(6)*10., [[.1, 0.]])
    assert peaks == [] and stats['search_complete']
    # The ceiling is checked before scanning any input pixels or making copies.
    many = [np.empty((512, 512)) for _ in range(64)]
    with pytest.raises(search.SearchLimitError) as caught:
        search.shift_stack(many, np.arange(64)*10., np.zeros((81, 2)))
    assert caught.value.details['pixel_evaluations'] > 100000000


@pytest.mark.parametrize('grid', [[], [[0., 0., 0.]], [[float('nan'), 0.]], [[.2, 0.]], np.zeros((82, 2))])
def test_bad_shift_stack_velocity_grids_are_refused(grid):
    with pytest.raises(ValueError):
        search.shift_stack([plane(seed=1701+k) for k in range(3)], [0., 10., 20.], grid)


def test_unknown_shapes_and_unavailable_stack_noise_are_not_claimed_complete():
    with pytest.raises(ValueError):
        search.shift_stack([plane(), np.ones((64, 64)), plane()], [0., 10., 20.], [[0., 0.]])
    # Large relative offsets leave too little shared field for a valid plane.
    _, stats = search.shift_stack([plane(seed=1801+k) for k in range(3)],
        [0., 10000., 20000.], [[.1, 0.]])
    assert not stats['search_complete']
    assert stats['grid_diagnostics'][0]['status'] == 'unavailable'


def test_returned_parameter_report_is_independent_from_profile_configuration():
    _, stats = search.associate_tracks(*catalogues())
    stats['parameters']['threshold_sigma'] = -1
    assert search.PROFILES['point']['threshold_sigma'] == 5.


def test_registered_plane_rotation_uses_native_half_pixel_centres():
    # Independent 90-degree geometry: native source (30.5,40.5) maps to
    # reference (80.5,30.5), hence reduced source (15,20) maps to (40,15).
    from gar.archive_processing import _aligned_plane, _map, _inverse
    model = dict(rotation_matrix=[[0., -1.], [1., 0.]], translation_pixels=[121., 0.])
    reduced = np.zeros((64, 64)); reduced[20, 15] = 1.
    warped = _aligned_plane(reduced, model)
    assert np.unravel_index(np.nanargmax(warped), warped.shape) == (15, 40)
    assert warped[15, 40] == pytest.approx(1.)
    assert np.allclose(_map([[30.5, 40.5]], model), [[80.5, 30.5]])
    assert np.allclose(_inverse([[80.5, 30.5]], model), [[30.5, 40.5]])
