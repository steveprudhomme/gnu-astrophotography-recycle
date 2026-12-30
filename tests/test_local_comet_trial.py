# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Essayer uniquement des FITS inventés, sans région donnée au moteur.
EN: Test invented FITS only, without supplying the region to the engine.
"""
import builtins
import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import subprocess
import uuid

import numpy as np
from astropy.io import fits
from PIL import Image
import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'examples/run_local_comet_trial.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d36-control/tests')))/'comet'


def _sha(path):
    with Path(path).open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def _save(path,value):
    Path(path).write_text(json.dumps(value,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def module(monkeypatch):
    """FR : Bloquer observations et réseau. EN: Block observations and network."""
    box=PRIVATE/uuid.uuid4().hex;(box/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(box))
    truth_permission={'after_saved_prediction':False}
    def denied(*args,**kwargs):raise AssertionError('No network or external command')
    monkeypatch.setattr(socket.socket,'connect',denied);monkeypatch.setattr(socket,'create_connection',denied)
    monkeypatch.setattr(socket,'getaddrinfo',denied);monkeypatch.setattr(subprocess,'run',denied);monkeypatch.setattr(subprocess,'Popen',denied)
    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                if target.suffix.lower() in ('.json','.fit','.fits','.fts','.npy') and ROOT/'local' in target.parents:
                    assert box in target.parents,'No observation or selected historical JSON'
                mode=args[0] if args else kwargs.get('mode','r')
                if target.name=='truth.json':assert any(c in mode for c in 'wax') or truth_permission['after_saved_prediction'],'No truth before predictions'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open));monkeypatch.setattr(io,'open',guard(io.open))
    original_stat=os.stat
    def stat(path,*args,**kwargs):
        if not isinstance(path,int):
            target=Path(os.path.abspath(os.fsdecode(path)))
            if target.suffix.lower() in ('.fit','.fits','.fts','.npy'):
                assert box in target.parents,'No real image metadata'
        return original_stat(path,*args,**kwargs)
    monkeypatch.setattr(os,'stat',stat)
    spec=importlib.util.spec_from_file_location('comet_fixture_'+uuid.uuid4().hex,SCRIPT)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    value.test_box=box;value.test_truth_permission=truth_permission
    monkeypatch.setattr(value,"resource_snapshot",lambda:dict(available_memory_bytes=12*1024**3,free_disk_bytes=20*1024**3))
    return value


def _demo(module):
    plan=Path(module.make_demo(module.test_box/'local/demo'))
    return plan,json.loads(plan.read_text(encoding='utf-8'))


def _run(module,path,name='trial'):
    return module.run_trial(path,expected_plan_sha=_sha(path),output=module.test_box/'local'/name)


def _refused(call):
    """FR : Accepter une erreur ou un reçu incomplet. EN: Accept an error or an incomplete receipt."""
    try:result=call()
    except (ValueError,OSError,RuntimeError):return
    assert result.get('complete') is False or result.get('products_valid') is False or result.get('exit_code')==2


def _fake_result(ids,*,candidates=None,usable=False):
    model=dict(rotation_matrix=[[1.,0.],[0.,1.]],translation_pixels=[0.,0.],model_usable=usable,strict_criteria_passed=False,exploratory_only=usable,reference_frame_id=ids[0])
    return dict(status='partial',candidates=candidates or [],frames_models={fid:copy.deepcopy(model) for fid in ids},diagnostics=dict(point=dict(status='unavailable',reason='fictional_registration_refusal'),diffuse=dict(status='unavailable',reason='fictional_registration_refusal'),streak=dict(status='complete',candidate_count=0),shift_stack=dict(status='not_requested')))


def test_detector_receives_only_pixels_times_and_ids_and_blind_output_precedes_region(module,monkeypatch):
    path,plan=_demo(module);calls=[];snapshots=[];original_read=module._read_frame;original_match=module._match_region
    def read(frame):
        calls.append(frame['frame_id']);image,receipt=original_read(frame);snapshots.append(np.asarray(image).copy());return image,receipt
    def processor(images,times,ids,**kwargs):
        assert len(images)==len(times)==len(ids)==8
        assert kwargs=={} or kwargs=={'metadata':None}
        assert ids==[f['frame_id'] for f in plan['frames']]
        assert times==[f['seconds_declared'] for f in plan['frames']]
        assert all(np.array_equal(a,b) for a,b in zip(images,snapshots))
        return _fake_result(ids)
    def match(result,region,frames):
        saved=module.test_box/'local/trial/blind-result.json'
        assert saved.is_file() and json.loads(saved.read_text())['engine_result']['candidates']==result['candidates']
        return original_match(result,region,frames)
    monkeypatch.setattr(module,'_read_frame',read);monkeypatch.setattr(module,'process_window_exploratory',processor);monkeypatch.setattr(module,'_match_region',match)
    _run(module,path)
    assert len(calls)==len(set(calls))==8


def test_real_engine_demo_keeps_bytes_and_scientific_qualification_false(module):
    """FR : Exercer le vrai moteur sur du fictif. EN: Exercise the real engine on fictional data."""
    path,plan=_demo(module);before={f['path']:_sha(module.test_box/f['path']) for f in plan['frames']}
    _run(module,path)
    output=module.test_box/'local/trial';report=json.loads((output/'trial.json').read_text())
    assert report['complete'] is True
    for field in ('natural_recovery_qualified','clock_qualified','absolute_astrometry_qualified','identity_confirmed'):
        if field in report:assert report[field] is False
    assert before=={f['path']:_sha(module.test_box/f['path']) for f in plan['frames']}
    assert (output/'blind-result.json').is_file() and (output/'region-comparison.json').is_file()
    blind=json.loads((output/'blind-result.json').read_text())
    comparison=json.loads((output/'region-comparison.json').read_text())
    assert blind['target_hints_sent'] is False and blind['metadata_sent'] is False
    assert blind['shift_stack_requested'] is False
    assert comparison['compatible_candidate_indices']
    # FR : Lire les réponses seulement après la sauvegarde des propositions.
    # EN: Read answers only after proposals have been saved.
    module.test_truth_permission['after_saved_prediction']=True
    truth=json.loads((path.parent/'truth.json').read_text())
    positions={p['frame_id']:p for p in truth['positions']}
    recovered=[]
    for index in comparison['compatible_candidate_indices']:
        candidate=blind['engine_result']['candidates'][index];matches=0
        for point in candidate['points']:
            assert point['frame_id'] in positions
            assert point['position_kind']=='native_centroid_mapped_rigidly'
            expected=positions[point['frame_id']]
            distance=np.hypot(point['x']-expected['x'],point['y']-expected['y'])
            matches+=distance<=3.0
        recovered.append(int(matches))
    # FR : Tolérance de fixture, pas un changement du moteur.
    # EN: Fixture tolerance, not an engine change.
    validation=dict(compatible_proposals=len(recovered),maximum_truth_matches=max(recovered),minimum_truth_matches=6,fixture_tolerance_native_pixels=3.,engine_threshold_changed=False,truth_read_after_saved_prediction=True)
    _save(module.test_box/'local/demo-validation.json',validation)
    print('COMET_DEMO_VALIDATION '+json.dumps(validation))
    assert max(recovered)>=6
    with Image.open(output/'raw.gif') as gif:
        assert gif.n_frames==8
        for i in range(8):gif.seek(i);assert gif.info['duration']==700
    with Image.open(output/'raw-montage.png') as montage:assert min(montage.size)>0


@pytest.mark.parametrize('fault',['duplicate_id','bad_manifest_index','bad_count','reverse_time','bad_shape','image_hash','external_image','source_hash','changed_parameters'])
def test_bad_plan_is_refused_before_any_decode(module,monkeypatch,fault):
    path,plan=_demo(module)
    if fault=='duplicate_id':plan['frames'][1]['frame_id']=plan['frames'][0]['frame_id']
    elif fault=='bad_manifest_index':plan['frames'][1]['manifest_index']=18
    elif fault=='bad_count':plan['frames'].pop()
    elif fault=='reverse_time':plan['frames'][1]['seconds_declared']=plan['frames'][0]['seconds_declared']
    elif fault=='bad_shape':plan['frames'][0]['shape']=[63,64]
    elif fault=='image_hash':plan['frames'][0]['sha256']='0'*64
    elif fault=='external_image':plan['frames'][0]['path']='D:/never-probed.fit'
    elif fault=='source_hash':plan['source_pins'][0]['sha256']='0'*64
    else:plan['parameters']['processing_parameters']['saturation_adu']=64000
    _save(path,plan)
    def denied(*args,**kwargs):raise AssertionError('Decode before refusal')
    monkeypatch.setattr(module,'_read_frame',denied)
    _refused(lambda:_run(module,path))


def test_wrong_plan_digest_cannot_decode(module,monkeypatch):
    path,plan=_demo(module)
    monkeypatch.setattr(module,'_read_frame',lambda *a,**k:pytest.fail('Unexpected decode'))
    _refused(lambda:module.run_trial(path,expected_plan_sha='0'*64,output=module.test_box/'local/trial'))


def test_refused_registration_keeps_raw_views_and_unavailable_profiles(module,monkeypatch):
    path,plan=_demo(module)
    monkeypatch.setattr(module,'process_window_exploratory',lambda images,times,ids,metadata=None:_fake_result(ids))
    _run(module,path);output=module.test_box/'local/trial';blind=json.loads((output/'blind-result.json').read_text())['engine_result']
    assert blind['diagnostics']['point']['status']=='unavailable'
    assert blind['diagnostics']['point']['reason']=='fictional_registration_refusal'
    assert (output/'raw.gif').is_file() and (output/'raw-montage.png').is_file()
    assert not (output/'aligned.gif').exists()


def test_processor_mutation_of_input_bytes_invalidates_trial(module,monkeypatch):
    path,plan=_demo(module)
    def changed(images,times,ids,metadata=None):
        target=module.test_box/plan['frames'][0]['path']
        with target.open('ab') as stream:stream.write(b'changed')
        return _fake_result(ids)
    monkeypatch.setattr(module,'process_window_exploratory',changed)
    _refused(lambda:_run(module,path))


def test_region_alone_is_not_a_measured_track_or_confirmed_identity(module):
    """FR : Prédiction et recouvrement restent distincts. EN: Prediction and overlap stay distinct."""
    path,plan=_demo(module);ids=[x['frame_id'] for x in plan['frames']];region=plan['post_search_region']
    x,y=region['x'],region['y']
    candidates=[dict(kind='point',points=[dict(frame_id=ids[0],x=x,y=y,aligned_x=x,aligned_y=y,time_seconds=0.,position_kind='native_centroid_mapped_rigidly')],velocity_pixels_per_declared_second=[1.,0.]),dict(kind='point',points=[dict(frame_id=ids[1],x=x+plan['frames'][1]['seconds_declared']-10.,y=y+3.,aligned_x=x+plan['frames'][1]['seconds_declared'],aligned_y=y,time_seconds=plan['frames'][1]['seconds_declared'],position_kind='native_centroid_mapped_rigidly')],velocity_pixels_per_declared_second=[1.,0.])]
    result=module._match_region(_fake_result(ids,candidates=candidates),region,plan['frames'])
    assert result['ambiguous'] is True and result['independent_truth_positions']==0
    assert result['comparisons'][0]['comparison_position_kind']=='measured_in_first_native_frame'
    assert result['comparisons'][1]['comparison_position_kind']=='predicted_at_first_epoch_not_observed'
    assert all(c['distance_native_pixels']==pytest.approx(0.) and c['identity_confirmed'] is False for c in result['comparisons'])


def test_unsigned_FITS_scaling_does_not_create_false_header_mutation_failure(module):
    """FR : BZERO reste vérifié avant data. EN: Check BZERO before data can mutate Astropy's in-memory header."""
    path,plan=_demo(module);frame=plan['frames'][0];target=module.test_box/frame['path']
    with fits.open(target,mode='readonly',memmap=False) as hdus:header=hdus[0].header.copy()
    pixels=np.full(tuple(frame['shape']),40000,dtype=np.uint16)
    fits.writeto(target,pixels,header=header,overwrite=True)
    frame['sha256']=_sha(target);before=_sha(target)
    image,receipt=module._read_frame(frame)
    assert np.asarray(image).dtype.kind in 'uif' and np.all(np.asarray(image)==40000)
    assert _sha(target)==before


