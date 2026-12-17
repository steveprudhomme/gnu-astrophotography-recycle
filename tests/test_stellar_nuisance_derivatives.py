# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Auditer des dérivées sur des fixtures distinctes des vingt cas retenus.
EN: Audit derivatives on fixtures distinct from the twenty retained cases.

No retained pixel file, generator truth, FITS or nonlinear optimization is used.
Declared ledgers test gates; analytic residuals test representation and stencils.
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
SCRIPT=ROOT/'examples/audit_stellar_nuisance_derivatives.py'
PRIVATE=Path(os.environ.get('GAR_TEST_TMP_ROOT',str(ROOT/'local/s2d18-control/tests')))


def _load(path,name):
    spec=importlib.util.spec_from_file_location(name+uuid.uuid4().hex,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _sha(path): return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def _save(path,document):
    Path(path).write_text(json.dumps(document,allow_nan=False)+'\n',encoding='utf-8')


@pytest.fixture
def workspace(monkeypatch):
    base=PRIVATE/uuid.uuid4().hex
    (base/'local').mkdir(parents=True)
    monkeypatch.setenv('GAR_BENCHMARK_BASE',str(base))
    for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
        monkeypatch.setenv(name,'1')

    def forbidden(*args,**kwargs):
        raise AssertionError('No network in off-selection derivative tests')

    monkeypatch.setattr(socket.socket,'connect',forbidden)
    monkeypatch.setattr(socket,'create_connection',forbidden)
    monkeypatch.setattr(socket,'getaddrinfo',forbidden)

    def guard(original):
        def opened(path,*args,**kwargs):
            if not isinstance(path,int):
                target=Path(os.path.abspath(os.fsdecode(path)))
                assert target.name.casefold()!='truth.json','No generator truth access'
                assert target.suffix.lower() not in ('.fit','.fits','.fts'),'No FITS in S18 tests'
                if target.suffix.lower()=='.npy':
                    assert base.absolute() in target.parents,'Only newly declared fixture pixels'
            return original(path,*args,**kwargs)
        return opened

    monkeypatch.setattr(builtins,'open',guard(builtins.open))
    monkeypatch.setattr(io,'open',guard(io.open))
    return base


@pytest.fixture
def driver(workspace):
    return _load(SCRIPT,'_nuisance_derivatives_')


def _off_selection_context(engine):
    """FR : Image analytique neuve en mémoire ; aucune convergence fabriquée.
    EN: New analytic in-memory image; no fabricated convergence result.
    The baseline is a declared refused case with no nonlinear-success field.
    """
    np=engine.np
    guide=np.array([28.,29.])
    xx,yy=np.meshgrid(np.arange(7,50,dtype=float),np.arange(9,50,dtype=float))
    centre=[28.31,28.77]

    def axis(coords,origin,width):
        return np.array([.5*(math.erf((v+.5-origin)/(width*math.sqrt(2.)))
                            -math.erf((v-.5-origin)/(width*math.sqrt(2.)))) for v in coords])

    image=(6021.+145678.*np.outer(axis(yy[:,0],centre[1],2.8),axis(xx[0],centre[0],2.6))
           +4.-.5*(xx-guide[0])+.9*(yy-guide[1]))
    parity=2*(yy.astype(int)%2)+xx.astype(int)%2
    invalid=np.zeros(image.shape,dtype=bool);invalid[16,19]=True
    count=int(np.count_nonzero(((xx-guide[0])**2+(yy-guide[1])**2<=144.) & ~invalid & (parity==0)))
    baseline=dict(case_id='primary',status='refused',accepted=False,refusal_reasons=['declared_unit_fixture'],
        centre_native_pixels=centre,shape={'sigma_x':2.6,'sigma_y':2.8,'rho':0.},
        coefficients=[145678.,4.,-.5,.9],weighted_rss=0.,degrees_of_freedom=count-9,
        valid_pixel_count_by_parity={'0':count},full_parameter_count=9)
    context=(image,xx,yy,parity,invalid,guide,
             [{'median_adu':6021.,'noise_proxy_adu':float(11+q)} for q in range(4)])
    return context,baseline


def test_capture_exception_escapes_the_four_historical_exception_classes(driver):
    assert driver._CaptureStop.__bases__==(Exception,)
    assert not any(issubclass(driver._CaptureStop,kind) for kind in
                   (ValueError,RuntimeError,FloatingPointError,OverflowError))


def test_exact_residual_capture_uses_one_initial_projection_and_never_calls_trf(driver):
    s16=driver._s17()._s16()
    parent=s16._h14()._engines()
    engine=SimpleNamespace(**parent.__dict__)
    context,baseline=_off_selection_context(engine)
    calls={'model':0,'linear':0,'trf':0}
    before_context=[a.tobytes() for a in context[:6]]
    before_baseline=copy.deepcopy(baseline)
    before_parameters=copy.deepcopy(parent.PARAMETERS)
    original_solver=parent.least_squares

    def forbidden(*args,**kwargs):
        calls['trf']+=1
        raise AssertionError('The original nonlinear solver must never be called')

    def linear(*args,**kwargs):
        calls['linear']+=1
        return parent.lsq_linear(*args,**kwargs)

    def kernel(*args,**kwargs):
        calls['model']+=1
        return parent.prf.evaluate_prf(*args,**kwargs)

    engine.least_squares=forbidden
    engine.lsq_linear=linear
    engine.prf=SimpleNamespace(evaluate_prf=kernel)
    case=dict(cell_id='off-selection-capture',baseline=baseline,delta_pixels=[.25,-.5],group_index=0)
    # FR : Référence de préparation par une interception de test indépendante.
    # EN: Obtain preparation metadata with an independent test interception.
    # Neither interception returns a solver result or evaluates a second residual.
    class UnitCapture(Exception): pass
    reference={}

    def intercept(residual,initial,**kwargs):
        local={name:cell.cell_contents for name,cell in zip(residual.__code__.co_freevars,residual.__closure__)}
        reference['row']=copy.deepcopy(local['row'])
        raise UnitCapture()

    reference_engine=SimpleNamespace(**engine.__dict__)
    reference_engine.least_squares=intercept
    with pytest.raises(UnitCapture):
        s16._fit_profile_cell(reference_engine,context,baseline,case['delta_pixels'],group=0)
    assert calls=={'model':2,'linear':1,'trf':0}
    case['original_result']=reference['row']
    for key in calls:calls[key]=0
    capture=driver._capture_residual(engine,context,case)
    assert calls=={'model':2,'linear':1,'trf':0}
    assert capture['residual'].__code__.co_filename==s16._fit_profile_cell.__code__.co_filename
    assert capture['row']['nonlinear_success'] is None and capture['row']['Q_final'] is None
    preparation=capture['preparation']
    assert preparation['residual_call_index']==1
    assert preparation['residual_vector'] is None and preparation['residual_vector_retained'] is False
    assert preparation['reason']
    assert capture['initial']==[math.log(2.6),math.log(2.8),0.]
    assert capture['options']['jac']=='3-point' and capture['options']['diff_step']==1e-4
    assert capture['options']['method']=='trf' and capture['options']['max_nfev']==300
    point=[.37,-.21,1e-11]
    first=driver._evaluate(capture,point,'base-1')
    second=driver._evaluate(capture,point,'base-2')
    np=parent.np
    for name in ['residual_vector','coefficients']:
        assert np.asarray(first[name],dtype=np.float64).tobytes()==np.asarray(second[name],dtype=np.float64).tobytes()
    assert first['linear_active_bounds']==second['linear_active_bounds']
    assert first['Q']==second['Q'] and calls=={'model':4,'linear':3,'trf':0}
    assert first['residual_call_index']==2 and second['residual_call_index']==3
    assert engine.least_squares is forbidden and parent.least_squares is original_solver
    assert parent.PARAMETERS==before_parameters and baseline==before_baseline
    assert [a.tobytes() for a in context[:6]]==before_context


def _analytic_capture(offset=0.,bounds=None):
    """FR : Fermeture analytique déclarée pour éprouver le stencil seulement.
    EN: Declare an analytic closure to test only the finite-difference stencil.
    It does not imitate an OptimizeResult or a converged historical case.
    """
    import numpy as np
    row={'residual_calls':0}
    latest={'coefficients':np.array([1.,0.,0.,0.]),'linear_active':np.zeros(4,dtype=int)}
    calls=[]

    def residual(point):
        row['residual_calls']+=1
        calls.append(np.asarray(point,dtype=float).copy())
        return offset+np.asarray(point,dtype=float)

    if bounds is None:
        bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8]))
    return dict(residual=residual,row=row,latest=latest,bounds=bounds),calls


