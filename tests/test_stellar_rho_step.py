# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Tester le pas rho avec des fixtures distinctes des quarante calculs retenus.
EN: Test the rho step using fixtures distinct from the forty retained fits.

No retained pixel file, generator truth or FITS is needed. Declared ledgers
test completeness and gates; they make no scientific recovery claim.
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
SCRIPT=ROOT/'examples/probe_stellar_rho_step.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d19-control/tests')))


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
    base=PRIVATE/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(base))
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        monkeypatch.setenv(name,'1')

    def forbidden(*args,**kwargs):raise AssertionError('No network in off-selection rho-step tests')
    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket,'getaddrinfo',forbidden)

    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                assert target.name.casefold()!='truth.json','No generator truth access'
                assert target.suffix.lower() not in ('.fit','.fits','.fts'),'No FITS in S19 tests'
                if target.suffix.lower()=='.npy':
                    assert base.absolute() in target.parents,'Only newly declared fixture pixels'
            return original(path,*args,**kwargs)
        return opened
    monkeypatch.setattr(builtins,'open',guard(builtins.open))
    monkeypatch.setattr(io,'open',guard(io.open))
    return base


@pytest.fixture
def driver(workspace):return _load(SCRIPT,'_rho_step_')


def test_adapter_incidents_escape_the_historical_four_exception_classes(driver):
    assert driver._AdapterError.__bases__==(Exception,)
    assert not any(issubclass(driver._AdapterError,t) for t in
                   (ValueError,RuntimeError,FloatingPointError,OverflowError))


def test_cache_never_skips_a_real_call_and_returns_a_private_f0_copy(driver):
    import numpy as np
    calls=[]
    def residual(point):
        calls.append(np.asarray(point).copy())
        return np.asarray(point,dtype=np.float64)**2+1.
    cache=driver._ResidualCache(residual)
    point=np.array([.37,-.21,1e-11],dtype=np.float64)
    first=cache(point);second=cache(point)
    assert len(calls)==cache.calls==2 and np.array_equal(first,second)
    f0,index=cache.at(point)
    assert index==2 and np.array_equal(f0,second) and len(calls)==2
    f0[0]=-123.
    assert cache.at(point)[0][0]==second[0] and cache.calls==2
    second[1]=-456.
    assert cache.at(point)[0][1]!=second[1]


def test_cache_rejects_missing_or_one_bit_wrong_point_without_replacement_call(driver):
    import numpy as np
    calls=[]
    def residual(point):calls.append(1);return np.asarray(point,dtype=np.float64).copy()
    cache=driver._ResidualCache(residual)
    point=np.array([.37,-.21,1e-11],dtype=np.float64)
    with pytest.raises(driver._AdapterError):cache.at(point)
    assert calls==[] and cache.calls==0
    cache(point)
    wrong=point.copy();wrong[0]=np.nextafter(wrong[0],np.inf)
    with pytest.raises(driver._AdapterError):cache.at(wrong)
    assert len(calls)==cache.calls==1
    assert np.array_equal(cache.at(point)[0],point)


@pytest.mark.parametrize('bad',[float('nan'),float('inf')])
def test_nonfinite_residual_is_an_incident_and_never_cached_as_zero(driver,bad):
    import numpy as np
    calls=[]
    def residual(point):calls.append(1);return np.array([bad,1.,2.],dtype=np.float64)
    cache=driver._ResidualCache(residual)
    point=np.array([.37,-.21,1e-11])
    with pytest.raises(driver._AdapterError):cache(point)
    assert len(calls)==cache.calls==1
    with pytest.raises(driver._AdapterError):cache.at(point)
    assert len(calls)==1


def test_cache_counts_a_real_residual_call_that_raises_without_inventing_f0(driver):
    import numpy as np
    incident=ValueError('declared BVLS failure')
    def residual(point):raise incident
    cache=driver._ResidualCache(residual);point=np.array([.37,-.21,1e-11])
    with pytest.raises(ValueError) as caught:cache(point)
    assert caught.value is incident and cache.calls==1
    with pytest.raises(driver._AdapterError):cache.at(point)
    assert cache.calls==1


