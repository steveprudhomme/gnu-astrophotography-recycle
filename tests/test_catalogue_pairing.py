# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Vérités fictives séparées des votes. EN: Fictional truth separated from voting."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from gar.catalogue_pairing import pair_catalogues, read_catalogue, reserve_ten, unique_mutual_votes, choose_reference
from gar.registration import CRITERIA, PARAMETERS

spec=importlib.util.spec_from_file_location('pair_demo',Path(__file__).parents[1]/'examples/catalogue_pairing_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def test_reserved_truth_recovery_without_mutating_inputs_or_thresholds():
    catalogues,truth=demo.fixture();original=deepcopy(catalogues);params=deepcopy((CRITERIA,PARAMETERS))
    a=pair_catalogues(catalogues);b=pair_catalogues(catalogues)
    assert a==b and catalogues==original and params==(CRITERIA,PARAMETERS)
    assert a['reference_epoch']==0
    record=a['epochs'][1]
    assert record['model_usable'] and len(record['pairs'])>=50
    for p in record['pairs']:
        s=p['source_id'].split(':')[1];r=p['reference_id'].split(':')[1]
        assert truth[r]==s
    split=record['partition'];assert len(split['control_indices'])==10
    assert not set(split['training_indices'])&set(split['control_indices'])
    assert not a['independent_identity_validation'] and not a['COM01_gate_passed']
    assert a['controls_participate_in_assignment'] and not a['controls_participate_in_fit']


def test_distractors_do_not_manufacture_pair_identities():
    catalogues,truth=demo.fixture();rng=np.random.default_rng(20270103)
    for c in catalogues:
        for i,(x,y) in enumerate(rng.uniform(50,950,(7,2))):
            c['catalogue'].append(dict(local_id=f'd{i}',x_native=float(x),y_native=float(y)))
    got=pair_catalogues(catalogues);record=got['epochs'][1]
    assert len(record['pairs'])>=30
    assert all(not p['source_id'].split(':')[1].startswith('d') and not p['reference_id'].split(':')[1].startswith('d') for p in record['pairs'])


@pytest.mark.parametrize('votes,expected',[
    ([[3,0],[0,4]],[(0,0,3),(1,1,4)]),
    ([[2,2],[0,3]],[(1,1,3)]),
    ([[3,0],[3,1]],[]),
    ([[0,0],[0,0]],[]),
])
def test_mutual_unique_maxima_or_ambiguity(votes,expected):
    pairs,ambiguous=unique_mutual_votes(votes);assert pairs==expected
    if votes==[[2,2],[0,3]]:assert ambiguous==[0]


def test_reference_choice_ignores_pairing_success_and_has_no_fallback():
    catalogues,_=demo.fixture()
    extra=deepcopy(catalogues[0]);extra['catalogue'].append(dict(local_id='extra',x_native=40.,y_native=40.));catalogues.append(extra)
    with patch('gar.catalogue_pairing.geometric_pairs',return_value=dict(pairs=[],ambiguous_source=[],votes=[],triangles_used=0)) as matcher:
        got=pair_catalogues(catalogues)
    assert got['reference_epoch']==2 and matcher.call_count==2
    assert all(not r['model_usable'] for r in got['epochs'])


def test_insufficient_catalogues_never_fit():
    catalogues,_=demo.fixture()
    for c in catalogues:c['catalogue']=c['catalogue'][:29]
    with patch('gar.catalogue_pairing.fit_controlled',side_effect=AssertionError('no fit')):
        got=pair_catalogues(catalogues)
    assert got['status']=='blocked_no_reference' and got['reference_epoch'] is None


def test_unrelated_fields_do_not_pass_model_gates():
    catalogues,_=demo.fixture();rng=np.random.default_rng(20270104)
    for r,(x,y) in zip(catalogues[1]['catalogue'],rng.uniform(100,900,(60,2))):
        r.update(x_native=float(x),y_native=float(y))
    got=pair_catalogues(catalogues)
    assert all(not r['model_usable'] for r in got['epochs'])


@pytest.mark.parametrize('mode',['nan','duplicate_id','duplicate_position','outside','boolean','shape'])
def test_invalid_catalogues_rejected(mode):
    catalogues,_=demo.fixture();c=catalogues[0]
    if mode=='nan':c['catalogue'][0]['x_native']=float('nan')
    if mode=='duplicate_id':c['catalogue'][0]['local_id']=c['catalogue'][1]['local_id']
    if mode=='duplicate_position':c['catalogue'][0].update({k:c['catalogue'][1][k] for k in ('x_native','y_native')})
    if mode=='outside':c['catalogue'][0]['x_native']=1000.
    if mode=='boolean':c['catalogue'][0]['x_native']=True
    if mode=='shape':c['shape']=[True,1000]
    with pytest.raises(ValueError):pair_catalogues(catalogues)


def test_exact_ten_controls_and_spatial_coverage_are_required():
    catalogues,_=demo.fixture();p,_,shape=read_catalogue(catalogues[0]);split=reserve_ten(p,shape)
    assert len(split['control_indices'])==10 and split['eligible']
    concentrated=np.array([[10+i,10+i%3] for i in range(40)])
    assert not reserve_ten(concentrated,shape)['eligible']