def test_insufficient_resources_refuse_before_decode(module,monkeypatch):
    path,plan=_demo(module)
    monkeypatch.setattr(module,'resource_snapshot',lambda:dict(available_memory_bytes=512*1024**2,free_disk_bytes=20*1024**3))
    monkeypatch.setattr(module,'_read_frame',lambda *a,**k:pytest.fail('Unexpected decode below reserve'))
    _refused(lambda:_run(module,path))


def test_usable_weak_models_keep_strict_failure_and_readonly_FITS(module,monkeypatch):
    path,plan=_demo(module);original=fits.open;opened=[]
    def readonly(path,*args,**kwargs):
        mode=kwargs.get('mode',args[0] if args else 'readonly')
        assert mode=='readonly';opened.append(str(path));return original(path,*args,**kwargs)
    monkeypatch.setattr(fits,'open',readonly)
    monkeypatch.setattr(module,'process_window_exploratory',lambda images,times,ids,metadata=None:_fake_result(ids,usable=True))
    _run(module,path);output=module.test_box/'local/trial';blind=json.loads((output/'blind-result.json').read_text())['engine_result']
    assert opened
    assert all(m['strict_criteria_passed'] is False and m['exploratory_only'] is True for m in blind['frames_models'].values())
    assert (output/'aligned-montage.png').is_file() and (output/'aligned.gif').is_file()
    trial=json.loads((output/'trial.json').read_text())
    for key in ('natural_recovery_qualified','clock_qualified','absolute_astrometry_qualified','identity_confirmed'):
        if key in trial:assert trial[key] is False