def _coupled_residual(point):
    import numpy as np
    a,b,c=point
    return np.array([a*a+.125*b*c,math.sin(b)+a*c,1000.+c+a*b,math.exp(a)+b*b+c*c],dtype=np.float64)


@pytest.mark.parametrize('point',[
    [.37,-.21,1e-11],[.37,-.21,-1e-11],[0.,0.,0.],
    [math.log(.5),math.log(4.),.79999999],[.1,-.1,-.8],
])
def test_mixed_vector_preserves_exact_historical_log_columns_and_rho_sign(driver,point):
    import numpy as np
    from scipy.optimize._numdiff import approx_derivative,_compute_absolute_step
    x=np.asarray(point,dtype=np.float64)
    bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8]))
    f0=_coupled_residual(x);old_points=[];new_points=[]
    def historical(p):old_points.append(np.asarray(p).copy());return _coupled_residual(p)
    def treatment(p):new_points.append(np.asarray(p).copy());return _coupled_residual(p)
    old=approx_derivative(historical,x,method='3-point',rel_step=1e-4,f0=f0,bounds=bounds)
    records=[]
    new=driver._mixed_jacobian(treatment,x,f0,bounds,mode='rho_absolute',evaluations=records)
    assert len(old_points)==len(new_points)==6 and len(records)==1
    assert np.array_equal(new[:,:2],old[:,:2])
    assert all(np.array_equal(a,b) for a,b in zip(old_points[:4],new_points[:4]))
    assert all(np.all(p>=bounds[0]) and np.all(p<=bounds[1]) for p in new_points)
    original=_compute_absolute_step(1e-4,x,f0,'3-point')
    record=records[0]
    assert np.array_equal(record['original_steps'],original)
    assert np.array_equal(record['requested_steps'][:2],original[:2])
    assert record['requested_steps'][2]==math.copysign(1e-4,float(original[2]))
    assert record['log_sampling_unchanged'] is True


def test_each_repeated_jacobian_makes_six_new_calls_even_when_stencil_points_are_cached(driver):
    import numpy as np
    calls=[]
    def residual(point):calls.append(np.asarray(point).copy());return _coupled_residual(point)
    cache=driver._ResidualCache(residual)
    x=np.array([.37,-.21,1e-11]);bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8]))
    cache(x);f0,index=cache.at(x);records=[]
    for _ in range(2):
        driver._mixed_jacobian(cache,x,f0,bounds,mode='relative_control',evaluations=records)
    assert index==1 and cache.calls==len(calls)==13 and len(records)==2
    assert all(not np.array_equal(p,x) for p in calls[1:])


def _tiny_context(engine):
    """FR : Petite image analytique indépendante, sans fichier de pixels.
    EN: Independent small analytic image without a pixel file.
    Native coordinates and parameters differ from every retained problem.
    """
    np=engine.np
    guide=np.array([19.,18.]);centre=[19.23,17.61]
    xx,yy=np.meshgrid(np.arange(2,37,dtype=float),np.arange(2,33,dtype=float))
    def axis(coords,origin,width):
        return np.array([.5*(math.erf((v+.5-origin)/(width*math.sqrt(2.)))
                            -math.erf((v-.5-origin)/(width*math.sqrt(2.)))) for v in coords])
    image=(4111.+87321.*np.outer(axis(yy[:,0],centre[1],2.7),axis(xx[0],centre[0],2.1))
           +3.5-.4*(xx-guide[0])+.6*(yy-guide[1]))
    parity=2*(yy.astype(int)%2)+xx.astype(int)%2
    invalid=np.zeros(image.shape,dtype=bool);invalid[12,15]=True
    N=int(np.count_nonzero(((xx-guide[0])**2+(yy-guide[1])**2<=144.) & ~invalid & (parity==0)))
    baseline=dict(case_id='primary',status='refused',accepted=False,refusal_reasons=['declared_unit_fixture'],
        centre_native_pixels=centre,shape={'sigma_x':2.1,'sigma_y':2.7,'rho':0.},coefficients=[87321.,3.5,-.4,.6],
        weighted_rss=0.,degrees_of_freedom=N-9,valid_pixel_count_by_parity={'0':N},full_parameter_count=9)
    context=(image,xx,yy,parity,invalid,guide,
             [{'median_adu':4111.,'noise_proxy_adu':float(9+q)} for q in range(4)])
    return context,baseline


