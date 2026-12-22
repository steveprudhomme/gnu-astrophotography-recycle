# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Contrôler le témoin accepté avec des données exclusivement fictives.
EN: Check the accepted witness using exclusively fictional data.

No selected real FITS or historical observation receipt is opened.
Declared ledgers isolate IO contracts; they are never fabricated D10 results.
"""
import builtins
import copy
import hashlib
import importlib.util
import io
import json
import math
import os
from pathlib import Path
import socket
import sys
from types import SimpleNamespace
import uuid

import pytest

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'examples/compare_accepted_stellar_witness.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d22-control/tests')))


def _sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def _save(path,value):Path(path).write_text(json.dumps(value,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    """FR : Autoriser seulement les nouveaux pixels de cette fixture.
    EN: Allow only this fixture's newly created pixel files.
    """
    base=PRIVATE/uuid.uuid4().hex;(base/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(base))
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):monkeypatch.setenv(key,'1')
    def forbidden(*args,**kwargs):raise AssertionError('No network in fictional witness tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden);monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket,'getaddrinfo',forbidden)
    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                if target.suffix.lower() in ('.fit','.fits','.fts','.npy'):
                    assert base.absolute() in target.parents,'Only newly declared fixture pixels'
                if target.suffix.lower()=='.json' and (ROOT/'local').absolute() in target.parents:
                    assert base.absolute() in target.parents,'No selected observation receipt'
                assert target.name.casefold()!='truth.json','No generator truth access'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open));monkeypatch.setattr(io,'open',guard(io.open))
    return base


@pytest.fixture
def driver(workspace):
    spec=importlib.util.spec_from_file_location('_accepted_witness_'+uuid.uuid4().hex,SCRIPT)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def _declared_inventory():
    """FR : Métadonnées en mémoire pour la politique de choix seulement.
    EN: In-memory metadata for selection policy only.
    These flags declare a unit fixture, never a D10 measurement ledger.
    """
    def profile(label,decisions,cost):
        guide={'x':29.,'y':31.}
        groups=[]
        for i,accepted in enumerate(decisions):
            case={'case_id':'primary','status':'accepted' if accepted else 'refused','accepted':accepted,
                'weighted_rss':cost,'declared_unit_metadata':True}
            groups.append({'group_id':'parity_'+('00','01','10','11')[i],'cases':[case]})
        return {'guide':guide,'groups':groups}
    foreign={'epoch':0,'profiles':{'foreign':profile('foreign',[True]*4,1e-8)},'guides':{'foreign':{'x':29.,'y':31.}}}
    profiles={'reference':profile('reference',[False]*4,1.),'mixed':profile('mixed',[True,False,True,True],2.),
              'first-eligible':profile('first-eligible',[True,True,False,False],1000.),
              'later-lower-cost':profile('later-lower-cost',[True]*4,1e-12)}
    target={'epoch':1,'profiles':profiles,'guides':{name:copy.deepcopy(p['guide']) for name,p in profiles.items()}}
    return {'frames':[foreign,target]}


def test_witness_selection_uses_target_epoch_and_first_recorded_eligible_profile(driver):
    history=_declared_inventory();before=copy.deepcopy(history)
    chosen=driver._select_witness(history,epoch=1)
    assert chosen['label']=='first-eligible'
    assert [c['accepted'] for c in chosen['source_cases']]==[True,True]
    assert [c['status'] for c in chosen['source_cases']]==['accepted','accepted']
    assert history==before
    chosen['source_cases'][0]['accepted']=False
    assert history==before


def test_accepted_flag_and_status_must_both_match_before_eligibility(driver):
    history=_declared_inventory();case=history['frames'][1]['profiles']['first-eligible']['groups'][0]['cases'][0]
    case['status']='refused'
    assert driver._select_witness(history,epoch=1)['label']=='later-lower-cost'
    case['status']='accepted';case['accepted']=False
    assert driver._select_witness(history,epoch=1)['label']=='later-lower-cost'


def test_selection_without_a_matching_pair_cannot_choose_another_epoch(driver):
    history=_declared_inventory()
    for profile in history['frames'][1]['profiles'].values():profile['groups'][1]['cases'][0]['accepted']=False
    with pytest.raises(ValueError):driver._select_witness(history,epoch=1)


def test_frame_epoch_mismatch_is_not_silently_relabelled(driver):
    history=_declared_inventory();history['frames'][1]['epoch']=7
    with pytest.raises(ValueError):driver._select_witness(history,epoch=1)


def test_two_accepted_demo_zones_follow_the_predeclared_witness_first_order(driver):
    history=_declared_inventory();frame=history['frames'][0]
    w=copy.deepcopy(frame['profiles']['foreign']);ref=copy.deepcopy(w)
    frame['profiles']={'demo-witness':w,'demo-reference':ref}
    frame['guides']={name:copy.deepcopy(p['guide']) for name,p in frame['profiles'].items()}
    before=copy.deepcopy(history)
    assert driver._select_witness(history,epoch=0)['label']=='demo-witness'
    assert history==before
    frame['profiles']={'demo-reference':ref,'demo-witness':w}
    assert driver._select_witness(history,epoch=0)['label']=='demo-reference'


def test_manifest_cannot_rename_the_selected_reference_as_a_distinct_witness(driver):
    manifest={'schema':'gar-accepted-witness-manifest-1','input_kind':'synthetic','execution_authorized':True,
        'history':{'path':'local/declared-only.json','sha256':'a'*64},
        'frame':{'epoch':0,'local_copy':'local/declared-only.fit','sha256':'b'*64,'shape_native':[70,78]},
        'reference_label':'same','witness_label':'same','historical_python_version':'0.17.0a26'}
    with pytest.raises(ValueError):driver._validate_manifest(manifest)


def _provenance_metadata(driver,workspace,monkeypatch,historical):
    """FR : Prouver un littéral sur des octets fictifs, sans ancien reçu de mesures.
    EN: Prove one literal on fictional bytes without an old measurement receipt.
    """
    legacy=driver._s15();h14=driver._h14();s21=driver._s21()
    old=('# Declared unit module\n__version__ = "'+historical+'"\nmarker = 42\n').encode()
    current=old.replace(historical.encode(),b'0.17.0a26')
    target=workspace/'src/gar/__init__.py';target.parent.mkdir(parents=True);target.write_bytes(current)
    sources={name:'a'*64 for name in legacy.GAR_FILES};sources['src/gar/__init__.py']=hashlib.sha256(current).hexdigest()
    before={'gar_sources':sources,'pillow':{'version':'13.0.0','code_sha256':'b'*64},'s15_sha256':driver.S15_SHA,
        's20_sha256':driver.S20_SHA,'s20_profile':{'declared':True},'reader_sha256':legacy.S1_SHA}
    saved={name:sources[name] for name in legacy.FUNCTIONAL_GAR}
    saved.update({'src/gar/__init__.py':hashlib.sha256(old).hexdigest(),'Pillow':copy.deepcopy(before['pillow'])})
    history={'source_profile':{'reader_sha256':legacy.S1_SHA,'s1_dependencies':saved,'pipeline_profile':{'libraries':{'unit':True}}}}
    manifest={'input_kind':'private_local_copy','historical_python_version':historical}
    monkeypatch.setattr(driver,'ROOT',workspace)
    monkeypatch.setattr(h14,'_profile',lambda:{'libraries':{'unit':True}})
    def forbidden(*a,**k):raise AssertionError('Never call an old fixed-version gate')
    monkeypatch.setattr(s21,'_current_profile',forbidden);monkeypatch.setattr(s21,'_load_plan',forbidden)
    monkeypatch.setattr(s21,'_selection',forbidden);monkeypatch.setattr(legacy,'_profile',forbidden)
    return SimpleNamespace(history=history,manifest=manifest,before=before,target=target,old=old,current=current)


@pytest.mark.parametrize('historical',['0.17.0a15','0.17.0a25'])
def test_version_26_explains_only_metadata_for_each_historical_version(driver,workspace,monkeypatch,historical):
    f=_provenance_metadata(driver,workspace,monkeypatch,historical);original=f.target.read_bytes()
    proof=driver._provenance(f.history,f.manifest,f.before);v=proof['package_metadata']
    assert v['current_version']=='0.17.0a26' and v['historical_version']==historical
    assert v['only_version_literal_explains_change'] is True
    assert v['normalised_bytes_written'] is v['normalised_bytes_executed'] is False
    assert proof['old_receipts_requalified'] is False and f.target.read_bytes()==original


@pytest.mark.parametrize('fault',['functional','pillow','reader','nonversion'])
def test_other_provenance_changes_cannot_be_explained_as_version_metadata(driver,workspace,monkeypatch,fault):
    f=_provenance_metadata(driver,workspace,monkeypatch,'0.17.0a15');saved=f.history['source_profile']['s1_dependencies']
    if fault=='functional':saved[driver._s15().FUNCTIONAL_GAR[0]]='0'*64
    elif fault=='pillow':saved['Pillow']['code_sha256']='0'*64
    elif fault=='reader':f.history['source_profile']['reader_sha256']='0'*64
    else:f.target.write_bytes(f.current.replace(b'marker = 42',b'marker = 43'))
    with pytest.raises(ValueError):driver._provenance(f.history,f.manifest,f.before)


def _reference_metadata(driver,workspace,monkeypatch):
    """FR : Doubler seulement le lecteur S21 déjà validé, sans fabriquer son fichier.
    EN: Double only the already validated S21 reader without fabricating its file.
    Fifty in-memory sentinel rows test reuse, not scientific recovery.
    """
    f=_provenance_metadata(driver,workspace,monkeypatch,'0.17.0a25')
    saved=copy.deepcopy(f.before);saved.update(tool_sha256=driver.S21_SHA,current_python_package_version='0.17.0a25')
    saved['gar_sources']['src/gar/__init__.py']=hashlib.sha256(f.old).hexdigest()
    plan={'schema':'gar-real-stellar-rho-plan-1','input_kind':'private_local_copy','complete':True,'products_valid':True,
        'exit_code':0,'source_profile':saved,'source_json_pins':[],**driver._s21()._flags()}
    rows=[{'cell_id':'declared-'+str(i),'result':{'sentinel':i}} for i in range(50)]
    pins=[{'path':'local/declared-zero/zero.json','sha256':'b'*64},{'path':'local/declared-zero/zero-seal.json','sha256':'c'*64},
          {'path':'local/declared-profile/profile.json','sha256':'d'*64},{'path':'local/declared-profile/profile-seal.json','sha256':'e'*64}]
    summary={'schema':'gar-real-stellar-rho-summary-1','input_kind':'private_local_copy','complete':True,'products_valid':True,
        'exit_code':0,'execution_complete':True,'plan_sha256':'f'*64,'source_profile_before':saved,'source_profile_after':saved,
        'cells':copy.deepcopy(rows),'sealed_phase_pins':copy.deepcopy(pins),**driver._s21()._flags()}
    pp=workspace/'local'/'declared-prior-plan.json';sp=workspace/'local'/'declared-prior-summary.json'
    def pin(path,digest=None):
        if Path(path)==pp:return copy.deepcopy(plan),pp,'f'*64
        assert Path(path)==sp;return copy.deepcopy(summary),sp,'a'*64
    calls=[]
    def validated(directory,stem,*a,**k):
        calls.append(stem)
        if stem=='zero':return {'cells':copy.deepcopy(rows[:2])},copy.deepcopy(pins[:2])
        return {'cells':copy.deepcopy(rows[2:]),'zero_product_pins':copy.deepcopy(pins[:2])},copy.deepcopy(pins[2:])
    monkeypatch.setattr(driver,'_pin',pin)
    monkeypatch.setattr(driver._s21(),'_read_product',validated)
    return SimpleNamespace(metadata=f,plan=plan,summary=summary,rows=rows,pp=pp,sp=sp,calls=calls)


def test_existing_fifty_reference_rows_are_reused_without_old_version_gates(driver,workspace,monkeypatch):
    f=_reference_metadata(driver,workspace,monkeypatch);before=copy.deepcopy((f.plan,f.summary))
    plan,summary,refs,pins,version=driver._read_reference_s21(f.pp,'f'*64,f.sp,'a'*64,f.metadata.before)
    assert summary['cells']==f.rows and f.calls==['zero','profile']
    assert version['current_version']=='0.17.0a26' and version['historical_version']=='0.17.0a25'
    assert (f.plan,f.summary)==before


def test_reference_summary_cannot_replace_one_retained_row(driver,workspace,monkeypatch):
    f=_reference_metadata(driver,workspace,monkeypatch);f.summary['cells'][-1]['result']['sentinel']=-123
    with pytest.raises(ValueError):driver._read_reference_s21(f.pp,'f'*64,f.sp,'a'*64,f.metadata.before)


def _fixed_view_fixture(driver,monkeypatch):
    """FR : Samples fictifs déjà sélectionnés pour vérifier l'arithmétique d'affichage.
    EN: Already selected fictional samples for display-arithmetic checks.
    This primitive double is not a fitted D10 baseline or observation.
    """
    import numpy as np
    roles={};expected={};contexts={};prf_calls=[];context_calls=[]
    for role_index,role in enumerate(('reference','witness')):
        guide={'x':float(10+40*role_index),'y':float(20+50*role_index)};cases=[];problems=[]
        contexts[role]={'role':role}
        for group in range(2):
            gx,gy=guide['x'],guide['y'];x=np.array([gx+2+group,gx+4+group]);y=np.array([gy+2,gy+2])
            noise=float(2+5*role_index+group);median=float(101+900*role_index+11*group)
            coef=[float(100+200*role_index+17*group),4.,.3,-.2];light=np.array([.2,.4])
            model=np.column_stack((light,np.ones(2),x-gx,y-gy))@np.array(coef)+median
            residual=np.array([4.+group,-6.-role_index]);data=model-residual
            base={'centre_native_pixels':[gx+.2,gy+.3],'shape':{'sigma_x':2.,'sigma_y':2.5,'rho':.1},
                'coefficients':coef,'weighted_rss':float((residual/noise)@(residual/noise))}
            cases.append(base);problems.append({'problem_id':role+'-'+str(group),'group_id':('parity_00','parity_01')[group]})
            expected[(role,group)]={'x':x,'y':y,'data':data,'model':model,'residual':residual,'noise':noise,'median':median,'guide':np.array([gx,gy]),'base':base}
        roles[role]={'selection':{'guide':guide,'source_cases':cases},'problems':problems}
    def selected(engine,context,base,group):
        role=context['role'];item=expected[(role,group)];assert base is item['base']
        return item['x'],item['y'],item['data'],item['guide'],item['noise'],item['median'],2
    def context(engine,image,guide,problems):
        role='reference' if guide==roles['reference']['selection']['guide'] else 'witness';context_calls.append(role);return contexts[role]
    def prf(x,y,**options):
        assert options['flux']==1.;prf_calls.append((x.copy(),y.copy(),copy.deepcopy(options)));return np.array([.2,.4])
    def no_fit(*a,**k):raise AssertionError('Fixed views must never fit nuisance parameters')
    engine=SimpleNamespace(np=np,prf=SimpleNamespace(evaluate_prf=prf),least_squares=no_fit,lsq_linear=no_fit)
    monkeypatch.setattr(driver._s15(),'_context',context);monkeypatch.setattr(driver._s16(),'_selected_arrays',selected)
    monkeypatch.setattr(driver._h14(),'_snapshot',lambda ctx:copy.deepcopy(ctx))
    return SimpleNamespace(plan={'input_kind':'synthetic','roles':roles},engine=engine,expected=expected,contexts=contexts,
        context_calls=context_calls,prf_calls=prf_calls)


def test_fixed_views_use_each_sources_own_background_noise_and_native_samples(driver,monkeypatch):
    f=_fixed_view_fixture(driver,monkeypatch);before=copy.deepcopy(f.plan)
    views=driver._fixed_views(f.engine,object(),f.plan,witness_context=f.contexts['witness'])
    assert views['fixed_PRF_calls']==len(f.prf_calls)==4 and views['new_fits']==views['new_decodes']==0
    assert f.context_calls==['reference'] and f.plan==before
    values=[];residuals=[]
    for view in views['views']:
        group=0 if view['group_id']=='parity_00' else 1;item=f.expected[(view['role'],group)]
        assert view['x_native_pixels']==item['x'].tolist() and view['y_native_pixels']==item['y'].tolist()
        assert view['data_adu']==item['data'].tolist() and view['model_adu']==item['model'].tolist()
        assert view['residual_model_minus_data_adu']==item['residual'].tolist()
        assert view['noise_proxy_adu']==item['noise'] and view['median_adu']==item['median']
        assert view['reconstructed_Q']==pytest.approx(item['base']['weighted_rss'],rel=1e-12)
        values+=view['data_adu']+view['model_adu'];residuals+=view['residual_model_minus_data_adu']
    assert views['scales']['data_and_model_adu']==[min(values),max(values)]
    largest=max(map(abs,residuals));assert views['scales']['residual_adu']==[-largest,largest]


def test_rendering_fixed_views_uses_only_retained_values_without_a_new_context(driver,monkeypatch):
    f=_fixed_view_fixture(driver,monkeypatch);views=driver._fixed_views(f.engine,object(),f.plan)
    count=len(f.prf_calls)
    def forbidden(*a,**k):raise AssertionError('Rendering must use retained values only')
    monkeypatch.setattr(driver._s15(),'_context',forbidden)
    monkeypatch.setattr(driver._s16(),'_selected_arrays',forbidden)
    f.engine.prf.evaluate_prf=forbidden
    image=driver._views_svg(views)
    assert '<svg' in image and 'data_adu' in image and 'model_adu' in image
    assert 'residual_model_minus_data_adu' in image and len(f.prf_calls)==count


def _io_roles(driver,workspace,monkeypatch,*,lower_zero=False,failed_profile=False):
    """FR : Réutiliser un double IO déclaré, sans reçu historique sur disque.
    EN: Reuse a declared IO double without a historical receipt on disk.
    The fake solver tests orchestration; it provides no scientific recovery claim.
    """
    path=ROOT/'tests/test_real_stellar_rho.py'
    spec=importlib.util.spec_from_file_location('_witness_io_'+uuid.uuid4().hex,path)
    helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
    f=helper._io_fixture(driver,workspace,monkeypatch,lower_zero=lower_zero,failed_profile=failed_profile)
    original=driver._fit_cell;view_calls=[];roles={}
    monkeypatch.setattr(driver._s16(),'_baseline_reconstruction',lambda engine,context,base,**k:base['weighted_rss'])
    for role in ('reference','witness'):
        roles[role]={'selection':copy.deepcopy(f.plan['selection']),'problems':copy.deepcopy(f.plan['manifest']['problems'])}
        for base in roles[role]['selection']['source_cases']:
            base.update(status='refused' if role=='reference' else 'accepted',accepted=role=='witness')
    roles['witness']['selection']['source_cases'][0]['weighted_rss']=500.
    roles['witness']['selection']['source_cases'][1]['weighted_rss']=500.
    plan={'input_kind':'synthetic','manifest':copy.deepcopy(f.plan['manifest']),'roles':roles,'source_json_pins':[],'S21_reference':None}
    def selected(path,digest):return plan,f.path,f.profile
    monkeypatch.setattr(driver,'_load_plan',selected)
    def fitted(engine,context,base,delta,group):
        prior=f.bases[group];f.bases[group]=base
        try:answer=original(engine,context,base,delta,group)
        finally:f.bases[group]=prior
        result=answer['result'];offset=base['weighted_rss']-10.
        for key in ('Q_fixed_nuisance','Q_initial_projection','Q_final'):
            if result[key] is not None:result[key]+=offset
        if result['Q_final'] is not None:result['delta_Q']=result['Q_final']-base['weighted_rss']
        return answer
    monkeypatch.setattr(driver,'_fit_cell',fitted)
    def views(*a,**k):
        view_calls.append(1)
        return {'schema':'gar-accepted-witness-fixed-views-1','input_kind':'synthetic','fixed_PRF_calls':4,'new_fits':0,'new_decodes':0,
            'views':[{'declared_unit_double':True,'role':r,'group_index':g} for r in ('reference','witness') for g in range(2)],'scales':{'data_and_model_adu':[0.,1.],'residual_adu':[-1.,1.]},'declared_unit_double':True}
    monkeypatch.setattr(driver,'_fixed_views',views)
    monkeypatch.setattr(driver,'_views_svg',lambda v:'<svg xmlns="http://www.w3.org/2000/svg"><title>Declared unit views</title></svg>')
    return SimpleNamespace(old=f,plan=plan,path=f.path,profile=f.profile,view_calls=view_calls)


@pytest.mark.parametrize('command',['zero','profile'])
def test_real_reference_role_refuses_before_reader_engine_or_new_output(driver,workspace,monkeypatch,command):
    path=workspace/'local'/'declared-role-plan.json';_save(path,{'declared':True});calls=[]
    monkeypatch.setattr(driver,'_load_plan',lambda *a:({'input_kind':'private_local_copy'},path,{'declared':True}))
    def forbidden(*a,**k):calls.append(1);raise AssertionError('A real historical reference permits no pixel or fit')
    monkeypatch.setattr(driver._s15(),'_load_s1',forbidden);monkeypatch.setattr(driver._h14(),'_engines',forbidden)
    out=workspace/'local'/'forbidden-reference'
    options={'expected_plan_sha':_sha(path),'role':'reference','output':out}
    if command=='profile':options['zero_path']=workspace/'local'/'unused-zero'
    with pytest.raises(ValueError):getattr(driver,command)(path,**options)
    assert calls==[] and not out.exists()


def test_role_data_view_preserves_its_own_centres_and_weights_without_aliasing(driver,workspace,monkeypatch):
    f=_io_roles(driver,workspace,monkeypatch);before=copy.deepcopy(f.plan)
    witness=driver._role_plan(f.plan,'witness');reference=driver._role_plan(f.plan,'reference')
    assert witness['selection']['source_cases']!=reference['selection']['source_cases']
    assert witness['selection']['source_cases'][0]['weighted_rss']==500.
    witness['selection']['source_cases'][0]['weighted_rss']=-1.
    assert f.plan==before


def _run_role(driver,f,workspace,role):
    zero=workspace/'local'/(role+'-zero');profile=workspace/'local'/(role+'-profile');summary=workspace/'local'/(role+'-summary')
    driver.zero(f.path,expected_plan_sha=_sha(f.path),role=role,output=zero)
    driver.profile(f.path,expected_plan_sha=_sha(f.path),role=role,zero_path=zero,output=profile)
    result=driver.summarize(f.path,expected_plan_sha=_sha(f.path),role=role,zero_path=zero,profile_path=profile,output=summary)
    return result,summary/'summary.json'


def test_two_synthetic_roles_keep_failures_and_compare_own_deltas_without_raw_cost_ranking(driver,workspace,monkeypatch):
    f=_io_roles(driver,workspace,monkeypatch,failed_profile=True);before=copy.deepcopy(f.plan)
    ref,ref_path=_run_role(driver,f,workspace,'reference');wit,wit_path=_run_role(driver,f,workspace,'witness')
    assert len(f.old.calls)==100 and len(f.old.decodes)==4 and f.view_calls==[1]
    assert ref['counts']['new_real_fits']==wit['counts']['new_real_fits']==0
    assert ref['counts']['new_synthetic_fits']==wit['counts']['new_synthetic_fits']==50
    assert any(c['result']['status']=='failed' and c['diagnostic']['complete'] is False for c in wit['cells'])
    original=builtins.__import__;attempts=[]
    def imported(name,*a,**k):
        if name.split('.')[0] in ('numpy','scipy','astropy','photutils','PIL'):attempts.append(name);raise AssertionError('Comparison is JSON only')
        return original(name,*a,**k)
    monkeypatch.setattr(builtins,'__import__',imported)
    comparison=driver.compare(f.path,expected_plan_sha=_sha(f.path),reference_path=ref_path,witness_path=wit_path,output=workspace/'local'/'comparison')
    assert comparison['complete'] and comparison['execution_complete'] and comparison['exit_code']==0
    assert comparison['absolute_costs_cross_subtracted'] is False and len(comparison['pairs'])==50
    for pair in comparison['pairs']:
        assert pair['reference']['historical_Q0']==10. and pair['witness']['historical_Q0']==500.
        if pair['reference']['state']=='computed' and pair['witness']['state']=='computed':
            assert pair['reference']['delta_Q']==pytest.approx(pair['witness']['delta_Q'],abs=1e-12)
    assert f.plan==before and attempts==[] and len(f.old.calls)==100 and len(f.old.decodes)==4


def test_improved_witness_origin_blocks_48_and_first_partial_comparison_payload_is_exit2(driver,workspace,monkeypatch):
    f=_io_roles(driver,workspace,monkeypatch);_,ref_path=_run_role(driver,f,workspace,'reference')
    original_fit=driver._fit_cell
    def improved(engine,context,base,delta,group):
        result=original_fit(engine,context,base,delta,group)
        if delta==[0.,0.]:
            result['result']['Q_final']=base['weighted_rss']-5.;result['result']['delta_Q']=-5.
        return result
    monkeypatch.setattr(driver,'_fit_cell',improved);zero=workspace/'local'/'witness-zero'
    with pytest.raises(ValueError):driver.zero(f.path,expected_plan_sha=_sha(f.path),role='witness',output=zero)
    failure=json.loads((zero/'failure.json').read_text(encoding='utf-8'))
    assert len(failure['blocked_nonzero_cells'])==48 and len(failure['unprocessed_cells'])==1
    assert failure['cells'][0]['zero_relation']=='lower_outside_marker'
    out=workspace/'local'/'witness-summary';wit=driver.summarize(f.path,expected_plan_sha=_sha(f.path),role='witness',zero_path=zero,output=out)
    assert wit['execution_complete'] is False and wit['exit_code']==2 and len(wit['cells'])==50
    parent=driver._parent();original_write=parent._write;payloads=[]
    def written(path,value,*a,**k):
        if Path(path).name=='comparison.json':payloads.append(copy.deepcopy(value))
        return original_write(path,value,*a,**k)
    monkeypatch.setattr(parent,'_write',written)
    comparison=driver.compare(f.path,expected_plan_sha=_sha(f.path),reference_path=ref_path,witness_path=out/'summary.json',output=workspace/'local'/'partial-comparison')
    assert comparison['exit_code']==2 and comparison['execution_complete'] is False
    assert payloads and all(p['exit_code']==2 for p in payloads)
    unknown=[p['witness'] for p in comparison['pairs'] if p['witness']['state']!='computed']
    assert unknown and all(p['delta_Q'] is None for p in unknown)
    assert len(f.old.calls)==51 and len(f.old.decodes)==3


def test_cli_entry_point_is_after_all_command_implementations():
    import ast
    tree=ast.parse(SCRIPT.read_text(encoding='utf-8'))
    functions=[n for n in tree.body if isinstance(n,ast.FunctionDef)]
    entries=[n for n in tree.body if isinstance(n,ast.If) and isinstance(n.test,ast.Compare)
        and isinstance(n.test.left,ast.Name) and n.test.left.id=='__name__']
    assert len(entries)==1 and entries[0].lineno>max(n.end_lineno for n in functions)


def test_typed_synthetic_reader_and_current_loaded_paths_do_not_invoke_old_gates(driver,workspace,monkeypatch):
    import numpy as np
    from astropy.io import fits
    s21=driver._s21()
    def forbidden(*a,**k):raise AssertionError('Never invoke the old current-version gate')
    monkeypatch.setattr(s21,'_current_profile',forbidden)
    yy,xx=np.indices((70,78));raw=(17*xx+83*yy-2100).astype(np.int16)
    path=workspace/'local'/'typed-synthetic.fit';hdu=fits.PrimaryHDU(raw)
    hdu.header['GARSYNTH']=True;hdu.header['BSCALE']=2;hdu.header['BZERO']=149
    hdu.header['BAYERPAT']='BGGR';hdu.header['ROWORDER']='BOTTOM-UP';hdu.writeto(path)
    before=path.read_bytes();image,header=driver._s15()._load_s1()._read_image(path)
    assert np.array_equal(image,raw.astype(float)*2+149) and header['dimensions']==[70,78]
    assert path.read_bytes()==before and 'gar' in driver._check_loaded_paths()


def test_small_native_fit_reuses_the_unchanged_rho_kernel_with_current_version(driver,monkeypatch):
    path=ROOT/'tests/test_stellar_rho_step.py';spec=importlib.util.spec_from_file_location('_witness_native_'+uuid.uuid4().hex,path)
    helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
    def forbidden(*a,**k):raise AssertionError('No old fixed-version gate during primitive reuse')
    monkeypatch.setattr(driver._s21(),'_current_profile',forbidden)
    engine=driver._h14()._engines();context,baseline=helper._tiny_context(engine)
    before=copy.deepcopy(baseline);parent=engine.__dict__.copy()
    result=driver._fit_cell(engine,context,baseline,[.25,0.],0)
    assert result['result']['status']=='computed' and result['diagnostic']['complete']
    assert result['adapter_records'][0]['mode']=='rho_absolute' and result['adapter_records'][0]['trf_calls']==1
    assert baseline==before and engine.__dict__==parent


@pytest.mark.parametrize('fault',['source','metadata'])
def test_late_plan_integrity_failure_invalidates_the_written_publication(driver,workspace,monkeypatch,fault):
    meta=workspace/'local'/'metadata.json';_save(meta,{'declared':True});before={'declared_profile':True};changed=[False]
    parent=driver._parent();write=parent._write
    monkeypatch.setattr(driver,'_current_profile',lambda:{'changed':True} if fault=='source' and changed[0] else before)
    bundle={'manifest':{'input_kind':'synthetic'},'roles':{},'references':{},'source_json_pins':[{'path':'local/metadata.json','sha256':_sha(meta)}]}
    monkeypatch.setattr(driver,'_bundle',lambda *a,**k:copy.deepcopy(bundle))
    def written(path,*a,**k):
        result=write(path,*a,**k)
        if Path(path).name=='plan.json':
            changed[0]=True
            if fault=='metadata':_save(meta,{'changed':True})
        return result
    monkeypatch.setattr(parent,'_write',written);out=workspace/'local'/'late-plan'
    with pytest.raises(ValueError):driver.prepare(meta,expected_manifest_sha=_sha(meta),output=out)
    product=json.loads((out/'plan.json').read_text(encoding='utf-8'))
    assert product['complete'] is product['products_valid'] is False and product['exit_code']==2
    assert (out/'failure.json').is_file()


def test_late_comparison_integrity_failure_never_leaves_valid_output(driver,workspace,monkeypatch):
    f=_io_roles(driver,workspace,monkeypatch);_,ref=_run_role(driver,f,workspace,'reference');_,wit=_run_role(driver,f,workspace,'witness')
    parent=driver._parent();write=parent._write;changed=[False]
    def written(path,*a,**k):
        result=write(path,*a,**k)
        if Path(path).name=='comparison.json':changed[0]=True
        return result
    monkeypatch.setattr(parent,'_write',written)
    monkeypatch.setattr(driver,'_current_profile',lambda:{'changed':True} if changed[0] else f.profile)
    out=workspace/'local'/'late-comparison'
    with pytest.raises(ValueError):driver.compare(f.path,expected_plan_sha=_sha(f.path),reference_path=ref,witness_path=wit,output=out)
    product=json.loads((out/'comparison.json').read_text(encoding='utf-8'))
    assert product['complete'] is product['products_valid'] is False and product['exit_code']==2
    assert (out/'failure.json').is_file()


def test_fixed_view_incident_keeps_partial_prf_calls_without_any_nuisance_fit(driver,monkeypatch):
    f=_fixed_view_fixture(driver,monkeypatch);original=f.engine.prf.evaluate_prf;count=[0]
    def interrupted(*a,**k):
        count[0]+=1
        if count[0]==3:raise ValueError('Declared third PRF incident')
        return original(*a,**k)
    f.engine.prf.evaluate_prf=interrupted
    with pytest.raises(driver._ViewIncident) as caught:driver._fixed_views(f.engine,object(),f.plan)
    assert caught.value.calls==3 and len(caught.value.views)==2 and count[0]==3
