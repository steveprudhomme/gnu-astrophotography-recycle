# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Uniquement des pixels fictifs. EN: Fictional pixels only, no real observations."""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

from gar import registration
from gar.star_shortage import background_grid, diagnose

spec=importlib.util.spec_from_file_location('shortage_demo',Path(__file__).resolve().parents[1]/'examples/star_shortage_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


@pytest.mark.parametrize('kind',['plain','mask','cube','edge','elongated'])
def test_observer_preserves_historical_centres_and_statistics(kind):
    image=demo.fixture()
    if kind=='mask':
        image[30,30]=65000;image[7,7]=np.nan
    elif kind=='cube':
        image=np.stack([image,image,image])
    elif kind=='edge':
        y,x=np.indices(image.shape);image+=500*np.exp(-((x-4)**2+(y-125)**2)/6)
    elif kind=='elongated':
        y,x=np.indices(image.shape);image+=500*np.exp(-((x-125)**2/40+(y-170)**2/2))
    centres,stats=registration.detect(image)
    result=diagnose(image,centres.tolist(),stats)
    assert result['parity_verified'] and result['detector_calls']==1
    assert np.array_equal(result['native_centres'],centres)
    assert result['stages'][-1]['remaining']==stats['selected']
    assert result['stages'][0]['remaining']==sum(s['rejected_here'] for s in result['stages'])+stats['selected']
    assert not result['grid']['used_to_change_detection']


def test_mismatched_cache_is_rejected():
    image=demo.fixture();centres,stats=registration.detect(image)
    centres[0,0]+=1
    with pytest.raises(ValueError,match='Historical cache differs'):
        diagnose(image,centres.tolist(),stats)


def test_trace_does_not_patch_global_finder_or_fit(monkeypatch):
    old=registration.DAOStarFinder
    def forbidden(*args,**kwargs):
        raise AssertionError('No fit or FITS access in diagnostic')
    for name in ('solve','rigid_fit'):
        monkeypatch.setattr(registration,name,forbidden)
    monkeypatch.setattr(registration.fits,'open',forbidden)
    assert diagnose(demo.fixture())['status']=='complete'
    assert registration.DAOStarFinder is old


def test_invalid_image_retains_refusal():
    result=diagnose(np.zeros((8,8)))
    assert result['status']=='refused' and not result['parity_verified']


def test_missing_trace_cannot_pass_an_expected_cache():
    with pytest.raises(ValueError,match='Historical cache differs'):
        diagnose(np.zeros((8,8)),[],{})


def test_background_descriptors_never_change_input():
    y,x=np.indices((90,90));a=100+2*x+np.random.default_rng(191).normal(0,2,x.shape)
    mask=np.zeros_like(a,dtype=bool);old=a.copy()
    result=background_grid(a,mask,30,0)
    assert len(result['tiles'])==9 and result['tile_median_range_adu']>100
    assert result['global_over_median_tile_noise']>1
    assert np.array_equal(a,old) and not result['used_to_change_detection']


def test_all_masked_tiles_are_unknown_not_zero():
    a=np.ones((90,90));mask=np.ones_like(a,dtype=bool)
    result=background_grid(a,mask,1,0)
    assert result['median_tile_noise_adu'] is None
    assert all(r['noise_adu'] is None for r in result['tiles'])
