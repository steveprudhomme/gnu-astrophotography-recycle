# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
import numpy as np
import pytest
from gar.archive_processing import intensity, _map, _inverse, _aligned_plane, fit_registration


def test_bayer_invalid_block_and_native_centres():
    image = np.ones((64, 64))*100
    image[4, 5] = 65000
    original = image.copy()
    plane = intensity(image)
    assert plane.shape == (32, 32) and np.isnan(plane[2, 2])
    assert np.array_equal(image, original)


@pytest.mark.parametrize('shape',[(63,64),(64,65),(4000,5002)])
def test_c2_geometry_refuses_before_float_conversion(shape,monkeypatch):
    import gar.archive_processing as processor
    # A zero-stride view describes a large shape without a large allocation.
    image=np.lib.stride_tricks.as_strided(np.zeros(1,dtype=np.int16),shape=shape,strides=(0,0))
    original=np.asarray
    def guarded(value,*args,**kwargs):
        if kwargs.get('dtype') is float:pytest.fail('Float conversion before geometry refusal')
        return original(value,*args,**kwargs)
    monkeypatch.setattr(processor.np,'asarray',guarded)
    with pytest.raises(ValueError):processor.intensity(image)


def test_c2_all_native_callbacks_declare_existing_capacity():
    import gar.archive_processing as processor
    for name in ['process_window','process_window_exploratory','process_window_deep','process_window_exploratory_deep']:
        caps=getattr(processor,name).archive_load_capabilities
        assert caps['maximum_frames']==8
        assert caps['maximum_native_pixels']==20_000_000
        assert caps['minimum_axis']==64 and caps['require_even'] and caps['require_common_shape']


@pytest.mark.parametrize('shape', [(63, 64), (64, 65), (3, 64, 64)])
def test_invalid_geometry(shape):
    with pytest.raises(ValueError):
        intensity(np.ones(shape))


def test_inverse_native_rotation_and_interpolation_translation():
    angle = .2
    r = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    model = dict(rotation_matrix=r, translation_pixels=[4., -2.])
    points = np.array([[21.4, 15.3], [64.5, 90.4]])
    assert np.allclose(_inverse(_map(points, model), model), points)
    plane = np.zeros((40, 40)); plane[20, 20] = 1
    shifted = _aligned_plane(plane, dict(rotation_matrix=np.eye(2), translation_pixels=[4., -2.]))
    assert np.unravel_index(np.nanargmax(shifted), shifted.shape) == (19, 22)


def test_spatial_holdout_recovers_transform_and_never_fits_controls():
    rng = np.random.default_rng(852314)
    reference = rng.uniform([15, 15], [370, 370], (160, 2))
    source = reference-np.array([2.3, -1.7])
    model = fit_registration(source, reference, (400, 400))
    assert model['model_usable']
    assert not set(model['control_indices']) & set(model['training_indices'])
    assert np.allclose(model['translation_pixels'], [2.3, -1.7], atol=1e-5)
    assert model['metrics']['control']['quadrants_occupied'] == 4


def test_sparse_field_opt_in_does_not_erase_strict_refusal():
    from scipy.ndimage import shift
    from gar.archive_processing import process_window, process_window_exploratory
    rng = np.random.default_rng(2026111801)
    yy, xx = np.indices((400, 400))
    sky = np.zeros((400, 400))
    for x, y in rng.uniform(35, 365, (20, 2)):
        sky += 600*np.exp(-((xx-x)**2+(yy-y)**2)/8)
    images = [100+shift(sky, (0, k), order=1)+rng.normal(0, 2, sky.shape) for k in range(3)]
    snapshots = [a.copy() for a in images]
    strict = process_window(images, [0, 60, 120], ['a', 'b', 'c'])
    weak = process_window_exploratory(images, [0, 60, 120], ['a', 'b', 'c'])
    assert strict['diagnostics']['point']['status'] == 'unavailable'
    assert weak['diagnostics']['point']['status'] == 'complete'
    assert weak['status'] == 'partial'
    assert not weak['diagnostics']['point']['geometric_coverage']['full_field_registration_controlled']
    assert any(not m.get('strict_criteria_passed', True) for m in weak['frames_models'].values())
    assert not any(c['kind'] in ('point', 'diffuse') for c in weak['candidates'])
    assert all(np.array_equal(a, b) for a, b in zip(images, snapshots))


@pytest.mark.parametrize('times,ids', [([0], ['a', 'b']), ([0, np.nan], ['a', 'b']), ([0, 1], ['a', 'a'])])
def test_callback_rejects_bad_time_or_identity_before_search(times, ids):
    from gar.archive_processing import process_window
    with pytest.raises(ValueError):
        process_window([np.ones((64, 64)), np.ones((64, 64))], times, ids)
