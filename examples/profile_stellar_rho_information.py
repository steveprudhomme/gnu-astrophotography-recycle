# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Cartographier 400 cellules fictives avec le seul profil rho S19 gelé.
EN: Map 400 synthetic cells with the frozen S19 rho-only profile.

Sixteen bilateral zero gates precede four batches of 96 cells. Original S16
baselines, covariances and results remain references, never replaced. Numerical
failures remain case states; source, cache and resource incidents stop a phase.
Prepare/summarize use JSON and standard libraries without pixels or truth.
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
S19_PATH='examples/probe_stellar_rho_step.py'
S19_SHA='b6564f90cd401f83c09a422b94730428c119a3d680048738ecf43f130e3529a0'
_S19=None


def _s19():
    """FR : Vérifier les octets S19 avant chargement, sans moteur anticipé.
    EN: Verify S19 bytes before loading, without an early numerical engine.
    """
    global _S19
    if _S19 is None:
        path=ROOT/S19_PATH
        for ancestor in (path,*path.parents):
            if ancestor.is_symlink() or getattr(ancestor,'is_junction',lambda:False)():
                raise ValueError('Source liée refusée. / Linked source refused.')
        raw=path.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=S19_SHA:
            raise ValueError('Source S19 différente. / Frozen S19 source differs.')
        spec=importlib.util.spec_from_file_location('_gar_rho_information_s19',path)
        module=importlib.util.module_from_spec(spec)
        exec(compile(raw,str(path),'exec'),module.__dict__)
        _S19=module
    return _S19


def _s16():
    return _s19()._s18()._s17()._s16()


def _profile():
    parent=_s16()._h14()._parent()
    if parent._sha(ROOT/S19_PATH)!=S19_SHA:
        raise ValueError('S19 modifié. / S19 changed.')
    return dict(schema='gar-rho-information-source-profile-1',s19_sha256=S19_SHA,
        s19_profile=_s19()._profile(),tool_sha256=parent._sha(Path(__file__)))


def _flags():
    return dict(truth_opened=False,truth_hashed=False,best_cell_selected=False,warm_starts_used=False,
        new_covariance_computed=False,historical_decisions_changed=False,physical_cause_inferred=False,
        real_images_authorized=False,exact_nonlinear_hessian=False,global_nuisance_minimum_verified=False,
        corrective_recipe_adopted=False,blind_study=False)


def _pins_unique(pins):
    result={}
    for pin in pins:
        if pin['path'] in result and result[pin['path']]!=pin['sha256']:
            raise ValueError('Deux empreintes pour un JSON. / Conflicting hashes for one JSON.')
        result[pin['path']]=pin['sha256']
    return [dict(path=path,sha256=digest) for path,digest in result.items()]


def _bundle(s16_plan, *, expected_plan_sha,comparison_path,expected_comparison_sha,s19_plan,
            expected_s19_plan_sha,intervention_path,expected_intervention_sha):
    """FR : Valider la filiation des 400 anciens résultats et des preuves S19.
    EN: Validate provenance of all 400 historical results and the S19 evidence.
    All readers here access JSON only; embedded pixel paths are not inspected.
    """
    s19=_s19()
    s18=s19._s18()
    s17=s18._s17()
    s16=_s16()
    plan19,path19,profile19=s19._load_plan(s19_plan,expected_s19_plan_sha)
    intervention,pathi,shai=s17._json_pin(intervention_path,expected_intervention_sha)
    s19._validate_intervention(intervention,profile19)
    if (intervention.get('plan_sha256')!=expected_s19_plan_sha.lower()
            or any(not s17._equivalent_strict(intervention.get(key),plan19[key])
                   for key in ('cases','cell_ids','source_references','source_json_pins'))):
        raise ValueError('Intervention sans filiation S19. / Intervention lacks S19 lineage.')
    control_pins=intervention.get('control_json_pins')
    if (not isinstance(control_pins,list) or len(control_pins)!=2
            or [Path(pin['path']).name for pin in control_pins]!=['controls.json','controls-seal.json']):
        raise ValueError('Références témoins S19 absentes. / Missing S19 control references.')
    control_dir=s16._local(control_pins[0]['path'],json_only=True).parent
    controls,actual_pins=s19._read_controls(control_dir,plan19,expected_s19_plan_sha.lower(),profile19)
    if (not s17._equivalent_strict(control_pins,actual_pins)
            or not s17._equivalent_strict(controls,intervention['controls'])):
        raise ValueError('Témoins S19 différents. / S19 controls differ.')
    ref18=plan19['source_references']['s18_plan']
    plan18,_,_=s18._load_plan(s16._local(ref18['path'],json_only=True),ref18['sha256'])
    ref17=plan18['source_references']['s17_plan']
    plan17,_,profile17=s17._load_plan(s16._local(ref17['path'],json_only=True),ref17['sha256'])
    refs17=plan17['source_references']
    parent=s16._h14()._parent()
    if (s16._relative_path(parent._safe_local(s16_plan))!=refs17['s16_plan']['path']
            or expected_plan_sha.lower()!=refs17['s16_plan']['sha256']
            or s16._relative_path(parent._safe_local(comparison_path))!=refs17['comparison']['path']
            or expected_comparison_sha.lower()!=refs17['comparison']['sha256']):
        raise ValueError('Références S16 substituées. / S16 references substituted.')
    bundle16=s17._bundle(s16_plan,expected_plan_sha=expected_plan_sha,zero_path=s16._local(refs17['zero_path']),
        profiles=[s16._local(path) for path in refs17['profile_dirs']],comparison_path=comparison_path,
        expected_comparison_sha=expected_comparison_sha,profile=profile17)
    plan16=bundle16['s16_plan']
    comparison,pathc,shac=s17._json_pin(comparison_path,expected_comparison_sha)
    historical=[]
    for problem in comparison['problems']:
        for row in problem['cells']:
            raw=copy.deepcopy(row['result'])
            raw.pop('profile_minus_quadratic')
            historical.append(dict(cell_id=row['cell_id'],original_result=raw))
    if len(historical)!=400 or len({row['cell_id'] for row in historical})!=400:
        raise ValueError('400 références uniques requises. / 400 unique references required.')
    refs=dict(s16_plan=copy.deepcopy(refs17['s16_plan']),comparison=dict(path=s16._relative_path(pathc),sha256=shac),
        s19_plan=dict(path=s16._relative_path(path19),sha256=expected_s19_plan_sha.lower()),
        intervention=dict(path=s16._relative_path(pathi),sha256=shai))
    pins=_pins_unique(bundle16['source_json_pins']+plan19['source_json_pins']+actual_pins+list(refs.values()))
    return dict(source_references=refs,source_json_pins=pins,bank_path=plan16['bank_path'],
        images=copy.deepcopy(plan16['images']),historical_cells=historical,
        grid_offsets=list(s16.GRID),nonzero_order=[list(delta) for delta in s16.NONZERO],group_order=plan16['group_order'])