def test_native_control_callable_reproduces_the_complete_original_result_without_parent_changes(driver):
    s17=driver._s18()._s17();s16=s17._s16();parent=s16._h14()._engines()
    context,baseline=_tiny_context(parent)
    before_arrays=[a.tobytes() for a in context[:6]]
    before_baseline=copy.deepcopy(baseline);before_parameters=copy.deepcopy(parent.PARAMETERS)
    original=parent.least_squares
    direct=s16._fit_profile_cell(SimpleNamespace(**parent.__dict__),context,baseline,(.25,0.),group=0)
    engine=SimpleNamespace(**parent.__dict__);retained=[];records=[]
    engine.least_squares=driver._adapter(original,mode='relative_control',retained=retained,records=records)
    control=s16._fit_profile_cell(engine,context,baseline,(.25,0.),group=0)
    assert control['Q_final'] is not None and control['nonlinear_nfev']>=1
    assert s17._equivalent_strict(control,direct) is True
    assert len(retained)==1 and records
    assert control['residual_calls']==2+int(retained[0].nfev)+6*int(retained[0].njev)
    assert parent.least_squares is original and parent.PARAMETERS==before_parameters
    assert baseline==before_baseline and [a.tobytes() for a in context[:6]]==before_arrays


def test_adapter_requires_a_real_cached_base_before_a_callable_jacobian(driver):
    import numpy as np
    calls=[];original_calls=[];retained=[];records=[]
    def residual(point):calls.append(1);return _coupled_residual(point)
    def original(fun,initial,**options):
        original_calls.append(1)
        assert callable(options['jac'])
        return options['jac'](initial)
    adapter=driver._adapter(original,mode='relative_control',retained=retained,records=records)
    with pytest.raises(driver._AdapterError):
        adapter(residual,np.array([.37,-.21,1e-11]),bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8])),
                method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',
                ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    assert calls==[] and original_calls==[1] and retained==[]


