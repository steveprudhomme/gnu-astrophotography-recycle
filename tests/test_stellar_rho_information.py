# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester les portes du profil rho sur des fixtures hors sélection.
EN: Test rho-profile gates on off-selection fixtures.

Declared ledgers test accounting, not recovered scientific values. No retained
pixel file, generator truth, FITS, USB or reserved 400-fit run is used.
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
from types import SimpleNamespace
import uuid

import pytest


ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/'examples/profile_stellar_rho_information.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d20-control/tests')))


def _load(path,name):
    spec=importlib.util.spec_from_file_location(name+uuid.uuid4().hex,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
def _sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def _save(path,document):
    Path(path).write_text(json.dumps(document,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base=PRIVATE/uuid.uuid4().hex;(base/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(base))
    for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        monkeypatch.setenv(key,'1')
    def forbidden(*args,**kwargs):raise AssertionError('No network in off-selection rho-information tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket,'getaddrinfo',forbidden)
    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                p=Path(os.path.abspath(os.fsdecode(path)))
                assert p.name.casefold()!='truth.json','No generator truth access'
                assert p.suffix.lower() not in ('.fit','.fits','.fts'),'No FITS in S20 tests'
                if p.suffix.lower()=='.npy':assert base.absolute() in p.parents,'Only new fixture pixels'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open))
    monkeypatch.setattr(io,'open',guard(io.open))
    return base


@pytest.fixture
def driver(workspace):return _load(SCRIPT,'_rho_information_')


@pytest.mark.parametrize('first,second,passed',[(0.,1e-6,True),(1e-6,0.,True),(1.0001e-6,0.,False),(0.,1.0001e-6,False)])
def test_zero_marker_is_inclusive_and_bilateral(driver,first,second,passed):
    row={'baseline_reconstructed_Q':first,'result':{'Q_final':second,'status':'computed','nonlinear_success':True}}
    checks=driver._zero_checks(row,{'weighted_rss':first})
    assert checks['baseline_reconstruction_passed'] is True
    assert checks['zero_reproduction_passed'] is passed
    assert checks['zero_signed_delta_Q']==second-first


def test_nonconvergence_inside_cost_marker_blocks_gate_without_false_outside_label(driver):
    row={'baseline_reconstructed_Q':20.,'result':{'Q_final':19.9999999,'status':'failed','nonlinear_success':False}}
    checks=driver._zero_checks(row,{'weighted_rss':20.})
    assert checks['baseline_reconstruction_passed'] is True and checks['zero_reproduction_passed'] is False
    assert checks['zero_relation']=='agreement_within_marker'
    assert checks['zero_signed_delta_Q']==19.9999999-20.


def test_fit_cell_reuses_the_real_s19_adapter_without_parent_or_baseline_changes(driver,monkeypatch):
    previous=_load(ROOT/'tests/test_stellar_rho_step.py','_tiny_rho_fixture_')
    s19=driver._s19();s16=driver._s16();parent=s16._h14()._engines()
    context,baseline=previous._tiny_context(parent)
    before_arrays=[a.tobytes() for a in context[:6]]
    before_baseline=copy.deepcopy(baseline);before_parameters=copy.deepcopy(parent.PARAMETERS)
    original_solver=parent.least_squares
    old=s16._fit_profile_cell(SimpleNamespace(**parent.__dict__),context,baseline,(0.,0.),group=0)
    before_old=copy.deepcopy(old);calls=[];actual=s19._adapter
    def adapter(original,**kwargs):
        calls.append((original,kwargs['mode']))
        return actual(original,**kwargs)
    monkeypatch.setattr(s19,'_adapter',adapter)
    entry={'delta_pixels':[0.,0.],'group_index':0}
    answer=driver._fit_cell(parent,context,entry,baseline,old)
    assert calls==[(original_solver,'rho_absolute')]
    assert len(answer['adapter_records'])==1 and answer['result']['Q_final'] is not None
    assert answer['result']['initial_nuisance']==old['initial_nuisance']
    assert answer['diagnostic']['fields'] and answer['adapter_records'][0]['mode']=='rho_absolute'
    assert baseline==before_baseline and old==before_old and parent.PARAMETERS==before_parameters
    assert parent.least_squares is original_solver and [a.tobytes() for a in context[:6]]==before_arrays


def test_fit_cell_retains_a_numerical_failure_and_unavailable_diagnostics(driver,monkeypatch):
    s16=driver._s16();failure={'status':'failed','reason':'declared numerical failure','Q_final':None,'residual_calls':1}
    before=copy.deepcopy(failure)
    monkeypatch.setattr(s16,'_fit_profile_cell',lambda *args,**kwargs:copy.deepcopy(failure))
    def forbidden(*args,**kwargs):raise AssertionError('No solver for the declared failed cell')
    answer=driver._fit_cell(SimpleNamespace(least_squares=forbidden),object(),
        {'delta_pixels':[0.,0.],'group_index':0},{},{'initial_nuisance':[.3,.4,.1]})
    assert answer['result']==before and answer['adapter_records']==[]
    assert answer['diagnostic']['status']=='unavailable'
    assert all(v is None for v in answer['diagnostic']['fields'].values())


def _fixture(driver,workspace,monkeypatch):
    """FR : Reçus S16 déclarés neufs et lecteurs S19 historiques doublés.
    EN: Fresh declared S16 receipts and doubled historical S19 readers.
    S20 lineage, hashes, cell readers and seals remain real; no pixels exist.
    """
    previous=_load(ROOT/'tests/test_stellar_nuisance_stops.py','_s16_receipt_builder_')
    previous_save=previous._save
    def save_legacy_plan(path,document):
        # FR : Le constructeur S17 était minimal ; compléter avant tous les SHA.
        # EN: The S17 builder was minimal; add this field before every digest.
        if Path(path).name=='s16-plan.json':
            document['group_order']=['parity_00','parity_01','parity_10','parity_11']
        return previous_save(path,document)
    monkeypatch.setattr(previous,'_save',save_legacy_plan)
    s19=driver._s19();s18=s19._s18();s17=s18._s17();s16=driver._s16()
    old=previous._declared_history(s17,workspace,monkeypatch)
    plan17,path17=previous._prepare_declared(s17,old)
    root=old.root;relative=lambda p:Path(p).relative_to(workspace).as_posix()
    profile19={'unit_fixture':'declared-S19-proof'}
    monkeypatch.setattr(s19,'_profile',lambda:copy.deepcopy(profile19))
    plan18={'source_references':{'s17_plan':{'path':relative(path17),'sha256':_sha(path17)}}}
    path18=root/'s18-plan.json';_save(path18,plan18)
    plan19={'cases':copy.deepcopy(plan17['cases']),'cell_ids':plan17['cell_ids'],
        'source_references':{'s18_plan':{'path':relative(path18),'sha256':_sha(path18)}},
        'source_json_pins':copy.deepcopy(plan17['source_json_pins'])}
    path19=root/'s19-plan.json';_save(path19,plan19)
    def load18(path,expected):
        if Path(path)!=path18 or _sha(path)!=expected:raise ValueError('Declared S18 hash differs')
        return copy.deepcopy(plan18),path18,{'unit_fixture':True}
    def load19(path,expected):
        if Path(path)!=path19 or _sha(path)!=expected:raise ValueError('Declared S19 hash differs')
        return copy.deepcopy(plan19),path19,copy.deepcopy(profile19)
    monkeypatch.setattr(s18,'_load_plan',load18);monkeypatch.setattr(s19,'_load_plan',load19)
    directory=root/'controls';directory.mkdir()
    controls={'complete':True,'controls_gate_passed':True,'declared_controls':20}
    _save(directory/'controls.json',controls)
    _save(directory/'controls-seal.json',{'controls_sha256':_sha(directory/'controls.json'),'complete':True})
    pins=[{'path':relative(directory/name),'sha256':_sha(directory/name)} for name in ('controls.json','controls-seal.json')]
    def read_controls(path,plan,plan_sha,profile):
        document=json.loads((Path(path)/'controls.json').read_text())
        seal=json.loads((Path(path)/'controls-seal.json').read_text())
        if not document['complete'] or not document['controls_gate_passed'] or seal['controls_sha256']!=_sha(Path(path)/'controls.json'):
            raise ValueError('Declared historical controls incomplete')
        return document,[{'path':relative(Path(path)/name),'sha256':_sha(Path(path)/name)} for name in ('controls.json','controls-seal.json')]
    monkeypatch.setattr(s19,'_read_controls',read_controls)
    def validate_intervention(document,profile):
        if document.get('complete') is not True:raise ValueError('Declared historical intervention incomplete')
        return document
    monkeypatch.setattr(s19,'_validate_intervention',validate_intervention)
    intervention=dict(complete=True,plan_sha256=_sha(path19),control_json_pins=pins,controls=copy.deepcopy(controls),
        **{key:copy.deepcopy(plan19[key]) for key in ('cases','cell_ids','source_references','source_json_pins')})
    pathi=root/'intervention.json';_save(pathi,intervention)
    def forbidden(*args,**kwargs):raise AssertionError('Metadata gate must precede every native engine or pixel read')
    monkeypatch.setattr(s16._h14(),'_engines',forbidden);monkeypatch.setattr(s16._h14(),'_read_image',forbidden)
    def prepare():
        output=root/'rho-prepared'
        plan=driver.prepare(old.plan_path,expected_plan_sha=_sha(old.plan_path),comparison_path=old.comparison_path,
            expected_comparison_sha=_sha(old.comparison_path),s19_plan=path19,expected_s19_plan_sha=_sha(path19),
            intervention_path=pathi,expected_intervention_sha=_sha(pathi),output=output)
        return plan,output/'plan.json'
    return SimpleNamespace(root=root,old=old,s19=s19,s16=s16,prepare=prepare,intervention=intervention,
        intervention_path=pathi,controls=controls,controls_dir=directory,workspace=workspace)


def _declared_fit(driver,baseline,old,*,failed=False,missing=False,no_cost=False,zero_final=None):
    """FR : Métadonnées cohérentes de registre, sans calculer une PRF ou un TRF.
    EN: Consistent ledger metadata without evaluating a PRF or TRF.
    This input fixture does not assert that declared costs came from pixels.
    """
    result=copy.deepcopy(old)
    if no_cost:
        result.update(status='failed',reason='declared early numerical failure',Q_final=None,delta_Q=None,
            final_coefficients=None,final_shape=None,nonlinear_success=None,nonlinear_active_bounds=None,
            linear_active_bounds=None,nonlinear_nfev=None,residual_calls=1)
        return dict(result=result,adapter_records=[],diagnostic=driver._s19()._extract_new_diagnostics(None,result,baseline))
    q=old['Q_final'] if zero_final is None else zero_final
    result.update(Q_final=q,delta_Q=q-baseline['weighted_rss'],residual_calls=9,nonlinear_nfev=1,
        nonlinear_success=not failed,status='failed' if failed else 'computed',
        reason='outer_nonconvergence' if failed else None)
    x=result['initial_nuisance'];N=result['valid_pixel_count'];fun=[math.sqrt(q)]+[0.]*(N-1)
    original=[1e-4*v for v in x];requested=original.copy();requested[2]=math.copysign(1e-4,original[2])
    adjusted=[abs(v) for v in requested];evaluations=[];stencils=[]
    for col in range(3):
        points=[]
        for sign in (-1.,1.):
            point=x.copy();point[col]+=sign*adjusted[col];points.append(point)
            evaluations.append({'point':point,'residual_vector':fun.copy()})
        stencils.append(dict(column=col,scheme='central',first_point=points[0],second_point=points[1],
                             actual_denominator=points[1][col]-points[0][col]))
    jac=dict(mode='rho_absolute',point=x.copy(),f0=fun.copy(),original_steps=original,requested_steps=requested,
        original_adjusted_steps=[abs(v) for v in original],adjusted_steps=adjusted,original_one_sided=[False]*3,
        one_sided=[False]*3,log_sampling_unchanged=True,historical_jacobian_on_new_trajectory_compared=False,
        evaluations=evaluations,stencils=stencils,jacobian=[[0.,0.,0.] for _ in range(N)],residual_evaluations=6,
        f0_observed_call_index=1)
    options=dict(bounds=[[math.log(.5),math.log(.5),-.8],[math.log(4.),math.log(4.),.8]],method='trf',jac='3-point',
        diff_step=1e-4,x_scale='jac',loss='linear',ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    record=dict(mode='rho_absolute',initial=x.copy(),original_options=options,jacobians=[jac],
        observed_residual_calls=7,trf_calls=1,solver_returned=True,error=None)
    fields=dict(status=0 if failed else 1,message='Declared unit stop',optimality=0.,njev=None if missing else 1,
        jac=copy.deepcopy(jac['jacobian']),grad=[0.,0.,0.],x=x.copy(),fun=fun,cost=q/2.,nfev=1,
        active_mask=[0]*3,success=not failed)
    checks=driver._s19()._validate_new_diagnostics(fields,result,baseline,allow_missing=missing)
    diagnostic=dict(complete=not missing,status='partial' if missing else 'complete',fields=fields,
        missing_fields=['njev'] if missing else [],errors=[],checks=checks)
    return dict(result=result,adapter_records=[record],diagnostic=diagnostic)


def _install_io(driver,fixture,monkeypatch,*,zero_final=None,reconstructed=None,states=False):
    import numpy as np
    h14=fixture.s16._h14();parent=h14._parent();calls=[];reads=[]
    def forbidden(*args,**kwargs):raise AssertionError('No native solver in declared IO ledgers')
    engine=SimpleNamespace(PARAMETERS={'declared':True},prf=object(),np=np,least_squares=forbidden,lsq_linear=forbidden,
        **{name:object() for name in ('_fit_case','_position','_cutout','_background','_empty_case','_full_covariance')})
    def image(bank,descriptor):
        assert fixture.workspace.absolute() in Path(bank).absolute().parents
        reads.append(descriptor['image_id']);return np.full((3,4),23.,dtype=float)
    def context(e,pixels,guide):
        yy,xx=np.indices(pixels.shape)
        return (pixels,xx,yy,xx%4,np.zeros(pixels.shape,dtype=bool),np.array([guide['x'],guide['y']]),
                [{'median_adu':23.,'noise_proxy_adu':7.} for _ in range(4)])
    def fit(e,context,entry,baseline,old):
        before=copy.deepcopy(baseline);calls.append((entry['cell_id'],copy.deepcopy(old['initial_nuisance'])))
        zero=entry['delta_pixels']==[0.,0.]
        answer=_declared_fit(driver,baseline,old,zero_final=zero_final if zero else None,
            failed=states and entry['cell_id']=='2/parity_01/4/4',
            missing=states and entry['cell_id']=='3/parity_10/0/0',
            no_cost=states and entry['cell_id']=='1/parity_11/4/4')
        assert baseline==before
        return answer
    old_sha=parent._sha
    def sha(path):
        if Path(path).suffix.lower()=='.npy':
            assert fixture.workspace.absolute() in Path(path).absolute().parents
            return 'a'*64
        return old_sha(path)
    monkeypatch.setattr(h14,'_engines',lambda:engine);monkeypatch.setattr(h14,'_read_image',image)
    monkeypatch.setattr(h14,'_context',context);monkeypatch.setattr(h14,'_numeric_environment',lambda:{'declared':True})
    monkeypatch.setattr(fixture.s16,'_baseline_reconstruction',lambda e,c,b,group:b['weighted_rss'] if reconstructed is None else reconstructed)
    monkeypatch.setattr(driver,'_fit_cell',fit);monkeypatch.setattr(parent,'_sha',sha)
    return calls,reads


def test_declared_400_cell_pipeline_preserves_states_starts_and_unknown_diagnostics(driver,workspace,monkeypatch):
    fixture=_fixture(driver,workspace,monkeypatch);plan,path=fixture.prepare()
    before_images=copy.deepcopy(plan['images']);before_history=copy.deepcopy(plan['historical_cells'])
    calls,reads=_install_io(driver,fixture,monkeypatch,states=True)
    zero_dir=fixture.root/'rho-zero'
    zero=driver.zero(path,expected_plan_sha=_sha(path),output=zero_dir)
    assert len(calls)==16 and zero['counts']['cells']==16
    profiles=[]
    for i in range(4):
        directory=fixture.root/('rho-i'+str(i));profiles.append(directory)
        product=driver.profile(path,expected_plan_sha=_sha(path),zero_path=zero_dir,image_index=i,output=directory)
        assert product['counts']['cells']==96
    original_import=builtins.__import__
    def no_numeric(name,*args,**kwargs):
        assert name.split('.')[0] not in {'numpy','scipy','photutils','astropy','PIL'},'Summary must remain standard-library only'
        return original_import(name,*args,**kwargs)
    monkeypatch.setattr(builtins,'__import__',no_numeric)
    summary=driver.summarize(path,expected_plan_sha=_sha(path),zero_path=zero_dir,profiles=profiles,output=fixture.root/'rho-summary')
    rows=[row for p in summary['problems'] for row in p['cells']]
    assert len(calls)==len(rows)==len({r['cell_id'] for r in rows})==400
    assert len(reads)==8 and summary['counts']['states']=={'computed':398,'failed':2,'not_executable':0}
    assert summary['counts']['complete_diagnostics']==398 and summary['counts']['unknown_quadratic']==2
    assert summary['native_modules_imported_by_summarize'] is False
    partial=next(r for r in rows if r['cell_id']=='3/parity_10/0/0')
    assert partial['diagnostic']['fields']['njev'] is None and partial['diagnostic']['checks']['counters_match'] is None
    missing=next(r for r in rows if r['cell_id']=='1/parity_11/4/4')
    assert missing['result']['Q_final'] is None and missing['gn_comparison_status']=='unknown'
    nonconverged=next(r for r in rows if r['cell_id']=='2/parity_01/4/4')
    assert nonconverged['diagnostic']['fields']['success'] is False and nonconverged['diagnostic']['fields']['status']==0
    assert plan['images']==before_images and plan['historical_cells']==before_history
    starts={row['cell_id']:row['result']['initial_nuisance'] for row in rows}
    assert all(initial==starts[cell_id] for cell_id,initial in calls)


def test_too_good_zero_blocks_all_384_cells_and_keeps_the_signed_improvement(driver,workspace,monkeypatch):
    fixture=_fixture(driver,workspace,monkeypatch);plan,path=fixture.prepare()
    calls,_=_install_io(driver,fixture,monkeypatch,zero_final=0.)
    directory=fixture.root/'bad-zero'
    with pytest.raises(ValueError):driver.zero(path,expected_plan_sha=_sha(path),output=directory)
    failure=json.loads((directory/'failure.json').read_text())
    assert len(calls)==len(failure['cells'])==1 and len(failure['unprocessed_cells'])==15
    assert len(failure['blocked_nonzero_cells'])==len({r['cell_id'] for r in failure['blocked_nonzero_cells']})==384
    assert all(r['reason']=='zero_gate_not_passed' for r in failure['blocked_nonzero_cells'])
    row=failure['cells'][0]
    assert row['zero_signed_delta_Q']==-100. and row['zero_relation']=='lower_outside_marker'
    assert row['zero_reproduction_passed'] is False and row['result']['Q_final']==0.


def test_bad_reconstruction_blocks_before_fit_and_preserves_pending_zero_ledger(driver,workspace,monkeypatch):
    fixture=_fixture(driver,workspace,monkeypatch);plan,path=fixture.prepare()
    calls,_=_install_io(driver,fixture,monkeypatch,reconstructed=0.)
    directory=fixture.root/'bad-reconstruction'
    with pytest.raises(ValueError):driver.zero(path,expected_plan_sha=_sha(path),output=directory)
    failure=json.loads((directory/'failure.json').read_text())
    assert calls==[] and len(failure['cells'])==1 and failure['cells'][0]['result'] is None
    assert failure['cells'][0]['reason'] and len(failure['unprocessed_cells'])==15
    assert len(failure['blocked_nonzero_cells'])==384


@pytest.mark.parametrize('fault',['incomplete','false_cost'])
def test_incomplete_or_resealed_false_zero_is_rejected_before_profile_pixels(driver,workspace,monkeypatch,fault):
    fixture=_fixture(driver,workspace,monkeypatch);plan,path=fixture.prepare()
    calls,_=_install_io(driver,fixture,monkeypatch)
    directory=fixture.root/'rho-zero'
    driver.zero(path,expected_plan_sha=_sha(path),output=directory)
    product_path=directory/'zero.json';seal_path=directory/'zero-seal.json'
    product=json.loads(product_path.read_text());seal=json.loads(seal_path.read_text())
    if fault=='incomplete':product['complete']=False
    else:
        row=product['cells'][0];row['result']['Q_final']=0.;row['result']['delta_Q']=-100.
        row['diagnostic']['fields']['cost']=0.;row['diagnostic']['fields']['fun']=[0.]*25
    _save(product_path,product);seal['product_sha256']=_sha(product_path);_save(seal_path,seal)
    def forbidden(*args,**kwargs):raise AssertionError('Invalid zero must be rejected before native loading')
    monkeypatch.setattr(fixture.s16._h14(),'_engines',forbidden)
    with pytest.raises(ValueError):
        driver.profile(path,expected_plan_sha=_sha(path),zero_path=directory,image_index=0,output=fixture.root/'forbidden-profile')
    assert len(calls)==16 and not (fixture.root/'forbidden-profile').exists()


def test_incomplete_s19_evidence_is_rejected_before_pixels(driver,workspace,monkeypatch):
    fixture=_fixture(driver,workspace,monkeypatch)
    fixture.intervention['complete']=False;_save(fixture.intervention_path,fixture.intervention)
    with pytest.raises(ValueError):fixture.prepare()
    assert not (fixture.root/'rho-prepared').exists()


def test_late_source_change_invalidates_both_new_zero_products(driver,workspace,monkeypatch):
    fixture=_fixture(driver,workspace,monkeypatch);plan,path=fixture.prepare()
    _install_io(driver,fixture,monkeypatch)
    parent=fixture.s16._h14()._parent();original=parent._write;profile=driver._profile;changed=[False]
    def write(path,*args,**kwargs):
        value=original(path,*args,**kwargs)
        if Path(path).name=='zero-seal.json':changed[0]=True
        return value
    monkeypatch.setattr(parent,'_write',write)
    monkeypatch.setattr(driver,'_profile',lambda:{'changed':True} if changed[0] else profile())
    directory=fixture.root/'late-zero'
    with pytest.raises(ValueError):driver.zero(path,expected_plan_sha=_sha(path),output=directory)
    for name in ['zero.json','zero-seal.json']:
        doc=json.loads((directory/name).read_text())
        assert doc['complete'] is doc['products_valid'] is False and doc['exit_code']==2
    assert (directory/'failure.json').exists()