def _check_saved_stencils(difference,point,calls):
    for column,stencil in enumerate(difference['stencils']):
        first,second=calls[2*column],calls[2*column+1]
        assert stencil['column']==column
        assert stencil['first_point']==first.tolist() and stencil['second_point']==second.tolist()
        assert stencil['first_displacement']==first[column]-point[column]
        assert stencil['second_displacement']==second[column]-point[column]
        denominator=second[column]-point[column] if stencil['scheme']=='one_sided' else second[column]-first[column]
        assert stencil['actual_denominator']==denominator and denominator!=0.


@pytest.mark.parametrize('offset',[0.,1000.])
def test_analytic_identity_controls_keep_f0_and_exactly_six_new_calls(driver,offset):
    import numpy as np
    capture,calls=_analytic_capture(offset)
    point=np.array([.37,-.21,1e-11])
    f0=driver._evaluate(capture,point,'base')['residual_vector']
    calls.clear()
    relative=driver._difference(capture,point,f0,relative=True)
    assert relative['status']=='computed' and len(relative['evaluations'])==len(calls)==6
    _check_saved_stencils(relative,point,calls)
    assert not any(np.array_equal(p,point) for p in calls),'Provided f0 must prevent a hidden base call'
    jac=np.asarray(relative['jacobian'])
    assert jac.shape==(3,3) and np.isfinite(jac).all()
    assert np.all(jac-np.diag(np.diag(jac))==0.)
    if offset==0.:
        assert np.allclose(jac,np.eye(3),rtol=1e-9,atol=1e-9)
    else:
        # FR : La référence exacte reste I ; l'addition peut perdre rho.
        # EN: The exact reference remains I; the addition can erase rho.
        assert jac[2,2]==0. and np.allclose(jac[:2,:2],np.eye(2),rtol=1e-7,atol=1e-7)
    for step in (1e-8,1e-6,1e-4,1e-3):
        calls.clear()
        absolute=driver._difference(capture,point,f0,absolute_step=step)
        assert absolute['status']=='computed' and len(absolute['evaluations'])==len(calls)==6
        _check_saved_stencils(absolute,point,calls)
        assert not any(np.array_equal(p,point) for p in calls)
        assert np.allclose(absolute['jacobian'],np.eye(3),rtol=2e-5,atol=2e-5)