def prepare(s16_plan, *, expected_plan_sha,comparison_path,expected_comparison_sha,s19_plan,
            expected_s19_plan_sha,intervention_path,expected_intervention_sha,output):
    """FR : Épingler les quatre images, sans les ouvrir ou lire la vérité.
    EN: Pin four images without opening them or reading generator truth.
    """
    h14=_s16()._h14()
    parent=h14._parent()
    before=_profile()
    bundle=_bundle(s16_plan,expected_plan_sha=expected_plan_sha,comparison_path=comparison_path,
        expected_comparison_sha=expected_comparison_sha,s19_plan=s19_plan,expected_s19_plan_sha=expected_s19_plan_sha,
        intervention_path=intervention_path,expected_intervention_sha=expected_intervention_sha)
    result=dict(schema='gar-stellar-rho-information-plan-1',source_profile=before,**bundle,
        starts='original_s16_baseline_nuisances',pixels_read=False,known_public_design=True,
        counts=dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,total_cells=400),**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before:
                raise ValueError('Sources modifiées. / Sources changed.')
            _s19()._s18()._s17()._check_json_pins(result['source_json_pins'])
        h14._save_completed(out,'plan.json',result,integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,'plan.json',result,exc)
        h14._write_failure(out,exc)
        raise


def _load_plan(plan_path,expected_plan_sha):
    s17=_s19()._s18()._s17()
    s16=_s16()
    plan,path,digest=s17._json_pin(plan_path,expected_plan_sha)
    profile=_profile()
    if (plan.get('schema')!='gar-stellar-rho-information-plan-1'
            or any(plan.get(key) is not True for key in ('complete','products_valid','known_public_design'))
            or type(plan.get('exit_code')) is not int or plan['exit_code']!=0
            or plan.get('source_profile')!=profile or plan.get('pixels_read') is not False
            or plan.get('starts')!='original_s16_baseline_nuisances'
            or any(plan.get(key) is not value for key,value in _flags().items())
            or not s17._equivalent_strict(plan.get('counts'),dict(images=4,problems=16,zero_cells=16,nonzero_cells=384,total_cells=400))):
        raise ValueError('Plan de carte rho invalide. / Invalid rho map plan.')
    refs=plan['source_references']
    bundle=_bundle(s16._local(refs['s16_plan']['path'],json_only=True),expected_plan_sha=refs['s16_plan']['sha256'],
        comparison_path=s16._local(refs['comparison']['path'],json_only=True),expected_comparison_sha=refs['comparison']['sha256'],
        s19_plan=s16._local(refs['s19_plan']['path'],json_only=True),expected_s19_plan_sha=refs['s19_plan']['sha256'],
        intervention_path=s16._local(refs['intervention']['path'],json_only=True),expected_intervention_sha=refs['intervention']['sha256'])
    if any(not s17._equivalent_strict(plan.get(key),value) for key,value in bundle.items()):
        raise ValueError('Sélection ou résultats historiques modifiés. / Selection or historical results changed.')
    return plan,path,profile


def _entries(plan, *, zero_only,image_index=None):
    return _s16()._entries(plan,zero_only=zero_only,image_index=image_index)


def _reference(plan,entry):
    found=[row['original_result'] for row in plan['historical_cells'] if row['cell_id']==entry['cell_id']]
    if len(found)!=1:
        raise ValueError('Référence historique ambiguë. / Ambiguous historical reference.')
    return found[0]


