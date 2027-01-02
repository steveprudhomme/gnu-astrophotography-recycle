# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Métriques fictives, aucun pixel. EN: Fictional metrics only, no pixels."""
from copy import deepcopy
import importlib.util
from pathlib import Path

import pytest
from gar.comet_report_audit import audit

spec=importlib.util.spec_from_file_location('audit_demo',Path(__file__).resolve().parents[1]/'examples/comet_report_audit_demo.py')
demo=importlib.util.module_from_spec(spec);spec.loader.exec_module(demo)


@pytest.mark.parametrize('n,expected',[(39,'blocked'),(40,'ready_for_separate_preparation')])
def test_quarter_capacity_is_necessary_not_sufficient(n,expected):
    workset,context=demo.fixture(n)
    result=audit(workset,[context]);assert result['windows'][0]['status']==expected
    assert result['windows'][0]['frames'][0]['count'] is None
    assert not result['reference_is_independent_control']


@pytest.mark.parametrize('key,value',[('matches',9),('median_pixels',.8),('p95_pixels',1.6),
                                    ('grid_cells_occupied',5),('quadrants_occupied',3)])
def test_saved_gate_failure_stays_blocked(key,value):
    w,c=demo.fixture();fid=c['window']['frame_ids'][1]
    c['window']['frames_models'][fid]['metrics']['control'][key]=value
    assert audit(w,[c])['windows'][0]['status']=='blocked'


def test_missing_model_is_unknown_not_zero():
    w,c=demo.fixture();c['window']['frames_models'].pop(c['window']['frame_ids'][1])
    row=audit(w,[c])['windows'][0]
    assert row['status']=='unknown' and row['frames'][1]['count']['inferred_count'] is None


def test_training_gate_failure_also_blocks():
    w,c=demo.fixture();fid=c['window']['frame_ids'][1]
    c['window']['frames_models'][fid]['metrics']['training']['matches']=19
    assert audit(w,[c])['windows'][0]['status']=='blocked'


def test_invalid_partition_cannot_qualify():
    w,c=demo.fixture();fid=c['window']['frame_ids'][1]
    c['window']['frames_models'][fid]['control_indices'][0]=0
    assert audit(w,[c])['eligible_contexts']==0


def test_wrong_reference_binding_cannot_qualify():
    w,c=demo.fixture();fid=c['window']['frame_ids'][1]
    c['window']['frames_models'][fid]['reference_frame_id']=fid
    assert audit(w,[c])['eligible_contexts']==0


def test_duplicate_selections_keep_separate_contexts():
    w,c=demo.fixture();other=deepcopy(c);other['context']='another-context'
    result=audit(w,[c,other])
    assert result['contexts_examined']==2 and result['unique_ordered_selections']==1
    assert result['duplicate_contexts']==1 and result['proposed_selection']['context']=='another-context'
    with pytest.raises(ValueError,match='Repeated context'):
        audit(w,[c,c])


def test_metadata_mismatch_blocks_and_missing_metadata_is_unknown():
    w,c=demo.fixture();cards=w['files'][1]['hdus'][0]['cards']
    next(r for r in cards if r['keyword']=='FILTER')['value']='different'
    assert audit(w,[c])['windows'][0]['status']=='blocked'
    w,c=demo.fixture();cards=w['files'][1]['hdus'][0]['cards']
    cards[:]=[r for r in cards if r['keyword']!='DATE-OBS']
    assert audit(w,[c])['windows'][0]['status']=='unknown'


def test_no_io_or_new_fit_in_pure_audit(monkeypatch):
    import builtins
    from gar import registration
    w,c=demo.fixture()
    def forbidden(*args,**kwargs):
        raise AssertionError('No file read, image or fit allowed')
    monkeypatch.setattr(builtins,'open',forbidden)
    for name in ('detect','solve','rigid_fit'):
        monkeypatch.setattr(registration,name,forbidden)
    result=audit(w,[c])
    assert result['images_read']==result['detector_calls']==result['fit_calls']==0
    assert result['coverage']['manifest_identities']==8


def test_measured_count_disagreement_is_unknown():
    w,c=demo.fixture();fid=c['window']['frame_ids'][1];c['measured_counts']={fid:41}
    assert audit(w,[c])['windows'][0]['status']=='unknown'
