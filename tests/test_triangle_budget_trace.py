# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Compteurs contrôlés, sans nouveau modèle. EN: Controlled counters without new models."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from gar.catalogue_pairing import pair_catalogues
from gar.catalogue_pairing_all import pair_catalogues_all
from gar.triangle_budget_trace import trace_catalogues,trace_pair
from gar.registration import CRITERIA,PARAMETERS

spec=importlib.util.spec_from_file_location('trace_demo',Path(__file__).parents[1]/'examples/triangle_budget_trace_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def test_exact_replay_and_no_new_model_or_pairing():
    catalogues=demo.fixture();previous=pair_catalogues_all(catalogues,pair_catalogues(catalogues))
    before=deepcopy((catalogues,previous,CRITERIA,PARAMETERS))
    with patch('numpy.linalg.svd',side_effect=AssertionError('no fit')),patch('gar.catalogue_pairing_all.unique_mutual_votes',side_effect=AssertionError('no pairing')):
        got=trace_catalogues(catalogues,previous)
    assert (catalogues,previous,CRITERIA,PARAMETERS)==before
    assert got['epochs'][0]['status']=='not_traced_no_saved_matrix'
    trace=got['epochs'][1]['trace'];assert trace['votes_reproduced_exactly']
    assert trace['triangles_used']<=1000
    for side in ('source','reference'):
        rows=trace[side]
        assert sum(r['support_after_cap'] for r in rows)==3*trace['triangles_used']
        assert sum(r['support_before_cap'] for r in rows)==3*trace['compatible_edges_seen']
        assert all(r['support_before_cap']>=r['support_after_cap'] for r in rows)
    assert not got['fit_performed'] and not got['pairing_performed']
    assert not got['physical_cause_established'] and not got['COM01_gate_passed']


def test_full_and_partial_support_loss_at_unchanged_cap():
    la=np.tile([21.,25.,29.],(1105,1));la[1000:,0]+=.1
    ids=np.tile([0,1,2],(1105,1));ids[1000:,2]=3
    source=(la,ids,np.ones(1105));reference=(np.array([[21.,25.,29.]]),np.array([[0,1,2]]),np.ones(1))
    votes=np.zeros((80,80),dtype=int);votes[0,0]=votes[1,1]=votes[2,2]=1000
    saved=dict(votes=votes.tolist(),compatible_edges_seen=1105,triangles_used=1000,cap_hit=True)
    with patch('gar.triangle_budget_trace.triangles',side_effect=[source,reference]):
        got=trace_pair(np.zeros((82,2)),np.zeros((80,2)),saved)
    assert got['source'][3]['cause']=='all_support_lost_at_cap'
    assert got['source'][3]['support_before_cap']==105 and got['source'][3]['support_after_cap']==0
    assert got['source'][0]['partial_loss'] and got['source'][0]['support_lost']==105
    assert got['source'][80]['cause']=='outside_centre_cap'
    assert got['reference'][0]['support_lost']==105


@pytest.mark.parametrize('mode,expected',[
    ('filtered','all_triangles_filtered'),('length','no_compatible_lengths'),
    ('orientation','orientation_incompatible')])
def test_no_support_stages_are_separate(mode,expected):
    source=(np.array([[21.,25.,29.]]),np.array([[0,1,2]]),np.ones(1))
    reference=(np.array([[21.,25.,29.]]),np.array([[0,1,2]]),np.ones(1))
    if mode=='filtered':source=(np.empty((0,3)),np.empty((0,3),int),np.empty(0))
    if mode=='length':reference=(np.array([[40.,50.,60.]]),np.array([[0,1,2]]),np.ones(1))
    if mode=='orientation':reference=(reference[0],reference[1],-reference[2])
    saved=dict(votes=np.zeros((3,3),int).tolist(),compatible_edges_seen=0,triangles_used=0,cap_hit=False)
    with patch('gar.triangle_budget_trace.triangles',side_effect=[source,reference]):
        got=trace_pair(np.zeros((3,2)),np.zeros((3,2)),saved)
    assert all(r['cause']==expected for r in got['source'])


def test_no_raw_triangle_is_not_filter_rejection():
    saved=dict(votes=np.zeros((2,2),int).tolist(),compatible_edges_seen=0,triangles_used=0,cap_hit=False)
    got=trace_pair(np.zeros((2,2)),np.zeros((2,2)),saved)
    assert all(r['cause']=='no_raw_triangle' for r in got['source'])


@pytest.mark.parametrize('field',['votes','compatible_edges_seen','triangles_used','cap_hit'])
def test_any_replay_mismatch_stops_trace(field):
    catalogues=demo.fixture();old=pair_catalogues_all(catalogues,pair_catalogues(catalogues))
    saved=old['epochs'][1]['assignment']
    if field=='votes':saved['votes'][0][0]+=1
    elif field=='cap_hit':saved[field]=not saved[field]
    else:saved[field]+=1
    with pytest.raises(ValueError):trace_catalogues(catalogues,old)


def test_wrong_reference_and_missing_epoch_refused():
    catalogues=demo.fixture();old=pair_catalogues_all(catalogues,pair_catalogues(catalogues))
    bad=deepcopy(old);bad['reference_epoch']=100
    with pytest.raises(ValueError):trace_catalogues(catalogues,bad)
    bad=deepcopy(old);bad['epochs'].pop()
    with pytest.raises(ValueError):trace_catalogues(catalogues,bad)