def test_adapter_preserves_options_and_uses_a_new_cache_for_every_fit(driver):
    import numpy as np
    point=np.array([.37,-.21,1e-11]);calls=[];seen=[];retained=[];records=[];sentinel=object()
    bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8]))
    options=dict(bounds=bounds,method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',
                 ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    def residual(p):calls.append(np.asarray(p).copy());return _coupled_residual(p)
    def original(fun,initial,**forwarded):
        assert initial is point and fun.residual is residual
        assert all(forwarded[key] is value for key,value in options.items() if key!='jac')
        assert callable(forwarded['jac'])
        seen.append(fun)
        if len(seen)==1:
            assert np.array_equal(fun(initial),_coupled_residual(initial))
            forwarded['jac'](initial)
            return sentinel
        return forwarded['jac'](initial)
    adapter=driver._adapter(original,mode='relative_control',retained=retained,records=records)
    assert adapter(residual,point,**options) is sentinel
    assert len(calls)==7 and retained==[sentinel] and len(records[0]['jacobians'])==1
    assert records[0]['observed_residual_calls']==7
    assert records[0]['jacobians'][0]['f0_observed_call_index']==1
    with pytest.raises(driver._AdapterError):adapter(residual,point,**options)
    assert seen[0] is not seen[1] and len(calls)==7 and retained==[sentinel]
    assert records[1]['observed_residual_calls']==0 and records[1]['error']


def _diagnostic_fixture():
    values=dict(status=0,message='Declared maximum-evaluation stop',optimality=.04,njev=1,
        jac=[[0.,0.,0.] for _ in range(25)],grad=[.01,-.04,.03],
        x=[math.log(2.1),math.log(2.7),.13],fun=[6.,8.]+[0.]*23,cost=50.,nfev=300,
        active_mask=[0,0,0],success=False)
    result=dict(status='failed',reason='outer_nonconvergence',Q_final=100.,nonlinear_nfev=300,
        nonlinear_active_bounds=[0,0,0],nonlinear_success=False,residual_calls=308,valid_pixel_count=25,
        historical_degrees_of_freedom=16,final_shape={'sigma_x':2.1,'sigma_y':2.7,'rho':.13})
    baseline={'degrees_of_freedom':16,'valid_pixel_count_by_parity':{'0':25}}
    return values,result,baseline


def test_nonconverged_diagnostics_keep_status_zero_false_success_and_available_fields(driver):
    values,result,baseline=_diagnostic_fixture();before=copy.deepcopy((values,result,baseline))
    diagnostic=driver._extract_new_diagnostics(SimpleNamespace(**values),result,baseline)
    assert diagnostic['complete'] is True and diagnostic['status']=='complete'
    assert diagnostic['fields']==values and diagnostic['fields']['status']==0
    assert diagnostic['fields']['success'] is False and diagnostic['fields']['nfev']==300
    assert diagnostic['missing_fields']==diagnostic['errors']==[]
    assert (values,result,baseline)==before


def test_no_solver_result_keeps_every_diagnostic_unavailable_without_zero(driver):
    _,result,baseline=_diagnostic_fixture()
    diagnostic=driver._extract_new_diagnostics(None,result,baseline)
    assert diagnostic['complete'] is False and diagnostic['status']=='unavailable'
    assert diagnostic['missing_fields'] and all(v is None for v in diagnostic['fields'].values())


@pytest.mark.parametrize('fault',['missing_optimality','missing_njev','nonfinite_cost'])
def test_partial_or_invalid_diagnostics_preserve_absence_and_reason(driver,fault):
    values,result,baseline=_diagnostic_fixture()
    if fault=='missing_optimality':del values['optimality']
    elif fault=='missing_njev':del values['njev']
    else:values['cost']=float('inf')
    diagnostic=driver._extract_new_diagnostics(SimpleNamespace(**values),result,baseline)
    assert diagnostic['complete'] is False
    field='cost' if fault=='nonfinite_cost' else 'njev' if fault=='missing_njev' else 'optimality'
    assert diagnostic['fields'][field] is None
    if fault=='nonfinite_cost':
        assert diagnostic['status']=='invalid' and any(e['field']==field for e in diagnostic['errors'])
    else:
        assert diagnostic['status']=='partial' and field in diagnostic['missing_fields']
    if fault=='missing_njev':assert diagnostic['checks']['counters_match'] is None


class DiagnosticTrap:
    def __init__(self):self.reads=[]
    def __getattr__(self,name):
        self.reads.append(name)
        raise AssertionError('No diagnostic read before the complete control gate')


def _unit_run(driver,monkeypatch,*,mismatch=None,incident=None,failed=None):
    """FR : Registre déclaré de vingt cas, sans appel de modèle ou TRF natif.
    EN: Declare twenty ledger cases without a native model or TRF call.
    The real adapter still validates options and owns each fresh cache.
    """
    import numpy as np
    s17=driver._s18()._s17();s16=s17._s16()
    cases=[];calls=[];solver_calls=[];extractions=[]
    traps=[DiagnosticTrap() for _ in range(20)]
    for i in range(20):
        shape={'sigma_x':2.1+.001*i,'sigma_y':2.7,'rho':.12}
        initial=[math.log(shape['sigma_x']),math.log(shape['sigma_y']),shape['rho']]
        cases.append(dict(cell_id='off-selection-'+str(i),baseline={'shape':shape},group_index=i%4,
            delta_pixels=[.25,0.],original_result={'initial_nuisance':initial,'status':'computed','reason':None,
            'Q_final':float(100+i),'residual_calls':2,'final_shape':{'sigma_x':3.7,'sigma_y':3.2,'rho':.2},
            'extra_declared':{'missing':None}}))
    contexts={c['cell_id']:{'guide':[19.,18.],'samples':[11.,23.]} for c in cases}

    def original(*args,**kwargs):
        solver_calls.append(1)
        return traps[(len(calls)-1)%20]

    engine=SimpleNamespace(least_squares=original,marker=object())
    before_engine=engine.__dict__.copy()
    def fit(proxy,context,baseline,delta,*,group):
        index=len(calls)%20;case=cases[index]
        assert proxy is not engine and engine.least_squares is original and proxy.marker is engine.marker
        assert context is contexts[case['cell_id']] and baseline is case['baseline']
        initial=[math.log(baseline['shape']['sigma_x']),math.log(baseline['shape']['sigma_y']),baseline['shape']['rho']]
        calls.append((index,initial.copy()))
        if index==incident:raise driver._AdapterError('declared cache incident')
        result=copy.deepcopy(case['original_result'])
        if index==failed:
            result.update(status='failed',reason='declared numerical failure',Q_final=None)
            return result
        proxy.least_squares(_coupled_residual,np.asarray(initial,dtype=np.float64),
            bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8])),
            method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',
            ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
        if index==mismatch:result['extra_declared']['missing']=0.
        return result

    def extract(opt,result,baseline):
        assert len(calls)==20
        assert opt is traps[len(extractions)]
        extractions.append(opt)
        return {'complete':True,'status':'complete','declared_ledger_only':True}

    old_new_extract=driver._extract_new_diagnostics
    def extract_new(opt,result,baseline):
        if opt is None:return old_new_extract(None,result,baseline)
        return {'complete':True,'status':'complete','declared_ledger_only':True}

    monkeypatch.setattr(s16,'_fit_profile_cell',fit)
    monkeypatch.setattr(s17,'_extract_diagnostics',extract)
    monkeypatch.setattr(driver,'_extract_new_diagnostics',extract_new)
    return SimpleNamespace(cases=cases,contexts=contexts,calls=calls,solver_calls=solver_calls,traps=traps,
        extractions=extractions,engine=engine,before_engine=before_engine,context_for=lambda c:contexts[c['cell_id']])