class _CellIncident(Exception):
    def __init__(self,message,records):
        super().__init__(message)
        self.records=records


def _fit_cell(engine,context,entry,baseline,old_result):
    """FR : Réutiliser exactement l'adaptateur S19 avec un cache neuf.
    EN: Reuse exactly the S19 adapter with a fresh cache for this cell.
    """
    refs=[]
    records=[]
    copied=SimpleNamespace(**engine.__dict__)
    copied.least_squares=_s19()._adapter(engine.least_squares,mode='rho_absolute',retained=refs,records=records)
    try:
        result=_s16()._fit_profile_cell(copied,context,baseline,entry['delta_pixels'],group=entry['group_index'])
        if len(records)>1 or len(refs)>1:
            raise _s19()._AdapterError('Un seul TRF par cellule. / Only one TRF per cell.')
        if records and not _s19()._s18()._s17()._equivalent_strict(records[0]['initial'],old_result['initial_nuisance']):
            raise _s19()._AdapterError('Départ de baseline modifié. / Baseline start changed.')
        diagnostic=_s19()._extract_new_diagnostics(refs[0] if refs else None,result,baseline)
        return dict(result=result,adapter_records=records,diagnostic=diagnostic)
    except Exception as exc:
        raise _CellIncident(type(exc).__name__+': '+str(exc),records) from exc


def _zero_checks(row,baseline):
    """FR : Porte bilatérale, incluant une amélioration hors repère.
    EN: Bilateral gate, including an improvement outside the marker.
    """
    q0=baseline['weighted_rss']
    reconstructed=row['baseline_reconstructed_Q']
    cell=row.get('result')
    q=None if not isinstance(cell,dict) else cell.get('Q_final')
    finite=lambda value:type(value) in (int,float) and math.isfinite(value) and value>=0
    agreement=bool(finite(q) and _s16()._gate(q,q0))
    passed=bool(isinstance(cell,dict) and cell.get('status')=='computed' and cell.get('nonlinear_success') is True and agreement)
    relation=('agreement_within_marker' if agreement else ('lower_outside_marker' if finite(q) and q<q0
        else 'higher_outside_marker' if finite(q) and q>q0 else 'failed_or_missing'))
    reasons=[]
    if not isinstance(cell,dict) or cell.get('status')!='computed':
        reasons.append('cell_not_computed')
    if not isinstance(cell,dict) or cell.get('nonlinear_success') is not True:
        reasons.append('nonlinear_success_not_recorded')
    if not agreement:
        reasons.append('cost_outside_marker' if finite(q) else 'cost_missing')
    return dict(historical_Q0=q0,baseline_reconstruction_passed=finite(reconstructed) and _s16()._gate(reconstructed,q0),
        baseline_reconstruction_signed_delta_Q=reconstructed-q0 if finite(reconstructed) else None,
        zero_reproduction_passed=passed,zero_cost_agreement=agreement,zero_gate_failure_reasons=reasons,
        zero_signed_delta_Q=q-q0 if finite(q) else None,zero_relation=relation)


def _counts(rows):
    states=Counter(row['result']['status'] for row in rows)
    return dict(cells=len(rows),states={state:states[state] for state in ('computed','failed','not_executable')},
        nuisance_fits=sum(len(row['adapter_records']) for row in rows),
        residual_calls=sum(row['result']['residual_calls'] for row in rows),
        complete_diagnostics=sum(row['diagnostic']['complete'] is True for row in rows))


