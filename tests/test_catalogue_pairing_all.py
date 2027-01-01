# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Comparaison fictive et décisions conservées. EN: Fictional comparison and retained decisions."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from gar.catalogue_pairing import pair_catalogues
from gar.catalogue_pairing_all import pair_catalogues_all, geometric_pairs_all, classify_votes
from gar.registration import CRITERIA, PARAMETERS

spec=importlib.util.spec_from_file_location('all_demo',Path(__file__).parents[1]/'examples/catalogue_pairing_all_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def test_new_reserved_geometry_truth_and_preservation():
    catalogues,truth=demo.fixture();baseline=pair_catalogues(catalogues)
    before=deepcopy((catalogues,baseline,CRITERIA,PARAMETERS))
    got=pair_catalogues_all(catalogues,baseline)
    assert got==pair_catalogues_all(catalogues,baseline)
    assert (catalogues,baseline,CRITERIA,PARAMETERS)==before
    record=got['epochs'][1];assert record['model_usable'] and len(record['pairs'])>=50
    for p in record['pairs']:
        assert truth[p['reference_id'].split(':',1)[1]]==p['source_id'].split(':',1)[1]
    assert got['baseline_audit'][1]['status']=='vote_decisions_reproduced'
    assert not got['COM01_gate_passed'] and not got['independent_identity_validation']


@pytest.mark.parametrize('matrix,expected',[
    ([[0,0]],['no_vote']),([[3,3]],['row_tie']),
    ([[3,0],[3,1]],['column_tie','column_tie']),
    ([[5,1],[3,0]],['retained_pair','non_mutual']),
    ([[4,0],[0,5]],['retained_pair','retained_pair'])])
def test_one_explicit_reason_per_source(matrix,expected):
    assert classify_votes(matrix)==expected


@pytest.mark.parametrize('matrix',[[[-1]],[[True]],[[1.5]],[[1,2],[3]],[[float('nan')]]])
def test_malformed_votes_refused(matrix):
    with pytest.raises(ValueError):classify_votes(matrix)


def test_second_compatible_orientation_is_considered():
    """FR : Le voisin le plus proche peut avoir le mauvais signe. EN: The nearest neighbour can have the wrong sign."""
    source=(np.array([[21.,25.,29.]]),np.array([[0,1,2]]),np.array([1]))
    target=(np.array([[21.1,25.,29.],[21.2,25.,29.]]),np.array([[0,1,2],[3,4,5]]),np.array([-1,1]))
    with patch('gar.catalogue_pairing_all.triangles',side_effect=[source,target]):
        got=geometric_pairs_all(np.zeros((3,2)),np.zeros((6,2)))
    assert got['pairs']==[[0,3,1],[1,4,1],[2,5,1]] and got['compatible_edges_seen']==1


def test_streaming_cap_never_exceeds_historical_thousand():
    source=(np.tile([21.,25.,29.],(1105,1)),np.tile([0,1,2],(1105,1)),np.ones(1105))
    target=(np.array([[21.,25.,29.]]),np.array([[0,1,2]]),np.ones(1))
    with patch('gar.catalogue_pairing_all.triangles',side_effect=[source,target]):
        got=geometric_pairs_all(np.zeros((3,2)),np.zeros((3,2)))
    assert got['triangles_used']==1000 and got['compatible_edges_seen']==1105 and got['cap_hit']
    assert sum(map(sum,got['votes']))==3000


def test_tampered_saved_pairs_refused_before_new_votes():
    c,_=demo.fixture();old=pair_catalogues(c);old['epochs'][1]['assignment']['pairs'].pop()
    with patch('gar.catalogue_pairing_all.geometric_pairs_all',side_effect=AssertionError('must not pair')):
        with pytest.raises(ValueError):pair_catalogues_all(c,old)


def test_missing_matrix_is_not_zero_votes():
    c,_=demo.fixture();old=pair_catalogues(c);got=pair_catalogues_all(c,old)
    assert got['baseline_audit'][0]['status']=='matrix_not_saved'
    assert 'counts' not in got['baseline_audit'][0]


def test_changed_reference_rejected_and_no_fallback():
    c,_=demo.fixture();old=pair_catalogues(c);old['reference_epoch']=1
    with pytest.raises(ValueError):pair_catalogues_all(c,old)


def test_regression_is_retained_rather_than_replaced_by_baseline():
    c,_=demo.fixture();old=pair_catalogues(c);assert old['epochs'][1]['model_usable']
    empty=dict(pairs=[],ambiguous_source=[],votes=[],compatible_edges_seen=0,triangles_used=0,cap_hit=False)
    with patch('gar.catalogue_pairing_all.geometric_pairs_all',return_value=empty) as matcher:
        got=pair_catalogues_all(c,old)
    assert matcher.call_count==1 and not got['epochs'][1]['model_usable']
    assert got['comparison'][1]['old_model_usable'] and not got['comparison'][1]['new_model_usable']


def test_insufficient_and_unrelated_fields_remain_unqualified():
    c,_=demo.fixture()
    for x in c:x['catalogue']=x['catalogue'][:29]
    old=pair_catalogues(c);assert pair_catalogues_all(c,old)['status']=='blocked_no_reference'
    c,_=demo.fixture();rng=np.random.default_rng(20270106)
    for row,(x,y) in zip(c[1]['catalogue'],rng.uniform(100,900,(len(c[1]['catalogue']),2))):row.update(x_native=float(x),y_native=float(y))
    old=pair_catalogues(c);got=pair_catalogues_all(c,old)
    assert all(not e['model_usable'] for e in got['epochs'])


def test_short_catalogue_returns_no_triangles():
    got=geometric_pairs_all(np.zeros((2,2)),np.zeros((3,2)))
    assert not got['pairs'] and got['triangles_used']==0
