# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Contrôles fictifs indépendants du calcul. EN: Fictional controls excluded from fitting."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from gar.controlled_registration import fit_controlled, count_bound, assess_saved_indices
from gar.registration import CRITERIA

spec=importlib.util.spec_from_file_location('controlled_demo',Path(__file__).parents[1]/'examples/controlled_registration_demo.py')
demo=importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


def test_known_rigid_transform_and_no_input_mutation():
    """FR : Retrouver la transformation connue. EN: Recover the known transformation."""
    a,c,r=demo.fixture(); original=deepcopy((a,c)); frozen=deepcopy(CRITERIA)
    got=fit_controlled(a,c,[1000,1000])
    assert got['model_usable'] and got['fit_performed']
    np.testing.assert_allclose(got['rotation_matrix'],r,atol=1e-12)
    np.testing.assert_allclose(got['translation_pixels'],[12,9],atol=1e-10)
    assert (a,c)==original and CRITERIA==frozen
    assert not got['pair_identities_independently_verified']


def test_perturbed_controls_cannot_change_fit():
    """FR : Un témoin mauvais ne règle pas le modèle. EN: Bad controls cannot tune the model."""
    a,c,_=demo.fixture(); good=fit_controlled(a,c,[1000,1000])
    for row in c:row['reference'][0]+=2
    bad=fit_controlled(a,c,[1000,1000])
    assert bad['status']=='refused' and not bad['model_usable']
    assert bad['rotation_matrix']==good['rotation_matrix']
    assert bad['translation_pixels']==good['translation_pixels']


def test_outlying_control_is_not_silently_removed():
    a,c,_=demo.fixture(); c[0]['reference'][0]+=20
    got=fit_controlled(a,c,[1000,1000])
    assert not got['model_usable']
    assert got['metrics']['control']['evaluated_pairs']==10
    assert got['metrics']['control']['matches']==9
    assert got['metrics']['control']['p95_pixels']>1.5


@pytest.mark.parametrize('nt,nc',[(19,10),(20,9),(3,2),(0,0)])
def test_count_refusal_never_fits(nt,nc):
    a,c,_=demo.fixture()
    with patch('gar.controlled_registration.rigid_fit',side_effect=AssertionError('must not fit')):
        got=fit_controlled(a[:nt],c[:nc],[1000,1000])
    assert not got['fit_performed'] and not got['model_usable']


@pytest.mark.parametrize('field', ['source_id','reference_id','source','reference'])
def test_control_training_leakage_rejected(field):
    a,c,_=demo.fixture();c[0][field]=deepcopy(a[0][field])
    with pytest.raises(ValueError):fit_controlled(a,c,[1000,1000])


@pytest.mark.parametrize('value', [[float('nan'),100],[-1,100],[1000,2],[True,2],[3]])
def test_bad_coordinates_rejected(value):
    a,c,_=demo.fixture(); c[0]['source']=value
    with pytest.raises(ValueError):fit_controlled(a,c,[1000,1000])


def test_collinear_training_and_local_controls_refused():
    a,c,_=demo.fixture()
    for i,row in enumerate(a):row['source']=[10+i,10+i]
    assert fit_controlled(a,c,[1000,1000])['reason']=='collinear_pairs'
    a,c,_=demo.fixture()
    for i,row in enumerate(c):row['source']=[10+i*3,10+(i%3)*7]
    assert fit_controlled(a,c,[1000,1000])['reason']=='insufficient_control_coverage'


@pytest.mark.parametrize('n',[0,1,20,29,30,40])
def test_total_bound_not_sufficient(n):
    got=count_bound(n,0)
    assert got['any_partition_possible']==(n>=30)
    assert not got['recorded_partition_possible'] and not got['model_qualified']


def test_saved_model_count_states():
    assert assess_saved_indices({'reference_identity':True})['status'].startswith('reference_identity')
    assert assess_saved_indices({})['status']=='unknown_missing_indices'
    assert assess_saved_indices({'training_indices':list(range(15)),'control_indices':list(range(15,20))})['status']=='blocked_any_partition'
    possible=assess_saved_indices({'training_indices':list(range(20)),'control_indices':list(range(20,30))})
    assert possible['status']=='not_excluded_by_counts_only' and not possible['model_qualified']


@pytest.mark.parametrize('model',[None, {'training_indices':[0],'control_indices':[0]}, {'training_indices':[True],'control_indices':[]}, {'training_indices':[-1],'control_indices':[]}, {'training_indices':[0,2],'control_indices':[]}])
def test_malformed_saved_models_rejected(model):
    with pytest.raises(ValueError):assess_saved_indices(model)