def _validate_cell(row,entry,plan, *, zero_only):
    """FR : Revalider paramètres, coûts et portes depuis les seuls champs reçus.
    EN: Revalidate parameters, costs and gates from received fields alone.
    Numeric failure is a preserved state, not silently promoted to convergence.
    """
    s16=_s16()
    s19=_s19()
    same=s19._s18()._s17()._equivalent_strict
    if any(not same(row.get(key),value) for key,value in entry.items()):
        raise ValueError('Cellule substituée. / Cell substituted.')
    image=plan['images'][entry['image_index']]
    baseline=image['baselines'][entry['group_index']]['result']
    old=_reference(plan,entry)
    cell=row.get('result')
    if (not isinstance(cell,dict) or set(cell)!=set(old) or cell.get('status') not in ('computed','failed','not_executable')
            or type(cell.get('residual_calls')) is not int or not 0<=cell['residual_calls']<=4000
            or cell.get('global_nuisance_minimum_verified') is not False):
        raise ValueError('Résultat de cellule mal formé. / Malformed cell result.')
    guide=[image['descriptor']['guide'][key] for key in ('x','y')]
    centre=[baseline['centre_native_pixels'][i]+entry['delta_pixels'][i] for i in range(2)]
    initial=[math.log(baseline['shape']['sigma_x']),math.log(baseline['shape']['sigma_y']),float(baseline['shape']['rho'])]
    outside=any(abs(centre[i]-guide[i])>6 for i in range(2))
    expected=dict(delta_pixels=entry['delta_pixels'],held_centre_native_pixels=centre,initial_nuisance=initial,
        baseline_coefficients=baseline['coefficients'],historical_degrees_of_freedom=baseline['degrees_of_freedom'],
        nuisance_parameter_count=7,fixed_centre_parameter_count=2,
        centre_on_original_bound=any(abs(centre[i]-guide[i])==6 for i in range(2)),
        quadratic=s16._cell_quadratic(baseline,entry['delta_pixels'],guide))
    if any(not same(cell.get(key),value) for key,value in expected.items()) or (cell['status']=='not_executable')!=outside:
        raise ValueError('Contrat du centre altéré. / Fixed-centre contract altered.')
    reconstruction=row.get('baseline_reconstructed_Q')
    if (type(reconstruction) not in (int,float) or not math.isfinite(reconstruction) or reconstruction<0
            or not s16._gate(reconstruction,baseline['weighted_rss'])
            or row.get('baseline_reconstruction_passed') is not True):
        raise ValueError('Reconstruction non reproduite. / Reconstruction not reproduced.')
    for name in ('Q_fixed_nuisance','Q_initial_projection','Q_final'):
        value=cell[name]
        if value is not None and (type(value) not in (int,float) or not math.isfinite(value) or value<0):
            raise ValueError('Coût présent invalide. / Invalid present cost.')
    if cell['Q_final'] is not None:
        if (cell.get('valid_pixel_count')!=baseline['degrees_of_freedom']+9
                or type(cell.get('valid_pixel_count')) is not int
                or not same(cell.get('delta_Q'),cell['Q_final']-baseline['weighted_rss'])
                or type(cell.get('nonlinear_success')) is not bool
                or not s19._vector(cell.get('final_coefficients'),4)
                or not isinstance(cell.get('final_shape'),dict) or set(cell['final_shape'])!={'sigma_x','sigma_y','rho'}):
            raise ValueError('Nuisances ou coût final incohérents. / Inconsistent final nuisance or cost.')
        shape=cell['final_shape']
        if (not all(type(v) in (int,float) and math.isfinite(v) for v in shape.values())
                or cell['final_coefficients'][0]<0 or not .5<=shape['sigma_x']<=4 or not .5<=shape['sigma_y']<=4 or not -.8<=shape['rho']<=.8):
            raise ValueError('Nuisances finales hors bornes. / Final nuisances outside bounds.')
        for name,size in (('linear_active_bounds',4),('nonlinear_active_bounds',3)):
            if not s19._vector(cell.get(name),size) or any(flag not in (-1,0,1) for flag in cell[name]):
                raise ValueError('Bornes présentes invalides. / Invalid present bounds.')
    if cell['status']=='computed' and (cell['Q_final'] is None or cell['nonlinear_success'] is not True):
        raise ValueError('Succès calculé incohérent. / Inconsistent computed success.')
    s19._validate_adapter_records(row.get('adapter_records'),cell,dict(original_result=old),'rho_absolute')
    diagnostic=row.get('diagnostic')
    if (not isinstance(diagnostic,dict) or diagnostic.get('status') not in ('complete','partial','unavailable','invalid')
            or type(diagnostic.get('complete')) is not bool):
        raise ValueError('Diagnostic non déclaré. / Undeclared diagnostic.')
    if diagnostic['complete']:
        checks=s19._validate_new_diagnostics(diagnostic.get('fields'),cell,baseline)
        if (diagnostic['status']!='complete' or diagnostic.get('missing_fields')!=[] or diagnostic.get('errors')!=[]
                or not same(checks,diagnostic.get('checks'))):
            raise ValueError('Diagnostic complet incohérent. / Inconsistent complete diagnostic.')
    elif not isinstance(diagnostic.get('missing_fields'),list) or not isinstance(diagnostic.get('errors'),list):
        raise ValueError('Absence diagnostique non expliquée. / Unexplained missing diagnostics.')
    data=diagnostic.get('fields',{})
    if isinstance(data,dict) and type(data.get('nfev')) is int and type(data.get('njev')) is int and cell['Q_final'] is not None:
        if (len(row['adapter_records'])!=1 or len(row['adapter_records'][0]['jacobians'])!=data['njev']
                or row['adapter_records'][0]['observed_residual_calls']!=data['nfev']+6*data['njev']):
            raise ValueError('Registre des appels différent. / Residual-call ledger differs.')
    if zero_only:
        checks=_zero_checks(row,baseline)
        if any(not same(row.get(key),value) for key,value in checks.items()) or not checks['zero_reproduction_passed']:
            raise ValueError('Porte zéro bilatérale non reproduite. / Bilateral zero gate not reproduced.')
    elif row.get('zero_reproduction_passed') is not None:
        raise ValueError('Cellule non nulle étiquetée zéro. / Nonzero cell labelled zero.')