def test_twentieth_full_control_mismatch_blocks_all_twenty_interventions_and_diagnostics(driver,monkeypatch):
    fixture=_unit_run(driver,monkeypatch,mismatch=19)
    with pytest.raises(driver._RunError) as caught:
        driver._run_cases(fixture.engine,fixture.cases,fixture.context_for,mode='relative_control')
    error=caught.value
    assert len(fixture.calls)==len(error.rows)==20 and error.pending==[]
    assert error.controls_gate_passed is False and len(error.blocked_interventions)==20
    assert all(r['reason'] for r in error.blocked_interventions)
    assert all(r['diagnostic'] is None for r in error.rows)
    assert fixture.extractions==[] and all(t.reads==[] for t in fixture.traps)
    assert fixture.engine.__dict__==fixture.before_engine


def test_both_variants_keep_original_baseline_starts_and_do_not_warm_start(driver,monkeypatch):
    fixture=_unit_run(driver,monkeypatch)
    before=copy.deepcopy((fixture.cases,fixture.contexts))
    control=driver._run_cases(fixture.engine,fixture.cases,fixture.context_for,mode='relative_control')
    assert control['controls_gate_passed'] is True and len(fixture.extractions)==20
    treatment=driver._run_cases(fixture.engine,fixture.cases,fixture.context_for,mode='rho_absolute')
    assert len(treatment['rows'])==20 and fixture.calls[:20]==fixture.calls[20:]
    assert all(row['adapter_records'][0]['initial']==case['original_result']['initial_nuisance']
               for row,case in zip(treatment['rows'],fixture.cases))
    assert all(row['adapter_records'][0]['initial'][0]!=math.log(row['result']['final_shape']['sigma_x'])
               for row in treatment['rows'])
    assert (fixture.cases,fixture.contexts)==before and fixture.engine.__dict__==fixture.before_engine


