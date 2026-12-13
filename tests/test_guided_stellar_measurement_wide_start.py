# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Nouveau profil, nouveau sceau ; garder l'ancien réservé hors des tests.
EN: Explicit wide-start copies preserve IO safeguards and independent integration.
Only new open fixtures are read; no old reserved prediction or answer is loaded.
Every temporary/evidence file stays in the configured dedicated local/ directory.
"""
import builtins
import copy
import importlib.util
import json
import math
import os
from pathlib import Path
import socket
from types import SimpleNamespace
import uuid

import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[1]
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/stellar-prf-wide-start-test-evidence')))
GIB=1024**3


def _load(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


@pytest.fixture
def benchmark(monkeypatch):
    def forbidden(*args,**kwargs):raise AssertionError('No network in synthetic software test')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    return _load('_test_stellar_benchmark_wide_start','examples/validate_stellar_prf_wide_start.py')


@pytest.fixture
def workspace():
    base=PRIVATE/'fixtures'/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    return base


def test_new_specification_is_deterministic_complete_and_has_no_fit_dependency(benchmark,monkeypatch):
    original=builtins.__import__
    def guarded(name,*args,**kwargs):
        if name.startswith('photutils') or name in ('guided_stellar_prf','measure_guided_stars','guided_stellar_prf_wide_start','measure_guided_stars_wide_start','reference_pixel_integrals','pixel_integrated_prf'):
            raise AssertionError('Generation imported production/reference machinery')
        return original(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',guarded)
    spec=benchmark.build_specification()
    assert spec==benchmark.build_specification()
    assert spec['seed']==2026121310
    assert [s['scene'] for s in spec['scenes']]==['A1','A2','A3','S1','S2','S3','S4','S5']
    assert sum(len(e['stars']) for s in spec['scenes'] for e in s['epochs'])==320
    assert len(spec['negatives'])==64
    for family in ('independent','correlated','hot_pixel','segment'):
        assert sum(r['family']==family for r in spec['negatives'])==16
    for scene in spec['scenes'][:3]:
        for row in scene['epochs']:
            assert len(row['stars'])==len(row['guides'])==5
            for star in row['stars']:
                assert star['family']=='gaussian'
                assert 1.2<=star['sigma_x']<=2.8 and 1.2<=star['sigma_y']<=2.8
                position=row['guides'][star['label']]
                assert max(abs(position[k]-star['centre'][i]) for i,k in enumerate(('x','y'))) <= (.5 if scene['scene']=='A1' else 4.)
            for i,star in enumerate(row['stars']):
                assert all(math.dist(star['centre'],s['centre'])>=60 for s in row['stars'][i+1:])


def test_prepare_writes_and_hashes_spec_before_rendering(benchmark,workspace,monkeypatch):
    def renderer(specification,output):
        path=Path(specification);seal=benchmark._load(path.parent/'specification-seal.json')
        assert seal['sha256']==benchmark._sha(path)
        assert seal['generation_started'] is False
        assert len(benchmark._load(path)['scenes'])==8
        assert not Path(output).exists()
        return dict(status='render_not_run_in_this_unit_test')
    monkeypatch.setattr(benchmark,'render_reserved',renderer)
    result=benchmark.prepare_reserved(workspace/'local/seal')
    assert result['status']=='render_not_run_in_this_unit_test'


def test_seal_only_does_not_render_or_import_a_production_model(benchmark,workspace,monkeypatch):
    def forbidden(*args,**kwargs):raise AssertionError('Seal-only attempted rendering/production')
    monkeypatch.setattr(benchmark,'_render_frame',forbidden)
    monkeypatch.setattr(benchmark,'_engine',forbidden)
    result=benchmark.prepare_reserved(workspace/'local/seal',seal_only=True)
    assert result['status']=='sealed'
    assert benchmark._sha(result['specification'])==result['sha256']
    with pytest.raises(ValueError):benchmark.prepare_reserved(workspace/'local/seal',seal_only=True)


def test_independent_midpoint_richardson_matches_erf(benchmark):
    star=dict(centre=[.17,.63],sigma_x=1.3,sigma_y=2.1,rho=0.,family='gaussian')
    x,y=np.meshgrid(np.arange(-1.,2.),np.arange(-1.,2.))
    low=benchmark._density_integral(x,y,star,order=64)
    high=benchmark._density_integral(x,y,star,order=128)
    actual=(4*high-low)/3
    expected=np.empty(x.shape)
    for index in np.ndindex(x.shape):
        def axis(value,centre,sigma):
            return .5*(math.erf((value+.5-centre)/(sigma*math.sqrt(2)))-math.erf((value-.5-centre)/(sigma*math.sqrt(2))))
        expected[index]=axis(x[index],.17,1.3)*axis(y[index],.63,2.1)
    assert np.max(abs(high-low))<=1e-4
    np.testing.assert_allclose(actual,expected,rtol=0,atol=1e-10)


def test_specification_change_is_refused_before_array_render(benchmark,workspace,monkeypatch):
    result=benchmark.prepare_reserved(workspace/'local/seal',seal_only=True)
    path=Path(result['specification']);document=benchmark._load(path);document['criteria']['nominal_expected']=1
    path.write_text(json.dumps(document),encoding='utf-8')
    def forbidden(*args,**kwargs):raise AssertionError('Rendered an altered specification')
    monkeypatch.setattr(benchmark,'_render_frame',forbidden)
    with pytest.raises(ValueError):benchmark.render_reserved(path,workspace/'local/rendered')
    assert not (workspace/'local/rendered').exists()


def test_benchmark_json_ambiguity_and_nonfinite_constants_are_refused(benchmark,workspace):
    for i,raw in enumerate(['{"seed":1,"seed":2}','{"seed":NaN}']):
        path=workspace/f'local/bad-{i}.json';path.write_text(raw,encoding='utf-8')
        with pytest.raises(ValueError):benchmark._load(path)


@pytest.fixture
def recipe(monkeypatch):
    def forbidden(*args,**kwargs):raise AssertionError('No network in synthetic IO tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    module=_load('_test_guided_stellar_measurement_wide_start','examples/measure_guided_stars_wide_start.py')
    for item in (module,module.S2B,module.S2C):
        monkeypatch.setattr(item,'resource_snapshot',lambda path:dict(disk_free_bytes=20*GIB,available_memory_bytes=12*GIB))
    return module


def _inputs(recipe,base):
    recipe.make_demo(base/'local/demo',base=base)
    path=base/'local/demo/plan.json'
    return path,json.loads(path.read_text(encoding='utf-8'))


def _save(path,value):
    Path(path).write_text(json.dumps(value,allow_nan=False,indent=2)+'\n',encoding='utf-8')


def _stub_fits(recipe,monkeypatch):
    """FR : Isoler le pipeline des tests numériques déjà distincts.
    EN: Isolate IO from independent numerical tests, without claiming recovery.
    """
    def fitted(image,position):
        return dict(guide=position,accepted=True,status='accepted',centre_native_pixels=[position['x'],position['y']],
            centre_max_standard_error_pixels=.1,formal_centre_covariance_pixels2=[[.01,0.],[0.,.01]],
            cases=[dict(case_id=name,status='accepted',accepted=True) for name in recipe.maths.VARIANTS],refusal_reasons=[])
    monkeypatch.setattr(recipe.maths,'fit_star',fitted)


def test_measurement_decodes_each_frame_once_and_preserves_identity_distinction(recipe,workspace,monkeypatch):
    path,_=_inputs(recipe,workspace);_stub_fits(recipe,monkeypatch)
    reader=recipe._read_image;calls=[]
    def counted(path):calls.append(str(path));return reader(path)
    monkeypatch.setattr(recipe,'_read_image',counted)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['execution_complete'] is True and result['exit_code']==0
    assert len(calls)==len(set(calls))==8
    assert len(result['frames'])==8 and sum(len(f['stars']) for f in result['frames'])==40
    assert result['frames'][0]['registration']['independent_control_test_performed'] is False
    assert result['all_inputs_unchanged'] is True
    assert result['comet_fit_run'] is False and result['motion_validated'] is False
    assert len(list((workspace/'local/result').glob('progress-*.json')))==8


@pytest.mark.parametrize('fault',['duplicate_role','unknown_key','bad_diagnostic_hash','flag_string','changed_guide','wrong_schema','wrong_labels'])
def test_invalid_plan_or_false_diagnostic_stops_before_pixels(recipe,workspace,monkeypatch,fault):
    path,plan=_inputs(recipe,workspace)
    if fault=='duplicate_role':plan['control_labels'][0]=plan['training_labels'][0]
    elif fault=='unknown_key':plan['unexpected']=True
    elif fault=='bad_diagnostic_hash':plan['diagnostic']['sha256']='0'*64
    elif fault in ('flag_string','wrong_schema','wrong_labels'):
        target=workspace/plan['diagnostic']['path'];doc=json.loads(target.read_text(encoding='utf-8'))
        if fault=='flag_string':doc['all_inputs_unchanged']='true'
        elif fault=='wrong_schema':doc['guided_star_diagnostic_schema_version']='2.0'
        else:doc['labels']=list(reversed(doc['labels']))
        _save(target,doc);plan['diagnostic']['sha256']=recipe.S1._digest(target)
    else:
        target=workspace/plan['diagnostic_plan']['path'];doc=json.loads(target.read_text(encoding='utf-8'))
        doc['epochs'][0]['choices'][0]['position']['x']+=1;_save(target,doc)
        plan['diagnostic_plan']['sha256']=recipe.S1._digest(target)
    _save(path,plan)
    def forbidden(*args,**kwargs):raise AssertionError('Decoded pixels before validating all evidence')
    monkeypatch.setattr(recipe,'_read_image',forbidden)
    with pytest.raises(ValueError):recipe.measure_session(path,workspace/'local/result',base=workspace)


def _first_copy(recipe,base,plan,last=False):
    diagnostic=json.loads((base/plan['diagnostic']['path']).read_text(encoding='utf-8'))
    return base/diagnostic['frames'][-1 if last else 0]['local_copy']


def test_last_copy_checked_before_first_decode(recipe,workspace,monkeypatch):
    path,plan=_inputs(recipe,workspace);target=_first_copy(recipe,workspace,plan,last=True)
    with target.open('ab') as stream:stream.write(b'changed before preflight')
    def forbidden(*args,**kwargs):raise AssertionError('Read a pixel before all eight hashes')
    monkeypatch.setattr(recipe,'_read_image',forbidden)
    with pytest.raises(ValueError):recipe.measure_session(path,workspace/'local/result',base=workspace)


def test_late_csv_input_change_invalidates_stars_and_registrations(recipe,workspace,monkeypatch):
    path,plan=_inputs(recipe,workspace);_stub_fits(recipe,monkeypatch)
    target=_first_copy(recipe,workspace,plan);original=recipe._csv;changed=False
    def writing(*args,**kwargs):
        nonlocal changed
        original(*args,**kwargs)
        if not changed:
            with target.open('ab') as stream:stream.write(b'changed during CSV writing')
            changed=True
    monkeypatch.setattr(recipe,'_csv',writing)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['execution_complete'] is False and result['exit_code']==2
    assert result['all_inputs_unchanged'] is False and result['all_generated_products_invalidated'] is True
    assert result['accepted_star_count']==result['accepted_nonreference_registration_count']==0
    assert all(f['registration']['R'] is None for f in result['frames'])
    assert all(s['accepted'] is False for f in result['frames'] for s in f['stars'].values())
    assert result['product_interpretation_warning']


def test_source_change_after_last_figure_invalidates_every_product(recipe,workspace,monkeypatch):
    path,_=_inputs(recipe,workspace);_stub_fits(recipe,monkeypatch)
    shared=recipe.source_profile();name=next(iter(shared['sources']));old=shared['sources'][name]
    monkeypatch.setattr(recipe,'source_profile',lambda:shared)
    figure=recipe._registration_figure
    def changed(*args,**kwargs):figure(*args,**kwargs);shared['sources'][name]='0'*64
    monkeypatch.setattr(recipe,'_registration_figure',changed)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['source_profile']['sources'][name]==old
    assert result['all_sources_unchanged'] is False and result['all_generated_products_invalidated'] is True
    assert result['exit_code']==2 and result['accepted_star_count']==0


@pytest.mark.parametrize('fault',['read','frame_media','csv','registration_media'])
def test_partial_processing_keeps_all_eight_slots(recipe,workspace,monkeypatch,fault):
    path,_=_inputs(recipe,workspace);_stub_fits(recipe,monkeypatch)
    def unavailable(*args,**kwargs):raise OSError('Injected fictional processing error')
    if fault=='read':
        original=recipe._read_image;count=0
        def reading(*args,**kwargs):
            nonlocal count
            count+=1
            if count==4:return unavailable()
            return original(*args,**kwargs)
        monkeypatch.setattr(recipe,'_read_image',reading)
    else:monkeypatch.setattr(recipe,{'frame_media':'_frame_figure','csv':'_csv','registration_media':'_registration_figure'}[fault],unavailable)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['execution_complete'] is False and result['exit_code']==2
    assert len(result['frames'])==8 and sum(len(f['stars']) for f in result['frames'])==40
    assert result['all_inputs_unchanged'] is True and result['errors']


def test_existing_output_and_unknown_resources_refuse_before_pixels(recipe,workspace,monkeypatch):
    path,_=_inputs(recipe,workspace)
    out=workspace/'local/old';out.mkdir();(out/'keep.txt').write_text('keep',encoding='utf-8')
    with pytest.raises(ValueError):recipe.measure_session(path,out,base=workspace)
    assert (out/'keep.txt').read_text(encoding='utf-8')=='keep'
    monkeypatch.setattr(recipe,'resource_snapshot',lambda path:dict(disk_free_bytes=None,available_memory_bytes=12*GIB))
    def forbidden(*args,**kwargs):raise AssertionError('Decoded with unknown resource budget')
    monkeypatch.setattr(recipe,'_read_image',forbidden)
    with pytest.raises(ValueError):recipe.measure_session(path,workspace/'local/result',base=workspace)


def test_model_refusals_are_complete_but_not_admitted_measurements(recipe,workspace,monkeypatch):
    path,_=_inputs(recipe,workspace)
    def refused(image,position):
        return dict(accepted=False,status='refused',guide=position,centre_native_pixels=None,
            refusal_reasons=['intentional_open_fixture_refusal'],cases=[])
    monkeypatch.setattr(recipe.maths,'fit_star',refused)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['execution_complete'] is True and result['exit_code']==0
    assert result['accepted_star_count']==result['accepted_nonreference_registration_count']==0
    assert all(f['registration']['accepted'] is False for f in result['frames'])


def _unit_receipt(recipe,base):
    """FR : Fausse preuve OUVERTE pour tester les gardes, jamais une qualification.
    EN: An explicitly fabricated open test receipt exercises guards only.
    It must never be used to admit an observation or reserved scientific run.
    """
    receipt=dict(guided_stellar_qualification_receipt_schema_version='1.0',
        record_kind='internal_reserved_stellar_qualification',input_kind='synthetic',
        qualification_passed=True,predictions_complete=True,all_inputs_unchanged=True,all_sources_unchanged=True,
        source_profile=copy.deepcopy(recipe.source_profile()),parameters=copy.deepcopy(recipe.PARAMETERS),
        criteria=copy.deepcopy(recipe.QUALIFICATION_CRITERIA),criteria_results=dict(nominal_recovered=120,
            nominal_error_passed=True,nominal_median_bias_norm_pixels=0.,nominal_bias_passed=True,
            negative_accepted=0,negative_passed=True,nominal_nonreference_registrations=21,
            nominal_registrations_passed=True,bad_comparisons_blocked=True,reference_refusal_blocks_all=True),
        reserved_benchmark=True,external_certification=False)
    for key in ('predictions','manifest','specification','answers'):
        target=base/f'local/unit-receipt-{key}.json';_save(target,dict(open_unit_fixture=True,key=key))
        receipt[key]=dict(path=target.relative_to(base).as_posix(),sha256=recipe.S1._digest(target))
    target=base/'local/unit-receipt.json';_save(target,receipt)
    return dict(path=target.relative_to(base).as_posix(),sha256=recipe.S1._digest(target)),receipt


def _private_unit_inputs(recipe,base,monkeypatch):
    """FR : Isoler la nouvelle porte privée des anciennes preuves déjà testées.
    EN: Bind synthetic diagnostics to simulated private roles. Only historical
    S2C binding/preflight is doubled; the new receipt gate runs unmodified.
    All decoded files remain the public fictional demo, never observations.
    """
    path,plan=_inputs(recipe,base)
    desc_path=base/plan['diagnostic_plan']['path'];desc=json.loads(desc_path.read_text(encoding='utf-8'))
    original_binding=recipe.S2C._evidence(desc,base)
    old_preflight=recipe.S2B._preflight
    monkeypatch.setattr(recipe.S2C,'_evidence',lambda document,base:original_binding)
    monkeypatch.setattr(recipe.S2B,'_preflight',lambda frames,kind,base:old_preflight(frames,'synthetic',base))
    desc['input_kind']='private_local_copy';desc['labels']+=['U3','U1']
    for epoch in desc['epochs']:
        by_label={c['label']:c for c in epoch['choices']}
        for new,old in (('U3','F1'),('U1','F3')):
            choice=copy.deepcopy(by_label[old]);choice['label']=new;epoch['choices'].append(choice)
    _save(desc_path,desc)
    diag_path=base/plan['diagnostic']['path'];diag=json.loads(diag_path.read_text(encoding='utf-8'))
    diag.update(input_kind='private_local_copy',labels=desc['labels'],plan_sha256=recipe.S1._digest(desc_path))
    for frame in diag['frames']:
        by_label={c['label']:c for c in frame['choices']}
        for new,old in (('U3','F1'),('U1','F3')):
            choice=copy.deepcopy(by_label[old]);choice['label']=new;frame['choices'].append(choice)
    diag.update(spot_count=56,described_spot_count=56,absent_spot_count=0)
    _save(diag_path,diag)
    plan.update(input_kind='private_local_copy',training_labels=['U3','F2','C2'],control_labels=['U1','C1'])
    plan['diagnostic_plan']['sha256']=recipe.S1._digest(desc_path);plan['diagnostic']['sha256']=recipe.S1._digest(diag_path)
    _save(path,plan)
    return path,plan


@pytest.mark.parametrize('fault',['absent','incomplete','failed','version','parameters','bool_count','false_flag','old_start','old_profile','old_source'])
def test_private_receipt_refusals_happen_before_pixels(recipe,workspace,monkeypatch,fault):
    path,plan=_private_unit_inputs(recipe,workspace,monkeypatch)
    pin,receipt=_unit_receipt(recipe,workspace)
    if fault=='incomplete':receipt.pop('predictions')
    elif fault=='failed':receipt['qualification_passed']=False
    elif fault=='version':receipt['source_profile']['gar_version']='different-historical-environment'
    elif fault=='parameters':receipt['parameters']['maximum_sensitivity_distance_pixels']=1.
    elif fault=='bool_count':receipt['criteria_results']['negative_accepted']=False
    elif fault=='false_flag':receipt['predictions_complete']='true'
    elif fault=='old_start':receipt['parameters']['initial_sigma_pixels']=2.
    elif fault=='old_profile':receipt['parameters']['profile_id']='historical_profile'
    elif fault=='old_source':
        old=receipt['source_profile']['sources'].pop('examples/guided_stellar_prf_wide_start.py')
        receipt['source_profile']['sources']['examples/guided_stellar_prf.py']=old
    target=workspace/pin['path'];_save(target,receipt);pin['sha256']=recipe.S1._digest(target)
    plan['qualification_receipt']=None if fault=='absent' else pin;_save(path,plan)
    def forbidden(*args,**kwargs):raise AssertionError('Decoded before private receipt was admitted')
    monkeypatch.setattr(recipe,'_read_image',forbidden)
    with pytest.raises(ValueError):recipe.measure_session(path,workspace/'local/result',base=workspace)


def test_late_pinned_qualification_evidence_change_invalidates_simulated_private_run(recipe,workspace,monkeypatch):
    path,plan=_private_unit_inputs(recipe,workspace,monkeypatch);pin,receipt=_unit_receipt(recipe,workspace)
    plan['qualification_receipt']=pin;_save(path,plan);_stub_fits(recipe,monkeypatch)
    target=workspace/receipt['answers']['path'];original=recipe._registration_figure
    def changed(*args,**kwargs):
        original(*args,**kwargs)
        with target.open('ab') as stream:stream.write(b'changed after last output medium')
    monkeypatch.setattr(recipe,'_registration_figure',changed)
    result=recipe.measure_session(path,workspace/'local/result',base=workspace)
    assert result['qualification_admitted'] is True
    assert result['integrity']['qualification_answers']!='unchanged'
    assert result['all_generated_products_invalidated'] is True and result['accepted_star_count']==0
    assert result['exit_code']==2


def _open_manifest(benchmark,base):
    """FR : Manifeste artificiel sans étoile ; ce n'est PAS le réservé rendu.
    EN: Artificial IO-only manifest, not rendered reserved data or predictions.
    Only the eight arrays needed by the A1 software path are materialized.
    """
    out=base/'local/open-manifest';(out/'arrays').mkdir(parents=True)
    scenes=[]
    for name in benchmark.SCENES:
        frames=[]
        for epoch in range(8):
            relative=f'arrays/{name}-{epoch:02d}.npy'
            if name=='A1':np.save(out/relative,np.zeros((384,384)),allow_pickle=False)
            frames.append(dict(epoch=epoch,path=relative,sha256=benchmark._sha(out/relative) if name=='A1' else '0'*64,
                guides={label:dict(x=80.+i*40.,y=100.) for i,label in enumerate(benchmark.LABELS)}))
        scenes.append(dict(scene=name,frames=frames))
    negatives=[dict(index=i,path=f'arrays/negative-{i:02d}.npy',sha256='0'*64,guide=dict(x=32.,y=32.)) for i in range(64)]
    manifest=dict(stellar_reserved_manifest_schema_version='1.0',seed=benchmark.SEED,profile_id=benchmark.PROFILE_ID,scenes=scenes,negatives=negatives,
        labels=list(benchmark.LABELS),training_labels=benchmark.TRAINING,control_labels=benchmark.CONTROLS,
        criteria=benchmark.CRITERIA,specification=dict(path=str(out/'forbidden-specification.json'),sha256='0'*64),
        answers=dict(path='forbidden-answers.json',sha256='0'*64))
    path=out/'manifest.json';_save(path,manifest)
    return path,manifest


def _unit_prediction_engine(benchmark,monkeypatch):
    def fitted(image,position):return dict(accepted=False,status='refused',centre_native_pixels=None,
        refusal_reasons=['open_software_fixture_has_no_star'],cases=[])
    def registered(stars,reference,**kwargs):return dict(accepted=False,
        reference_identity_by_definition=kwargs['is_reference'],independent_control_test_performed=False)
    profile=dict(sources={'open_unit_source':'1'*64},libraries={'open_unit_library':'not-a-scientific-qualification'})
    engine=SimpleNamespace(maths=SimpleNamespace(fit_star=fitted,fit_stellar_registration=registered,PARAMETERS={'open_unit_fixture':True,'profile_id':benchmark.PROFILE_ID,'initial_sigma_pixels':3.5}),
        source_profile=lambda:copy.deepcopy(profile))
    monkeypatch.setattr(benchmark,'_engine',lambda:engine)
    monkeypatch.setattr(benchmark,'_guard',lambda path:None)


@pytest.mark.parametrize('mutation',['manifest','benchmark_source'])
def test_open_prediction_records_initial_hash_and_detects_late_change(benchmark,workspace,monkeypatch,mutation):
    path,_=_open_manifest(benchmark,workspace);_unit_prediction_engine(benchmark,monkeypatch)
    initial=benchmark._sha(path);original_save=benchmark._save;original_sha=benchmark._sha;changed=False
    def saving(target,value):
        nonlocal changed
        original_save(target,value)
        if Path(target).name=='progress-08.json':
            changed=True
            if mutation=='manifest':
                with path.open('a',encoding='utf-8') as stream:stream.write('\n')
    def digest(target):
        if mutation=='benchmark_source' and changed and Path(target)==Path(benchmark.__file__):return '0'*64
        return original_sha(target)
    monkeypatch.setattr(benchmark,'_save',saving);monkeypatch.setattr(benchmark,'_sha',digest)
    result=benchmark.predict(path,'A1',workspace/'local/predicted')
    assert result['exit_code']==2 and result['status']=='partial'
    report=benchmark._load(result['predictions'])
    assert report['manifest_sha256']==initial
    if mutation=='manifest':
        assert report['manifest_unchanged'] is False and report['all_inputs_unchanged'] is False
        assert report['manifest_final_sha256']!=initial
    else:
        assert report['benchmark_source_unchanged'] is False and report['all_sources_unchanged'] is False


def test_open_prediction_does_not_open_truth_or_specification(benchmark,workspace,monkeypatch):
    path,_=_open_manifest(benchmark,workspace);_unit_prediction_engine(benchmark,monkeypatch)
    original=Path.open
    def guarded(file,*args,**kwargs):
        if 'forbidden' in str(file):raise AssertionError('Opened truth/specification during prediction')
        return original(file,*args,**kwargs)
    monkeypatch.setattr(Path,'open',guarded)
    result=benchmark.predict(path,'A1',workspace/'local/predicted')
    assert result['exit_code']==0 and result['predictions_complete'] is True


@pytest.mark.parametrize('mode',['predict','render'])
def test_partial_benchmark_stage_propagates_nonzero_cli_code(benchmark,workspace,monkeypatch,mode):
    compact=dict(status='partial',exit_code=2,predictions_complete=False)
    if mode=='predict':
        monkeypatch.setattr(benchmark,'predict',lambda *args,**kwargs:compact)
        args=['--predict','unused-open-fixture','--scene','A1']
    else:
        monkeypatch.setattr(benchmark,'render_reserved',lambda *args,**kwargs:compact)
        args=['--render-reserved','unused-open-fixture']
    assert benchmark.main([*args,'--output',str(workspace/'local/result')])==2


def test_comparison_rejects_fabricated_completeness_counters_and_truncated_truth(benchmark):
    prediction=dict(stellar_reserved_predictions_schema_version='1.0',scene='A1',results=[],registrations=[],
        predictions_complete=True,all_inputs_unchanged=True,all_sources_unchanged=True,manifest_unchanged=True,
        benchmark_source_unchanged=True,nominal_recovered=120)
    with pytest.raises(ValueError):benchmark._prediction_ledger(prediction)
    answers=dict(seed=benchmark.SEED,scenes=[dict(scene=name,epochs=[]) for name in benchmark.SCENES])
    with pytest.raises(ValueError):benchmark._answer_ledger(answers)


def test_last_npy_header_is_checked_before_any_model_call(benchmark,workspace,monkeypatch):
    path,manifest=_open_manifest(benchmark,workspace);_unit_prediction_engine(benchmark,monkeypatch)
    row=manifest['scenes'][0]['frames'][-1];target=path.parent/row['path']
    np.save(target,np.zeros(3),allow_pickle=False);row['sha256']=benchmark._sha(target);_save(path,manifest)
    def forbidden(*args,**kwargs):raise AssertionError('Started a model before checking every NPY header')
    monkeypatch.setattr(benchmark._engine().maths,'fit_star',forbidden)
    with pytest.raises(ValueError):benchmark.predict(path,'A1',workspace/'local/predicted')
    assert not (workspace/'local/predicted').exists()


def test_benchmark_refuses_outside_base_local_and_large_header(benchmark,workspace):
    with pytest.raises(ValueError):benchmark._new(benchmark.BENCHMARK_BASE/'outside-local')
    header=workspace/'local/oversized.npy'
    with header.open('wb') as stream:
        np.lib.format.write_array_header_1_0(stream,dict(descr='<f8',fortran_order=False,shape=(100000,100000)))
    with pytest.raises(ValueError):benchmark._array_descriptor(header,(384,384))