def _read_product(directory,stem,plan,expected_sha,before, *, image_index=None):
    s17=_s19()._s18()._s17()
    parent=_s16()._h14()._parent()
    directory=parent._safe_local(directory)
    if parent._safe_local(directory/'failure.json').exists():
        raise ValueError('Phase interrompue. / Phase has a failure marker.')
    seal,seal_path,seal_sha=s17._json_pin(directory/(stem+'-seal.json'))
    product,path,digest=s17._json_pin(directory/(stem+'.json'),seal.get('product_sha256'))
    expected=_entries(plan,zero_only=stem=='zero',image_index=image_index)
    valid_index=lambda value:value is None if image_index is None else type(value) is int and value==image_index
    if (seal.get('schema')!='gar-stellar-rho-information-'+stem+'-seal-1'
            or any(seal.get(key) is not True for key in ('complete','products_valid'))
            or type(seal.get('exit_code')) is not int or seal['exit_code']!=0
            or seal.get('plan_sha256')!=expected_sha.lower() or not valid_index(seal.get('image_index'))
            or seal.get('cell_ids')!=[entry['cell_id'] for entry in expected]):
        raise ValueError('Sceau de carte invalide. / Invalid map seal.')
    if (product.get('schema')!='gar-stellar-rho-information-'+stem+'-1'
            or any(product.get(key) is not True for key in ('complete','products_valid','zero_gate_passed',
                'sources_unchanged','inputs_unchanged','parent_application_unchanged'))
            or type(product.get('exit_code')) is not int or product['exit_code']!=0
            or product.get('source_profile_before')!=before or product.get('source_profile_after')!=before
            or product.get('plan_sha256')!=expected_sha.lower() or not valid_index(product.get('image_index'))
            or any(product.get(key) is not value for key,value in _flags().items())
            or not isinstance(product.get('cells'),list) or len(product['cells'])!=len(expected)
            or (stem=='zero' and product.get('zero_product_pins')!=[])):
        raise ValueError('Produit de carte incomplet. / Incomplete map product.')
    for row,entry in zip(product['cells'],expected):
        _validate_cell(row,entry,plan,zero_only=stem=='zero')
    if not s17._equivalent_strict(product.get('counts'),_counts(product['cells'])):
        raise ValueError('Comptage de carte différent. / Map counts differ.')
    return product,[dict(path=_s16()._relative_path(p),sha256=d) for p,d in ((path,digest),(seal_path,seal_sha))]


def _run(plan_path, *, expected_plan_sha,output,zero_path=None,image_index=None):
    s16=_s16()
    h14=s16._h14()
    parent=h14._parent()
    plan,path,before=_load_plan(plan_path,expected_plan_sha)
    zero_only=image_index is None
    stem='zero' if zero_only else 'profile'
    zero_pins=[]
    if not zero_only:
        if type(image_index) is not int or image_index not in range(4) or zero_path is None:
            raise ValueError('Indice 0..3 et porte zéro requis. / Index 0..3 and zero gate required.')
        _,zero_pins=_read_product(zero_path,'zero',plan,expected_plan_sha,before)
    entries=_entries(plan,zero_only=zero_only,image_index=image_index)
    engine=h14._engines()
    application=h14._parent_snapshot(engine)
    objects={name:getattr(engine,name) for name in ('least_squares','lsq_linear','np','prf')}
    out=parent._new(output)
    rows=[]
    cache={}
    reconstructed={}
    result=None
    seal=None
    started=time.monotonic()
    try:
        with parent._safe_local(out/'progress.jsonl').open('x',encoding='utf-8',newline='\n') as stream:
            for entry in entries:
                s16._budget(started)
                index=entry['image_index']
                image=plan['images'][index]
                descriptor=image['descriptor']
                if index not in cache:
                    pixels=h14._read_image(s16._local(plan['bank_path']),descriptor)
                    context=h14._context(engine,pixels,descriptor['guide'])
                    cache[index]=dict(pixels=pixels,context=context,snapshot=h14._snapshot(context),
                        pixel_sha256=hashlib.sha256(pixels.tobytes()).hexdigest(),descriptor=descriptor)
                item=cache[index]
                baseline=image['baselines'][entry['group_index']]['result']
                key=(index,entry['group_index'])
                if key not in reconstructed:
                    reconstructed[key]=s16._baseline_reconstruction(engine,item['context'],baseline,group=entry['group_index'])
                reconstruction=reconstructed[key]
                row=dict(**entry,baseline_reconstructed_Q=reconstruction,baseline_reconstruction_passed=s16._gate(reconstruction,baseline['weighted_rss']),
                    zero_reproduction_passed=None)
                try:
                    if not row['baseline_reconstruction_passed']:
                        raise ValueError('Baseline reconstruite non reproduite. / Reconstructed baseline not reproduced.')
                    row.update(_fit_cell(engine,item['context'],entry,baseline,_reference(plan,entry)))
                except Exception as exc:
                    row.update(result=None,diagnostic=None,status='interrupted',reason=type(exc).__name__+': '+str(exc),
                        adapter_records=exc.records if isinstance(exc,_CellIncident) else [])
                    rows.append(row)
                    stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush()
                    raise
                if zero_only:
                    row.update(_zero_checks(row,baseline))
                rows.append(row)
                stream.write(json.dumps(row,ensure_ascii=False,allow_nan=False)+'\n');stream.flush()
                h14._check_parent(engine,application)
                if any(getattr(engine,name) is not obj for name,obj in objects.items()) or h14._snapshot(item['context'])!=item['snapshot']:
                    raise ValueError('Contexte ou parent modifié. / Context or parent changed.')
                if zero_only and not row['zero_reproduction_passed']:
                    raise ValueError('Zéro non reproduit, baisse incluse. / Zero not reproduced, including a decrease.')
                _validate_cell(row,entry,plan,zero_only=zero_only)
        if len(rows)!=len(entries):
            raise ValueError('Registre de phase incomplet. / Incomplete phase ledger.')
        result=dict(schema='gar-stellar-rho-information-'+stem+'-1',source_profile_before=before,source_profile_after=before,
            plan_sha256=expected_plan_sha.lower(),image_index=image_index,zero_gate_passed=True,cells=rows,counts=_counts(rows),
            zero_product_pins=zero_pins,parent_application_unchanged=True,sources_unchanged=True,inputs_unchanged=True,
            numerical_environment=h14._numeric_environment(),**_flags())
        def integrity():
            if _profile()!=before or parent._sha(path)!=expected_plan_sha.lower():
                raise ValueError('Source ou plan modifié. / Source or plan changed.')
            _s19()._s18()._s17()._check_json_pins(plan['source_json_pins']+zero_pins)
            h14._check_parent(engine,application)
            if any(getattr(engine,name) is not obj for name,obj in objects.items()):
                raise ValueError('Objet parent modifié. / Parent object changed.')
            for item in cache.values():
                if (h14._snapshot(item['context'])!=item['snapshot']
                        or hashlib.sha256(item['pixels'].tobytes()).hexdigest()!=item['pixel_sha256']):
                    raise ValueError('Tableau mémoire modifié. / In-memory array changed.')
                location=parent._safe_local(s16._local(plan['bank_path'])/item['descriptor']['path'])
                if parent._sha(location)!=item['descriptor']['sha256']:
                    raise ValueError('NPY choisi modifié. / Selected NPY changed.')
        h14._save_completed(out,stem+'.json',result,integrity)
        digest=parent._sha(parent._safe_local(out/(stem+'.json')))
        seal=dict(schema='gar-stellar-rho-information-'+stem+'-seal-1',plan_sha256=expected_plan_sha.lower(),
            product_sha256=digest,image_index=image_index,cell_ids=[entry['cell_id'] for entry in entries])
        def seal_integrity():
            integrity()
            if parent._sha(parent._safe_local(out/(stem+'.json')))!=digest:
                raise ValueError('Produit modifié après écriture. / Product changed after writing.')
        h14._save_completed(out,stem+'-seal.json',seal,seal_integrity)
        return result
    except Exception as exc:
        h14._invalidate_created(out,stem+'.json',result,exc)
        h14._invalidate_created(out,stem+'-seal.json',seal,exc)
        done={row['cell_id'] for row in rows}
        pending=[dict(**entry,reason='phase_interrupted: '+type(exc).__name__) for entry in entries if entry['cell_id'] not in done]
        blocked=[dict(**entry,reason='zero_gate_not_passed') for entry in _entries(plan,zero_only=False)] if zero_only else []
        h14._write_failure(out,exc,cells=rows,unprocessed_cells=pending,blocked_nonzero_cells=blocked)
        raise


