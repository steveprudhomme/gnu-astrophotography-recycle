# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
"""FR : Temps/effectifs inventés ; aucun essai de détection astronomique.
EN: Invented timestamps/counts, not an astronomical detection experiment.
"""
import json
from copy import deepcopy
from pathlib import Path
import socket
import subprocess,sys
import pytest
from gar.archive_time_coverage import temporal_seed_domain


def test_short_passage_has_no_temporally_admissible_pair():
    result=temporal_seed_domain([0,10,20,30,40,100],[1,1,1,0,0,0])
    assert result['minimum_seed_span_seconds']==50
    assert result['admissible_seed_frame_pairs']==[] and result['temporally_excluded_pairs']==3
    assert not result['natural_recovery_measured'] and result['geometric_hypotheses_not_counted']


def test_exact_seed_boundary_is_inclusive():
    r=temporal_seed_domain([0,25,50,60,80,100],[1,1,1,0,0,0])
    assert r['admissible_seed_frame_pairs']==[[0,2]] and r['temporally_excluded_pairs']==2


def test_offset_and_detection_multiplicity_do_not_change_temporal_domain():
    a=temporal_seed_domain([0,25,50,60,80,100],[1,1,1,0,0,0])
    b=temporal_seed_domain([2000,2025,2050,2060,2080,2100],[10,30,5,0,0,0])
    assert a==b


def test_no_detections_means_no_seed_pairs_not_full_sensitivity():
    r=temporal_seed_domain([0,50,100],[0,0,0])
    assert r['admissible_seed_frame_pairs']==[] and r['temporally_excluded_pairs']==0
    assert r['search_complete_scope']=='configured_hypotheses_only_not_all_moving_objects'


def test_zero_fraction_and_full_fraction_boundaries():
    assert len(temporal_seed_domain([0,50,100],[1,1,1],seed_min_span_fraction=0)['admissible_seed_frame_pairs'])==3
    assert temporal_seed_domain([0,50,100],[1,1,1],seed_min_span_fraction=1)['admissible_seed_frame_pairs']==[[0,2]]


@pytest.mark.parametrize('times',[[0,0,100],[0,50,float('nan')],[0,50,float('inf')],
    [0,True,100],[-1e308,0,1e308],[0,50,10**1000],['0',50,100]])
def test_bad_times_refuse(times):
    with pytest.raises(ValueError):temporal_seed_domain(times,[1,1,1])


@pytest.mark.parametrize('fraction',[-1,1.1,float('nan'),float('inf'),True,None])
def test_bad_fraction_refuses(fraction):
    with pytest.raises(ValueError):temporal_seed_domain([0,50,100],[1,1,1],seed_min_span_fraction=fraction)


@pytest.mark.parametrize('counts',[[1,1],[1,-1,1],[1,True,1],[1,1.,1]])
def test_invalid_counts_refuse(counts):
    with pytest.raises(ValueError):temporal_seed_domain([0,50,100],counts)


def test_pure_diagnostic_keeps_inputs_and_does_not_read_files(monkeypatch):
    times=[0,50,100];counts=[1,2,3];before=deepcopy((times,counts))
    def forbidden(*a,**k):pytest.fail('No filesystem/network access')
    for name in ['open','exists','stat','resolve']:monkeypatch.setattr(Path,name,forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    result=temporal_seed_domain(times,counts)
    assert (times,counts)==before and json.loads(json.dumps(result))==result


def test_example_runs_isolated_and_does_not_claim_a_position_search(tmp_path):
    script=Path(__file__).resolve().parents[1]/'examples/check_short_passage_coverage.py'
    execution=subprocess.run([sys.executable,'-I',str(script)],cwd=tmp_path,capture_output=True,text=True,check=True)
    r=json.loads(execution.stdout)
    assert r['positions_not_searched'] and r['short_passage']['admissible_seed_frame_pairs']==[]
    assert r['boundary_passage']['admissible_seed_frame_pairs']==[[0,2]]
    assert not list(tmp_path.iterdir())
