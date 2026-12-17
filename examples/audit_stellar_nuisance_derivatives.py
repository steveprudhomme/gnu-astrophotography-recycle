# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Auditer les différences finies aux vingt points fictifs gelés, sans TRF.
EN: Audit finite differences at twenty frozen synthetic points without TRF.

Capture the original S16 residual closure, never a parallel implementation.
Twenty repeated bases and relative Jacobians must reproduce S17 before any
absolute stencil. No real image, truth, new covariance, best step or admission.
The initial preparation vector was not retained by S16; its absence stays explicit.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import importlib.metadata
import importlib.util
import itertools
import json
import math
from pathlib import Path
import struct
import sys
import time
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
S17_PATH='examples/trace_stellar_nuisance_stops.py'
S17_SHA='5c3fd7bd2847dfbbac51d9a96322f7c355dbf59574476590c72ceeead44e76ae'
S16_SHA='610b0e47142512d15c3dc0066f5ab71433691d9e4f5327dc4a98bd45fffe4e37'
ABSOLUTE_STEPS=(1e-8,1e-6,1e-4,1e-3)
RELATIVE_STEP=1e-4
INITIAL_VECTOR_REASON='initial_vector_not_retained_by_frozen_source'
_S17=None


def _s17():
    """FR : Charger les octets épinglés, sans importer de moteur numérique.
    EN: Load pinned bytes without importing a numerical engine.
    """
    global _S17
    if _S17 is None:
        path=ROOT/S17_PATH
        for ancestor in (path,*path.parents):
            if ancestor.is_symlink() or getattr(ancestor,'is_junction',lambda:False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=S17_SHA:
            raise ValueError('Source S17 différente. / Frozen S17 source differs.')
        spec=importlib.util.spec_from_file_location('_gar_derivative_s17',path)
        module=importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__)
        _S17=module
    return _S17


def _numdiff_path():
    distribution=importlib.metadata.distribution('scipy')
    if distribution.version!='1.18.1':
        raise ValueError('SciPy 1.18.1 requis. / SciPy 1.18.1 required.')
    return Path(distribution.locate_file('scipy/optimize/_numdiff.py')).absolute()


def _profile():
    s17=_s17()
    parent=s17._s16()._h14()._parent()
    historical=s17._profile()
    if parent._sha(ROOT/S17_PATH)!=S17_SHA or historical['s16_sha256']!=S16_SHA:
        raise ValueError('Filiation des fermetures différente. / Residual-closure provenance differs.')
    return dict(schema='gar-nuisance-derivative-source-profile-1',s17_profile=historical,
        s17_sha256=S17_SHA,s16_sha256=S16_SHA,tool_sha256=parent._sha(Path(__file__)),
        numdiff_sha256=parent._sha(_numdiff_path()))


def _numeric():
    """FR : Imports réservés à audit/tests ; prepare/summarize restent standards.
    EN: Imports belong to audit/tests only; prepare/summarize remain standard-only.
    """
    import numpy as np
    import scipy.optimize._numdiff as numdiff
    parent=_s17()._s16()._h14()._parent()
    actual=Path(numdiff.__file__).absolute()
    if actual!=_numdiff_path():
        raise ValueError('Module numdiff hors installation. / numdiff from another installation.')
    parent._check_links(actual)
    return SimpleNamespace(np=np,approx_derivative=numdiff.approx_derivative)


class _CaptureStop(Exception):
    """FR : Sortir avant TRF ; cette classe n'est pas interceptée par S16.
    EN: Exit before TRF; this class is not intercepted by S16.
    No fake solver result or converged case is constructed.
    """
    def __init__(self,residual,initial,args,options):
        super().__init__('Original residual captured before TRF')
        self.residual=residual
        self.initial=initial
        self.args=args
        self.options=options