def test_cache_incident_keeps_interrupted_and_pending_cases_without_retry(driver,monkeypatch):
    fixture=_unit_run(driver,monkeypatch,incident=6)
    with pytest.raises(driver._RunError) as caught:
        driver._run_cases(fixture.engine,fixture.cases,fixture.context_for,mode='relative_control')
    error=caught.value
    assert len(fixture.calls)==7 and len(fixture.solver_calls)==6
    assert len(error.rows)==7 and error.rows[-1]['result'] is None and error.rows[-1]['reason']
    assert error.rows[-1]['status']=='interrupted' and len(error.pending)==13
    assert {r['cell_id'] for r in error.rows+error.pending}=={c['cell_id'] for c in fixture.cases}
    assert all(r['reason'] for r in error.pending) and len(error.blocked_interventions)==20
    assert fixture.extractions==[]


def test_numerical_failure_remains_a_requested_treatment_with_unavailable_diagnostics(driver,monkeypatch):
    fixture=_unit_run(driver,monkeypatch,failed=5)
    result=driver._run_cases(fixture.engine,fixture.cases,fixture.context_for,mode='rho_absolute')
    assert len(result['rows'])==20 and len(fixture.calls)==20
    failed=result['rows'][5]
    assert failed['result']['status']=='failed' and failed['result']['Q_final'] is None
    assert failed['diagnostic']['status']=='unavailable'
    assert all(v is None for v in failed['diagnostic']['fields'].values())


@pytest.mark.parametrize('before,after,category',[
    (0.,1e-6,'agreement_within_marker'),(1e-6,0.,'agreement_within_marker'),
    (0.,1.0001e-6,'increase_beyond_marker'),(1.0001e-6,0.,'decrease_beyond_marker'),
])
def test_cost_marker_has_its_own_inclusive_boundary(driver,before,after,category):
    comparison=driver._cost_comparison({'Q_final':before},
        {'Q_final':after,'status':'computed','nonlinear_success':True})
    assert comparison['category']==comparison['cost_relation']==category
    assert comparison['signed_delta_Q']==after-before and comparison['reference_relative_tolerance']==1e-6


def test_full_result_marker_and_cost_marker_are_distinct_and_failures_keep_their_cost(driver):
    old={'Q_final':0.};new={'Q_final':1e-8,'status':'computed','nonlinear_success':True}
    assert driver._s18()._s17()._equivalent_strict(0.,1e-8) is False
    assert driver._cost_comparison(old,new)['category']=='agreement_within_marker'
    failed=driver._cost_comparison({'Q_final':2.},{'Q_final':1.,'status':'failed','nonlinear_success':False})
    assert failed['category']=='failed_case' and failed['cost_relation']=='decrease_beyond_marker'
    assert failed['signed_delta_Q']==-1.
    missing=driver._cost_comparison(old,{'Q_final':None,'status':'failed'})
    assert missing['category']=='missing_cost' and missing['cost_relation']=='unknown'
    assert missing['signed_delta_Q'] is missing['relative_signed_delta_Q'] is None