def test_zero_rho_uses_the_historical_representable_relative_fallback(driver):
    import numpy as np
    capture,calls=_analytic_capture()
    point=np.array([.37,-.21,0.])
    f0=driver._evaluate(capture,point,'base')['residual_vector'];calls.clear()
    difference=driver._difference(capture,point,f0,relative=True)
    rho_points=[p[2] for p in calls if p[2]!=0.]
    assert len(calls)==6 and len(rho_points)==2
    assert min(abs(v) for v in rho_points)>1e-8
    assert np.allclose(difference['jacobian'],np.eye(3),rtol=1e-9,atol=1e-9)


def test_historical_relative_stencil_adjusts_at_bound_without_leaving_it(driver):
    import numpy as np
    capture,calls=_analytic_capture()
    point=np.array([math.log(4.),-.21,1e-11])
    f0=driver._evaluate(capture,point,'base')['residual_vector'];calls.clear()
    difference=driver._difference(capture,point,f0,relative=True)
    moved=[p[0] for p in calls if p[0]!=point[0]]
    assert len(calls)==6 and len(moved)==2 and all(p<point[0] for p in moved)
    assert all(np.all(p>=capture['bounds'][0]) and np.all(p<=capture['bounds'][1]) for p in calls)
    assert np.allclose(difference['jacobian'],np.eye(3),rtol=1e-9,atol=1e-9)


