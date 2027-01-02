# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2027 Steve Prud'Homme
"""FR : Oracles fictifs pour une revue sans nouvelle détection.
EN: Fictional oracles for review without new detection.
"""
from copy import deepcopy
import importlib.util
import json
from pathlib import Path

from astropy.io import fits
import numpy as np
from PIL import Image
import pytest

from gar.proposal_review import prepare,render

spec = importlib.util.spec_from_file_location('review_test_fixture',Path(__file__).parents[1]/'examples/proposal_review_demo.py')
demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(demo)


@pytest.fixture
def scene(tmp_path):
    manifest = demo.fixture(tmp_path/'local/demo',{n:'0'*64 for n in demo.runner.SOURCES})
    plan = json.loads(manifest.read_text())
    search = json.loads(Path(plan['search_path']).read_text())
    contract = json.loads(Path(plan['contract_path']).read_text())
    return search,contract


def test_registry_retains_missing_epochs_and_neighbours_do_not_classify(scene):
    search,_ = scene
    before = deepcopy(search)
    registry = prepare(search)
    assert registry['selected_proposal_ids']==['P0003','P0002','P0001']
    rows = {r['proposal_id']:r for r in registry['proposals']}
    assert rows['P0001']['context_only_epochs']==[2,5]
    assert rows['P0003']['context_only_epochs']==[0,1,2,4,5,6,7]
    # The real synthetic mover and the deliberately drifting fixed-star markers
    # both keep the same nearest reference feature. This cannot classify motion.
    assert rows['P0001']['distinct_nearest_reference_features']==1
    assert rows['P0002']['distinct_nearest_reference_features']==1
    assert all(not r['automatically_rejected'] and not r['physical_identity_established'] for r in rows.values())
    assert registry['reference_neighbour_is_descriptive_only'] and not registry['human_review_performed']
    assert search==before


def test_selection_cap_is_deterministic_and_all_deferred_records_remain(scene):
    search,_ = scene
    source = deepcopy(search['candidates'][1])
    for i in range(20):
        c = deepcopy(source)
        c['proposal_id']=f'X{i:03d}'
        c['rms_native_pixels']=i/100
        search['candidates'].append(c)
    first = prepare(search)
    search['candidates'].reverse()
    second = prepare(search)
    assert first['selected_proposal_ids']==second['selected_proposal_ids']
    assert len(first['selected_proposal_ids'])==12 and first['deferred_count']==11
    assert first['proposal_count']==23 and first['selected_proposal_ids'][0]=='P0003'
    row = next(r for r in first['proposals'] if r['proposal_id']=='P0002')
    assert len(row['other_proposals_sharing_detections'])==20
    assert not first['all_proposals_are_distinct_objects']


def test_tampered_centroid_refused_instead_of_creating_another_measurement(scene):
    search,_ = scene
    search['candidates'][0]['points'][0]['x'] += 1
    with pytest.raises(ValueError,match='catalogue'):
        prepare(search)


def test_render_all_epochs_even_for_streak_and_missing_detections(scene,tmp_path):
    search,contract = scene
    images = [fits.getdata(f['path']) for f in contract['frames']]
    original = [a.copy() for a in images]
    source = deepcopy(search)
    registry = prepare(search)
    result = render(images,search,registry,tmp_path/'gallery')
    assert result['generated_count']==3 and result['all_epochs_in_generated_cards']
    for e in result['entries']:
        assert e['represented_epochs']==list(range(8)) and not e['native_measurements_recomputed']
        with Image.open(tmp_path/'gallery'/e['gif']) as gif:
            assert gif.n_frames==8
            assert gif.info['duration']==700
        with Image.open(tmp_path/'gallery'/e['sheet']) as sheet:
            assert sheet.size==(1248,992)
    trail = next(e for e in result['entries'] if e['proposal_id']=='P0003')
    assert [e['retained_position_count'] for e in trail['epoch_contexts']]==[0,0,0,2,0,0,0,0]
    mover = next(e for e in result['entries'] if e['proposal_id']=='P0001')
    assert [e['retained_position_count'] for e in mover['epoch_contexts']]==[1,1,0,1,1,0,1,1]
    assert search==source and all(np.array_equal(a,b) for a,b in zip(images,original))


def test_render_refuses_a_changed_selection_before_output(scene,tmp_path):
    search,_ = scene
    registry=prepare(search)
    registry['selected_proposal_ids'].pop()
    with pytest.raises(ValueError,match='lection'):
        render([np.zeros((256,256))]*8,search,registry,tmp_path/'bad')
    assert not (tmp_path/'bad').exists()