def zero(plan_path, *, expected_plan_sha,output):
    """FR : Les seize zéros sont inclus dans les 400 ajustements maximum.
    EN: Sixteen zeros are included in the maximum 400 fits.
    """
    return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output)


def profile(plan_path, *, expected_plan_sha,zero_path,image_index,output):
    """FR : Traiter 96 cellules, jamais depuis un zéro réoptimisé.
    EN: Process 96 cells, never starting from a reoptimised zero.
    """
    return _run(plan_path,expected_plan_sha=expected_plan_sha,output=output,zero_path=zero_path,image_index=image_index)


def _paired(row,entry,plan,phase_pin):
    """FR : Garder l'ancien coût et la portée GN locale sans nouvelle covariance.
    EN: Retain the historical cost and local GN scope without new covariance.
    Full per-Jacobian stencils remain in the sealed phase, not duplicated here.
    """
    s16=_s16()
    old=_reference(plan,entry)
    image=plan['images'][entry['image_index']]
    baseline=image['baselines'][entry['group_index']]['result']
    guide=[image['descriptor']['guide'][key] for key in ('x','y')]
    quadratic=s16._cell_quadratic(baseline,entry['delta_pixels'],guide)
    cell=copy.deepcopy(row['result'])
    final=cell['Q_final']
    observed=None if final is None else final-baseline['weighted_rss']
    available=quadratic['available'] and cell['status']=='computed' and cell['nonlinear_success'] is True
    predicted=quadratic['predicted_delta_Q']
    compensation=dict(linear_projection_change=None if cell['Q_initial_projection'] is None or cell['Q_fixed_nuisance'] is None
        else cell['Q_initial_projection']-cell['Q_fixed_nuisance'],
        nonlinear_change=None if final is None or cell['Q_initial_projection'] is None else final-cell['Q_initial_projection'],
        total_nuisance_change=None if final is None or cell['Q_fixed_nuisance'] is None else final-cell['Q_fixed_nuisance'])
    return dict(**entry,result=cell,original_result=copy.deepcopy(old),diagnostic=copy.deepcopy(row['diagnostic']),
        baseline_reconstructed_Q=row['baseline_reconstructed_Q'],historical_Q0=baseline['weighted_rss'],
        cost_comparison=_s19()._cost_comparison(old,cell),compensation=compensation,observed_delta_Q=observed,
        historical_quadratic=quadratic,profile_minus_quadratic=observed-predicted if available else None,
        gn_comparison_status='local_recipe_conditional' if available else 'unknown',
        gn_comparison_reason=None if available else ('cell_not_computed' if cell['status']!='computed' else quadratic.get('reason')),
        phase_product_pin=copy.deepcopy(phase_pin),full_adapter_stencils_retained_in_phase=True,
        adapter_counts=dict(trf_calls=sum(record['trf_calls'] for record in row['adapter_records']),
            observed_residual_calls=sum(record['observed_residual_calls'] for record in row['adapter_records']),
            jacobians=sum(len(record['jacobians']) for record in row['adapter_records'])))