def test_absolute_crossing_is_retained_without_clipping_or_unilateral_replacement(driver):
    import numpy as np
    capture,calls=_analytic_capture()
    point=np.array([math.log(4.)-.0005,-.21,1e-11])
    f0=driver._evaluate(capture,point,'base')['residual_vector'];calls.clear()
    difference=driver._difference(capture,point,f0,absolute_step=.001)
    assert difference['status']=='not_executable' and difference['jacobian'] is None
    assert difference['reason'] and calls==[]


def test_changed_constraint_is_retained_even_when_all_six_perturbations_share_the_new_regime(driver):
    import numpy as np
    capture,calls=_analytic_capture()
    point=np.array([.37,-.21,1e-11]);original=capture['residual']

    def residual(theta):
        value=original(theta)
        capture['latest']['linear_active']=np.array([0,0,0,0] if np.array_equal(theta,point) else [-1,0,0,0])
        return value

    capture['residual']=residual
    base=driver._evaluate(capture,point,'base');calls.clear()
    difference=driver._difference(capture,point,base['residual_vector'],relative=True)
    assert len(difference['evaluations'])==len(calls)==6
    assert all(e['linear_active_bounds']==[-1,0,0,0] for e in difference['evaluations'])
    assert difference['constraint_regime_changed'] is True
    assert difference['jacobian'] is not None


@pytest.mark.parametrize('f0',[None,[float('nan'),0.,0.],[0.,float('inf'),0.]])
def test_missing_or_nonfinite_supplied_base_is_rejected_without_hidden_residual_call(driver,f0):
    capture,calls=_analytic_capture()
    with pytest.raises(ValueError):
        driver._difference(capture,[.37,-.21,1e-11],f0,relative=True)
    assert calls==[]


def _unit_audit(driver,monkeypatch,*,mismatch_last=False,nondeterministic=False):
    """FR : Vingt fonctions analytiques arbitraires, sans banque ou solveur.
    EN: Twenty arbitrary analytic functions without a bank or a solver.
    Their first three components have exact derivative I; the rest are zero.
    """
    import numpy as np
    cases=[];captures={};points={};difference_calls=[];sealed=[]
    point=np.array([.37,-.21,1e-11]);f0=np.r_[point,np.zeros(22)]
    coefficients=[1.,0.,0.,0.]
    for i in range(20):
        jac=np.vstack([np.eye(3),np.zeros((22,3))])
        if mismatch_last and i==19:jac[0,0]=2.
        cases.append(dict(cell_id='off-selection-'+str(i),group_index=0,delta_pixels=[.25,-.5],
            baseline={'coefficients':coefficients.copy()},
            original_result=dict(initial_nuisance=point.tolist(),Q_fixed_nuisance=float(f0@f0),
                Q_initial_projection=float(f0@f0),Q_final=float(f0@f0),final_coefficients=coefficients.copy(),
                linear_active_bounds=[0,0,0,0],valid_pixel_count=25),
            fields={'x':point.tolist(),'fun':f0.tolist(),'jac':jac.tolist(),'cost':float(f0@f0)/2.}))

    def capture(engine,context,case):
        row={'residual_calls':0};latest={'coefficients':np.array(coefficients),'linear_active':np.zeros(4,dtype=int)}
        calls=[]

        def residual(theta):
            row['residual_calls']+=1;calls.append(np.array(theta,dtype=float).copy())
            value=np.r_[np.asarray(theta,dtype=float),np.zeros(22)]
            if nondeterministic and case['cell_id']==cases[0]['cell_id'] and row['residual_calls']==3:
                value[0]=np.nextafter(value[0],np.inf)
            return value

        # S16's initial vector is evaluated then discarded, never reconstructed.
        residual(point)
        preparation=dict(label='preparation_initial',point=point.tolist(),Q=float(f0@f0),coefficients=coefficients.copy(),
            linear_active_bounds=[0,0,0,0],residual_call_index=1,residual_vector=None,
            residual_vector_retained=False,reason=driver.INITIAL_VECTOR_REASON)
        cap=dict(residual=residual,row=row,latest=latest,initial=point.tolist(),preparation=preparation,
            bounds=(np.array([math.log(.5),math.log(.5),-.8]),np.array([math.log(4.),math.log(4.),.8])),
            np=np,evaluations=[preparation],fixed_prf_evaluations=1,trf_calls=0,closure_source_sha256=driver.S16_SHA)
        row.update(Q_fixed_nuisance=float(f0@f0),Q_initial_projection=float(f0@f0),valid_pixel_count=25)
        captures[case['cell_id']]=cap;points[case['cell_id']]=calls
        return cap

    original=driver._difference

    def difference(*args,**kwargs):
        relative=kwargs.get('relative',False)
        if not relative:
            assert len([v for v in difference_calls if v])==20 and sealed
        difference_calls.append(relative)
        return original(*args,**kwargs)

    def seal(*args,**kwargs):
        assert difference_calls==[True]*20
        assert all(cap['row']['residual_calls']==9 for cap in captures.values())
        assert sum(len(v) for v in points.values())==180
        sealed.append((args,kwargs))

    monkeypatch.setattr(driver,'_capture_residual',capture)
    monkeypatch.setattr(driver,'_difference',difference)
    return SimpleNamespace(cases=cases,captures=captures,points=points,differences=difference_calls,
                           sealed=sealed,seal=seal,context_for=lambda c:object())