def _metadata_history(driver,workspace,monkeypatch):
    """FR : Contrôler la nouvelle filiation, sans rejouer le validateur numérique S18.
    EN: Test the new lineage without replaying the S18 numerical validator.
    Trusted legacy readers are doubled; S19 hashes, links and gates stay real.
    All receipts are newly declared; no historical measurements are loaded.
    """
    s18=driver._s18();s17=s18._s17();s16=s17._s16();h14=s16._h14()
    root=workspace/'local'/('metadata-'+uuid.uuid4().hex);root.mkdir()
    previous_profile={'unit_fixture':'declared-S18-lineage'}
    monkeypatch.setattr(s18,'_profile',lambda:copy.deepcopy(previous_profile))
    meta=root/'legacy-input.json';_save(meta,{'declared':True})
    relative=lambda p:Path(p).relative_to(workspace).as_posix()
    cases=[]
    for i,cell_id in enumerate(s17.CELL_IDS):
        shape={'sigma_x':2.1,'sigma_y':2.7,'rho':.12}
        cases.append(dict(cell_id=cell_id,role='gain_control' if i==0 else 'unchanged_known',
            image_index=0 if i==0 else 1 if i<13 else 3,group_index=i%4,
            baseline={'shape':shape},delta_pixels=[.25,0.],
            original_result={'initial_nuisance':[math.log(2.1),math.log(2.7),.12],'status':'computed','reason':None,
                             'Q_final':100.,'residual_calls':9}))
    images=[dict(image_index=i,descriptor={'image_id':name,'path':'images/'+name+'.npy','sha256':'a'*64,
             'guide':{'x':19,'y':18}}) for i,name in [(0,'c0-r0'),(1,'c0-noiseless'),(3,'c7-noiseless')]]
    plan=dict(cases=cases,cell_ids=list(s17.CELL_IDS),source_profile=previous_profile,
        source_json_pins=[{'path':relative(meta),'sha256':_sha(meta)}],source_references={'declared':True},
        bank_path=relative(root/'nonexistent-bank'),images=images)
    path=root/'s18-plan.json';_save(path,plan)

    def old_plan(selected,expected):
        if Path(selected)!=path or _sha(selected)!=expected:raise ValueError('Declared legacy hash differs')
        return copy.deepcopy(plan),path,copy.deepcopy(previous_profile)

    def old_validator(document,profile):
        if document.get('complete') is not True or document.get('source_profile_before')!=profile:
            raise ValueError('Declared legacy audit incomplete')
        return document

    monkeypatch.setattr(s18,'_load_plan',old_plan)
    monkeypatch.setattr(s18,'_validate_audit',old_validator)
    relative_cases=[{'cell_id':c['cell_id'],'declared_relative_gate':True} for c in cases]
    gate=dict(schema='gar-stellar-nuisance-relative-gate-1',complete=True,products_valid=True,exit_code=0,
        relative_gate_passed=True,absolute_evaluations_started=False,plan_sha256=_sha(path),
        source_profile_before=previous_profile,source_profile_after=previous_profile,cases=relative_cases)
    gate_path=root/'relative-gate.json';_save(gate_path,gate)
    seal=dict(schema='gar-stellar-nuisance-relative-gate-seal-1',complete=True,products_valid=True,exit_code=0,
        relative_gate_sha256=_sha(gate_path),plan_sha256=_sha(path),absolute_evaluations_started=False)
    seal_path=root/'relative-gate-seal.json';_save(seal_path,seal)
    audit=dict(complete=True,source_profile_before=previous_profile,plan_sha256=_sha(path),
        counts={'computed_absolute_jacobians':80},relative_cases=relative_cases,
        relative_gate_seals={'relative-gate.json':_sha(gate_path),'relative-gate-seal.json':_sha(seal_path)},
        **{key:copy.deepcopy(plan[key]) for key in ('cases','cell_ids','source_references','source_json_pins')})
    audit_path=root/'audit.json';_save(audit_path,audit)
    def forbidden(*args,**kwargs):raise AssertionError('JSON gate must precede every native engine or pixel read')
    monkeypatch.setattr(h14,'_engines',forbidden);monkeypatch.setattr(h14,'_read_image',forbidden)
    return SimpleNamespace(root=root,s18=s18,s17=s17,s16=s16,plan=plan,plan_path=path,audit=audit,
        audit_path=audit_path,gate=gate,gate_path=gate_path,seal=seal,seal_path=seal_path)


