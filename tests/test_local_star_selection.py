# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Témoins fictifs de sélection stellaire. EN: Fictional stellar-selection controls."""
import importlib.util
from pathlib import Path
from copy import deepcopy
import numpy as np
import pytest
from scipy.spatial import cKDTree
from gar.local_star_selection import select_local_stars, partition_catalogue, LOCAL_PARAMETERS
from gar.registration import CRITERIA, PARAMETERS

spec=importlib.util.spec_from_file_location('local_demo',Path(__file__).parents[1]/'examples/local_star_selection_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def test_known_stars_gradient_recovery_and_reproducibility():
    """FR : Vérifier positions connues et absence de mutation. EN: Check known positions and no mutation."""
    image,truth=demo.fixture();before=image.copy();frozen=deepcopy((CRITERIA,PARAMETERS,LOCAL_PARAMETERS))
    a=select_local_stars(image);b=select_local_stars(image)
    xy=np.array([[r['x_native'],r['y_native']] for r in a['catalogue']])
    distance,_=cKDTree(xy).query(truth)
    assert np.mean(distance<1)>=.95
    assert len(xy)<=len(truth)+10
    assert a==b and a['partition']['eligible_for_pairing']
    assert not a['identity_qualified']
    assert frozen==(CRITERIA,PARAMETERS,LOCAL_PARAMETERS)
    np.testing.assert_array_equal(image,before)


def test_saturation_nan_and_margin_not_accepted_as_stars():
    image,_=demo.fixture();image[130:136,130:136]=65000;image[220:226,220:226]=np.nan
    got=select_local_stars(image)
    assert got['invalid_native_pixels']==72
    assert got['invalid_reduced_pixels']>=18
    xy=np.array([[r['x_native'],r['y_native']] for r in got['catalogue']])
    assert np.all(xy>=10) and np.all(xy<1014)
    assert np.all(np.linalg.norm(xy-[132.5,132.5],axis=1)>8)


def test_faint_gradient_case_is_not_claimed_as_recovered():
    """FR : Conserver la limite du premier témoin faible. EN: Retain the first faint control's limit."""
    image,truth=demo.fixture(amplitude=180)
    got=select_local_stars(image)
    assert got['selected']<.95*len(truth)


@pytest.mark.parametrize('image',[np.ones((64,64)),np.ones((129,128)),np.ones((3,128,128)),np.full((128,128),np.nan),np.full((128,128),65000),np.ones((128,128))])
def test_invalid_or_unmeasurable_image_refused(image):
    with pytest.raises(ValueError):select_local_stars(image)


@pytest.mark.parametrize('n',[0,1,20,29,30,39])
def test_insufficient_quarter_partition_cannot_pass(n):
    p=np.array([[20+(i%8)*110,20+(i//8)*110] for i in range(n)]).reshape(-1,2)
    got=partition_catalogue(p,[1000,1000]);assert not got['eligible_for_pairing']
    t,c=got['training_indices'],got['control_indices']
    assert not set(t)&set(c) and sorted(t+c)==list(range(n))


def test_coverage_refusal_even_with_enough_counts():
    p=np.array([[20+(i%10)*10,20+(i//10)*10] for i in range(60)])
    got=partition_catalogue(p,[1000,1000]);assert got['gates']['training'] and got['gates']['controls']
    assert not got['eligible_for_pairing'] and not got['pair_identity_verified']
    assert 'median_pixels' not in got['control_coverage']


def test_local_parameters_keep_old_detection_factors():
    assert LOCAL_PARAMETERS['threshold_sigma']==PARAMETERS['threshold_sigma']==5
    assert LOCAL_PARAMETERS['isolation_native']==PARAMETERS['isolation_pixels']==8
    assert LOCAL_PARAMETERS['saturation_adu']==PARAMETERS['saturation_adu']==65000