def test_twentieth_relative_mismatch_blocks_all_eighty_absolute_jacobians(driver,monkeypatch):
    fixture=_unit_audit(driver,monkeypatch,mismatch_last=True)
    with pytest.raises(driver._AuditError) as caught:
        driver._run_audit(SimpleNamespace(),fixture.cases,fixture.context_for,seal_relative=fixture.seal)
    error=caught.value
    assert fixture.differences==[True]*20 and fixture.sealed==[]
    assert error.relative_gate_passed is False
    assert len(error.blocked_absolute_jacobians)==80 and error.absolute_cases==[]
    assert all(row.get('reason') for row in error.blocked_absolute_jacobians)
    assert len(error.unprocessed_evaluations)==480
    assert sum(len(v) for v in fixture.points.values())==180
    done={(row['cell_id'],row['label']) for row in error.evaluations}
    pending={(row['cell_id'],row['label']) for row in error.unprocessed_evaluations}
    assert len(done)==180 and len(pending)==480 and not done.intersection(pending)
    assert all(row['reason'] for row in error.unprocessed_evaluations)
    assert len({(row['cell_id'],row['step']) for row in error.blocked_absolute_jacobians})==80


def test_all_twenty_relative_gates_are_sealed_before_eighty_absolute_matrices(driver,monkeypatch):
    fixture=_unit_audit(driver,monkeypatch)
    result=driver._run_audit(SimpleNamespace(),fixture.cases,fixture.context_for,seal_relative=fixture.seal)
    assert result['relative_gate_passed'] is True
    assert len(result['relative_cases'])==len(result['absolute_cases'])==20
    assert len(fixture.sealed)==1 and fixture.differences==[True]*20+[False]*80
    assert all(len(cap['row'])>0 and cap['row']['residual_calls']==33 for cap in fixture.captures.values())
    assert sum(len(v) for v in fixture.points.values())==660
    assert all(len(case['jacobians'])==4 for case in result['absolute_cases'])
    assert result['counts']['residual_evaluations']==result['counts']['linear_solves']==660
    assert result['counts']['total_prf_evaluations']==680 and result['counts']['trf_calls']==0
    assert len(result['evaluations'])==660
    initial=[row for row in result['evaluations'] if row['label']=='preparation_initial']
    retained=[row for row in result['evaluations'] if row['label']!='preparation_initial']
    assert len(initial)==20 and len(retained)==640
    assert all(row['residual_vector'] is None and row['reason'] for row in initial)
    assert all(row['residual_vector_retained'] is True and len(row['residual_vector'])==25 for row in retained)


