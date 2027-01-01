# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Oracle exhaustif et contrôles exclus du choix. EN: Exhaustive oracle and controls excluded from selection."""
from copy import deepcopy
import importlib.util
from pathlib import Path
from unittest.mock import patch
import numpy as np
import pytest
from gar.vote_feasibility import matching_certificate,graph_uniqueness,analyze_votes,enumerate_maxima,training_only_trial
from gar.registration import CRITERIA,PARAMETERS

spec=importlib.util.spec_from_file_location('feas_demo',Path(__file__).parents[1]/'examples/vote_feasibility_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


def brute_matchings(graph):
    """FR : Petit oracle par énumération, distinct des chemins augmentants.
    EN: Small enumeration oracle, independent of augmenting paths.
    """
    found=[]
    def walk(i,used,edges):
        if i==len(graph):found.append(frozenset(edges));return
        walk(i+1,used,edges)
        for j in range(graph.shape[1]):
            if graph[i,j] and j not in used:walk(i+1,used|{j},edges+[(i,j)])
    walk(0,set(),[]);k=max(map(len,found));return k,[s for s in found if len(s)==k]


def test_all_three_by_three_graphs_against_independent_oracle():
    for bits in range(512):
        g=np.array([(bits>>i)&1 for i in range(9)],bool).reshape(3,3)
        k,solutions=brute_matchings(g);got=graph_uniqueness(g)
        assert got['certificate']['cardinality']==k
        expected=set.intersection(*(set(s) for s in solutions))
        assert {tuple(e['edge']) for e in got['essential']}==expected
        assert got['unique_maximum']==(len(solutions)==1)


def test_graph_uniqueness_does_not_change_strict_pair_admission():
    a=analyze_votes([[5,5],[6,0]])
    assert len(a['strict_pairs'])==1 and a['mutual_graph']['certificate']['cardinality']==2
    assert a['mutual_graph']['unique_maximum'] and not a['operational_pairing_changed']
    b=analyze_votes([[1,1],[1,1]])
    assert b['mutual_graph']['certificate']['cardinality']==2
    assert not b['mutual_graph']['unique_maximum'] and not b['mutual_graph']['essential']


def test_truthful_training_selection_and_no_mutation():
    v,s,r,truth=demo.fixture();before=deepcopy((v.tolist(),s,r,CRITERIA,PARAMETERS))
    got=training_only_trial(v,s,r)
    assert got['model_usable'] and truth in got['selected_assignment']
    assert len(got['control_edges'])==10 and not got['controls_used_for_selection']
    assert len(got['training_pairs'])>=20 and all(got['model']['gates'].values())
    assert (v.tolist(),s,r,CRITERIA,PARAMETERS)==before
    assert not got['physical_identity_established'] and not got['COM01_gate_passed']


def test_correct_candidate_can_be_second_in_enumeration():
    v,s,r,_=demo.fixture();r['catalogue'][29],r['catalogue'][30]=r['catalogue'][30],r['catalogue'][29]
    got=training_only_trial(v,s,r)
    assert got['model_usable'] and [29,30] in got['selected_assignment']
    assert got['selected_assignment_index']==1


def test_controls_change_acceptance_but_never_hypothesis_choice():
    v,s,r,_=demo.fixture();good=training_only_trial(v,s,r);bad_ref=deepcopy(r)
    for i,j in good['control_edges']:bad_ref['catalogue'][j]['x_native']+=2
    with patch('gar.vote_feasibility.fit_controlled',wraps=__import__('gar.controlled_registration',fromlist=['fit_controlled']).fit_controlled) as check:
        bad=training_only_trial(v,s,bad_ref)
    assert check.call_count==1 and not bad['model_usable']
    assert bad['selected_assignment']==good['selected_assignment'] and bad['scores']==good['scores']
    assert bad['model']['rotation_matrix']==good['model']['rotation_matrix']
    assert bad['model']['translation_pixels']==good['model']['translation_pixels']


def test_bad_training_does_not_force_a_control_trial():
    v,s,r,_=demo.fixture()
    r['catalogue'][29].update(x_native=950.,y_native=50.)
    r['catalogue'][30].update(x_native=50.,y_native=950.)
    with patch('gar.vote_feasibility.fit_controlled',side_effect=AssertionError('no control trial')):
        got=training_only_trial(v,s,r)
    assert got['status']=='blocked_training' and not got['model_usable']


def test_equal_training_scores_are_not_broken_by_index_or_controls():
    v,s,r,_=demo.fixture()
    for a,b in zip(s['catalogue'],r['catalogue']):b.update(x_native=a['x_native'],y_native=a['y_native'])
    r['catalogue'][29]['x_native']-=1
    r['catalogue'][30].update(x_native=s['catalogue'][29]['x_native']+1,y_native=s['catalogue'][29]['y_native'])
    with patch('gar.vote_feasibility.rigid_fit',return_value=(np.eye(2),np.zeros(2))),patch('gar.vote_feasibility.fit_controlled',side_effect=AssertionError('no controls')):
        got=training_only_trial(v,s,r)
    assert got['status']=='blocked_training_score_tie' and not got['model_usable']


def test_incomplete_enumeration_stops_before_any_fit():
    answers,complete=enumerate_maxima(np.ones((7,7),bool),[],7)
    assert len(answers)==1000 and not complete
    v,s,r,_=demo.fixture()
    with patch('gar.vote_feasibility.enumerate_maxima',return_value=([[]],False)),patch('gar.vote_feasibility.rigid_fit',side_effect=AssertionError('no fit')):
        got=training_only_trial(v,s,r)
    assert got['status']=='blocked_incomplete_enumeration'


@pytest.mark.parametrize('votes',[[[True]],[[float('nan')]],[[1.5]],[[-1]],[],[[0]*81]])
def test_bad_vote_matrices_rejected(votes):
    with pytest.raises(ValueError):analyze_votes(votes)


def test_graph_phase_does_not_fit_and_zero_graph_is_not_admission():
    with patch('numpy.linalg.svd',side_effect=AssertionError('no fit')):
        got=analyze_votes(np.zeros((3,4),dtype=int))
    assert got['positive_graph']['cardinality']==0 and not got['strict_pairs']