def _prepare_history(driver,history):
    output=history.root/'rho-plan'
    result=driver.prepare(history.plan_path,expected_plan_sha=_sha(history.plan_path),audit_path=history.audit_path,
        expected_audit_sha=_sha(history.audit_path),output=output)
    return result,output/'plan.json'


def test_prepare_preserves_original_cases_starts_and_three_descriptors_without_pixels(driver,workspace,monkeypatch):
    history=_metadata_history(driver,workspace,monkeypatch);plan,path=_prepare_history(driver,history)
    assert plan['cases']==history.plan['cases'] and plan['images']==history.plan['images']
    assert plan['starts']=='original_s16_baseline_nuisances' and plan['pixels_read'] is False
    assert plan['counts']==dict(cases=20,images=3,planned_controls=20,planned_interventions=20,maximum_trf_calls=40)
    assert driver._load_plan(path,_sha(path))[0]==plan


@pytest.mark.parametrize('fault',['plan_digest','gate_digest','gate_cases','new_case'])
def test_bad_legacy_lineage_is_rejected_before_pixels(driver,workspace,monkeypatch,fault):
    history=_metadata_history(driver,workspace,monkeypatch)
    if fault=='plan_digest':history.audit['plan_sha256']='0'*64
    elif fault=='gate_digest':history.audit['relative_gate_seals']['relative-gate.json']='0'*64
    elif fault=='gate_cases':history.audit['relative_cases'][0]['declared_relative_gate']=False
    else:history.audit['cases'][0]['baseline']['shape']['rho']+=.01
    _save(history.audit_path,history.audit)
    with pytest.raises(ValueError):_prepare_history(driver,history)
    assert not (history.root/'rho-plan').exists()


def test_incomplete_control_seal_blocks_every_treatment_before_native_loading(driver,workspace,monkeypatch):
    history=_metadata_history(driver,workspace,monkeypatch);plan,path=_prepare_history(driver,history)
    directory=history.root/'bad-controls';directory.mkdir()
    document=dict(complete=False,products_valid=False,exit_code=2,controls_gate_passed=False,plan_sha256=_sha(path))
    _save(directory/'controls.json',document)
    _save(directory/'controls-seal.json',dict(**document,controls_sha256=_sha(directory/'controls.json')))
    with pytest.raises(ValueError):
        driver.intervene(path,expected_plan_sha=_sha(path),controls_path=directory,output=history.root/'forbidden-treatment')
    assert not (history.root/'forbidden-treatment').exists()


def test_late_source_change_invalidates_the_new_plan_and_keeps_its_failure(driver,workspace,monkeypatch):
    history=_metadata_history(driver,workspace,monkeypatch)
    parent=history.s16._h14()._parent();write=parent._write;profile=driver._profile;changed=[False]
    def hooked(path,*args,**kwargs):
        answer=write(path,*args,**kwargs)
        if Path(path).name=='plan.json':changed[0]=True
        return answer
    monkeypatch.setattr(parent,'_write',hooked)
    monkeypatch.setattr(driver,'_profile',lambda:{'changed':True} if changed[0] else profile())
    with pytest.raises(ValueError):_prepare_history(driver,history)
    output=history.root/'rho-plan';invalid=json.loads((output/'plan.json').read_text())
    assert invalid['complete'] is invalid['products_valid'] is False and invalid['exit_code']==2
    assert (output/'failure.json').exists()


def test_changed_s18_source_pin_prevents_execution_or_numerical_loading(driver,workspace,monkeypatch):
    path=workspace/'local'/'unverified-s18.py';path.write_text("raise AssertionError('Unverified code executed')\n")
    monkeypatch.setattr(driver,'S18_PATH',str(path));monkeypatch.setattr(driver,'S18_SHA','0'*64)
    monkeypatch.setattr(driver,'_S18',None)
    with pytest.raises(ValueError,match='S18'):driver._s18()
    assert driver._S18 is None