def test_one_bit_base_difference_blocks_derivatives_even_when_engineering_tolerance_would_pass(driver,monkeypatch):
    fixture=_unit_audit(driver,monkeypatch,nondeterministic=True)
    with pytest.raises(driver._AuditError) as caught:
        driver._run_audit(SimpleNamespace(),fixture.cases,fixture.context_for,seal_relative=fixture.seal)
    assert fixture.differences==[] and fixture.sealed==[]
    assert caught.value.relative_gate_passed is False
    assert len(caught.value.blocked_absolute_jacobians)==80
    assert all(cap['row']['residual_calls']==3 for cap in fixture.captures.values())
    assert len(caught.value.evaluations)==3 and len(caught.value.unprocessed_evaluations)==657


def _base_gate_fixture():
    first=dict(residual_vector=[0.,0.,0.],coefficients=[1.,0.,0.,0.],linear_active_bounds=[0,0,0,0],Q=0.)
    case=dict(fields={'fun':[0.,0.,0.],'cost':0.},
              original_result={'Q_final':0.,'final_coefficients':[1.,0.,0.,0.],'linear_active_bounds':[0,0,0,0]})
    return first,copy.deepcopy(first),case


def test_base_engineering_gate_includes_the_prescribed_boundary_without_zero_imputation(driver):
    first,second,case=_base_gate_fixture()
    case['fields']['fun'][0]=1e-10
    case['fields']['cost']=5e-11
    case['original_result']['Q_final']=1e-10
    case['original_result']['final_coefficients'][1]=1e-10
    checks=driver._base_checks(first,second,case)
    assert all(checks.values())


@pytest.mark.parametrize('fault',['fun','cost','coefficients','missing_fun','nonfinite_fun'])
def test_bad_recorded_base_data_blocks_the_gate_instead_of_becoming_zero(driver,fault):
    first,second,case=_base_gate_fixture()
    if fault=='fun':case['fields']['fun'][0]=1.0001e-10
    elif fault=='cost':case['fields']['cost']=5.001e-11
    elif fault=='coefficients':case['original_result']['final_coefficients'][1]=1.0001e-10
    elif fault=='missing_fun':case['fields']['fun']=None
    else:case['fields']['fun'][0]=float('nan')
    with pytest.raises(ValueError):driver._base_checks(first,second,case)


@pytest.mark.parametrize('field',['residual_vector','coefficients','linear_active_bounds'])
def test_base_repetition_requires_bits_and_exact_bound_types(driver,field):
    import numpy as np
    first,second,case=_base_gate_fixture()
    if field=='linear_active_bounds':second[field][0]=0.
    else:second[field][0]=float(np.nextafter(second[field][0],np.inf))
    with pytest.raises(ValueError):driver._base_checks(first,second,case)


def _declared_history(driver,workspace,monkeypatch):
    """FR : Réutiliser seulement le constructeur JSON de tests S17, jamais ses essais.
    EN: Reuse only the S17 JSON test builder, never its test executions.
    It creates fresh declared receipts and no pixels or OptimizeResult object.
    """
    s17=driver._s17()
    previous=_load(ROOT/'tests/test_stellar_nuisance_stops.py','_declared_s17_')
    fixture=previous._declared_history(s17,workspace,monkeypatch)
    fixture.profile['s16_sha256']=driver.S16_SHA
    plan,path=previous._prepare_declared(s17,fixture)
    cases=[]
    for reference in plan['cases']:
        case=copy.deepcopy(reference);result=case['original_result']
        values,_,_=previous._diagnostic_fixture()
        values['x']=result['initial_nuisance'].copy()
        values['cost']=result['Q_final']/2.
        values['fun']=[math.sqrt(result['Q_final'])]+[0.]*24
        diagnostic=dict(complete=True,status='complete',fields=values,
                        checks=s17._validate_diagnostics(values,result,case['baseline']))
        case.update(replay_result=copy.deepcopy(result),matched_original=True,diagnostic=diagnostic)
        cases.append(case)
    trace=dict(schema='gar-stellar-nuisance-stop-trace-1',complete=True,products_valid=True,exit_code=0,
        source_profile_before=fixture.profile,source_profile_after=fixture.profile,
        plan_sha256=_sha(path),source_references=copy.deepcopy(plan['source_references']),
        source_json_pins=copy.deepcopy(plan['source_json_pins']),cell_ids=list(s17.CELL_IDS),cases=cases,
        counts=dict(cells=20,matched=20,diagnostics=20,nuisance_fits=20,images=3,free_centre_fits=0,
            extra_model_evaluations=0,extra_residual_evaluations=0,extra_jacobian_evaluations=0,extra_gradient_evaluations=0),
        equivalence_gate_passed=True,diagnostics_released=True,diagnostics_complete=True,sources_unchanged=True,
        inputs_unchanged=True,relay_forwarded_unchanged=True,parent_application_unchanged=True,
        truth_opened=False,truth_hashed=False,best_cell_selected=False,historical_decisions_changed=False,
        new_covariance_computed=False,real_images_authorized=False,old_receipts_requalified=False,blind_study=False,
        physical_cause_inferred=False,global_minimum_verified=False,numerical_environment={'declared_test_only':True})
    trace_path=fixture.root/'declared-s17-trace.json';_save(trace_path,trace)
    return SimpleNamespace(previous=previous,s17=s17,fixture=fixture,plan=plan,plan_path=path,
                           trace=trace,trace_path=trace_path,root=fixture.root)


