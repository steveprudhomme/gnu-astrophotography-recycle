# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Partition et affichage de propositions entièrement fictives.
EN: Partition and display of entirely fictional proposals.
"""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path

from astropy.io import fits
from PIL import Image,ImageChops
import pytest

from gar.review_batches import schedule,render_batch

spec=importlib.util.spec_from_file_location('batch_fixture',Path(__file__).parents[1]/'examples/review_batches_demo.py')
demo=importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


@pytest.fixture
def scene(tmp_path):
    p=demo.fixture(tmp_path/'local/demo',{n:'0'*64 for n in demo.runner.SOURCES})
    plan=json.loads(p.read_text())
    data={k:json.loads(Path(plan[k+'_path']).read_text()) for k in demo.runner.KINDS}
    return data


def test_exhaustive_disjoint_stable_partition_never_counts_generated_as_inspected(scene):
    s,r,o=(scene[k] for k in ('search','review_result','observations'))
    result=schedule(s,r,o)
    assert result['source_proposal_count']==29 and result['remaining_count']==17
    ids=[p for b in result['batches'] for p in b['proposal_ids']]
    assert len(ids)==len(set(ids))==17 and [len(b['proposal_ids']) for b in result['batches']]==[12,5]
    assert set(ids).isdisjoint(result['previous_inspected_ids'])
    assert set(ids)|set(result['previous_inspected_ids'])=={c['proposal_id'] for c in s['candidates']}
    o['observations'].reverse()
    assert schedule(s,r,o)==result
    assert not result['human_review_performed'] and not result['new_fit_performed']


@pytest.mark.parametrize('case',['missing_note','duplicate_note','missing_text','wrong_sheet_hash','wrong_registry','not_generated'])
def test_incomplete_unbound_history_is_rejected(scene,case):
    s,r,o=(scene[k] for k in ('search','review_result','observations'))
    if case=='missing_note':o['observations'].pop()
    if case=='duplicate_note':o['observations'].append(o['observations'][0])
    if case=='missing_text':o['observations'][0]['visual_observation']=''
    if case=='wrong_sheet_hash':o['observations'][0]['sheet_sha256']='0'*64
    if case=='wrong_registry':r['registry']['proposal_count']=0
    if case=='not_generated':r['all_selected_media_generated']=False
    with pytest.raises(ValueError):schedule(s,r,o)


def test_historical_renderer_subset_keeps_all_epochs_and_atlas_pixel_provenance(scene,tmp_path):
    s,r,o=(scene[k] for k in ('search','review_result','observations'))
    batch=schedule(s,r,o)['batches'][1]
    images=[fits.getdata(f['path']) for f in scene['contract']['frames']]
    original=deepcopy(s)
    report=render_batch(images,s,batch,tmp_path/'gallery')
    assert s==original and report['gallery']['generated_count']==5 and len(report['atlases'])==2
    assert report['reviewed_proposal_count']==0
    atlas=report['atlases'][0]
    assert atlas['proposal_ids']==batch['proposal_ids'][:4] and atlas['epochs']==list(range(8))
    with Image.open(tmp_path/'gallery'/atlas['file']) as im,Image.open(tmp_path/'gallery/card-01.png') as sheet:
        # Independent landmark checks: epoch0 unmarked native and epoch7 aligned.
        expected=sheet.crop((0,40,208,248)).resize((104,104),Image.Resampling.BILINEAR)
        actual=im.crop((0,56,104,160))
        assert ImageChops.difference(expected,actual).getbbox() is None
        expected=sheet.crop((1040,784,1248,992)).resize((104,104),Image.Resampling.BILINEAR)
        actual=im.crop((728,160,832,264))
        assert ImageChops.difference(expected,actual).getbbox() is None
    for entry in report['gallery']['entries']:
        with Image.open(tmp_path/'gallery'/entry['gif']) as gif:assert gif.n_frames==8


def test_batch_above_cap_or_reordered_is_refused_before_output(scene,tmp_path):
    s,r,o=(scene[k] for k in ('search','review_result','observations'))
    batch=schedule(s,r,o)['batches'][0]
    bad=deepcopy(batch)
    bad['proposal_ids']*=2
    with pytest.raises(ValueError):render_batch([],s,bad,tmp_path/'bad')
    bad=deepcopy(batch)
    bad['proposal_ids'].reverse()
    with pytest.raises(ValueError):render_batch([],s,bad,tmp_path/'bad')
    assert not (tmp_path/'bad').exists()