def _private_region_fixture(module):
    """FR : Imiter un plan privé avec des données inventées. EN: Simulate a private plan using invented data."""
    path,plan=_demo(module);plan['input_kind']='private_local_copy';plan['session_id']='T1-S1'
    region=plan['post_search_region'];first=plan['frames'][0]
    source=module.test_box/'local/fictional-region-source.json'
    _save(source,dict(reference_plan_schema_version='1.0',input_kind='private_local_copy',frame=dict(local_copy=first['path'],sha256=first['sha256']),region=dict(x=region['x'],y=region['y'],exclusion_radius_pixels=region['radius'])))
    plan['post_search_region_source']=dict(path=source.relative_to(module.test_box).as_posix(),sha256=_sha(source))
    _save(path,plan)
    return path,plan,source


@pytest.mark.parametrize('fault',['missing_pin','bad_source_SHA','different_region'])
def test_private_region_requires_exact_pinned_fictional_provenance_before_decode(module,monkeypatch,fault):
    path,plan,source=_private_region_fixture(module)
    if fault=='missing_pin':plan.pop('post_search_region_source')
    elif fault=='bad_source_SHA':plan['post_search_region_source']['sha256']='0'*64
    else:plan['post_search_region']['x']+=1.
    _save(path,plan)
    monkeypatch.setattr(module,'_read_frame',lambda *a,**k:pytest.fail('Decode before regional provenance refusal'))
    _refused(lambda:_run(module,path))


def test_private_region_comes_from_pinned_generic_fixture_not_public_hardcode(module,monkeypatch):
    path,plan,source=_private_region_fixture(module)
    monkeypatch.setattr(module,'process_window_exploratory',lambda images,times,ids,metadata=None:_fake_result(ids))
    _run(module,path)
    comparison=json.loads((module.test_box/'local/trial/region-comparison.json').read_text())
    assert comparison['reference_region']==plan['post_search_region']
    assert comparison['compatibility_is_not_identification'] is True


def test_late_private_region_source_mutation_invalidates_trial(module,monkeypatch):
    path,plan,source=_private_region_fixture(module)
    def changed(images,times,ids,metadata=None):
        with source.open('a',encoding='utf-8') as stream:stream.write(' ')
        return _fake_result(ids)
    monkeypatch.setattr(module,'process_window_exploratory',changed)
    _refused(lambda:_run(module,path))