def _prepare_history(driver,history,name='derivative-plan'):
    out=history.root/name
    plan=driver.prepare(history.plan_path,expected_plan_sha=_sha(history.plan_path),trace_path=history.trace_path,
                        expected_trace_sha=_sha(history.trace_path),output=out)
    return plan,out/'plan.json'


def test_prepare_pins_exact_received_points_fun_jacobian_and_three_descriptors_without_pixels(driver,workspace,monkeypatch):
    history=_declared_history(driver,workspace,monkeypatch)
    plan,path=_prepare_history(driver,history)
    assert plan['complete'] is plan['products_valid'] is True
    assert plan['counts']==dict(cases=20,images=3,planned_residual_evaluations=660,
        planned_fixed_prf_evaluations=20,planned_total_prf_evaluations=680,planned_trf_calls=0)
    assert plan['images']==history.plan['images']
    assert plan['absolute_steps']==[1e-8,1e-6,1e-4,1e-3] and plan['relative_step']==1e-4
    assert [case['fields'] for case in plan['cases']]==[case['diagnostic']['fields'] for case in history.trace['cases']]
    assert all(plan[key] is False for key in ['pixels_read','truth_opened','truth_hashed','best_step_selected'])
    assert driver._load_plan(path,_sha(path))[0]==plan


@pytest.mark.parametrize('fault',['plan_digest','source_pins','new_coefficients','missing_fun','profile'])
def test_incoherent_trace_or_provenance_is_rejected_before_pixels(driver,workspace,monkeypatch,fault):
    history=_declared_history(driver,workspace,monkeypatch)
    if fault=='plan_digest':history.trace['plan_sha256']='0'*64
    elif fault=='source_pins':history.trace['source_json_pins'][0]['sha256']='0'*64
    elif fault=='new_coefficients':
        for key in ('original_result','replay_result'):
            history.trace['cases'][0][key]['final_coefficients'][1]+=1.
    elif fault=='missing_fun':history.trace['cases'][0]['diagnostic']['fields']['fun']=None
    elif fault=='profile':history.trace['source_profile_after']={'different':True}
    _save(history.trace_path,history.trace)
    with pytest.raises(ValueError):_prepare_history(driver,history)
    assert not (history.root/'derivative-plan').exists()


def test_resealed_plan_cannot_replace_a_fixed_point(driver,workspace,monkeypatch):
    history=_declared_history(driver,workspace,monkeypatch)
    plan,path=_prepare_history(driver,history)
    plan['cases'][-1]['fields']['x'][2]+=.001
    _save(path,plan)
    with pytest.raises(ValueError):driver._load_plan(path,_sha(path))


def test_late_source_change_invalidates_the_new_plan_and_preserves_failure(driver,workspace,monkeypatch):
    history=_declared_history(driver,workspace,monkeypatch)
    parent=history.s17._s16()._h14()._parent()
    write=parent._write;profile=driver._profile;changed=[False]

    def hooked(path,*args,**kwargs):
        answer=write(path,*args,**kwargs)
        if Path(path).name=='plan.json':changed[0]=True
        return answer

    monkeypatch.setattr(parent,'_write',hooked)
    monkeypatch.setattr(driver,'_profile',lambda:{'changed':True} if changed[0] else profile())
    with pytest.raises(ValueError):_prepare_history(driver,history)
    output=history.root/'derivative-plan'
    document=json.loads((output/'plan.json').read_text())
    assert document['complete'] is document['products_valid'] is False and document['exit_code']==2
    assert (output/'failure.json').exists()


