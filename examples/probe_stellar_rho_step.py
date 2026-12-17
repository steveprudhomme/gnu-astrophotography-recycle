# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Essayer un seul pas rho, après vingt témoins complets de l'adaptateur.
EN: Try one rho step only after twenty complete adapter controls.

Both variants start from original S16 baseline nuisances. Historical sources,
results, guides and admissions stay unchanged. Prepare/summarize use JSON and
the standard library; controls/intervene alone read three fictional NPY files.
"""
import argparse
from collections import Counter
import copy
import hashlib
import html
import importlib.util
import json
import math
from pathlib import Path
import sys
import time
from types import SimpleNamespace

ROOT=Path(__file__).resolve().parents[1]
S18_PATH='examples/audit_stellar_nuisance_derivatives.py'
S18_SHA='e848c177aa184752cb21bda8d562c1d548eb5e5a1e56b41f14c0595717df8452'
RELATIVE_STEP=1e-4
RHO_ABSOLUTE_STEP=1e-4
MODES=('relative_control','rho_absolute')
_S18=None


def _s18():
    """FR : Vérifier les octets avant chargement, sans import numérique.
    EN: Verify bytes before loading, without numerical imports.
    """
    global _S18
    if _S18 is None:
        path=ROOT/S18_PATH
        for ancestor in (path,*path.parents):
            if ancestor.is_symlink() or getattr(ancestor,'is_junction',lambda:False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=S18_SHA:
            raise ValueError('Source S18 différente. / Frozen S18 source differs.')
        spec=importlib.util.spec_from_file_location('_gar_rho_s18',path)
        module=importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__)
        _S18=module
    return _S18


def _profile():
    previous=_s18()._profile()
    parent=_s18()._s17()._s16()._h14()._parent()
    if parent._sha(ROOT/S18_PATH)!=S18_SHA:
        raise ValueError('S18 modifié. / S18 changed.')
    return dict(schema='gar-stellar-rho-step-source-profile-1',s18_sha256=S18_SHA,
        s18_profile=previous,tool_sha256=parent._sha(Path(__file__)))


def _numeric():
    """FR : Réutiliser le numdiff installé et épinglé, sans copie de formule.
    EN: Reuse installed pinned numdiff, without copying a derivative formula.
    """
    numerical=_s18()._numeric()
    import scipy.optimize._numdiff as numdiff
    return SimpleNamespace(np=numerical.np,approx_derivative=numerical.approx_derivative,
        compute_absolute_step=numdiff._compute_absolute_step,adjust_scheme_to_bounds=numdiff._adjust_scheme_to_bounds)


class _AdapterError(Exception):
    """FR : Incident de contrat hors des erreurs numériques absorbées par S16.
    EN: Contract incident outside the numerical errors absorbed by S16.
    """


class _ResidualCache:
    """FR : Garder seulement des valeurs réellement calculées dans cet ajustement.
    EN: Retain only values actually evaluated within this fit.
    Every call reaches the original residual, including duplicate stencil points.
    """
    def __init__(self,residual):
        self.residual=residual
        self.calls=0
        self.values={}

    def _point(self,point):
        np=_numeric().np
        value=np.asarray(point)
        if value.dtype!=np.dtype('float64') or value.shape!=(3,) or not np.isfinite(value).all():
            raise _AdapterError('Point float64 fini requis. / Finite float64 point required.')
        return value,value.tobytes(order='C')

    def __call__(self,point):
        value,key=self._point(point)
        self.calls+=1
        returned=self.residual(point)
        np=_numeric().np
        vector=np.asarray(returned)
        if vector.dtype!=np.dtype('float64') or vector.ndim!=1 or not np.isfinite(vector).all():
            raise _AdapterError('Résidu de cache invalide. / Invalid cached residual.')
        self.values[key]=(vector.copy(),self.calls)
        return returned

    def at(self,point):
        _,key=self._point(point)
        if key not in self.values:
            raise _AdapterError('f0 non calculé au point exact. / f0 was not evaluated at the exact point.')
        value,index=self.values[key]
        np=_numeric().np
        if value.dtype!=np.dtype('float64') or value.ndim!=1 or not np.isfinite(value).all():
            raise _AdapterError('f0 conservé non fini. / Retained f0 is nonfinite.')
        return value.copy(),index


def _mixed_jacobian(residual,x,f0,bounds, *, mode,evaluations):
    """FR : Six appels réels ; deux règles log historiques et une seule variante rho.
    EN: Six real calls; two historical log rules and one rho-only variant.
    No base evaluation, gradient or alternate step is added by this function.
    """
    numeric=_numeric()
    np=numeric.np
    x=np.asarray(x)
    base=np.asarray(f0) if f0 is not None else None
    if (mode not in MODES or x.dtype!=np.dtype('float64') or x.shape!=(3,) or not np.isfinite(x).all()
            or base is None or base.dtype!=np.dtype('float64') or base.ndim!=1 or not np.isfinite(base).all()):
        raise _AdapterError('Point et f0 réels finis requis. / Actual finite point and f0 required.')
    lower,upper=(np.asarray(value,dtype=np.float64) for value in bounds)
    if (lower.shape!=(3,) or upper.shape!=(3,) or not np.isfinite(lower).all() or not np.isfinite(upper).all()
            or np.any(lower>=upper) or np.any(x<lower) or np.any(x>upper)):
        raise _AdapterError('Bornes originales invalides. / Invalid original bounds.')
    original=numeric.compute_absolute_step(RELATIVE_STEP,x,base,'3-point')
    requested=original.copy()
    if mode=='rho_absolute':
        requested[2]=math.copysign(RHO_ABSOLUTE_STEP,float(original[2]))
    # FR : Garder aussi la preuve des règles, sans réévaluer une colonne témoin.
    # EN: Retain rule evidence without evaluating an extra control column.
    original_adjusted,original_one=numeric.adjust_scheme_to_bounds(x,original,1,'2-sided',lower,upper)
    adjusted,one_sided=numeric.adjust_scheme_to_bounds(x,requested,1,'2-sided',lower,upper)
    if (not np.array_equal(original[:2],requested[:2]) or not np.array_equal(original_adjusted[:2],adjusted[:2])
            or not np.array_equal(original_one[:2],one_sided[:2])):
        raise _AdapterError('Règle log modifiée. / Historical log rule changed.')
    record=dict(mode=mode,point=x.tolist(),f0=base.tolist(),original_steps=original.tolist(),
        requested_steps=requested.tolist(),original_adjusted_steps=original_adjusted.tolist(),
        adjusted_steps=adjusted.tolist(),original_one_sided=original_one.tolist(),one_sided=one_sided.tolist(),
        log_sampling_unchanged=True,evaluations=[],stencils=[],jacobian=None,residual_evaluations=0,
        historical_jacobian_on_new_trajectory_compared=False)
    evaluations.append(record)
    def observed(point):
        value=residual(point)
        vector=np.asarray(value)
        if vector.dtype!=np.dtype('float64') or vector.shape!=base.shape or not np.isfinite(vector).all():
            raise _AdapterError('Résidu de stencil invalide. / Invalid stencil residual.')
        record['evaluations'].append(dict(point=np.asarray(point).tolist(),residual_vector=vector.tolist()))
        record['residual_evaluations']+=1
        return value
    options=dict(method='3-point',f0=base,bounds=(lower,upper))
    if mode=='relative_control':
        options['rel_step']=RELATIVE_STEP
    else:
        options['abs_step']=requested
    jacobian=numeric.approx_derivative(observed,x,**options)
    if len(record['evaluations'])!=6 or jacobian.shape!=(len(base),3) or not np.isfinite(jacobian).all():
        raise _AdapterError('Six appels par Jacobien requis. / Six calls per Jacobian required.')
    for column in range(3):
        first,second=record['evaluations'][column*2:column*2+2]
        expected_first=x.copy()
        expected_second=x.copy()
        if one_sided[column]:
            expected_first[column]=x[column]+adjusted[column]
            expected_second[column]=x[column]+2*adjusted[column]
        else:
            expected_first[column]=x[column]-adjusted[column]
            expected_second[column]=x[column]+adjusted[column]
        if (not np.array_equal(np.asarray(first['point']),expected_first)
                or not np.array_equal(np.asarray(second['point']),expected_second)):
            raise _AdapterError('Échantillonnage différent de la règle. / Sampling differs from its rule.')
        denominator=second['point'][column]-(x[column] if one_sided[column] else first['point'][column])
        if not math.isfinite(denominator) or denominator==0:
            raise _AdapterError('Séparation effective invalide. / Invalid effective separation.')
        record['stencils'].append(dict(column=column,scheme='one_sided' if one_sided[column] else 'central',
            first_point=first['point'],second_point=second['point'],actual_denominator=float(denominator)))
    record['jacobian']=jacobian.tolist()
    return jacobian


def _adapter(original, *, mode,retained,records):
    """FR : Copier le mécanisme d'appel, pas le solveur ou le résidu.
    EN: Adapt the calling mechanism, never copy the solver or the residual.
    The sole forwarded argument change is the callable form of jac.
    """
    if mode not in MODES:
        raise _AdapterError('Variante inconnue. / Unknown variant.')
    def forwarded(residual,initial,*args,**options):
        s17=_s18()._s17()
        serial=s17._serial
        expected=dict(bounds=[[math.log(.5),math.log(.5),-.8],[math.log(4.),math.log(4.),.8]],
            method='trf',jac='3-point',diff_step=RELATIVE_STEP,x_scale='jac',loss='linear',
            ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
        if args or not s17._equivalent_strict({key:serial(value) for key,value in options.items()},expected):
            raise _AdapterError('Arguments historiques différents. / Historical arguments differ.')
        cache=_ResidualCache(residual)
        record=dict(mode=mode,initial=serial(initial),original_options=expected,jacobians=[],
            observed_residual_calls=0,trf_calls=1,solver_returned=False,error=None)
        records.append(record)
        def jacobian(point):
            base,index=cache.at(point)
            before=cache.calls
            value=_mixed_jacobian(cache,point,base,options['bounds'],mode=mode,evaluations=record['jacobians'])
            record['jacobians'][-1]['f0_observed_call_index']=index
            if cache.calls-before!=6:
                raise _AdapterError('Appels du callable différents. / Callable residual-call count differs.')
            return value
        forwarded_options=dict(options,jac=jacobian)
        try:
            result=original(cache,initial,**forwarded_options)
            retained.append(result)
            record['solver_returned']=True
            return result
        except Exception as exc:
            record['error']=type(exc).__name__+': '+str(exc)
            raise
        finally:
            record['observed_residual_calls']=cache.calls
    return forwarded


def _extract_new_diagnostics(opt,result,baseline):
    """FR : Garder non-convergence, champs absents et valeurs invalides distincts.
    EN: Keep nonconvergence, missing fields and invalid values distinct.
    No missing diagnostic becomes zero or an invented success.
    """
    s17=_s18()._s17()
    if opt is None:
        return dict(complete=False,status='unavailable',fields={name:None for name in s17.STOP_FIELDS},
            missing_fields=list(s17.STOP_FIELDS),errors=[],checks={})
    fields={}
    absent=[]
    errors=[]
    missing=object()
    for name in s17.STOP_FIELDS:
        value=getattr(opt,name,missing)
        if value is missing or value is None:
            fields[name]=None
            absent.append(name)
        else:
            try:
                fields[name]=s17._serial(value)
            except (ValueError,TypeError,OverflowError) as exc:
                fields[name]=None
                errors.append(dict(field=name,reason=type(exc).__name__+': '+str(exc)))
    checks={}
    try:
        checks=_validate_new_diagnostics(fields,result,baseline,allow_missing=True)
    except (ValueError,TypeError,KeyError,OverflowError) as exc:
        errors.append(dict(field='relationships',reason=type(exc).__name__+': '+str(exc)))
    return dict(complete=not absent and not errors,status='invalid' if errors else ('partial' if absent else 'complete'),
        fields=fields,missing_fields=absent,errors=errors,checks=checks)


def _validate_new_diagnostics(data,result,baseline, *, allow_missing=False):
    s17=_s18()._s17()
    if not isinstance(data,dict) or set(data)!=set(s17.STOP_FIELDS):
        raise ValueError('Champs diagnostiques différents. / Diagnostic fields differ.')
    def finite(value):
        return type(value) in (int,float) and math.isfinite(value)
    present=lambda key:data[key] is not None
    for key in ('cost','optimality'):
        if present(key) and (not finite(data[key]) or data[key]<0):
            raise ValueError('Diagnostic scalaire invalide / Invalid scalar diagnostic: '+key)
    for key in ('nfev','njev'):
        if present(key) and (type(data[key]) is not int or data[key]<0):
            raise ValueError('Compteur invalide / Invalid counter: '+key)
    if present('status') and (type(data['status']) is not int or data['status'] not in (-1,0,1,2,3,4)):
        raise ValueError('Status TRF invalide. / Invalid TRF status.')
    if present('message') and (not isinstance(data['message'],str) or not data['message']):
        raise ValueError('Message TRF invalide. / Invalid TRF message.')
    if present('success') and type(data['success']) is not bool:
        raise ValueError('Succès TRF invalide. / Invalid TRF success.')
    if present('status') and present('success') and data['success']!=(data['status']>0):
        raise ValueError('Status et succès incohérents. / Status and success differ.')
    count=result.get('valid_pixel_count')
    if type(count) is not int or count-9!=baseline['degrees_of_freedom']:
        raise ValueError('Dimension historique différente. / Historical dimension differs.')
    for key,size in (('x',3),('grad',3),('active_mask',3),('fun',count)):
        if present(key) and (not isinstance(data[key],list) or len(data[key])!=size or not all(finite(v) for v in data[key])):
            raise ValueError('Vecteur invalide / Invalid vector: '+key)
    if present('jac') and (not isinstance(data['jac'],list) or len(data['jac'])!=count
            or any(not isinstance(row,list) or len(row)!=3 or not all(finite(v) for v in row) for row in data['jac'])):
        raise ValueError('Jacobien invalide. / Invalid Jacobian.')
    if present('active_mask') and any(v not in (-1,0,1) for v in data['active_mask']):
        raise ValueError('Bornes TRF invalides. / Invalid TRF bounds.')
    if present('nfev') and not 1<=data['nfev']<=300:
        raise ValueError('Budget TRF invalide. / Invalid TRF budget.')
    if present('njev') and present('nfev') and data['njev']>data['nfev']:
        raise ValueError('Compteurs TRF incohérents. / Inconsistent TRF counters.')
    for name,target in (('success','nonlinear_success'),('nfev','nonlinear_nfev'),('active_mask','nonlinear_active_bounds')):
        if present(name) and result.get(target) is not None and not s17._equivalent_strict(data[name],result[target]):
            raise ValueError('Diagnostic et résultat incohérents / Diagnostic and result differ: '+name)
    if present('x') and result.get('final_shape') is not None:
        expected=dict(sigma_x=math.exp(data['x'][0]),sigma_y=math.exp(data['x'][1]),rho=float(data['x'][2]))
        if not s17._equivalent_strict(expected,result['final_shape']):
            raise ValueError('Forme finale différente. / Final shape differs.')
    costs=None
    if present('fun') and present('cost'):
        costs=s17._equivalent_strict(float(math.fsum(v*v for v in data['fun'])),2.*data['cost'])
        if result.get('Q_final') is not None:
            costs=costs and s17._equivalent_strict(2.*data['cost'],result['Q_final'])
        if not costs:
            raise ValueError('Coûts diagnostiques différents. / Diagnostic costs differ.')
    counter=None
    if present('nfev') and present('njev'):
        counter=type(result.get('residual_calls')) is int and result['residual_calls']==2+data['nfev']+6*data['njev']
        if not counter:
            raise ValueError('Formule des appels différente. / Residual-call formula differs.')
    if not allow_missing and any(value is None for value in data.values()):
        raise ValueError('Diagnostic incomplet. / Incomplete diagnostic.')
    return dict(costs_match=costs,counters_match=counter,dimensions_checked=True,
        residual_call_formula='2+nfev+6*njev',gradient_recomputed=False)


class _RunError(ValueError):
    def __init__(self,message, *, rows,pending,blocked_interventions,controls_gate_passed):
        super().__init__(message)
        self.rows=rows
        self.pending=pending
        self.blocked_interventions=blocked_interventions
        self.controls_gate_passed=controls_gate_passed


def _run_cases(engine,cases,context_for, *, mode,emit=None,after_each=None):
    """FR : Vingt témoins globaux, ou vingt traitements avec états conservés.
    EN: Twenty global controls, or twenty treatments retaining all case states.
    Every fit uses the original S16 baseline, never a preceding fitted nuisance.
    """
    if mode not in MODES or not isinstance(cases,list) or len(cases)!=20:
        raise ValueError('Variante et vingt cas requis. / A mode and twenty cases required.')
    s17=_s18()._s17()
    rows=[]
    retained=[]
    gate=False
    try:
        for case in cases:
            context=context_for(case)
            refs=[]
            records=[]
            copied=SimpleNamespace(**engine.__dict__)
            copied.least_squares=_adapter(engine.least_squares,mode=mode,retained=refs,records=records)
            try:
                result=s17._s16()._fit_profile_cell(copied,context,case['baseline'],case['delta_pixels'],group=case['group_index'])
            except Exception as exc:
                rows.append(dict(cell_id=case['cell_id'],result=None,matched_original=None,adapter_records=records,
                    diagnostic=None,status='interrupted',reason=type(exc).__name__+': '+str(exc)))
                raise
            matched=s17._equivalent_strict(result,case['original_result']) if mode=='relative_control' else None
            row=dict(cell_id=case['cell_id'],result=result,matched_original=matched,adapter_records=records,diagnostic=None)
            rows.append(row)
            if len(records)>1 or len(refs)>1:
                raise _AdapterError('Un seul appel TRF permis. / Only one TRF call allowed.')
            if records:
                if not s17._equivalent_strict(records[0]['initial'],case['original_result']['initial_nuisance']):
                    raise _AdapterError('Départ différent de S16. / Start differs from S16.')
                if result.get('Q_final') is not None and result['residual_calls']!=records[0]['observed_residual_calls']+2:
                    raise _AdapterError('Comptage observé différent. / Observed call count differs.')
            if mode=='relative_control':
                if not matched or len(refs)!=1:
                    raise ValueError('Résultat complet témoin différent. / Complete control result differs.')
                retained.append(refs[0])
            else:
                row['diagnostic']=_extract_new_diagnostics(refs[0] if refs else None,result,case['baseline'])
            if emit is not None:
                emit(row)
            if after_each is not None:
                after_each(case,context)
        if mode=='relative_control':
            gate=True
            for case,row,opt in zip(cases,rows,retained):
                row['diagnostic']=s17._extract_diagnostics(opt,row['result'],case['baseline'])
        return dict(rows=rows,controls_gate_passed=gate if mode=='relative_control' else True)
    except Exception as exc:
        done={row['cell_id'] for row in rows}
        pending=[dict(cell_id=case['cell_id'],reason='run_interrupted: '+type(exc).__name__) for case in cases if case['cell_id'] not in done]
        blocked=[dict(cell_id=case['cell_id'],reason='controls_gate_not_passed') for case in cases] if mode=='relative_control' else []
        raise _RunError(type(exc).__name__+': '+str(exc),rows=rows,pending=pending,
            blocked_interventions=blocked,controls_gate_passed=gate) from exc


def _flags():
    return dict(truth_opened=False,truth_hashed=False,best_point_selected=False,best_step_selected=False,
        historical_decisions_changed=False,new_covariance_computed=False,free_centre_fit=False,
        old_receipts_requalified=False,real_images_authorized=False,physical_cause_inferred=False,
        global_minimum_verified=False,blind_study=False,corrective_recipe_adopted=False)


def _bundle(s18_plan, *, expected_plan_sha,audit_path,expected_audit_sha):
    s18=_s18()
    s17=s18._s17()
    s16=s17._s16()
    plan,plan_file,profile=s18._load_plan(s18_plan,expected_plan_sha)
    audit,path,digest=s17._json_pin(audit_path,expected_audit_sha)
    s18._validate_audit(audit,profile)
    if (audit.get('plan_sha256')!=expected_plan_sha.lower()
            or audit['counts']['computed_absolute_jacobians']!=80
            or any(not s17._equivalent_strict(audit.get(key),plan[key]) for key in
                   ('cases','cell_ids','source_references','source_json_pins'))):
        raise ValueError('Audit sans filiation complète S18. / Audit lacks complete S18 lineage.')
    seals=audit.get('relative_gate_seals')
    if not isinstance(seals,dict) or set(seals)!={'relative-gate.json','relative-gate-seal.json'}:
        raise ValueError('Porte relative manquante. / Missing relative gate.')
    gate,gate_file,gate_sha=s17._json_pin(path.parent/'relative-gate.json',seals['relative-gate.json'])
    seal,seal_file,seal_sha=s17._json_pin(path.parent/'relative-gate-seal.json',seals['relative-gate-seal.json'])
    if (any(doc.get('complete') is not True or doc.get('products_valid') is not True
            or type(doc.get('exit_code')) is not int or doc['exit_code']!=0 for doc in (gate,seal))
            or gate.get('schema')!='gar-stellar-nuisance-relative-gate-1'
            or seal.get('schema')!='gar-stellar-nuisance-relative-gate-seal-1'
            or gate.get('relative_gate_passed') is not True
            or gate.get('absolute_evaluations_started') is not False or seal.get('absolute_evaluations_started') is not False
            or seal.get('relative_gate_sha256')!=gate_sha or seal.get('plan_sha256')!=expected_plan_sha.lower()
            or gate.get('plan_sha256')!=expected_plan_sha.lower()
            or gate.get('source_profile_before')!=profile or gate.get('source_profile_after')!=profile
            or not s17._equivalent_strict(gate.get('cases'),audit['relative_cases'])):
        raise ValueError('Sceau ou porte relative différent. / Relative seal or gate differs.')
    refs=dict(s18_plan=dict(path=s16._relative_path(plan_file),sha256=expected_plan_sha.lower()),
        audit=dict(path=s16._relative_path(path),sha256=digest),
        relative_gate=dict(path=s16._relative_path(gate_file),sha256=gate_sha),
        relative_gate_seal=dict(path=s16._relative_path(seal_file),sha256=seal_sha))
    return dict(source_references=refs,source_json_pins=copy.deepcopy(plan['source_json_pins'])+list(refs.values()),
        bank_path=plan['bank_path'],images=copy.deepcopy(plan['images']),cases=copy.deepcopy(plan['cases']))


def prepare(s18_plan, *, expected_plan_sha,audit_path,expected_audit_sha,output):
    """FR : Épingler vingt problèmes avant pixels ; aucune génération.
    EN: Pin twenty problems before pixels; generate nothing.
    """
    h14=_s18()._s17()._s16()._h14()
    parent=h14._parent()
    before=_profile()
    bundle=_bundle(s18_plan,expected_plan_sha=expected_plan_sha,audit_path=audit_path,expected_audit_sha=expected_audit_sha)
    result=dict(schema='gar-stellar-rho-step-plan-1',source_profile=before,**bundle,
        cell_ids=list(_s18()._s17().CELL_IDS),relative_step=RELATIVE_STEP,rho_absolute_step=RHO_ABSOLUTE_STEP,
        starts='original_s16_baseline_nuisances',known_exploratory_selection=True,pixels_read=False,
        counts=dict(cases=20,images=3,planned_controls=20,planned_interventions=20,maximum_trf_calls=40),**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before:
                raise ValueError('Sources modifiées. / Sources changed.')
            _s18()._s17()._check_json_pins(result['source_json_pins'])
        h14._save_completed(out,'plan.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'plan.json',result,exc)
        h14._write_failure(out,exc)
        raise


def _load_plan(plan_path,expected_plan_sha):
    s17=_s18()._s17()
    s16=s17._s16()
    plan,path,digest=s17._json_pin(plan_path,expected_plan_sha)
    profile=_profile()
    if (plan.get('schema')!='gar-stellar-rho-step-plan-1'
            or any(plan.get(key) is not True for key in ('complete','products_valid','known_exploratory_selection'))
            or type(plan.get('exit_code')) is not int or plan['exit_code']!=0
            or plan.get('source_profile')!=profile or plan.get('cell_ids')!=list(s17.CELL_IDS)
            or type(plan.get('relative_step')) is not float or plan['relative_step']!=RELATIVE_STEP
            or type(plan.get('rho_absolute_step')) is not float or plan['rho_absolute_step']!=RHO_ABSOLUTE_STEP
            or plan.get('starts')!='original_s16_baseline_nuisances' or plan.get('pixels_read') is not False
            or any(plan.get(key) is not value for key,value in _flags().items())
            or not s17._equivalent_strict(plan.get('counts'),dict(cases=20,images=3,planned_controls=20,
                planned_interventions=20,maximum_trf_calls=40))):
        raise ValueError('Plan rho invalide. / Invalid rho plan.')
    refs=plan['source_references']
    bundle=_bundle(s16._local(refs['s18_plan']['path'],json_only=True),expected_plan_sha=refs['s18_plan']['sha256'],
        audit_path=s16._local(refs['audit']['path'],json_only=True),expected_audit_sha=refs['audit']['sha256'])
    if any(not s17._equivalent_strict(plan.get(key),value) for key,value in bundle.items()):
        raise ValueError('Références rho différentes. / Rho references differ.')
    return plan,path,profile


def _vector(value,size):
    return isinstance(value,list) and len(value)==size and all(type(v) in (int,float) and math.isfinite(v) for v in value)


def _validate_adapter_records(records,result,case,mode):
    """FR : Revalider les traces reçues, sans calculer un nouveau Jacobien.
    EN: Revalidate received traces without calculating a new Jacobian.
    """
    s17=_s18()._s17()
    if not isinstance(records,list) or len(records)>1:
        raise ValueError('Registre adaptateur invalide. / Invalid adapter ledger.')
    if not records:
        if result.get('Q_final') is not None:
            raise ValueError('TRF absent avec coût final. / Missing TRF with final cost.')
        return
    record=records[0]
    if (record.get('mode')!=mode or record.get('trf_calls')!=1
            or not s17._equivalent_strict(record.get('initial'),case['original_result']['initial_nuisance'])
            or type(record.get('observed_residual_calls')) is not int or record['observed_residual_calls']<0
            or type(record.get('solver_returned')) is not bool or not isinstance(record.get('jacobians'),list)):
        raise ValueError('Adaptateur ou départ différent. / Adapter or start differs.')
    expected=dict(bounds=[[math.log(.5),math.log(.5),-.8],[math.log(4.),math.log(4.),.8]],method='trf',jac='3-point',
        diff_step=RELATIVE_STEP,x_scale='jac',loss='linear',ftol=1e-8,xtol=1e-8,gtol=1e-8,max_nfev=300)
    if not s17._equivalent_strict(record.get('original_options'),expected):
        raise ValueError('Options historiques différentes. / Historical options differ.')
    count=result.get('valid_pixel_count')
    for jac in record['jacobians']:
        if jac.get('jacobian') is None and result.get('status')=='failed' and isinstance(record.get('error'),str):
            # FR : Un arrêt numérique ordinaire garde son stencil partiel.
            # EN: An ordinary numerical stop retains its partial stencil.
            if (jac.get('mode')!=mode or not _vector(jac.get('point'),3)
                    or not isinstance(jac.get('evaluations'),list) or len(jac['evaluations'])>6
                    or any(not _vector(item.get('point'),3) or not _vector(item.get('residual_vector'),count)
                           for item in jac['evaluations'])):
                raise ValueError('Stencil partiel mal formé. / Malformed partial stencil.')
            continue
        if (jac.get('mode')!=mode or not _vector(jac.get('point'),3) or not _vector(jac.get('f0'),count)
                or any(not _vector(jac.get(key),3) for key in ('original_steps','requested_steps','original_adjusted_steps','adjusted_steps'))
                or any(not isinstance(jac.get(key),list) or len(jac[key])!=3 or any(type(v) is not bool for v in jac[key])
                       for key in ('original_one_sided','one_sided'))
                or jac.get('log_sampling_unchanged') is not True
                or jac.get('historical_jacobian_on_new_trajectory_compared') is not False
                or type(jac.get('f0_observed_call_index')) is not int or not 1<=jac['f0_observed_call_index']<=record['observed_residual_calls']
                or jac.get('residual_evaluations')!=6 or not isinstance(jac.get('evaluations'),list) or len(jac['evaluations'])!=6
                or not isinstance(jac.get('stencils'),list) or len(jac['stencils'])!=3
                or not isinstance(jac.get('jacobian'),list) or len(jac['jacobian'])!=count
                or any(not _vector(row,3) for row in jac['jacobian'])):
            raise ValueError('Trace Jacobienne incomplète. / Incomplete Jacobian trace.')
        if (jac['original_steps'][:2]!=jac['requested_steps'][:2]
                or jac['original_adjusted_steps'][:2]!=jac['adjusted_steps'][:2]
                or jac['original_one_sided'][:2]!=jac['one_sided'][:2]
                or (mode=='relative_control' and jac['original_steps']!=jac['requested_steps'])
                or (mode=='rho_absolute' and jac['requested_steps'][2]!=math.copysign(RHO_ABSOLUTE_STEP,jac['original_steps'][2]))):
            raise ValueError('Règle mixte différente. / Mixed step rule differs.')
        x=jac['point']
        for col in range(3):
            first,second=jac['evaluations'][2*col:2*col+2]
            points=[]
            for multiplier in ((1.,2.) if jac['one_sided'][col] else (-1.,1.)):
                point=x.copy()
                point[col]=x[col]+multiplier*jac['adjusted_steps'][col]
                points.append(point)
            if (first.get('point')!=points[0] or second.get('point')!=points[1]
                    or not _vector(first.get('residual_vector'),count) or not _vector(second.get('residual_vector'),count)):
                raise ValueError('Points conservés différents. / Retained points differ.')
            denominator=points[1][col]-(x[col] if jac['one_sided'][col] else points[0][col])
            expected_stencil=dict(column=col,scheme='one_sided' if jac['one_sided'][col] else 'central',
                first_point=points[0],second_point=points[1],actual_denominator=float(denominator))
            if denominator==0 or not s17._equivalent_strict(jac['stencils'][col],expected_stencil):
                raise ValueError('Stencil conservé différent. / Retained stencil differs.')
    if result.get('Q_final') is not None and record['observed_residual_calls']+2!=result['residual_calls']:
        raise ValueError('Compteur observé différent. / Observed count differs.')


def _validate_rows(rows,cases,mode):
    s17=_s18()._s17()
    if not isinstance(rows,list) or len(rows)!=20:
        raise ValueError('Vingt états demandés requis. / Twenty requested states required.')
    for row,case in zip(rows,cases):
        result=row.get('result')
        if row.get('cell_id')!=case['cell_id'] or not isinstance(result,dict):
            raise ValueError('État de cas absent. / Missing case state.')
        if (set(result)!=set(case['original_result']) or result.get('status') not in ('computed','failed','not_executable')
                or type(result.get('residual_calls')) is not int or not 0<=result['residual_calls']<=4000
                or result.get('global_nuisance_minimum_verified') is not False
                or any(result.get(key) is not None and (type(result[key]) not in (int,float)
                    or not math.isfinite(result[key]) or result[key]<0)
                       for key in ('Q_fixed_nuisance','Q_initial_projection','Q_final'))):
            raise ValueError('Résultat numérique mal formé. / Malformed numerical result.')
        if (result.get('delta_pixels')!=case['delta_pixels']
                or not s17._equivalent_strict(result.get('initial_nuisance'),case['original_result']['initial_nuisance'])
                or result.get('held_centre_native_pixels')!=case['original_result']['held_centre_native_pixels']):
            raise ValueError('Problème ou départ substitué. / Problem or start substituted.')
        _validate_adapter_records(row.get('adapter_records'),result,case,mode)
        diagnostic=row.get('diagnostic')
        if not isinstance(diagnostic,dict):
            raise ValueError('Diagnostic non déclaré. / Undeclared diagnostic.')
        data=diagnostic.get('fields')
        if isinstance(data,dict) and type(data.get('njev')) is int and type(data.get('nfev')) is int:
            if row['adapter_records'] and result.get('Q_final') is not None:
                record=row['adapter_records'][0]
                if (len(record['jacobians'])!=data['njev']
                        or record['observed_residual_calls']!=data['nfev']+6*data['njev']):
                    raise ValueError('Appels observés et TRF différents. / Observed and TRF calls differ.')
        if mode=='relative_control':
            if row.get('matched_original') is not True or not s17._equivalent_strict(result,case['original_result']):
                raise ValueError('Porte témoin non reproduite. / Control gate not reproduced.')
            checks=s17._validate_diagnostics(diagnostic.get('fields'),result,case['baseline'])
            if diagnostic.get('complete') is not True or diagnostic.get('status')!='complete' or not s17._equivalent_strict(checks,diagnostic.get('checks')):
                raise ValueError('Diagnostic témoin incomplet. / Incomplete control diagnostic.')
        else:
            if row.get('matched_original') is not None or diagnostic.get('status') not in ('complete','partial','unavailable','invalid'):
                raise ValueError('État nouveau invalide. / Invalid new state.')
            if diagnostic.get('complete') is True:
                checks=_validate_new_diagnostics(diagnostic.get('fields'),result,case['baseline'])
                if diagnostic.get('status')!='complete' or diagnostic.get('missing_fields')!=[] or diagnostic.get('errors')!=[] or not s17._equivalent_strict(checks,diagnostic.get('checks')):
                    raise ValueError('Diagnostic nouveau incohérent. / Inconsistent new diagnostic.')
            elif diagnostic.get('complete') is not False or not isinstance(diagnostic.get('missing_fields'),list) or not isinstance(diagnostic.get('errors'),list):
                raise ValueError('Absences non déclarées. / Missing values not declared.')
    return rows


def _counts(rows):
    return dict(cases=len(rows),trf_calls=sum(sum(record['trf_calls'] for record in row['adapter_records']) for row in rows),
        observed_trf_residual_calls=sum(sum(record['observed_residual_calls'] for record in row['adapter_records']) for row in rows),
        residual_calls=sum(row['result'].get('residual_calls',0) for row in rows),
        callable_jacobians=sum(sum(len(record['jacobians']) for record in row['adapter_records']) for row in rows),
        complete_diagnostics=sum(row['diagnostic']['complete'] is True for row in rows),
        result_statuses=dict(sorted(Counter(row['result']['status'] for row in rows).items())),
        diagnostic_statuses=dict(sorted(Counter(row['diagnostic']['status'] for row in rows).items())))


def _read_controls(directory,plan,plan_sha,profile):
    """FR : Vérifier le sceau et les vingt résultats avant tout pixel de traitement.
    EN: Check the seal and twenty results before any treatment pixel access.
    """
    s17=_s18()._s17()
    parent=s17._s16()._h14()._parent()
    directory=parent._safe_local(directory)
    if parent._safe_local(directory/'failure.json').exists():
        raise ValueError('Témoins interrompus. / Controls have a failure marker.')
    seal,seal_path,seal_sha=s17._json_pin(directory/'controls-seal.json')
    doc,path,digest=s17._json_pin(directory/'controls.json',seal.get('controls_sha256'))
    for item in (doc,seal):
        if (item.get('complete') is not True or item.get('products_valid') is not True
                or type(item.get('exit_code')) is not int or item['exit_code']!=0
                or item.get('plan_sha256')!=plan_sha or item.get('controls_gate_passed') is not True):
            raise ValueError('Porte témoin incomplète. / Incomplete control gate.')
    if (seal.get('schema')!='gar-stellar-rho-step-controls-seal-1'
            or doc.get('schema')!='gar-stellar-rho-step-controls-1'
            or doc.get('source_profile_before')!=profile or doc.get('source_profile_after')!=profile
            or any(doc.get(key) is not True for key in ('sources_unchanged','inputs_unchanged','parent_application_unchanged'))
            or any(doc.get(key) is not value for key,value in _flags().items())
            or not s17._equivalent_strict(doc.get('cases'),plan['cases'])
            or doc.get('cell_ids')!=plan['cell_ids'] or doc.get('mode')!='relative_control'
            or not s17._equivalent_strict(doc.get('source_json_pins'),plan['source_json_pins'])
            or not s17._equivalent_strict(doc.get('source_references'),plan['source_references'])):
        raise ValueError('Filiation des témoins différente. / Control lineage differs.')
    _validate_rows(doc.get('rows'),plan['cases'],'relative_control')
    if not s17._equivalent_strict(doc.get('counts'),_counts(doc['rows'])):
        raise ValueError('Comptage témoin différent. / Control counts differ.')
    return doc,[dict(path=s17._s16()._relative_path(p),sha256=d) for p,d in ((path,digest),(seal_path,seal_sha))]


def _phase(plan_path, *, expected_plan_sha,output,mode,controls_path=None):
    s17=_s18()._s17()
    s16=s17._s16()
    h14=s16._h14()
    parent=h14._parent()
    plan,path,before=_load_plan(plan_path,expected_plan_sha)
    control_document=None
    control_pins=[]
    if mode=='rho_absolute':
        control_document,control_pins=_read_controls(controls_path,plan,expected_plan_sha.lower(),before)
    engine=h14._engines()
    snapshot=h14._parent_snapshot(engine)
    objects={name:getattr(engine,name) for name in ('least_squares','lsq_linear','np','prf')}
    out=parent._new(output)
    cache={}
    run=None
    result=None
    seal=None
    filename='controls.json' if mode=='relative_control' else 'intervention.json'
    started=time.monotonic()
    try:
        def context_for(case):
            s16._budget(started)
            index=case['image_index']
            if index not in cache:
                images=[image for image in plan['images'] if image['image_index']==index]
                if len(images)!=1:
                    raise ValueError('Image ambiguë. / Ambiguous image.')
                descriptor=images[0]['descriptor']
                pixels=h14._read_image(s16._local(plan['bank_path']),descriptor)
                context=h14._context(engine,pixels,descriptor['guide'])
                cache[index]=dict(context=context,descriptor=descriptor,pixels=pixels,
                    snapshot=h14._snapshot(context),pixel_sha256=hashlib.sha256(pixels.tobytes()).hexdigest())
            return cache[index]['context']
        def after_each(case,context):
            h14._check_parent(engine,snapshot)
            if any(getattr(engine,name) is not obj for name,obj in objects.items()):
                raise _AdapterError('Global parent modifié. / Parent global changed.')
            if h14._snapshot(context)!=cache[case['image_index']]['snapshot']:
                raise _AdapterError('Contexte modifié. / Context changed.')
            s16._budget(started)
        def integrity():
            if _profile()!=before or parent._sha(path)!=expected_plan_sha.lower():
                raise ValueError('Sources ou plan modifiés. / Sources or plan changed.')
            s17._check_json_pins(plan['source_json_pins']+control_pins)
            h14._check_parent(engine,snapshot)
            if any(getattr(engine,name) is not obj for name,obj in objects.items()):
                raise _AdapterError('Global parent modifié. / Parent global changed.')
            for item in cache.values():
                if (h14._snapshot(item['context'])!=item['snapshot']
                        or hashlib.sha256(item['pixels'].tobytes()).hexdigest()!=item['pixel_sha256']):
                    raise ValueError('Tableau modifié. / Array changed.')
                location=parent._safe_local(s16._local(plan['bank_path'])/item['descriptor']['path'])
                if parent._sha(location)!=item['descriptor']['sha256']:
                    raise ValueError('NPY choisi modifié. / Selected NPY changed.')
        with parent._safe_local(out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            def emit(row):
                stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n')
                stream.flush()
            run=_run_cases(engine,plan['cases'],context_for,mode=mode,emit=emit,after_each=after_each)
        if len(cache)!=3:
            raise ValueError('Trois images fictives requises. / Three fictional images required.')
        _validate_rows(run['rows'],plan['cases'],mode)
        result=dict(schema='gar-stellar-rho-step-'+('controls' if mode=='relative_control' else 'intervention')+'-1',
            mode=mode,source_profile_before=before,source_profile_after=before,plan_sha256=expected_plan_sha.lower(),
            source_references=copy.deepcopy(plan['source_references']),source_json_pins=copy.deepcopy(plan['source_json_pins']),
            cases=copy.deepcopy(plan['cases']),cell_ids=plan['cell_ids'],rows=run['rows'],counts=_counts(run['rows']),
            controls_gate_passed=True,sources_unchanged=True,inputs_unchanged=True,parent_application_unchanged=True,
            starts='original_s16_baseline_nuisances',relative_step=RELATIVE_STEP,rho_absolute_step=RHO_ABSOLUTE_STEP,
            numerical_environment=h14._numeric_environment(),**_flags())
        if control_document is not None:
            result.update(controls=copy.deepcopy(control_document),control_json_pins=control_pins)
        h14._save_completed(out,filename,result,integrity)
        if mode=='relative_control':
            digest=parent._sha(parent._safe_local(out/filename))
            seal=dict(schema='gar-stellar-rho-step-controls-seal-1',controls_sha256=digest,
                plan_sha256=expected_plan_sha.lower(),controls_gate_passed=True)
            def seal_integrity():
                integrity()
                if parent._sha(parent._safe_local(out/filename))!=digest:
                    raise ValueError('Témoins modifiés après écriture. / Controls changed after writing.')
            h14._save_completed(out,'controls-seal.json',seal,seal_integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,filename,result,exc)
        if mode=='relative_control':
            h14._invalidate_created(out,'controls-seal.json',seal,exc)
        if isinstance(exc,_RunError):
            details=dict(rows=exc.rows,pending=exc.pending,blocked_interventions=exc.blocked_interventions,
                controls_gate_passed=exc.controls_gate_passed)
        else:
            done=[] if run is None else run['rows']
            details=dict(rows=done,pending=[dict(cell_id=case['cell_id'],reason='phase_interrupted: '+type(exc).__name__)
                for case in plan['cases'] if case['cell_id'] not in {row['cell_id'] for row in done}],
                controls_gate_passed=control_document is not None or (run is not None and run['controls_gate_passed']),
                blocked_interventions=[dict(cell_id=case['cell_id'],reason='controls_product_incomplete')
                    for case in plan['cases']] if mode=='relative_control' else [])
        h14._write_failure(out,exc,**details)
        raise


def controls(plan_path, *, expected_plan_sha,output):
    """FR : Reproduire les vingt dictionnaires historiques avant de sceller.
    EN: Reproduce twenty complete historical dictionaries before sealing.
    """
    return _phase(plan_path,expected_plan_sha=expected_plan_sha,output=output,mode='relative_control')


def intervene(plan_path, *, expected_plan_sha,controls_path,output):
    """FR : Changer seulement le pas rho après contrôle de la porte globale.
    EN: Change only the rho step after checking the global control gate.
    """
    return _phase(plan_path,expected_plan_sha=expected_plan_sha,output=output,mode='rho_absolute',controls_path=controls_path)


def _cost_comparison(old,new):
    """FR : Repère descriptif 1e-6, distinct de la reproduction 1e-10.
    EN: Descriptive 1e-6 marker, distinct from 1e-10 reproduction.
    Failed cases retain their finite cost but receive a separate outcome.
    """
    before=old.get('Q_final')
    after=new.get('Q_final')
    finite=lambda value:type(value) in (int,float) and math.isfinite(value) and value>=0
    if not finite(before) or not finite(after):
        return dict(category='missing_cost',signed_delta_Q=None,relative_signed_delta_Q=None,
            cost_relation='unknown',reference_relative_tolerance=1e-6)
    signed=after-before
    relative=signed/max(1.,abs(before),abs(after))
    relation='agreement_within_marker' if abs(relative)<=1e-6 else ('decrease_beyond_marker' if signed<0 else 'increase_beyond_marker')
    return dict(category=relation if new.get('status')=='computed' and new.get('nonlinear_success') is True else 'failed_case',
        signed_delta_Q=signed,relative_signed_delta_Q=relative,cost_relation=relation,reference_relative_tolerance=1e-6)


def _validate_intervention(doc,profile):
    s17=_s18()._s17()
    if (not isinstance(doc,dict) or doc.get('schema')!='gar-stellar-rho-step-intervention-1'
            or any(doc.get(key) is not True for key in ('complete','products_valid','controls_gate_passed',
                'sources_unchanged','inputs_unchanged','parent_application_unchanged'))
            or type(doc.get('exit_code')) is not int or doc['exit_code']!=0
            or doc.get('mode')!='rho_absolute' or doc.get('source_profile_before')!=profile or doc.get('source_profile_after')!=profile
            or doc.get('cell_ids')!=list(s17.CELL_IDS) or not isinstance(doc.get('cases'),list) or len(doc['cases'])!=20
            or any(doc.get(key) is not value for key,value in _flags().items())
            or doc.get('starts')!='original_s16_baseline_nuisances' or doc.get('relative_step')!=RELATIVE_STEP
            or doc.get('rho_absolute_step')!=RHO_ABSOLUTE_STEP):
        raise ValueError('Intervention incomplète ou différente. / Incomplete or changed intervention.')
    for case,cell_id in zip(doc['cases'],s17.CELL_IDS):
        if case.get('cell_id')!=cell_id:
            raise ValueError('Sélection différente. / Selection differs.')
    control=doc.get('controls')
    if (not isinstance(control,dict) or control.get('schema')!='gar-stellar-rho-step-controls-1'
            or any(control.get(key) is not True for key in ('complete','products_valid','controls_gate_passed'))
            or type(control.get('exit_code')) is not int or control['exit_code']!=0
            or control.get('source_profile_before')!=profile or control.get('source_profile_after')!=profile
            or control.get('plan_sha256')!=doc.get('plan_sha256')
            or not s17._equivalent_strict(control.get('cases'),doc['cases'])):
        raise ValueError('Témoins incorporés invalides. / Invalid embedded controls.')
    _validate_rows(control.get('rows'),doc['cases'],'relative_control')
    _validate_rows(doc.get('rows'),doc['cases'],'rho_absolute')
    if (not s17._equivalent_strict(control.get('counts'),_counts(control['rows']))
            or not s17._equivalent_strict(doc.get('counts'),_counts(doc['rows']))):
        raise ValueError('Comptage reçu différent. / Receipt counts differ.')
    return doc


def _report(result):
    lines=['# Pas rho expérimental / Experimental rho step','',
        'Vingt témoins complets avant vingt interventions. / Twenty complete controls before twenty interventions.',
        'Les deux variantes partent des nuisances initiales S16. / Both variants start from original S16 baseline nuisances.','',
        '| Cellule / Cell | État / State | Relation du coût / Cost relation | Delta Q signé / Signed Q change |',
        '|---|---|---|---:|']
    for case in result['pairs']:
        comparison=case['cost_comparison']
        value=comparison['signed_delta_Q']
        lines.append('| '+case['cell_id']+' | '+case['intervention']['result']['status']+' | '+comparison['category']+
            ' | '+('absent / missing' if value is None else format(value,'.9g'))+' |')
    lines+=['','Le repère des coûts 1e-6 est distinct de la porte de reproduction 1e-10 et des seuils d’admission.',
        'The 1e-6 cost marker differs from the 1e-10 reproduction gate and admission thresholds.',
        'Une baisse de coût au même centre peut contredire un minimum global ancien dans ce modèle.',
        'A lower cost at the same centre can contradict an old global minimum within this model.',
        'Elle ne qualifie ni une mesure réelle, une précision instrumentale ou une covariance.',
        'It does not qualify a real measurement, instrumental precision or covariance.',
        'Cas connus, sans aveugle ; aucune cause physique, nouvelle position ou recette corrective adoptée.',
        'Known cases, not blind; no physical cause, new position or corrective recipe adopted.',
        'H2 réel et grande fouille restent différés. / Real H2 and general search remain deferred.']
    return '\n'.join(lines)


def _svg(result):
    height=120+26*len(result['pairs'])
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1060" height="'+str(height)+'" viewBox="0 0 1060 '+str(height)+'" role="img" aria-labelledby="title desc">',
        '<title id="title">Intervention sur rho / Rho step intervention</title>',
        '<desc id="desc">Vingt paires conservées sans choix du meilleur point. Les catégories décrivent le coût à un centre inchangé. / Twenty pairs retained without selecting a best point. Categories describe cost at an unchanged centre.</desc>',
        '<rect width="1060" height="'+str(height)+'" fill="white"/><g font-family="sans-serif" font-size="16" fill="#17212b">',
        '<text x="20" y="30">20 témoins / controls → 20 interventions ; aucune adoption / no adoption</text>']
    for index,case in enumerate(result['pairs']):
        parts.append('<text x="20" y="'+str(65+26*index)+'">'+html.escape(case['cell_id']+' : '+case['cost_comparison']['category'])+'</text>')
    parts+=['<text x="20" y="'+str(height-15)+'">Coûts : repère 1e-6 / Costs: 1e-6 marker ; aucune admission / no admission</text></g></svg>']
    return '\n'.join(parts)


def summarize(intervention_path, *, expected_intervention_sha,output):
    """FR : Lire le reçu seul, sans ancien chemin ni import numérique.
    EN: Read the receipt alone, without old path access or numerical imports.
    """
    h14=_s18()._s17()._s16()._h14()
    parent=h14._parent()
    before=_profile()
    doc,path,digest=_s18()._s17()._json_pin(intervention_path,expected_intervention_sha)
    _validate_intervention(doc,before)
    pairs=[]
    for reference,control,row in zip(doc['cases'],doc['controls']['rows'],doc['rows']):
        pairs.append(dict(cell_id=reference['cell_id'],role=reference['role'],original_result=reference['original_result'],
            control=control,intervention=row,cost_comparison=_cost_comparison(reference['original_result'],row['result'])))
    categories=dict(sorted(Counter(pair['cost_comparison']['category'] for pair in pairs).items()))
    result=dict(schema='gar-stellar-rho-step-summary-1',source_profile_before=before,source_profile_after=before,
        intervention_sha256=digest,pairs=pairs,counts=dict(**doc['counts'],pairs=20,cost_categories=categories),
        controls_gate_passed=True,native_modules_imported_by_summarize=False,sources_unchanged=True,inputs_unchanged=True,
        cost_relative_marker=1e-6,reproduction_relative_marker=1e-10,**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before or parent._sha(path)!=digest:
                raise ValueError('Source ou intervention modifiée. / Source or intervention changed.')
        parent._write(out/'report.md',_report(result))
        parent._write(out/'rho-step.svg',_svg(result))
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
    child.add_argument('s18_plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--audit',type=Path,required=True)
    child.add_argument('--expected-audit-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    for command in ('controls','intervene'):
        child=commands.add_parser(command)
        child.add_argument('plan',type=Path)
        child.add_argument('--expected-plan-sha',required=True)
        if command=='intervene':
            child.add_argument('--controls',type=Path,required=True)
        child.add_argument('--output',type=Path,required=True)
    child=commands.add_parser('summarize')
    child.add_argument('intervention',type=Path)
    child.add_argument('--expected-intervention-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='prepare':
            prepare(args.s18_plan,expected_plan_sha=args.expected_plan_sha,audit_path=args.audit,
                expected_audit_sha=args.expected_audit_sha,output=args.output)
        elif args.command=='controls':
            controls(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        elif args.command=='intervene':
            intervene(args.plan,expected_plan_sha=args.expected_plan_sha,controls_path=args.controls,output=args.output)
        else:
            summarize(args.intervention,expected_intervention_sha=args.expected_intervention_sha,output=args.output)
        return 0
    except (_AdapterError,ValueError,OSError,TypeError,KeyError,RuntimeError,RecursionError,OverflowError) as exc:
        print('Essai rho interrompu / Rho-step probe interrupted: '+str(exc),file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