def _capture_residual(engine,context,case):
    """FR : Capturer la fermeture originale et lire son état, sans le modifier.
    EN: Capture the original closure and read, never modify, its local state.
    S16 already performed one fixed PRF and one projected initial residual.
    """
    s17,s16=_s17(),_s17()._s16()
    copied=SimpleNamespace(**engine.__dict__)
    calls=[]
    def intercept(residual,initial,*args,**options):
        calls.append(True)
        raise _CaptureStop(residual,initial,args,options)
    copied.least_squares=intercept
    try:
        returned=s16._fit_profile_cell(copied,context,case['baseline'],case['delta_pixels'],group=case['group_index'])
    except _CaptureStop as captured:
        stop=captured
    else:
        raise ValueError('Interception non atteinte / Interception not reached: '+str(returned.get('reason')))
    function=stop.residual
    expected_locals={'data','engine','guide','latest','light_at','median','noise','np','row','x','y'}
    if (len(calls)!=1 or not callable(function) or getattr(function,'__globals__',None) is not s16.__dict__
            or function.__code__.co_name!='residual' or function.__code__.co_filename!=str(ROOT/'examples/profile_stellar_centre_information.py')
            or set(function.__code__.co_freevars)!=expected_locals or function.__closure__ is None):
        raise ValueError('Fermeture inattendue. / Unexpected residual closure.')
    local={name:cell.cell_contents for name,cell in zip(function.__code__.co_freevars,function.__closure__)}
    if local['engine'] is not copied or local['np'] is not engine.np or not isinstance(local['row'],dict) or not isinstance(local['latest'],dict):
        raise ValueError('État de fermeture inattendu. / Unexpected residual-closure state.')
    row,latest=local['row'],local['latest']
    original=case['original_result']
    compare_fields=('delta_pixels','held_centre_native_pixels','initial_nuisance','baseline_coefficients',
        'Q_fixed_nuisance','Q_initial_projection','valid_pixel_count','historical_degrees_of_freedom',
        'nuisance_parameter_count','fixed_centre_parameter_count','centre_on_original_bound','quadratic')
    if any(not s17._equivalent_strict(row.get(name),original.get(name)) for name in compare_fields):
        raise ValueError('Préparation différente de S16. / Preparation differs from S16.')
    options={name:s17._serial(value) for name,value in stop.options.items()}
    expected_options=dict(bounds=[[math.log(.5),math.log(.5),-.8],[math.log(4.),math.log(4.),.8]],
        method='trf',jac='3-point',diff_step=1e-4,x_scale='jac',loss='linear',ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    initial=s17._serial(stop.initial)
    if (stop.args or not s17._equivalent_strict(options,expected_options)
            or not s17._equivalent_strict(initial,original['initial_nuisance']) or row.get('residual_calls')!=1):
        raise ValueError('Arguments de solveur modifiés. / Original solver arguments differ.')
    preparation=dict(label='preparation_initial',point=initial,Q=row['Q_initial_projection'],
        coefficients=s17._serial(latest['coefficients']),linear_active_bounds=s17._serial(latest['linear_active']),
        residual_call_index=1,residual_vector=None,residual_vector_retained=False,
        reason=INITIAL_VECTOR_REASON)
    return dict(residual=function,row=row,latest=latest,initial=initial,options=options,
        bounds=stop.options['bounds'],np=engine.np,preparation=preparation,evaluations=[preparation],
        fixed_prf_evaluations=1,trf_calls=0,closure_source_sha256=S16_SHA)


def _float64_bits(values):
    return struct.pack('!'+str(len(values))+'d',*values)


def _evaluate(capture,point,label):
    """FR : Un seul appel original ; conserver son vecteur et la projection.
    EN: Make exactly one original call; retain its vector and linear projection.
    """
    np=capture.get('np')
    if np is None:
        np=_numeric().np
    point=np.asarray(point,dtype=np.float64)
    if point.shape!=(3,) or not np.isfinite(point).all():
        raise ValueError('Point de nuisance invalide. / Invalid nuisance point.')
    previous=capture['row']['residual_calls']
    vector=np.asarray(capture['residual'](point))
    coefficients=np.asarray(capture['latest']['coefficients'])
    flags=_s17()._serial(capture['latest']['linear_active'])
    if (vector.dtype!=np.dtype('float64') or vector.ndim!=1 or not np.isfinite(vector).all()
            or coefficients.dtype!=np.dtype('float64') or coefficients.shape!=(4,) or not np.isfinite(coefficients).all()
            or not isinstance(flags,list) or len(flags)!=4
            or any(type(v) not in (int,float) or not math.isfinite(v) or v not in (-1,0,1) for v in flags)
            or capture['row']['residual_calls']!=previous+1):
        raise ValueError('Résidu ou projection invalide. / Invalid residual or projection.')
    record=dict(label=label,point=point.tolist(),residual_vector=vector.tolist(),residual_vector_retained=True,
        residual_dtype='float64',coefficients=coefficients.tolist(),coefficients_dtype='float64',
        linear_active_bounds=flags,Q=float(vector@vector),residual_call_index=previous+1,
        residual_float64_sha256=hashlib.sha256(_float64_bits(vector.tolist())).hexdigest(),
        coefficient_float64_sha256=hashlib.sha256(_float64_bits(coefficients.tolist())).hexdigest())
    if not math.isfinite(record['Q']):
        raise ValueError('Coût non fini. / Nonfinite cost.')
    capture.setdefault('evaluations',[]).append(record)
    return record


def _difference(capture,x,f0, *, relative=False,absolute_step=None):
    """FR : Appeler le numdiff épinglé avec f0 fourni, jamais une base implicite.
    EN: Call pinned numdiff with supplied f0, never an implicit base evaluation.
    Absolute stencils must remain central and inside all original bounds.
    """
    numeric=_numeric()
    np=numeric.np
    x=np.asarray(x,dtype=np.float64)
    if (x.shape!=(3,) or not np.isfinite(x).all() or f0 is None):
        raise ValueError('Point et f0 finis requis. / Finite point and supplied f0 required.')
    base=np.asarray(f0)
    if base.dtype!=np.dtype('float64') or base.ndim!=1 or not np.isfinite(base).all():
        raise ValueError('f0 float64 fini requis. / Finite float64 f0 required.')
    lower,upper=(np.asarray(values,dtype=np.float64) for values in capture['bounds'])
    if lower.shape!=(3,) or upper.shape!=(3,) or np.any(x<lower) or np.any(x>upper):
        raise ValueError('Bornes originales invalides. / Invalid original bounds.')
    if relative:
        if absolute_step is not None:
            raise ValueError('Un seul type de pas requis. / Exactly one step type required.')
        kind,step='relative',RELATIVE_STEP
    else:
        if type(absolute_step) not in (int,float) or not math.isfinite(absolute_step) or absolute_step not in ABSOLUTE_STEPS:
            raise ValueError('Pas absolu non prévu. / Unregistered absolute step.')
        kind,step='absolute',float(absolute_step)
        if np.any(x-step<lower) or np.any(x+step>upper) or np.any(x-step==x) or np.any(x+step==x):
            return dict(status='not_executable',reason='absolute_central_stencil_outside_bounds_or_unrepresentable',
                kind=kind,step=step,jacobian=None,evaluations=[],stencils=[],residual_evaluations=0,
                constraint_regime_changed=None)
    records=[]
    reference_flags=_s17()._serial(copy.deepcopy(capture.get('base_linear_active_bounds',capture['latest']['linear_active'])))
    def observed(point):
        index=len(records)
        label=kind+'/'+format(step,'.12g')+'/p'+str(index//2)+'/'+('a' if index%2==0 else 'b')
        record=_evaluate(capture,point,label)
        records.append(record)
        return np.asarray(record['residual_vector'],dtype=np.float64)
    options=dict(method='3-point',f0=base,bounds=(lower,upper))
    if relative:
        options['rel_step']=RELATIVE_STEP
    else:
        options['abs_step']=step
    jacobian=numeric.approx_derivative(observed,x,**options)
    if (len(records)!=6 or not isinstance(jacobian,np.ndarray) or jacobian.shape!=(len(base),3)
            or not np.isfinite(jacobian).all()):
        raise ValueError('Six appels par Jacobien requis. / Six calls per Jacobian required.')
    stencils=[]
    for column in range(3):
        first,second=records[2*column],records[2*column+1]
        if any(first['point'][j]!=x[j] or second['point'][j]!=x[j] for j in range(3) if j!=column):
            raise ValueError('Plusieurs composantes perturbées. / More than one component perturbed.')
        left,right=first['point'][column]-x[column],second['point'][column]-x[column]
        one_sided=left*right>0
        if not relative and one_sided:
            raise ValueError('Pas absolu devenu unilatéral. / Absolute stencil became one-sided.')
        denominator=second['point'][column]-x[column] if one_sided else second['point'][column]-first['point'][column]
        if denominator==0 or not math.isfinite(denominator):
            raise ValueError('Séparation de stencil nulle. / Zero stencil separation.')
        stencils.append(dict(column=column,scheme='one_sided' if one_sided else 'central',
            first_point=first['point'],second_point=second['point'],first_displacement=float(left),
            second_displacement=float(right),actual_denominator=float(denominator)))
    changed=any(row['linear_active_bounds']!=reference_flags for row in records)
    return dict(status='computed',reason=None,kind=kind,step=step,jacobian=jacobian.tolist(),
        evaluations=records,stencils=stencils,residual_evaluations=6,constraint_regime_changed=changed,
        reference_linear_active_bounds=reference_flags)


class _AuditError(ValueError):
    """FR : Conserver les évaluations et tous les contrastes bloqués.
    EN: Retain evaluations and every blocked contrast without substituting values.
    """
    def __init__(self,message, *, relative_cases,absolute_cases,pending_cases,blocked_absolute_jacobians,
                 unprocessed_evaluations,relative_gate_passed,evaluations):
        super().__init__(message)
        self.relative_cases=relative_cases
        self.absolute_cases=absolute_cases
        self.pending_cases=pending_cases
        self.blocked_absolute_jacobians=blocked_absolute_jacobians
        self.unprocessed_evaluations=unprocessed_evaluations
        self.relative_gate_passed=relative_gate_passed
        self.evaluations=evaluations


def _planned_evaluations(cases):
    entries=[]
    for case in cases:
        labels=['preparation_initial','base_a','base_b']
        for kind,steps in (('relative',(RELATIVE_STEP,)),('absolute',ABSOLUTE_STEPS)):
            for step in steps:
                labels.extend(kind+'/'+format(step,'.12g')+'/p'+str(column)+'/'+side
                              for column in range(3) for side in ('a','b'))
        entries.extend(dict(cell_id=case['cell_id'],label=label) for label in labels)
    return entries


def _base_checks(first,second,case):
    s17=_s17()
    if (_float64_bits(first['residual_vector'])!=_float64_bits(second['residual_vector'])
            or _float64_bits(first['coefficients'])!=_float64_bits(second['coefficients'])
            or not s17._equivalent_strict(first['linear_active_bounds'],second['linear_active_bounds'])):
        raise ValueError('Bases répétées non identiques en binaire. / Repeated bases are not bitwise identical.')
    fields=case['fields']
    original=case['original_result']
    if (not s17._equivalent_strict(first['residual_vector'],fields['fun'])
            or not s17._equivalent_strict(first['Q'],original['Q_final'])
            or not s17._equivalent_strict(first['Q'],2.*fields['cost'])
            or not s17._equivalent_strict(first['coefficients'],original['final_coefficients'])
            or not s17._equivalent_strict(first['linear_active_bounds'],original['linear_active_bounds'])):
        raise ValueError('Base différente de S17. / Fixed-point base differs from S17.')
    return dict(bitwise_residual_repeat=True,bitwise_coefficient_repeat=True,bounds_repeat=True,
                recorded_fun_match=True,recorded_cost_match=True,recorded_coefficients_match=True,
                recorded_bounds_match=True)


def _run_audit(engine,cases,context_for, *, emit=None,after_each=None,seal_relative=None):
    """FR : Vingt portes relatives avant toute évaluation absolue.
    EN: Twenty relative gates precede every absolute evaluation.
    Closures stay in memory; capture and base calculations are never repeated.
    """
    if not isinstance(cases,list) or len(cases)!=20:
        raise ValueError('Vingt cas fixes requis. / Twenty fixed cases required.')
    captures=[]
    relatives=[]
    absolutes=[]
    gate=False
    refused=set()
    try:
        for case in cases:
            context=context_for(case)
            capture=_capture_residual(engine,context,case)
            captures.append(capture)
            record=dict(cell_id=case['cell_id'],preparation=copy.deepcopy(capture['preparation']),
                        base_a=None,base_b=None,relative=None,checks=None,relative_match=False)
            relatives.append(record)
            fixed=case['fields']['x']
            record['base_a']=_evaluate(capture,fixed,'base_a')
            record['base_b']=_evaluate(capture,fixed,'base_b')
            record['checks']=_base_checks(record['base_a'],record['base_b'],case)
            capture['base_linear_active_bounds']=copy.deepcopy(record['base_a']['linear_active_bounds'])
            relative=_difference(capture,fixed,record['base_a']['residual_vector'],relative=True)
            record['relative']=relative
            if not _s17()._equivalent_strict(relative['jacobian'],case['fields']['jac']):
                raise ValueError('Jacobien relatif différent. / Relative Jacobian differs from S17.')
            if capture['row']['residual_calls']!=9:
                raise ValueError('Neuf résidus avant porte requis. / Nine residuals required before the gate.')
            record['relative_match']=True
            if emit is not None:
                emit(dict(stage='relative',cell_id=case['cell_id'],data=record))
            if after_each is not None:
                after_each(case,context)
        relative_gate=dict(schema='gar-stellar-nuisance-relative-gate-1',relative_gate_passed=True,
            cases=copy.deepcopy(relatives),counts=dict(cases=20,relative_jacobians=20,
                residual_evaluations=180,linear_solves=180,fixed_prf_evaluations=20,total_prf_evaluations=200,
                trf_calls=0,initial_vectors_unavailable=20,retained_vectors=160),
            absolute_evaluations_started=False)
        if seal_relative is not None:
            seal_relative(relative_gate)
        gate=True
        for case,capture,relative in zip(cases,captures,relatives):
            record=dict(cell_id=case['cell_id'],jacobians=[])
            absolutes.append(record)
            for step in ABSOLUTE_STEPS:
                result=_difference(capture,case['fields']['x'],relative['base_a']['residual_vector'],absolute_step=step)
                record['jacobians'].append(result)
                if result['status']=='not_executable':
                    refused.update((case['cell_id'],'absolute/'+format(step,'.12g')+'/p'+str(column)+'/'+side)
                                   for column in range(3) for side in ('a','b'))
                if emit is not None:
                    emit(dict(stage='absolute',cell_id=case['cell_id'],data=result))
                if after_each is not None:
                    after_each(case,context_for(case))
        actual=sum(capture['row']['residual_calls'] for capture in captures)
        computed=sum(jac['status']=='computed' for item in absolutes for jac in item['jacobians'])
        if actual!=180+6*computed:
            raise ValueError('Compteurs globaux différents. / Global residual counts differ.')
        return dict(relative_cases=relatives,absolute_cases=absolutes,relative_gate_passed=True,
            counts=dict(cases=20,relative_jacobians=20,absolute_jacobians=80,
                computed_absolute_jacobians=computed,not_executable_absolute_jacobians=80-computed,
                residual_evaluations=actual,linear_solves=actual,fixed_prf_evaluations=20,
                total_prf_evaluations=actual+20,trf_calls=0,initial_vectors_unavailable=20,
                retained_vectors=actual-20),
            evaluations=[dict(cell_id=case['cell_id'],**copy.deepcopy(evaluation))
                         for case,capture in zip(cases,captures) for evaluation in capture['evaluations']])
    except Exception as exc:
        evaluations=[dict(cell_id=case['cell_id'],**copy.deepcopy(evaluation))
                     for case,capture in zip(cases,captures) for evaluation in capture.get('evaluations',[])]
        done={(record['cell_id'],record['label']) for record in evaluations}
        pending=[dict(**entry,reason='audit_interrupted: '+type(exc).__name__) for entry in _planned_evaluations(cases)
                 if (entry['cell_id'],entry['label']) not in done and (entry['cell_id'],entry['label']) not in refused]
        completed={record['cell_id'] for record in relatives if record['relative_match']}
        pending_cases=[dict(cell_id=case['cell_id'],reason='relative_gate_not_passed')
                       for case in cases if case['cell_id'] not in completed]
        blocked=[dict(cell_id=case['cell_id'],step=step,reason='relative_gate_not_passed')
                 for case in cases for step in ABSOLUTE_STEPS] if not gate else []
        raise _AuditError(type(exc).__name__+': '+str(exc),relative_cases=relatives,absolute_cases=absolutes,
            pending_cases=pending_cases,blocked_absolute_jacobians=blocked,
            unprocessed_evaluations=pending,relative_gate_passed=gate,evaluations=evaluations) from exc


def _flags():
    return dict(truth_opened=False,truth_hashed=False,best_step_selected=False,free_centre_fit=False,
        historical_decisions_changed=False,new_covariance_computed=False,real_images_authorized=False,
        old_receipts_requalified=False,blind_study=False,physical_cause_inferred=False,
        global_minimum_verified=False)


def _bundle(s17_plan, *, expected_plan_sha,trace_path,expected_trace_sha):
    """FR : Vérifier toute la filiation JSON avant les pixels.
    EN: Validate the full JSON lineage before any pixel access.
    """
    s17=_s17()
    s16=s17._s16()
    plan,path,profile=s17._load_plan(s17_plan,expected_plan_sha)
    trace,trace_file,trace_sha=s17._json_pin(trace_path,expected_trace_sha)
    s17._validate_trace(trace,profile)
    if (trace.get('plan_sha256')!=expected_plan_sha.lower()
            or not s17._equivalent_strict(trace['source_references'],plan['source_references'])
            or not s17._equivalent_strict(trace['source_json_pins'],plan['source_json_pins'])):
        raise ValueError('Trace sans filiation au plan. / Trace does not descend from the plan.')
    cases=[]
    for reference,observed in zip(plan['cases'],trace['cases']):
        if any(not s17._equivalent_strict(observed.get(key),value) for key,value in reference.items()):
            raise ValueError('Cas de trace différent du plan. / Trace case differs from its plan.')
        cases.append(dict(**copy.deepcopy(reference),fields=copy.deepcopy(observed['diagnostic']['fields'])))
    refs=dict(s17_plan=dict(path=s16._relative_path(path),sha256=expected_plan_sha.lower()),
        trace=dict(path=s16._relative_path(trace_file),sha256=trace_sha))
    pins=copy.deepcopy(plan['source_json_pins'])+list(copy.deepcopy(refs).values())
    return dict(source_references=refs,source_json_pins=pins,bank_path=plan['bank_path'],
        images=copy.deepcopy(plan['images']),cases=cases)


def prepare(s17_plan, *, expected_plan_sha,trace_path,expected_trace_sha,output):
    """FR : Épingler vingt points existants depuis les seuls JSON.
    EN: Pin twenty existing points using JSON only, never pixels or truth.
    """
    h14=_s17()._s16()._h14()
    parent=h14._parent()
    before=_profile()
    bundle=_bundle(s17_plan,expected_plan_sha=expected_plan_sha,trace_path=trace_path,
        expected_trace_sha=expected_trace_sha)
    result=dict(schema='gar-stellar-nuisance-derivative-plan-1',source_profile=before,**bundle,
        cell_ids=list(_s17().CELL_IDS),relative_step=RELATIVE_STEP,absolute_steps=list(ABSOLUTE_STEPS),
        known_exploratory_selection=True,pixels_read=False,counts=dict(cases=20,images=3,
        planned_residual_evaluations=660,planned_fixed_prf_evaluations=20,planned_total_prf_evaluations=680,
        planned_trf_calls=0),**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before:
                raise ValueError('Sources modifiées. / Sources changed.')
            _s17()._check_json_pins(result['source_json_pins'])
        h14._save_completed(out,'plan.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'plan.json',result,exc)
        h14._write_failure(out,exc)
        raise


def _load_plan(plan_path,expected_plan_sha):
    s17=_s17()
    s16=s17._s16()
    plan,path,digest=s17._json_pin(plan_path,expected_plan_sha)
    profile=_profile()
    if (plan.get('schema')!='gar-stellar-nuisance-derivative-plan-1'
            or any(plan.get(flag) is not True for flag in ('complete','products_valid','known_exploratory_selection'))
            or type(plan.get('exit_code')) is not int or plan['exit_code']!=0
            or plan.get('source_profile')!=profile or plan.get('cell_ids')!=list(s17.CELL_IDS)
            or plan.get('relative_step')!=RELATIVE_STEP or plan.get('absolute_steps')!=list(ABSOLUTE_STEPS)
            or plan.get('pixels_read') is not False or any(plan.get(key) is not value for key,value in _flags().items())):
        raise ValueError('Plan dérivé invalide. / Invalid derivative plan.')
    refs=plan['source_references']
    bundle=_bundle(s16._local(refs['s17_plan']['path'],json_only=True),expected_plan_sha=refs['s17_plan']['sha256'],
        trace_path=s16._local(refs['trace']['path'],json_only=True),expected_trace_sha=refs['trace']['sha256'])
    if any(not s17._equivalent_strict(plan.get(key),value) for key,value in bundle.items()):
        raise ValueError('Filiation dérivée différente. / Derivative lineage differs.')
    if plan.get('counts')!=dict(cases=20,images=3,planned_residual_evaluations=660,
            planned_fixed_prf_evaluations=20,planned_total_prf_evaluations=680,planned_trf_calls=0):
        raise ValueError('Budget dérivé différent. / Derivative budget differs.')
    return plan,path,profile


def audit(plan_path, *, expected_plan_sha,output):
    """FR : Capturer puis auditer ; aucune optimisation non linéaire.
    EN: Capture then audit; no nonlinear optimisation or alternate recipe.
    The relative gate is sealed while all twenty original closures remain alive.
    """
    s17=_s17()
    s16=s17._s16()
    h14=s16._h14()
    parent=h14._parent()
    plan,path,before=_load_plan(plan_path,expected_plan_sha)
    engine=h14._engines()
    application=h14._parent_snapshot(engine)
    objects={name:getattr(engine,name) for name in ('least_squares','lsq_linear','np','prf')}
    out=parent._new(output)
    cache={}
    result=None
    run=None
    gate=None
    sealed={}
    started=time.monotonic()
    try:
        def context_for(case):
            s16._budget(started)
            index=case['image_index']
            if index not in cache:
                images=[item for item in plan['images'] if item['image_index']==index]
                if len(images)!=1:
                    raise ValueError('Image ambiguë. / Ambiguous image.')
                descriptor=images[0]['descriptor']
                pixels=h14._read_image(s16._local(plan['bank_path']),descriptor)
                context=h14._context(engine,pixels,descriptor['guide'])
                cache[index]=dict(pixels=pixels,context=context,snapshot=h14._snapshot(context),
                    pixel_sha256=hashlib.sha256(pixels.tobytes()).hexdigest(),descriptor=descriptor)
            return cache[index]['context']
        def after_each(case,context):
            h14._check_parent(engine,application)
            if any(getattr(engine,name) is not value for name,value in objects.items()):
                raise ValueError('Global parent modifié. / Parent global changed.')
            if h14._snapshot(context)!=cache[case['image_index']]['snapshot']:
                raise ValueError('Contexte modifié. / Context changed.')
            s16._budget(started)
        def integrity():
            if _profile()!=before or parent._sha(path)!=expected_plan_sha.lower():
                raise ValueError('Source ou plan modifié. / Source or plan changed.')
            s17._check_json_pins(plan['source_json_pins'])
            for item in cache.values():
                if (h14._snapshot(item['context'])!=item['snapshot']
                        or hashlib.sha256(item['pixels'].tobytes()).hexdigest()!=item['pixel_sha256']):
                    raise ValueError('Pixels en mémoire modifiés. / In-memory pixels changed.')
                location=parent._safe_local(s16._local(plan['bank_path'])/item['descriptor']['path'])
                if parent._sha(location)!=item['descriptor']['sha256']:
                    raise ValueError('NPY choisi modifié. / Selected NPY changed.')
            h14._check_parent(engine,application)
            if any(getattr(engine,name) is not value for name,value in objects.items()):
                raise ValueError('Global parent modifié. / Parent global changed.')
            for filename,digest in sealed.items():
                if parent._sha(parent._safe_local(out/filename))!=digest:
                    raise ValueError('Porte scellée modifiée. / Sealed gate changed.')
        def seal_relative(payload):
            nonlocal gate
            gate=dict(**payload,source_profile_before=before,source_profile_after=before,
                plan_sha256=expected_plan_sha.lower(),sources_unchanged=True,inputs_unchanged=True,**_flags())
            h14._save_completed(out,'relative-gate.json',gate,integrity)
            digest=parent._sha(parent._safe_local(out/'relative-gate.json'))
            seal=dict(schema='gar-stellar-nuisance-relative-gate-seal-1',relative_gate_sha256=digest,
                plan_sha256=expected_plan_sha.lower(),absolute_evaluations_started=False)
            h14._save_completed(out,'relative-gate-seal.json',seal,integrity)
            sealed.update({'relative-gate.json':digest,
                'relative-gate-seal.json':parent._sha(parent._safe_local(out/'relative-gate-seal.json'))})
            integrity()
        with parent._safe_local(out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            def emit(record):
                stream.write(json.dumps(record,ensure_ascii=False,allow_nan=False)+'\n')
                stream.flush()
            run=_run_audit(engine,plan['cases'],context_for,emit=emit,after_each=after_each,seal_relative=seal_relative)
        if len(cache)!=3:
            raise ValueError('Trois contextes requis. / Three contexts required.')
        result=dict(schema='gar-stellar-nuisance-derivative-audit-1',source_profile_before=before,
            source_profile_after=before,plan_sha256=expected_plan_sha.lower(),source_references=plan['source_references'],
            source_json_pins=plan['source_json_pins'],cell_ids=plan['cell_ids'],cases=plan['cases'],
            relative_step=RELATIVE_STEP,absolute_steps=list(ABSOLUTE_STEPS),relative_gate_seals=sealed,
            sources_unchanged=True,inputs_unchanged=True,parent_application_unchanged=True,
            numerical_environment=h14._numeric_environment(),**run,**_flags())
        h14._save_completed(out,'audit.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'audit.json',result,exc)
        if isinstance(exc,_AuditError):
            details={key:getattr(exc,key) for key in ('relative_cases','absolute_cases','pending_cases',
                'blocked_absolute_jacobians','unprocessed_evaluations','relative_gate_passed','evaluations')}
        else:
            details=dict(relative_gate_passed=run is not None,partial_result=run,
                blocked_absolute_jacobians=[dict(cell_id=case['cell_id'],step=step,reason='audit_interrupted')
                    for case in plan['cases'] for step in ABSOLUTE_STEPS] if gate is None else [])
        h14._write_failure(out,exc,**details)
        raise


def _finite_vector(value,size):
    return (isinstance(value,list) and len(value)==size
        and all(type(item) in (int,float) and math.isfinite(item) for item in value))


def _validate_evaluation(record, *, size,point,initial=False):
    """FR : Contrôler le reçu sans rappeler le résidu ou suivre un chemin.
    EN: Check the receipt without calling the residual or following any path.
    """
    same=_s17()._equivalent_strict
    if (not isinstance(record,dict) or not _finite_vector(record.get('point'),3)
            or not same(record['point'],point) or not _finite_vector(record.get('coefficients'),4)
            or not _finite_vector(record.get('linear_active_bounds'),4)
            or any(flag not in (-1,0,1) for flag in record['linear_active_bounds'])
            or type(record.get('Q')) is not float or not math.isfinite(record['Q']) or record['Q']<0
            or type(record.get('residual_call_index')) is not int or record['residual_call_index']<1):
        raise ValueError('Évaluation conservée invalide. / Invalid retained evaluation.')
    if initial:
        if (record.get('label')!='preparation_initial' or record.get('residual_vector') is not None
                or record.get('residual_vector_retained') is not False
                or record.get('reason')!=INITIAL_VECTOR_REASON or record['residual_call_index']!=1):
            raise ValueError('Absence initiale non préservée. / Initial absence not preserved.')
        return
    if (not _finite_vector(record.get('residual_vector'),size) or record.get('residual_vector_retained') is not True
            or record.get('residual_dtype')!='float64' or record.get('coefficients_dtype')!='float64'
            or record.get('residual_float64_sha256')!=hashlib.sha256(_float64_bits(record['residual_vector'])).hexdigest()
            or record.get('coefficient_float64_sha256')!=hashlib.sha256(_float64_bits(record['coefficients'])).hexdigest()
            or not same(record['Q'],math.fsum(v*v for v in record['residual_vector']))):
        raise ValueError('Vecteur conservé invalide. / Invalid retained vector.')


def _validate_difference(jac,case,base, *, relative,step):
    x=case['fields']['x']
    lower=[math.log(.5),math.log(.5),-.8]
    upper=[math.log(4.),math.log(4.),.8]
    size=len(base['residual_vector'])
    if (not isinstance(jac,dict) or jac.get('kind')!=('relative' if relative else 'absolute')
            or type(jac.get('step')) is not float or jac['step']!=step):
        raise ValueError('Type de stencil invalide. / Invalid stencil type.')
    outside=any(x[j]-step<lower[j] or x[j]+step>upper[j] or x[j]-step==x[j] or x[j]+step==x[j] for j in range(3))
    if jac.get('status')=='not_executable':
        if (relative or not outside or jac.get('reason')!='absolute_central_stencil_outside_bounds_or_unrepresentable'
                or jac.get('jacobian') is not None or jac.get('evaluations')!=[] or jac.get('stencils')!=[]
                or jac.get('residual_evaluations')!=0 or jac.get('constraint_regime_changed') is not None):
            raise ValueError('Refus absolu invalide. / Invalid absolute refusal.')
        return
    if (jac.get('status')!='computed' or jac.get('reason') is not None or (not relative and outside)
            or not isinstance(jac.get('jacobian'),list) or len(jac['jacobian'])!=size
            or any(not _finite_vector(row,3) for row in jac['jacobian'])
            or not isinstance(jac.get('evaluations'),list) or len(jac['evaluations'])!=6
            or not isinstance(jac.get('stencils'),list) or len(jac['stencils'])!=3
            or type(jac.get('residual_evaluations')) is not int or jac['residual_evaluations']!=6
            or not _s17()._equivalent_strict(jac.get('reference_linear_active_bounds'),base['linear_active_bounds'])):
        raise ValueError('Jacobien conservé incomplet. / Incomplete retained Jacobian.')
    changed=False
    for column,stencil in enumerate(jac['stencils']):
        first,second=jac['evaluations'][column*2:column*2+2]
        for offset,record in enumerate((first,second)):
            point=record.get('point')
            if (not _finite_vector(point,3) or any(point[j]!=x[j] for j in range(3) if j!=column)
                    or any(point[j]<lower[j] or point[j]>upper[j] for j in range(3))
                    or record.get('label')!=jac['kind']+'/'+format(step,'.12g')+'/p'+str(column)+'/'+('a' if offset==0 else 'b')):
                raise ValueError('Point de stencil invalide. / Invalid stencil point.')
            _validate_evaluation(record,size=size,point=point)
            changed|=record['linear_active_bounds']!=base['linear_active_bounds']
        left=first['point'][column]-x[column]
        right=second['point'][column]-x[column]
        unilateral=left*right>0
        denominator=second['point'][column]-x[column] if unilateral else second['point'][column]-first['point'][column]
        expected=dict(column=column,scheme='one_sided' if unilateral else 'central',first_point=first['point'],
            second_point=second['point'],first_displacement=left,second_displacement=right,actual_denominator=denominator)
        if (denominator==0 or (not relative and (unilateral or first['point'][column]!=x[column]-step
                or second['point'][column]!=x[column]+step)) or not _s17()._equivalent_strict(stencil,expected)):
            raise ValueError('Séparation conservée invalide. / Invalid retained stencil separation.')
    if type(jac.get('constraint_regime_changed')) is not bool or jac['constraint_regime_changed']!=changed:
        raise ValueError('Changement de contrainte mal décrit. / Constraint change misreported.')


def _validate_audit(document,profile):
    """FR : Vérifier toutes les évaluations depuis le seul reçu final.
    EN: Validate every evaluation using only the final receipt, with no numerical imports.
    These metadata checks do not independently repeat the scientific calculation.
    """
    s17=_s17()
    if (not isinstance(document,dict) or document.get('schema')!='gar-stellar-nuisance-derivative-audit-1'
            or any(document.get(key) is not True for key in ('complete','products_valid','relative_gate_passed',
                'sources_unchanged','inputs_unchanged','parent_application_unchanged'))
            or type(document.get('exit_code')) is not int or document['exit_code']!=0
            or document.get('source_profile_before')!=profile or document.get('source_profile_after')!=profile
            or document.get('cell_ids')!=list(s17.CELL_IDS) or document.get('relative_step')!=RELATIVE_STEP
            or document.get('absolute_steps')!=list(ABSOLUTE_STEPS)
            or any(document.get(key) is not value for key,value in _flags().items())
            or any(not isinstance(document.get(key),list) or len(document[key])!=20
                   for key in ('cases','relative_cases','absolute_cases'))):
        raise ValueError('Audit incomplet ou différent. / Incomplete or changed audit.')
    evaluations=[]
    computed=0
    for case,relative,absolute,cell_id in zip(document['cases'],document['relative_cases'],document['absolute_cases'],s17.CELL_IDS):
        if (case.get('cell_id')!=cell_id or relative.get('cell_id')!=cell_id or absolute.get('cell_id')!=cell_id
                or relative.get('relative_match') is not True or not _finite_vector(case['fields'].get('x'),3)):
            raise ValueError('Ordre ou porte des cas invalide. / Invalid case order or gate.')
        original=case['original_result']
        fields=case['fields']
        s17._validate_diagnostics(fields,original,case['baseline'])
        preparation=relative['preparation']
        size=original['valid_pixel_count']
        _validate_evaluation(preparation,size=size,point=original['initial_nuisance'],initial=True)
        if not s17._equivalent_strict(preparation['Q'],original['Q_initial_projection']):
            raise ValueError('Préparation Q différente. / Preparation Q differs.')
        for name,index in (('base_a',2),('base_b',3)):
            _validate_evaluation(relative[name],size=size,point=fields['x'])
            if relative[name]['label']!=name or relative[name]['residual_call_index']!=index:
                raise ValueError('Compteur de base différent. / Base counter differs.')
        checks=_base_checks(relative['base_a'],relative['base_b'],case)
        if not s17._equivalent_strict(relative.get('checks'),checks):
            raise ValueError('Contrôles de base différents. / Base checks differ.')
        _validate_difference(relative['relative'],case,relative['base_a'],relative=True,step=RELATIVE_STEP)
        if not s17._equivalent_strict(relative['relative']['jacobian'],fields['jac']):
            raise ValueError('Jacobien relatif historique différent. / Historical relative Jacobian differs.')
        if not isinstance(absolute.get('jacobians'),list) or len(absolute['jacobians'])!=4:
            raise ValueError('Quatre contrastes requis. / Four contrasts required.')
        local=[preparation,relative['base_a'],relative['base_b'],*relative['relative']['evaluations']]
        for jac,step in zip(absolute['jacobians'],ABSOLUTE_STEPS):
            _validate_difference(jac,case,relative['base_a'],relative=False,step=step)
            computed+=jac['status']=='computed'
            local.extend(jac['evaluations'])
        if [item['residual_call_index'] for item in local]!=list(range(1,len(local)+1)):
            raise ValueError('Registre non continu. / Evaluation ledger is not contiguous.')
        evaluations.extend(dict(cell_id=cell_id,**copy.deepcopy(item)) for item in local)
    actual=180+computed*6
    expected=dict(cases=20,relative_jacobians=20,absolute_jacobians=80,computed_absolute_jacobians=computed,
        not_executable_absolute_jacobians=80-computed,residual_evaluations=actual,linear_solves=actual,
        fixed_prf_evaluations=20,total_prf_evaluations=actual+20,trf_calls=0,initial_vectors_unavailable=20,
        retained_vectors=actual-20)
    if (not s17._equivalent_strict(document.get('counts'),expected)
            or not s17._equivalent_strict(document.get('evaluations'),evaluations)):
        raise ValueError('Comptage ou registre différent. / Counts or ledger differ.')
    return document


def _column_difference(left,right,column):
    """FR : Distance descriptive normalisée, sans seuil de stabilité.
    EN: Descriptive normalized distance, without a stability threshold.
    """
    a=[row[column] for row in left]
    b=[row[column] for row in right]
    denominator=max(1.,math.hypot(*a),math.hypot(*b))
    # FR : Normaliser avant soustraction évite un débordement intermédiaire.
    # EN: Normalize before subtracting to avoid intermediate overflow.
    return math.hypot(*(x/denominator-y/denominator for x,y in zip(a,b)))


def _comparisons(relative,absolute):
    jacobians=[relative['relative'],*absolute['jacobians']]
    names=['relative_1e-4']+['absolute_'+format(step,'.12g') for step in ABSOLUTE_STEPS]
    pairs=list(itertools.combinations(range(1,5),2))+[(0,index) for index in range(1,5)]
    comparisons=[]
    for left,right in pairs:
        for column in range(3):
            a,b=jacobians[left],jacobians[right]
            available=a['status']=='computed' and b['status']=='computed'
            changed=available and (a['constraint_regime_changed'] or b['constraint_regime_changed'])
            comparisons.append(dict(left=names[left],right=names[right],column=column,
                normalized_column_difference=_column_difference(a['jacobian'],b['jacobian'],column) if available else None,
                status='descriptive' if available else 'not_comparable',
                smooth_derivative_interpretation='indecisive_constraint_change' if changed else
                    ('not_established' if available else 'not_executable'),constraint_regime_changed=changed if available else None))
    return comparisons


def _report(result):
    lines=['# Dérivées des nuisances / Nuisance derivatives','',
        'Vingt points fixes ; aucune optimisation non linéaire. / Twenty fixed points; no nonlinear optimisation.',
        'La porte globale a précédé tous les contrastes absolus. / The global gate preceded every absolute contrast.',
        'Les vingt vecteurs initiaux absents restent absents. / The twenty unavailable initial vectors remain unavailable.','',
        '| Cellule / Cell | Comparaisons / Comparisons | Contraintes changées / Constraint changes |',
        '|---|---:|---:|']
    for case in result['cases']:
        lines.append('| '+case['cell_id']+' | '+str(len(case['column_comparisons']))+' | '+
            str(sum(row['constraint_regime_changed'] is True for row in case['column_comparisons']))+' |')
    lines+=['','Les cinq Jacobiennes, tous les stencils et les 600 distances restent dans summary.json.',
        'The five Jacobians, all stencils and all 600 distances remain in summary.json.',
        'Aucun meilleur pas ni seuil binaire de stabilité. / No best step or binary stability threshold.',
        'Une contrainte différente rend la lecture lisse indécidable. / A constraint change makes smooth interpretation indecisive.',
        'Un accord ne prouve pas une dérivée exacte ; un désaccord ne sépare pas PRF, conversion, arithmétique et BVLS.',
        'Agreement does not prove an exact derivative; disagreement does not separate PRF, conversion, arithmetic and BVLS.',
        'Aucun gradient global, covariance, nouveau minimum, cause physique ou validation réelle.',
        'No global gradient, covariance, new minimum, physical cause or real-data validation.',
        'H2 réel reste différé ; aucun point adopté. / Real H2 remains deferred; no point adopted.']
    return '\n'.join(lines)


def _svg(result):
    height=130+25*len(result['cases'])
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="'+str(height)+'" viewBox="0 0 1040 '+str(height)+'" role="img" aria-labelledby="title desc">',
        '<title id="title">Dérivées aux points fixes / Fixed-point derivatives</title>',
        '<desc id="desc">Vingt cas, cinq Jacobiennes et trente comparaisons par cas. Aucun classement ou meilleur pas. / Twenty cases, five Jacobians and thirty comparisons per case. No ranking or best step.</desc>',
        '<rect width="1040" height="'+str(height)+'" fill="white"/><g font-family="sans-serif" font-size="16" fill="#17212b">',
        '<text x="20" y="30">20 points fixes / fixed points — 0 TRF — 600 comparaisons / comparisons</text>']
    for index,case in enumerate(result['cases']):
        comparable=sum(row['status']=='descriptive' for row in case['column_comparisons'])
        parts.append('<text x="20" y="'+str(65+index*25)+'">'+html.escape(case['cell_id'])+
            ' : '+str(comparable)+'/30 distances ; aucun meilleur pas / no best step</text>')
    parts+=['<text x="20" y="'+str(height-20)+'">Distances descriptives seulement / Descriptive distances only ; H2 réel différé / real H2 deferred</text></g></svg>']
    return '\n'.join(parts)


def summarize(audit_path, *, expected_audit_sha,output):
    """FR : Décrire le reçu seul ; aucun pixel, gradient ou moteur numérique.
    EN: Describe the receipt alone; no pixels, gradient or numerical engine.
    """
    h14=_s17()._s16()._h14()
    parent=h14._parent()
    before=_profile()
    document,path,digest=_s17()._json_pin(audit_path,expected_audit_sha)
    _validate_audit(document,before)
    cases=[]
    for reference,relative,absolute in zip(document['cases'],document['relative_cases'],document['absolute_cases']):
        cases.append(dict(cell_id=reference['cell_id'],role=reference['role'],point=reference['fields']['x'],
            relative=copy.deepcopy(relative),absolute=copy.deepcopy(absolute),column_comparisons=_comparisons(relative,absolute)))
    result=dict(schema='gar-stellar-nuisance-derivative-summary-1',source_profile_before=before,source_profile_after=before,
        audit_sha256=digest,counts=dict(**document['counts'],column_comparisons=600),cases=cases,
        relative_gate_passed=True,native_modules_imported_by_summarize=False,sources_unchanged=True,
        inputs_unchanged=True,**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before or parent._sha(path)!=digest:
                raise ValueError('Source ou audit modifié. / Source or audit changed.')
        parent._write(out/'report.md',_report(result))
        parent._write(out/'derivatives.svg',_svg(result))
        h14._save_completed(out,'summary.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'summary.json',result,exc)
        h14._write_failure(out,exc)
        raise


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('prepare',help='Préparer depuis JSON seuls / Prepare from JSON only')
    child.add_argument('s17_plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--trace',type=Path,required=True)
    child.add_argument('--expected-trace-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('audit')
    child.add_argument('plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('summarize')
    child.add_argument('audit',type=Path)
    child.add_argument('--expected-audit-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='prepare':
            prepare(args.s17_plan,expected_plan_sha=args.expected_plan_sha,trace_path=args.trace,
                expected_trace_sha=args.expected_trace_sha,output=args.output)
        elif args.command=='audit':
            audit(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        else:
            summarize(args.audit,expected_audit_sha=args.expected_audit_sha,output=args.output)
        return 0
    except (ValueError,OSError,TypeError,KeyError,RuntimeError,RecursionError,OverflowError) as exc:
        print('Audit interrompu / Derivative audit interrupted: '+str(exc),file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