def test_changed_s17_source_pin_stops_before_execution_or_numerical_import(driver,workspace,monkeypatch):
    source=workspace/'local'/'unverified-s17.py'
    source.write_text("raise AssertionError('Unverified source must not execute')\n",encoding='utf-8')
    monkeypatch.setattr(driver,'S17_PATH',str(source))
    monkeypatch.setattr(driver,'S17_SHA','0'*64)
    monkeypatch.setattr(driver,'_S17',None)
    with pytest.raises(ValueError,match='S17'):driver._s17()
    assert driver._S17 is None


def test_all_ten_column_pairs_remain_descriptive_with_constraints_and_refusals(driver):
    matrices=[[[3.,0.,0.],[4.,1.,0.]],[[6.,0.,0.],[8.,2.,0.]],
              [[0.,0.,0.],[0.,0.,0.]],[[3.,1.,0.],[4.,1.,1.]],[[3.,0.,0.],[4.,1.,0.]]]
    descriptors=[dict(status='computed',jacobian=matrix,constraint_regime_changed=(i==1))
                 for i,matrix in enumerate(matrices)]
    relative={'relative':descriptors[0]};absolute={'jacobians':descriptors[1:]}
    before=copy.deepcopy((relative,absolute))
    comparisons=driver._comparisons(relative,absolute)
    assert len(comparisons)==len({(r['left'],r['right'],r['column']) for r in comparisons})==30
    assert len({(r['left'],r['right']) for r in comparisons if r['left'].startswith('absolute_')})==6
    assert len({(r['left'],r['right']) for r in comparisons if r['left'].startswith('relative_')})==4
    names=['relative_1e-4']+['absolute_'+format(h,'.12g') for h in driver.ABSOLUTE_STEPS]
    for row in comparisons:
        a=matrices[names.index(row['left'])];b=matrices[names.index(row['right'])];c=row['column']
        numerator=math.sqrt(sum((x[c]-y[c])**2 for x,y in zip(a,b)))
        denominator=max(1.,math.sqrt(sum(x[c]**2 for x in a)),math.sqrt(sum(y[c]**2 for y in b)))
        assert row['normalized_column_difference']==pytest.approx(numerator/denominator,rel=1e-14,abs=1e-14)
        assert row['status']=='descriptive' and 'best' not in row and 'stable' not in row
    assert sum(row['smooth_derivative_interpretation']=='indecisive_constraint_change' for row in comparisons)==12
    assert (relative,absolute)==before
    absolute['jacobians'][0]=dict(status='not_executable',jacobian=None,constraint_regime_changed=None)
    refused=driver._comparisons(relative,absolute)
    assert len(refused)==30 and sum(row['status']=='not_comparable' for row in refused)==12
    assert all(row['normalized_column_difference'] is None for row in refused if row['status']=='not_comparable')


def test_only_the_prescribed_initial_vector_absence_is_valid_without_zero_substitution(driver):
    point=[.37,-.21,1e-11]
    initial=dict(label='preparation_initial',point=point,Q=0.,coefficients=[1.,0.,0.,0.],
        linear_active_bounds=[0,0,0,0],residual_call_index=1,residual_vector=None,
        residual_vector_retained=False,reason=driver.INITIAL_VECTOR_REASON)
    driver._validate_evaluation(initial,size=25,point=point,initial=True)
    invented=copy.deepcopy(initial);invented['residual_vector']=[0.]*25
    with pytest.raises(ValueError):driver._validate_evaluation(invented,size=25,point=point,initial=True)
    missing=copy.deepcopy(initial)
    missing.update(label='base_a',residual_call_index=2,residual_vector_retained=True)
    with pytest.raises(ValueError):driver._validate_evaluation(missing,size=25,point=point)