def _report(result):
    lines=['# Carte H2, profil rho séparé / H2 map, separate rho profile','',
        'Domaine fictif S16 connu, sans généralisation. / Known S16 synthetic domain, without generalisation.',
        'Seize zéros bilatéraux précèdent 384 cellules. / Sixteen bilateral zeros precede 384 cells.','',
        '| Objet / Item | Nombre / Count |','|---|---:|']
    for key in ('images','problems','zero_cells','nonzero_cells','cells','nuisance_fits','free_centre_fits','unknown_quadratic'):
        lines.append('| '+key+' | '+str(result['counts'][key])+' |')
    for state,count in result['counts']['states'].items():
        lines.append('| '+state+' | '+str(count)+' |')
    lines+=['','Toutes les cellules restent appariées à S16 ; aucune meilleure position choisie.',
        'All cells remain paired with S16; no best position is selected.',
        'Q fixe conserve les coefficients ; la projection initiale résout quatre termes linéaires.',
        'Fixed Q retains coefficients; initial projection solves four linear terms.',
        'Q final provient de la recette S19, sous réserve de ses arrêts et diagnostics.',
        'Final Q comes from the S19 recipe, conditional on its stops and diagnostics.',
        'Les départs restent ceux des baselines originales, jamais d’un zéro ajusté ou d’une voisine.',
        'Starts remain original baseline nuisances, never a fitted zero or a neighbouring cell.',
        'Q0, Cc et I=max(1,Q0/(N-9)) restent historiques ; Gauss–Newton est local, pas un Hessien exact.',
        'Q0, Cc and I=max(1,Q0/(N-9)) remain historical; Gauss–Newton is local, not an exact Hessian.',
        'Les données GN absentes restent inconnues ; aucune égalité globale entre profil et prédiction n’est exigée.',
        'Missing GN information stays unknown; no global equality of profile and prediction is required.',
        'Les stencils complets restent dans les phases scellées, référencées par chemin et empreinte.',
        'Complete stencils remain in sealed phases, referenced by path and hash.',
        'Les coins c0/c7 changent phase, largeur et flux ensemble ; aucune attribution séparée.',
        'Corners c0/c7 change phase, width and flux together; no separate attribution.',
        'Les nouveaux minima ne sont pas certifiés ; aucune covariance, admission, probabilité ou cause physique.',
        'New minima are not certified; no covariance, admission, probability or physical cause.',
        'H2 réel et grande fouille restent différés ; aucune recette corrective adoptée.',
        'Real H2 and general search remain deferred; no corrective recipe adopted.']
    return '\n'.join(lines)


def _svg(result):
    # FR : Une cellule défaillante conserve son coût dans le JSON, pas une
    # apparence de surface convergée dans l'illustration.
    # EN: A failed cell retains its cost in JSON, never the appearance of a
    # converged surface value in the illustration.
    display=dict(problems=[dict(image_id=problem['image_id'],group_id=problem['group_id'],
        cells=[dict(delta_pixels=row['delta_pixels'],result=dict(delta_Q=row['observed_delta_Q']
            if row['result']['status']=='computed' else None)) for row in problem['cells']]) for problem in result['problems']])
    rendered=_s16()._svg(display)
    return rendered.replace('inconnues notées ? /','échecs ou inconnues notés ? /').replace('unknown shown as ?', 'failed or unknown shown as ?')


def summarize(plan_path, *, expected_plan_sha,zero_path,profiles,output):
    """FR : Assembler les 400 états et les coûts appariés, en bibliothèque standard.
    EN: Assemble all 400 states and paired costs using standard libraries only.
    Historical GN algebra is reused without any model, pixel or gradient call.
    """
    s16=_s16()
    h14=s16._h14()
    parent=h14._parent()
    plan,path,before=_load_plan(plan_path,expected_plan_sha)
    zeros,zero_pins=_read_product(zero_path,'zero',plan,expected_plan_sha,before)
    if (not isinstance(profiles,(list,tuple)) or len(profiles)!=4
            or len({str(parent._safe_local(directory)) for directory in profiles})!=4):
        raise ValueError('Quatre dossiers de profil distincts requis. / Four distinct profile directories required.')
    rows=list(zeros['cells'])
    pins=list(zero_pins)
    source_by_id={row['cell_id']:zero_pins[0] for row in rows}
    for index,directory in enumerate(profiles):
        product,product_pins=_read_product(directory,'profile',plan,expected_plan_sha,before,image_index=index)
        if product.get('zero_product_pins')!=zero_pins:
            raise ValueError('Autre porte zéro utilisée. / Different zero gate used.')
        rows.extend(product['cells'])
        pins.extend(product_pins)
        source_by_id.update({row['cell_id']:product_pins[0] for row in product['cells']})
    if len(rows)!=400 or len({row['cell_id'] for row in rows})!=400:
        raise ValueError('400 états uniques requis. / 400 unique states required.')
    lookup={row['cell_id']:row for row in rows}
    problems=[]
    all_pairs=[]
    for image in plan['images']:
        for group_index,baseline in enumerate(image['baselines']):
            cells=[]
            for x in s16.GRID:
                for y in s16.GRID:
                    entry=dict(cell_id=s16._cell_id(image['image_index'],baseline['group_id'],(x,y)),image_index=image['image_index'],
                        image_id=image['descriptor']['image_id'],group_id=baseline['group_id'],group_index=group_index,delta_pixels=[x,y])
                    pair=_paired(lookup[entry['cell_id']],entry,plan,source_by_id[entry['cell_id']])
                    cells.append(pair)
                    all_pairs.append(pair)
            problems.append(dict(image_index=image['image_index'],image_id=image['descriptor']['image_id'],
                group_id=baseline['group_id'],baseline=copy.deepcopy(baseline['result']),cells=cells))
    algebra=s16._algebra_controls()
    if not all(control['answers_match'] for control in algebra):
        raise ValueError('Contrôle algébrique erroné. / Incorrect algebraic control.')
    counts=dict(**_counts(rows),images=4,problems=16,zero_cells=16,nonzero_cells=384,free_centre_fits=0,
        unknown_quadratic=sum(pair['gn_comparison_status']=='unknown' for pair in all_pairs),
        cost_categories=dict(sorted(Counter(pair['cost_comparison']['category'] for pair in all_pairs).items())))
    result=dict(schema='gar-stellar-rho-information-summary-1',source_profile_before=before,source_profile_after=before,
        plan_sha256=expected_plan_sha.lower(),counts=counts,problems=problems,algebra_controls=algebra,
        zero_gate_passed=True,sealed_phase_pins=pins,native_modules_imported_by_summarize=False,
        sources_unchanged=True,inputs_unchanged=True,**_flags())
    out=parent._new(output)
    try:
        def integrity():
            if _profile()!=before or parent._sha(path)!=expected_plan_sha.lower():
                raise ValueError('Sources ou plan modifiés. / Sources or plan changed.')
            _s19()._s18()._s17()._check_json_pins(plan['source_json_pins']+pins)
        parent._write(out/'report.md',_report(result))
        # FR : Le renderer S16 montre toutes les cellules, sans classement.
        # EN: The S16 renderer displays every cell without ranking or selection.
        parent._write(out/'surface.svg',_svg(result))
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
    child.add_argument('s16_plan',type=Path)
    child.add_argument('--expected-plan-sha',required=True)
    child.add_argument('--comparison',type=Path,required=True)
    child.add_argument('--expected-comparison-sha',required=True)
    child.add_argument('--s19-plan',type=Path,required=True)
    child.add_argument('--expected-s19-plan-sha',required=True)
    child.add_argument('--intervention',type=Path,required=True)
    child.add_argument('--expected-intervention-sha',required=True)
    child.add_argument('--output',type=Path,required=True)
    for command in ('zero','profile','summarize'):
        child=commands.add_parser(command)
        child.add_argument('plan',type=Path)
        child.add_argument('--expected-plan-sha',required=True)
        child.add_argument('--output',type=Path,required=True)
        if command!='zero':
            child.add_argument('--zero',type=Path,required=True)
        if command=='profile':
            child.add_argument('--image-index',type=int,choices=range(4),required=True)
        elif command=='summarize':
            child.add_argument('--profiles',nargs=4,type=Path,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command=='prepare':
            prepare(args.s16_plan,expected_plan_sha=args.expected_plan_sha,comparison_path=args.comparison,
                expected_comparison_sha=args.expected_comparison_sha,s19_plan=args.s19_plan,
                expected_s19_plan_sha=args.expected_s19_plan_sha,intervention_path=args.intervention,
                expected_intervention_sha=args.expected_intervention_sha,output=args.output)
        elif args.command=='zero':
            zero(args.plan,expected_plan_sha=args.expected_plan_sha,output=args.output)
        elif args.command=='profile':
            profile(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,image_index=args.image_index,output=args.output)
        else:
            summarize(args.plan,expected_plan_sha=args.expected_plan_sha,zero_path=args.zero,profiles=args.profiles,output=args.output)
        return 0
    except (_CellIncident,ValueError,OSError,TypeError,KeyError,RuntimeError,RecursionError,OverflowError) as exc:
        print('Carte rho interrompue / Rho information map interrupted: '+str(exc),file=sys.stderr)
        return 2


if __name__=='__main__':
    raise SystemExit(main())
