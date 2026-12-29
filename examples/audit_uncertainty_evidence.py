# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Auditer les preuves enregistrées des conditions d’incertitude.
EN: Audit recorded evidence for uncertainty conditions.
Only standard-library JSON readers are used; no historical module is imported.
"""
import argparse
import copy
import hashlib
import json
import math
import os
from pathlib import Path, PureWindowsPath
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
BASE=Path(os.environ.get('GAR_BENCHMARK_BASE',str(ROOT))).absolute()
GRID=(-.5,-.25,0.,.25,.5)
RADII_SQUARED=(0.,.0625,.125,.25,.3125,.5)
FACTORS=(.5,.25,.125,.0625)
ROLES=('reference','witness')
PREREQUISITES=('rank','condition','convergence','bounds','historical_scale','centre_covariance')
SHA=re.compile(r'[0-9a-fA-F]{64}\Z')
S23_SOURCE_SHA='c4f125f20a5cecd3abc688060f285816605954821855ae5ce0696dfb562f2e1c'
S24_SOURCE_SHA='df0a8d605b139ae2dd16d9dde016bb97807571622d359436d4ac7bb37f3e49d1'
S27_SOURCE_SHA='bbfcc66743135556a470166ec81feac5d1c7dd20b9626c0715a56096d87eb084'
PRIMITIVE_SHA='b3f7e275c6b929a79dbb4f072e128cca613e605075a59650304e27255b53f6cf'
_READ_PINS={}

# FR : Contrôles JSON repris textuellement ; aucun ancien pilote importé.
# EN: JSON checks retained as text; no historical driver is imported.
def _safe(path,*,json_only=True):
    """FR : Refuser liens et autres supports avant ouverture.
    EN: Refuse links and other drives before opening a path.
    """
    path=Path(path)
    if '..' in path.parts or (PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:'):
        raise ValueError('Chemin hors périmètre. / Path outside scope.')
    if not path.is_absolute():path=BASE/path
    path=Path(os.path.abspath(path))
    if PureWindowsPath(path).drive and PureWindowsPath(path).drive.lower()!='c:':
        raise ValueError('Copie locale C: requise. / Local C: copy required.')
    if not path.is_relative_to(BASE/'local') or json_only and path.suffix.lower()!='.json':raise ValueError('JSON local requis. / Local JSON required.')
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Lien refusé. / Link refused.')
    return path

def _hash(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def _source_hash(path):
    """FR : Vérifier les parents avant de lire les octets du source.
    EN: Check parents before reading source bytes.
    """
    path=Path(path).absolute()
    for part in reversed((path,*path.parents)):
        if part.is_symlink() or getattr(part,'is_junction',lambda:False)():raise ValueError('Source liée refusée. / Linked source refused.')
    return _hash(path)
def _fail(message):raise ValueError(message)
def _pairs(items):
    result={}
    for key,value in items:
        if key in result:raise ValueError('Clé JSON répétée. / Duplicate JSON key.')
        result[key]=value
    return result
def _load_verified(path,digest=None):
    path=_safe(path)
    if digest is not None and (not isinstance(digest,str) or not SHA.fullmatch(digest)):raise ValueError('SHA complet requis. / Complete SHA required.')
    raw=path.read_bytes();actual=hashlib.sha256(raw).hexdigest()
    if digest is not None and actual!=digest.lower():raise ValueError('Empreinte différente. / Hash differs.')
    if str(path) in _READ_PINS and _READ_PINS[str(path)]!=actual:raise ValueError('JSON changé pendant lecture. / JSON changed during reading.')
    _READ_PINS[str(path)]=actual
    result=json.loads(raw,object_pairs_hook=_pairs,parse_constant=lambda value:_fail('Nombre JSON non fini. / Nonfinite JSON number.'))
    if not isinstance(result,dict):raise ValueError('Objet JSON requis. / JSON object required.')
    return result,path,actual

def _same(a,b):
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(_same(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(_same(x,y) for x,y in zip(a,b))
    return a==b
def _finite(value):
    if type(value) not in (int,float):return False
    try:return math.isfinite(value)
    except OverflowError:return False
def _near(a,b):return _finite(a) and _finite(b) and abs(a-b)<=1e-10*max(1.,abs(a),abs(b))
def _complete(document):
    return document.get('complete') is True and document.get('products_valid') is True and type(document.get('exit_code')) is int and document['exit_code']==0

def _check_pin_list(pins):
    if not isinstance(pins,list):raise ValueError('Liste de références requise. / Reference list required.')
    for pin in pins:
        if not isinstance(pin,dict) or set(pin)!={'path','sha256'}:raise ValueError('Référence invalide. / Invalid reference.')
        _load_verified(pin['path'],pin['sha256'])

def _expected():
    # FR : Même grille entière ; aucun sous-ensemble favorable.
    # EN: The same whole grid; no favourable subset.
    return {letter+'/'+str(ix)+'/'+str(iy):dict(cell_id=letter+'/'+str(ix)+'/'+str(iy),problem_id=letter,group_index=g,
        group_id=('parity_00','parity_01')[g],delta_pixels=[x,y]) for g,letter in enumerate(('A','B')) for ix,x in enumerate(GRID) for iy,y in enumerate(GRID)}

def _validate_s22_bundle(plan,comparison,plan_sha):
    """FR : Relier chaque paire à ses lignes sources exactes.
    EN: Link each pair to its exact source rows.
    Different historical summary keys are validated through received row fields.
    """
    profile=plan.get('source_profile')
    if (plan.get('schema')!='gar-accepted-witness-plan-1' or comparison.get('schema')!='gar-accepted-witness-comparison-1'
        or not _complete(plan) or not _complete(comparison) or comparison.get('execution_complete') is not True
        or not isinstance(profile,dict) or not _same(profile,comparison.get('source_profile_before')) or not _same(profile,comparison.get('source_profile_after'))
        or comparison.get('plan_sha256')!=plan_sha.lower() or plan.get('input_kind') not in ('synthetic','private_local_copy')
        or comparison.get('input_kind')!=plan['input_kind']):raise ValueError('Filiation S22 invalide. / Invalid S22 lineage.')
    for doc in (plan,comparison):
        for field in ('historical_decisions_changed','new_covariance_computed','old_receipts_requalified','physical_cause_inferred','global_nuisance_minimum_verified','instrumental_precision_qualified','best_cell_selected'):
            if doc.get(field) is not False:raise ValueError('Portée scientifique différente. / Scientific scope differs.')
    if comparison.get('absolute_costs_cross_subtracted') is not False:raise ValueError('Coûts propres requis. / Individual costs required.')
    manifest=plan.get('manifest',{});frame=manifest.get('frame');shared_frame=None
    if manifest.get('input_kind')!=plan['input_kind'] or not isinstance(frame,dict):raise ValueError('Cadre de manifeste absent. / Missing manifest frame.')
    if type(frame.get('epoch')) is not int or frame['epoch']!=0 or not isinstance(frame.get('sha256'),str) or not SHA.fullmatch(frame['sha256']):raise ValueError('Référence de pose invalide. / Invalid frame reference.')
    declared=frame.get('local_copy')
    if (not isinstance(declared,str) or '\\' in declared or PureWindowsPath(declared).drive or '..' in Path(declared).parts
        or Path(declared).is_absolute() or not Path(declared).parts or Path(declared).parts[0]!='local' or Path(declared).suffix.lower() not in ('.fit','.fits')):
        raise ValueError('Référence de copie invalide. / Invalid copy reference.')
    # FR : Comparer les références déclarées, sans ouvrir ou statuer le FITS.
    # EN: Compare declared references without opening or statting the FITS.
    for role in ROLES:
        data=plan.get('roles',{}).get(role,{ });selection=data.get('selection',{});f=selection.get('frame');shape=selection.get('shape_native');reader=selection.get('reader_descriptor')
        if (not isinstance(f,dict) or not isinstance(shape,list) or len(shape)!=2 or any(type(n) is not int or n<=0 for n in shape)
            or shape!=frame.get('shape_native') or shape!=f.get('shape_native') or not isinstance(reader,dict) or reader!=f.get('reader_descriptor')
            or reader.get('dimensions')!=shape or reader.get('synthetic') is not (plan['input_kind']=='synthetic')
            or any(not _same(f.get(k),v) for k,v in frame.items())):raise ValueError('Cadres ou lecteurs incohérents. / Inconsistent frames or readers.')
        if shared_frame is None:shared_frame=f
        elif not _same(shared_frame,f):raise ValueError('Deux copies différentes. / Different copies.')
        problems=data.get('problems')
        if not isinstance(problems,list) or len(problems)!=2 or not isinstance(manifest.get(role+'_label'),str):raise ValueError('Deux problèmes étiquetés requis. / Two labelled problems required.')
        for i,problem in enumerate(problems):
            expected_problem=dict(problem_id=('A','B')[i],epoch=0,label=manifest[role+'_label'],group_id=('parity_00','parity_01')[i],case_id='primary')
            if not isinstance(problem,dict) or not _same(problem,expected_problem):raise ValueError('Identité de problème substituée. / Problem identity substituted.')
    expected=_expected();pairs=comparison.get('pairs')
    if not isinstance(pairs,list) or len(pairs)!=50:raise ValueError('Cinquante paires requises. / Fifty pairs required.')
    lookup={}
    for pair in pairs:
        if not isinstance(pair,dict) or pair.get('cell_id') not in expected or pair['cell_id'] in lookup:raise ValueError('Paire répétée ou substituée. / Duplicate or substituted pair.')
        entry=expected[pair['cell_id']]
        if any(not _same(pair.get(k),entry[k]) for k in ('group_id','delta_pixels')):raise ValueError('Grille différente. / Grid differs.')
        lookup[pair['cell_id']]=pair
    pins=comparison.get('summary_pins')
    if not isinstance(pins,list) or len(pins)!=2 or len({p.get('path') for p in pins if isinstance(p,dict)})!=2:raise ValueError('Deux résumés distincts requis. / Two distinct summaries required.')
    summaries={};summary_rows={}
    for pin in pins:
        doc,_,_=_load_verified(pin['path'],pin['sha256']);role=doc.get('role')
        if (role not in ROLES or role in summaries or doc.get('schema')!='gar-accepted-witness-summary-1' or not _complete(doc)
            or doc.get('execution_complete') is not True or doc.get('plan_sha256')!=plan_sha.lower() or doc.get('input_kind')!=plan['input_kind']
            or not _same(doc.get('source_profile_before'),profile) or not _same(doc.get('source_profile_after'),profile)):
            raise ValueError('Résumé substitué ou incomplet. / Substituted or incomplete summary.')
        rows=doc.get('cells')
        if not isinstance(rows,list) or len(rows)!=50:raise ValueError('Cinquante états par rôle requis. / Fifty states per role required.')
        rowmap={}
        data=plan['roles'][role]
        if len(data['selection']['source_cases'])!=2 or [p['group_id'] for p in data['problems']]!=['parity_00','parity_01']:
            raise ValueError('Deux groupes ordonnés requis. / Two ordered groups required.')
        for row in rows:
            if not isinstance(row,dict) or row.get('cell_id') not in expected or row['cell_id'] in rowmap:raise ValueError('État répété ou substitué. / Duplicate or substituted state.')
            entry=expected[row['cell_id']]
            if any(not _same(row.get(k),v) for k,v in entry.items()):raise ValueError('Identité de cellule différente. / Cell identity differs.')
            baseline=data['selection']['source_cases'][entry['group_index']];pair=lookup[row['cell_id']].get(role)
            if not isinstance(pair,dict) or pair.get('historical_baseline_status')!=baseline.get('status') or pair.get('historical_baseline_accepted') is not baseline.get('accepted') or not _same(pair.get('historical_Q0'),baseline.get('weighted_rss')):
                raise ValueError('Baseline substituée. / Baseline substituted.')
            result=row.get('result');diagnostic=row.get('diagnostic')
            if not isinstance(result,dict) or result.get('status') not in ('computed','failed','not_executable') or diagnostic is not None and not isinstance(diagnostic,dict):raise ValueError('Résultat absent. / Missing result.')
            if not _same(diagnostic,pair.get('diagnostic')) or not _same(result.get('linear_active_bounds'),pair.get('linear_active_bounds')) or not _same(result.get('nonlinear_active_bounds'),pair.get('nonlinear_active_bounds')):
                raise ValueError('Diagnostic ou bornes substitués. / Diagnostic or bounds substituted.')
            if result['status']=='computed':
                q=result.get('Q_final');q0=baseline.get('weighted_rss')
                if not _finite(q) or q<0 or not _finite(q0) or q0<0 or result.get('nonlinear_success') is not True or pair.get('state')!='computed' or not _near(pair.get('delta_Q'),q-q0):
                    raise ValueError('Coût calculé incohérent. / Inconsistent computed cost.')
                quadratic=result.get('quadratic')
                if not _same(quadratic,pair.get('historical_quadratic')) or ('historical_quadratic' in row and not _same(quadratic,row['historical_quadratic'])):
                    raise ValueError('Référence GN substituée. / GN reference substituted.')
                if 'observed_delta_Q' in row and not _near(row['observed_delta_Q'],q-q0):raise ValueError('Différence de coût incohérente. / Inconsistent cost change.')
            elif pair.get('state')=='computed' or pair.get('delta_Q') is not None or pair.get('historical_quadratic') is not None:
                raise ValueError('Échec promu en calcul. / Failure promoted to computation.')
            rowmap[row['cell_id']]=row
        _check_pin_list(doc.get('sealed_phase_pins',[]));summaries[role]=doc;summary_rows[role]=rowmap
    if set(summaries)!=set(ROLES):raise ValueError('Deux rôles requis. / Two roles required.')
    _check_pin_list(plan.get('source_json_pins',[]))
    return dict(pairs=lookup,rows=summary_rows,summaries=summaries,expected=expected)

def _describe_state(role,entry,baseline,pair_role,summary_row):
    """FR : Décrire trois échelles, sans créer de covariance.
    EN: Describe three scales without creating covariance.
    Missing or invalid scales remain explicitly unknown.
    """
    dx,dy=entry['delta_pixels'];radius2=dx*dx+dy*dy;unknown={};shape=baseline.get('shape')
    shape=shape if isinstance(shape,dict) else {};axes=[]
    for key,value in zip(('sigma_x','sigma_y'),(dx,dy)):
        width=shape.get(key)
        if _finite(width) and width>0 and math.isfinite(value/width):axes.append(value/width)
        else:axes.append(None);unknown[key]='missing_or_invalid_baseline_width'
    width_norm=None if any(x is None for x in axes) else math.hypot(*axes)
    if width_norm is not None and not math.isfinite(width_norm):width_norm=None
    if width_norm is None:unknown['width_relative_distance']='one_or_more_axis_widths_unknown'
    state=pair_role.get('state');q0=baseline.get('weighted_rss');observed=pair_role.get('delta_Q')
    relative=observed/max(1.,abs(q0)) if state=='computed' and _finite(observed) and _finite(q0) and q0>=0 else None
    if relative is None:unknown['own_relative_cost_change']='cost_missing_or_state_not_computed'
    gn=pair_role.get('historical_quadratic');gn=gn if isinstance(gn,dict) else {};prereq=gn.get('prerequisites');prereq=prereq if isinstance(prereq,dict) else {}
    reason=None
    if state!='computed':reason='state_not_computed'
    elif gn.get('available') is not True:reason=gn.get('reason') or 'historical_GN_unavailable'
    elif gn.get('regular_interpretation') is not True:reason='historical_regular_interpretation_unavailable'
    elif any(prereq.get(k)!='met' for k in PREREQUISITES):reason='historical_prerequisite_missing_or_not_met'
    inflation=gn.get('I');pred=gn.get('predicted_delta_Q')
    if reason is None and (not _finite(inflation) or inflation<=0):reason='stored_inflation_missing_or_invalid'
    if reason is None and (not _finite(pred) or pred<0):reason='stored_prediction_missing_or_invalid'
    # FR : Deux racines évitent un débordement intermédiaire du quotient.
    # EN: Two square roots avoid intermediate quotient overflow.
    formal=None if reason is not None else math.sqrt(pred)/math.sqrt(inflation)
    if formal is not None and not math.isfinite(formal):formal=None;reason='formal_distance_nonfinite'
    if reason is not None:unknown['formal_distance']=reason
    ratio=None
    if radius2==0:unknown['observed_over_predicted_ratio']='centre_has_no_ratio'
    elif reason is not None:unknown['observed_over_predicted_ratio']=reason
    elif pred<=0:unknown['observed_over_predicted_ratio']='prediction_not_strictly_positive'
    elif not _finite(observed):unknown['observed_over_predicted_ratio']='observed_cost_change_missing'
    else:
        ratio=observed/pred
        if not math.isfinite(ratio):ratio=None;unknown['observed_over_predicted_ratio']='ratio_nonfinite'
    if pair_role.get('diagnostic') is None:unknown['diagnostic']='not_recorded'
    return dict(role=role,cell_id=entry['cell_id'],group_id=entry['group_id'],delta_pixels=[dx,dy],state=state,
        historical_baseline_status=baseline.get('status'),historical_baseline_accepted=baseline.get('accepted'),
        native_radius_squared_pixels2=radius2,native_distance_pixels=math.hypot(dx,dy),axis_displacement_widths=axes,width_relative_distance=width_norm,
        formal_distance=formal,stored_GN=copy.deepcopy(gn),own_delta_Q=observed,own_Q0=q0,own_relative_cost_change=relative,
        observed_over_predicted_ratio=ratio,unknown_reasons=unknown,diagnostic=copy.deepcopy(pair_role.get('diagnostic')),
        linear_active_bounds=copy.deepcopy(pair_role.get('linear_active_bounds')),nonlinear_active_bounds=copy.deepcopy(pair_role.get('nonlinear_active_bounds')))

def _bins(states):
    """FR : Six rayons prédéclarés, sans nouveau seuil. EN: Six preregistered radii, without a new threshold."""
    result=[]
    for role in ROLES:
        for group in ('parity_00','parity_01'):
            for radius in RADII_SQUARED:
                subset=[s for s in states if s['role']==role and s['group_id']==group and s['native_radius_squared_pixels2']==radius]
                record=dict(role=role,group_id=group,native_radius_squared_pixels2=radius,states=len(subset),cell_ids=[s['cell_id'] for s in subset],metrics={})
                for metric in ('native_distance_pixels','width_relative_distance','formal_distance','own_relative_cost_change','observed_over_predicted_ratio'):
                    values=[s[metric] for s in subset if s[metric] is not None]
                    record['metrics'][metric]=dict(known=len(values),unknown=len(subset)-len(values),minimum=min(values) if values else None,maximum=max(values) if values else None)
                result.append(record)
    return result


def _validate_analysis(document):
    """FR : Revalider S23 et sa fermeture JSON, sans importer son lecteur.
    EN: Revalidate S23 and its JSON closure without importing its reader.
    """
    if document.get('schema')!='gar-stellar-locality-analysis-1' or not _complete(document):
        raise ValueError('Analyse S23 complète requise. / Complete S23 analysis required.')
    if document.get('source_sha256')!=S23_SOURCE_SHA:
        raise ValueError('Source S23 différente. / S23 source differs.')
    if document.get('counts')!=dict(pairs=50,states=100) or document.get('predeclared_native_radius_squared_pixels2')!=list(RADII_SQUARED):
        raise ValueError('Registre S23 différent. / S23 ledger differs.')
    for field in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'):
        if type(document.get(field)) is not int or document[field]!=0:raise ValueError('Compteur S23 différent. / S23 counter differs.')
    for field in ('new_covariance_computed','historical_decisions_changed','locality_threshold_fitted','correlation_fitted','best_position_selected','physical_cause_inferred','instrumental_precision_qualified'):
        if document.get(field) is not False:raise ValueError('Portée S23 différente. / S23 scope differs.')
    pins=document.get('input_JSON_pins')
    if not isinstance(pins,list) or not pins:raise ValueError('Fermeture JSON requise. / JSON closure required.')
    docs={};declared={};wanted=(document.get('input_plan_sha256'),document.get('input_comparison_sha256'))
    if any(not isinstance(d,str) or not SHA.fullmatch(d) for d in wanted):
        raise ValueError('Empreintes citées invalides. / Invalid cited hashes.')
    for pin in pins:
        if not isinstance(pin,dict) or set(pin)!={'path','sha256'}:raise ValueError('Référence invalide. / Invalid reference.')
        value,path,digest=_load_verified(pin['path'],pin['sha256'])
        if str(path) in declared:raise ValueError('Référence répétée. / Duplicate reference.')
        declared[str(path)]=digest
        # FR : La fermeture peut être volumineuse ; ne retenir que deux objets.
        # EN: The closure can be large; retain only the two needed objects.
        if digest in wanted:docs.setdefault(digest,[]).append(value)
        del value
    def cited(digest,schema):
        if not isinstance(digest,str) or not SHA.fullmatch(digest):raise ValueError('Empreinte citée invalide. / Invalid cited hash.')
        matches=[d for d in docs.get(digest,[]) if d.get('schema')==schema]
        if len(matches)!=1:raise ValueError('Référence citée ambiguë ou absente. / Ambiguous or missing cited reference.')
        return matches[0]
    plan=cited(document.get('input_plan_sha256'),'gar-accepted-witness-plan-1')
    comparison=cited(document.get('input_comparison_sha256'),'gar-accepted-witness-comparison-1')
    if document.get('input_kind')!=plan.get('input_kind') or not _same(document.get('S22_source_profile'),plan.get('source_profile')):
        raise ValueError('Provenance S23 différente. / S23 provenance differs.')
    before=set(_READ_PINS);bundle=_validate_s22_bundle(plan,comparison,document['input_plan_sha256'])
    if any(path not in declared for path in set(_READ_PINS)-before):
        raise ValueError('Fermeture JSON incomplète. / Incomplete JSON closure.')
    # FR : Recomposer chaque description avec ses seules références propres.
    # EN: Recompose each description using only its individual references.
    expected=[]
    for cid,entry in bundle['expected'].items():
        for role in ROLES:
            baseline=plan['roles'][role]['selection']['source_cases'][entry['group_index']]
            expected.append(_describe_state(role,entry,baseline,bundle['pairs'][cid][role],bundle['rows'][role][cid]))
    if not _same(document.get('states'),expected) or not _same(document.get('bins'),_bins(expected)):
        raise ValueError('Descriptions ou classes substituées. / Substituted descriptions or bins.')
    return dict(plan=plan,comparison=comparison,states=expected)


def _scaled(value,factor,*,nonnegative=False):
    """FR : Garder les inconnues et détecter les pertes numériques.
    EN: Retain unknowns and detect numerical loss.
    """
    if value is None:return None,'inherited_value_unknown'
    if not _finite(value) or nonnegative and value<0:return None,'inherited_value_invalid'
    try:result=value*factor
    except OverflowError:return None,'scaled_value_overflow'
    if not _finite(result):return None,'scaled_value_overflow'
    if value!=0 and result==0:return None,'scaled_value_underflow'
    return result,None


def _propose(state,factor,level_index):
    """FR : Décrire une proposition ; aucune valeur observée n'est calculée.
    EN: Describe a proposal; no observed value is computed.
    """
    if factor not in FACTORS or type(level_index) is not int or not 0<=level_index<4 or FACTORS[level_index]!=factor:
        raise ValueError('Niveau prédéclaré requis. / Preregistered level required.')
    unknown={};preview={}
    for metric in ('native_distance_pixels','width_relative_distance','formal_distance'):
        value,reason=_scaled(state.get(metric),factor,nonnegative=True);preview[metric]=value
        if reason:unknown['preview.'+metric]=state.get('unknown_reasons',{}).get(metric,reason) if reason=='inherited_value_unknown' else reason
    axes=state.get('axis_displacement_widths')
    if not isinstance(axes,list) or len(axes)!=2:axes=[None,None]
    preview['axis_displacement_widths']=[]
    for index,value in enumerate(axes):
        scaled,reason=_scaled(value,factor);preview['axis_displacement_widths'].append(scaled)
        if reason:unknown['preview.axis_displacement_widths.'+str(index)]=reason
    gn=state.get('stored_GN');gn=gn if isinstance(gn,dict) else {};prerequisites=gn.get('prerequisites',{})
    valid=(state.get('state')=='computed' and gn.get('available') is True and gn.get('regular_interpretation') is True
        and isinstance(prerequisites,dict) and all(prerequisites.get(k)=='met' for k in PREREQUISITES)
        and _finite(gn.get('I')) and gn['I']>0)
    if valid:
        preview['predicted_delta_Q'],reason=_scaled(gn.get('predicted_delta_Q'),factor*factor,nonnegative=True)
        if reason:unknown['preview.predicted_delta_Q']=reason
    else:preview['predicted_delta_Q']=None;unknown['preview.predicted_delta_Q']='inherited_GN_prerequisites_missing_or_invalid'
    if state.get('formal_distance')==0 and _finite(gn.get('predicted_delta_Q')) and gn['predicted_delta_Q']>0:
        preview['formal_distance']=None;unknown['preview.formal_distance']='inherited_formal_underflow'
    delta=[]
    for original in state['delta_pixels']:
        value,reason=_scaled(original,factor)
        if reason:raise ValueError('Décalage non représentable. / Unrepresentable displacement.')
        delta.append(value)
    unknown.update(observed_new_Q='not_executed',observed_new_delta_Q='not_executed',observed_new_relative_cost_change='not_executed',observed_over_predicted_ratio='not_executed')
    return dict(proposal_id='L'+str(level_index+1)+'/'+state['role']+'/'+state['cell_id'],level_index=level_index,
        factor=factor,role=state['role'],group_id=state['group_id'],source_cell_id=state['cell_id'],delta_pixels=delta,
        is_zero=all(value==0 for value in delta),inherited_state=copy.deepcopy(state),preview=preview,
        observed_new_Q=None,observed_new_delta_Q=None,observed_new_relative_cost_change=None,observed_over_predicted_ratio=None,unknown_reasons=unknown,
        executed=False,independent_new_observation=False)


def _proposals(states):
    result=[];first={}
    for level,factor in enumerate(FACTORS):
        for state in states:
            row=_propose(state,factor,level);key=(row['role'],row['group_id'],*row['delta_pixels'])
            row['repeated_position']=key in first;first.setdefault(key,row['proposal_id']);row['first_proposal_id']=first[key]
            result.append(row)
    if (len(result),sum(r['is_zero'] for r in result),len(first),sum(r['repeated_position'] for r in result))!=(400,16,292,108):
        raise ValueError('Grilles incomplètes. / Incomplete grids.')
    return result



def _scope(input_kind):
    if input_kind not in ('synthetic','private_local_copy'):raise ValueError('Type invalide. / Invalid kind.')
    return dict(fictional_execution_authorized=input_kind=='synthetic',real_execution_authorized=input_kind=='private_local_copy',S24_execution_authorized=False,
        historical_decisions_changed=False,new_covariance_computed=False,old_receipts_requalified=False,
        D10_gates_invoked=False,D10_gates_bypassed=False,physical_cause_inferred=False,global_nuisance_minimum_verified=False,
        instrumental_precision_qualified=False,best_cell_selected=False,warm_starts_used=False,USB_access_authorized=False,
        catalogue_access_authorized=False,locality_threshold_fitted=False,correlation_fitted=False)


def _load_authorization(path,digest,protocol,protocol_sha):
    """FR : Lier le mandat au protocole et à la copie, sans inspecter de FITS.
    EN: Bind the mandate to its protocol and copy without inspecting a FITS.
    """
    authorization,ap,ad=_load_verified(path,digest)
    keys={'schema','input_kind','protocol_sha256','frame','scope','execution_authorized','maximum_new_fits','maximum_native_decodes','protocol_execution_authorized'}
    frame=authorization.get('frame');declared=protocol.get('source_manifest',{}).get('frame',{})
    if (set(authorization)!=keys or authorization.get('schema')!='gar-real-small-displacement-authorization-1'
        or authorization.get('input_kind')!=protocol['input_kind'] or authorization.get('protocol_sha256')!=protocol_sha
        or authorization.get('scope')!='S27_fixed_400_cell_trial' or authorization.get('execution_authorized') is not True
        or authorization.get('protocol_execution_authorized') is not False or protocol.get('execution_authorized') is not False
        or type(authorization.get('maximum_new_fits')) is not int or authorization['maximum_new_fits']!=400
        or type(authorization.get('maximum_native_decodes')) is not int or authorization['maximum_native_decodes']!=16
        or not isinstance(frame,dict) or set(frame)!={'local_copy','sha256'}):
        raise ValueError('Mandat distinct absent ou différent. / Missing or different separate mandate.')
    name=frame.get('local_copy');sha=frame.get('sha256')
    if (not isinstance(name,str) or '\\' in name or PureWindowsPath(name).drive or Path(name).is_absolute()
        or '..' in Path(name).parts or not Path(name).parts or Path(name).parts[0]!='local' or Path(name).suffix.lower() not in ('.fit','.fits')
        or not isinstance(sha,str) or not SHA.fullmatch(sha) or name!=declared.get('local_copy') or sha!=declared.get('sha256')):
        raise ValueError('Copie autorisée différente. / Authorized copy differs.')
    return authorization,dict(path=ap.relative_to(BASE).as_posix(),sha256=ad)



def _validate_bundle(summary,protocol,authorization,protocol_sha,authorization_pin):
    """FR : Vérifier S27 et sa filiation avant toute division.
    EN: Verify S27 and its lineage before any division.
    """
    if (summary.get('schema')!='gar-real-small-displacement-summary-1' or not _complete(summary)
        or summary.get('execution_complete') is not True or summary.get('protocol_sha256')!=protocol_sha
        or protocol.get('schema')!='gar-small-displacement-protocol-1' or not _complete(protocol)
        or protocol.get('input_kind') not in ('synthetic','private_local_copy') or summary.get('input_kind')!=protocol['input_kind']
        or protocol.get('source_sha256')!=S24_SOURCE_SHA or protocol.get('S23_source_sha256')!=S23_SOURCE_SHA):
        raise ValueError('Registre complet S27 requis. / Complete S27 ledger required.')
    before=summary.get('source_profile_before')
    if (not isinstance(before,dict) or before.get('schema')!='gar-real-small-displacement-source-profile-1' or not _same(before,summary.get('source_profile_after')) or before.get('tool_sha256')!=S27_SOURCE_SHA
        or before.get('primitive_sha256')!=PRIMITIVE_SHA or before.get('authorization_pin')!=authorization_pin
        or summary.get('authorization_pin')!=authorization_pin or before.get('package_version')!='0.17.0a31'
        or before.get('normalized_bytes_written') is not False or before.get('normalized_bytes_executed') is not False):
        raise ValueError('Sources S27 substituées. / Substituted S27 sources.')
    for key,value in _scope(protocol['input_kind']).items():
        if summary.get(key) is not value:raise ValueError('Portée S27 différente. / S27 scope differs.')
    pins=protocol.get('input_JSON_pins',[]);candidates=[p for p in pins if isinstance(p,dict) and p.get('sha256')==protocol.get('input_analysis_sha256')]
    if len(candidates)!=1:raise ValueError('Analyse S23 ambiguë. / Ambiguous S23 analysis.')
    analysis,_,_=_load_verified(candidates[0]['path'],protocol['input_analysis_sha256'])
    if analysis.get('input_kind')!=protocol['input_kind']:raise ValueError('Type de source différent. / Source kind differs.')
    # FR : Même filiation S23/S22, sans ouvrir leurs chemins d'image.
    # EN: Same S23/S22 lineage without opening their image paths.
    lineage=_validate_analysis(analysis)
    if (not _same(protocol.get('proposals'),_proposals(lineage['states'])) or not _same(protocol.get('source_problem_context'),lineage['plan']['roles'])
        or not _same(protocol.get('source_manifest'),lineage['plan']['manifest']) or protocol.get('factors')!=list(FACTORS)
        or protocol.get('counts')!=dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108)):
        raise ValueError('Protocole substitué. / Substituted protocol.')
    _check_pin_list(pins)
    for key in ('execution_authorized','new_covariance_computed','historical_decisions_changed','locality_threshold_fitted','correlation_fitted','best_position_selected','physical_cause_inferred','instrumental_precision_qualified'):
        if protocol.get(key) is not False:raise ValueError('Portée S24 différente. / S24 scope differs.')
    rows=summary.get('cells');proposals=protocol['proposals']
    if not isinstance(rows,list) or len(rows)!=400:raise ValueError('Quatre cents cellules requises. / Four hundred cells required.')
    lookup={};totals=dict(new_fits_attempted=400,native_pixel_decodes=16,native_pixel_decode_attempts=16,known_residual_calls=0,retained_adapter_records=0,retained_jacobian_records=0,complete_diagnostics=0)
    for row,p in zip(rows,proposals):
        expected=dict(cell_id=p['proposal_id'],proposal_id=p['proposal_id'],source_cell_id=p['source_cell_id'],level=p['level_index']+1,role=p['role'],group_id=p['group_id'],group_index=0 if p['group_id']=='parity_00' else 1,delta_pixels=p['delta_pixels'],factor=p['factor'],first_proposal_id=p['first_proposal_id'],repeated_position=p['repeated_position'])
        if not isinstance(row,dict) or any(not _same(row.get(k),v) for k,v in expected.items()) or row['cell_id'] in lookup or row.get('execution_state')!='computed' or row.get('reason') is not None:
            raise ValueError('Identité ou état substitué. / Substituted identity or state.')
        b=protocol['source_problem_context'][p['role']]['selection']['source_cases'][expected['group_index']];r=row.get('result');d=row.get('diagnostic');records=row.get('adapter_records')
        if not isinstance(r,dict) or r.get('status')!='computed' or r.get('nonlinear_success') is not True or not isinstance(d,dict) or not isinstance(records,list) or len(records)!=1:
            raise ValueError('Résultat incomplet. / Incomplete result.')
        q=r.get('Q_final');qref=b.get('weighted_rss');dq=row.get('observed_delta_Q')
        if not _finite(q) or q<0 or not _finite(qref) or qref<0 or not _same(row.get('historical_Q0'),qref) or not _finite(dq) or not _near(dq,q-qref) or not _near(r.get('delta_Q'),dq) or not _near(row.get('observed_relative_cost_change'),dq/max(1.,abs(qref))):
            raise ValueError('Coût propre incohérent. / Inconsistent individual cost.')
        if (r.get('initial_nuisance')!=[math.log(b['shape']['sigma_x']),math.log(b['shape']['sigma_y']),float(b['shape']['rho'])]
            or r.get('held_centre_native_pixels')!=[b['centre_native_pixels'][i]+p['delta_pixels'][i] for i in (0,1)]
            or r.get('baseline_coefficients')!=b['coefficients'] or r.get('historical_degrees_of_freedom')!=b['degrees_of_freedom']):
            raise ValueError('Contexte ou départ différent. / Context or start differs.')
        reconstructed=row.get('baseline_reconstructed_Q')
        if not _finite(reconstructed) or row.get('baseline_reconstruction_passed') is not True or abs(reconstructed-qref)>1e-6*max(1.,abs(reconstructed),abs(qref)):
            raise ValueError('Reconstruction incohérente. / Inconsistent reconstruction.')
        if p['is_zero'] and (row.get('zero_reproduction_passed') is not True or abs(q-qref)>1e-6*max(1.,abs(q),abs(qref))):raise ValueError('Porte zéro différente. / Zero gate differs.')
        calls=r.get('residual_calls');record=records[0];fields=d.get('fields',{})
        if type(calls) is not int or not 0<=calls<=4000 or not isinstance(record,dict) or record.get('initial')!=r['initial_nuisance'] or record.get('observed_residual_calls')+2!=calls or not isinstance(record.get('jacobians'),list):
            raise ValueError('Compteurs incohérents. / Inconsistent counters.')
        if d.get('complete') is not True or d.get('status')!='complete' or type(fields.get('njev')) is not int or len(record['jacobians'])!=fields['njev']:
            raise ValueError('Diagnostic incomplet. / Incomplete diagnostic.')
        for metric,size in (('linear_active_bounds',4),('nonlinear_active_bounds',3)):
            if not isinstance(r.get(metric),list) or len(r[metric])!=size or any(type(v) not in (int,float) or not math.isfinite(v) or v not in (-1,0,1) for v in r[metric]):raise ValueError('Bornes invalides. / Invalid bounds.')
        totals['known_residual_calls']+=calls;totals['retained_adapter_records']+=1;totals['retained_jacobian_records']+=len(record['jacobians']);totals['complete_diagnostics']+=1;lookup[row['cell_id']]=row
    expected_counts=dict(requested_cells=400,recorded_states=400,states=dict(computed=400,blocked=0,interrupted=0,unprocessed=0),**totals,
        residual_calls=totals['known_residual_calls'],interrupted_fit_residual_calls_unknown=False)
    if not _same(summary.get('counts'),expected_counts):raise ValueError('Comptage total différent. / Total count differs.')
    phase_pins=summary.get('sealed_phase_pins')
    if not isinstance(phase_pins,list) or len(phase_pins)!=32:raise ValueError('Seize phases scellées requises. / Sixteen sealed phases required.')
    previous=[];zero_pins={};position=0;covered=set()
    for level in (1,2,3,4):
        for role in ROLES:
            for stem in ('zero','profile'):
                product_pin,seal_pin=phase_pins[position:position+2];position+=2
                product,pp,pd=_load_verified(product_pin['path'],product_pin['sha256']);seal,sp,sd=_load_verified(seal_pin['path'],seal_pin['sha256'])
                if pp.name!=stem+'.json' or sp!=pp.with_name(stem+'-seal.json') or pp.parent.name!=stem or pp.parent.parent.name!=role or pp.parent.parent.parent.name!='level-'+str(level):raise ValueError('Chemin de phase substitué. / Substituted phase path.')
                for doc,schema in ((product,'gar-real-small-displacement-'+stem+'-1'),(seal,'gar-real-small-displacement-'+stem+'-seal-1')):
                    if not _complete(doc) or doc.get('schema')!=schema or type(doc.get('level')) is not int or doc['level']!=level or doc.get('role')!=role or doc.get('input_kind')!=protocol['input_kind'] or doc.get('protocol_sha256')!=protocol_sha or doc.get('authorization_pin')!=authorization_pin or any(doc.get(k) is not v for k,v in _scope(protocol['input_kind']).items()):raise ValueError('Sceau ou phase substitué. / Substituted seal or phase.')
                zp=[] if stem=='zero' else zero_pins[(level,role)]
                if (product.get('source_profile_before')!=before or product.get('source_profile_after')!=before or seal.get('source_profile')!=before
                    or product.get('previous_phase_pins')!=previous or product.get('zero_product_pins')!=zp or seal.get('zero_product_pins')!=zp
                    or seal.get('product_sha256')!=pd or product.get('zero_gate_passed') is not True or product.get('sources_unchanged') is not True or product.get('inputs_unchanged') is not True):raise ValueError('Filiation de phase différente. / Phase lineage differs.')
                wanted=[p['proposal_id'] for p in proposals if p['level_index']+1==level and p['role']==role and p['is_zero'] is (stem=='zero')]
                cells=product.get('cells')
                if not isinstance(cells,list) or [r.get('cell_id') for r in cells]!=wanted:raise ValueError('Cellules de phase différentes. / Phase cells differ.')
                for row in cells:
                    if row['cell_id'] in covered or any(not _same(lookup[row['cell_id']].get(k),v) for k,v in row.items()):raise ValueError('Ligne source différente. / Source row differs.')
                    covered.add(row['cell_id'])
                pc=dict(cells=len(cells),native_pixel_decodes=1,native_pixel_decode_attempts=1,new_fits_attempted=len(cells),residual_calls=sum(r['result']['residual_calls'] for r in cells),known_residual_calls=sum(r['result']['residual_calls'] for r in cells),interrupted_fit_residual_calls_unknown=False,retained_adapter_records=len(cells),retained_jacobian_records=sum(len(r['adapter_records'][0]['jacobians']) for r in cells),complete_diagnostics=len(cells))
                if not _same(product.get('counts'),pc):raise ValueError('Comptes de phase différents. / Phase counts differ.')
                current=[dict(path=pp.relative_to(BASE).as_posix(),sha256=pd),dict(path=sp.relative_to(BASE).as_posix(),sha256=sd)]
                if not _same([product_pin,seal_pin],current):raise ValueError('Référence de phase différente. / Phase reference differs.')
                if stem=='zero':zero_pins[(level,role)]=current
                previous+=current
    if len(covered)!=400:raise ValueError('Couverture incomplète. / Incomplete coverage.')
    return lookup


def _quotient(numerator,denominator,reason):
    if numerator is None or denominator is None:return None,'component_unknown'
    if denominator==0:return None,reason
    value=numerator/denominator
    if not _finite(value):return None,'quotient_nonfinite'
    if numerator!=0 and value==0:return None,'quotient_underflow'
    return value,None


def _pair(plus,minus,baseline,proposal_plus,proposal_minus):
    """FR : Séparer les composantes brutes, sans soustraire le zéro.
    EN: Split raw components without subtracting the zero.
    D is a directional quotient, never a measured gradient.
    """
    h=plus['delta_pixels'];opposite=minus['delta_pixels']
    if opposite!=[-h[0],-h[1]] or not (h[0]>0 or h[0]==0 and h[1]>0):raise ValueError('Paire opposée invalide. / Invalid opposite pair.')
    a=plus['observed_delta_Q'];b=minus['observed_delta_Q']
    if not _finite(a) or not _finite(b):raise ValueError('Coûts non finis. / Nonfinite costs.')
    odd=a/2-b/2;even=a/2+b/2;unknown={}
    if odd==0 and a!=b:odd=None;unknown['odd_component_O']='half_difference_underflow'
    if even==0 and a!=-b:even=None;unknown['even_component_E']='half_sum_underflow'
    radius=math.hypot(*h);direction,reason=_quotient(odd,radius,'zero_displacement_norm')
    if reason:unknown['directional_quotient_D']=reason
    ratio,reason=_quotient(None if odd is None else abs(odd),None if even is None else abs(even),'even_component_zero')
    if reason:unknown['odd_to_even_abs_ratio']=reason
    gp=plus['result'].get('quadratic');gm=minus['result'].get('quadratic');prediction=None;why=None
    for gn in (gp,gm):
        if not isinstance(gn,dict) or gn.get('available') is not True or gn.get('regular_interpretation') is not True or any(gn.get('prerequisites',{}).get(k)!='met' for k in PREREQUISITES):why='GN_unavailable_or_prerequisites_not_met'
    if why is None:
        vp=gp.get('predicted_delta_Q');vm=gm.get('predicted_delta_Q')
        if not _finite(vp) or not _finite(vm) or vp<=0 or vm<=0:why='GN_prediction_missing_or_nonpositive'
        elif abs(vp-vm)>1e-10*max(abs(vp),abs(vm)):why='GN_predictions_not_symmetric'
        else:prediction=vp
    gn_ratio=None
    if why is None:gn_ratio,why=_quotient(even,prediction,'GN_prediction_zero')
    if why:unknown['even_over_GN_ratio']=why
    return dict(pair_id=plus['cell_id']+'|'+minus['cell_id'],level=plus['level'],role=plus['role'],group_id=plus['group_id'],
        plus_cell_id=plus['cell_id'],minus_cell_id=minus['cell_id'],positive_delta_pixels=copy.deepcopy(h),negative_delta_pixels=copy.deepcopy(opposite),
        radius_pixels=radius,own_Qref=baseline['weighted_rss'],plus_delta_Q=a,minus_delta_Q=b,odd_component_O=odd,even_component_E=even,
        directional_quotient_D=direction,odd_to_even_abs_ratio=ratio,even_over_GN_ratio=gn_ratio,stored_GN_prediction=prediction,
        unknown_reasons=unknown,plus_proposal=copy.deepcopy(proposal_plus),minus_proposal=copy.deepcopy(proposal_minus),
        historical_status=baseline['status'],historical_accepted=baseline['accepted'])


def _analyze_rows(summary,protocol):
    lookup={(r['level'],r['role'],r['group_id'],*r['delta_pixels']):r for r in summary['cells']};proposals={p['proposal_id']:p for p in protocol['proposals']};pairs=[];zeros=[]
    for level in (1,2,3,4):
        for role in ROLES:
            for group_index,group in enumerate(('parity_00','parity_01')):
                rows=[r for r in summary['cells'] if r['level']==level and r['role']==role and r['group_id']==group]
                if len(rows)!=25:raise ValueError('Grille incomplète. / Incomplete grid.')
                for row in rows:
                    x,y=row['delta_pixels']
                    if x==y==0:zeros.append(copy.deepcopy(row));continue
                    if x<0 or x==0 and y<0:continue
                    opposite=lookup.get((level,role,group,-x,-y))
                    if opposite is None:raise ValueError('Opposé absent. / Missing opposite.')
                    b=protocol['source_problem_context'][role]['selection']['source_cases'][group_index]
                    pairs.append(_pair(row,opposite,b,proposals[row['cell_id']],proposals[opposite['cell_id']]))
    if len(pairs)!=192 or len(zeros)!=16 or len({c for p in pairs for c in (p['plus_cell_id'],p['minus_cell_id'])})!=384:raise ValueError('Couverture des paires incomplète. / Incomplete pair coverage.')
    return pairs,zeros



def _validate_asymmetry(asymmetry,summary,protocol,summary_sha,protocol_sha,authorization_pin):
    """FR : Relier S29 aux mêmes cellules S27, sans ancienne importation.
    EN: Link S29 to the same S27 cells without a historical import.
    """
    if (asymmetry.get('schema')!='gar-cost-asymmetry-v2-analysis-1' or not _complete(asymmetry)
        or asymmetry.get('source_sha256')!='5056e3bf61c38d8052326f8b38a0e0b683572e0006767f24340c348a128ea24a'
        or asymmetry.get('input_summary_sha256')!=summary_sha or asymmetry.get('input_protocol_sha256')!=protocol_sha
        or asymmetry.get('authorization_pin')!=authorization_pin or asymmetry.get('input_kind')!=protocol['input_kind']
        or asymmetry.get('counts')!=dict(source_cells=400,pairs=192,zeros=16)):
        raise ValueError('Analyse S29 substituée. / Substituted S29 analysis.')
    for key in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'):
        if type(asymmetry.get(key)) is not int or asymmetry[key]!=0:raise ValueError('Compteur S29 différent. / S29 counter differs.')
    for key in ('new_covariance_computed','historical_decisions_changed','zero_costs_subtracted','costs_recentered','slope_fitted','best_direction_selected','locality_threshold_fitted','physical_cause_inferred','gradient_measured','instrumental_precision_qualified'):
        if asymmetry.get(key) is not False:raise ValueError('Portée S29 différente. / S29 scope differs.')
    _check_pin_list(asymmetry.get('input_JSON_pins'))
    pairs,zeros=_analyze_rows(summary,protocol)
    if not _same(asymmetry.get('pairs'),pairs) or not _same(asymmetry.get('zeros'),zeros):
        raise ValueError('Paires ou zéros S29 substitués. / Substituted S29 pairs or zeros.')


def _parameters(shape,coefficients):
    """FR : Garder les valeurs ou une absence explicite, sans conversion.
    EN: Keep values or an explicit absence without conversion.
    """
    unknown={};shape=shape if isinstance(shape,dict) else {};result={}
    for key in ('sigma_x','sigma_y','rho'):
        value=shape.get(key);result[key]=value if _finite(value) else None
        if result[key] is None:unknown[key]='missing_or_nonfinite_parameter'
    coeff=coefficients if isinstance(coefficients,list) and len(coefficients)==4 else [None]*4
    values=[]
    for i,value in enumerate(coeff):
        values.append(value if _finite(value) else None)
        if values[-1] is None:unknown['coefficients.'+str(i)]='missing_or_nonfinite_parameter'
    return dict(shape=result,coefficients=values,unknown_reasons=unknown)


def _parameter_difference(left,right):
    """FR : Différence signée gauche moins droite, sans seuil de saut.
    EN: Signed left-minus-right difference without a jump threshold.
    """
    unknown={}
    def delta(a,b,name):
        if not _finite(a) or not _finite(b):unknown[name]='source_parameter_unknown';return None
        value=a-b
        if not _finite(value):unknown[name]='parameter_difference_nonfinite';return None
        return value
    return dict(shape={key:delta(left['shape'][key],right['shape'][key],'shape.'+key) for key in ('sigma_x','sigma_y','rho')},
        coefficients=[delta(a,b,'coefficients.'+str(i)) for i,(a,b) in enumerate(zip(left['coefficients'],right['coefficients']))],unknown_reasons=unknown)


def _recorded_state(row,baseline):
    result=row['result'];diagnostic=row.get('diagnostic') or {};fields=diagnostic.get('fields') or {};stop={};unknown={}
    for name in ('status','message','success','optimality','nfev','njev'):
        value=fields.get(name)
        if value is None or type(value) in (int,float) and not _finite(value):value=None;unknown['stop.'+name]='missing_or_nonfinite_diagnostic'
        stop[name]=copy.deepcopy(value)
    return dict(cell_id=row['cell_id'],delta_pixels=copy.deepcopy(row['delta_pixels']),
        final_parameters=_parameters(result.get('final_shape'),result.get('final_coefficients')),
        original_parameters=_parameters(baseline.get('shape'),baseline.get('coefficients')),
        initial_nuisance=copy.deepcopy(result.get('initial_nuisance')),held_centre_native_pixels=copy.deepcopy(result.get('held_centre_native_pixels')),
        linear_active_bounds=copy.deepcopy(result.get('linear_active_bounds')),nonlinear_active_bounds=copy.deepcopy(result.get('nonlinear_active_bounds')),
        stop=stop,residual_calls=result.get('residual_calls'),diagnostic_complete=diagnostic.get('complete'),
        Q_final=result.get('Q_final'),own_Qref=row['historical_Q0'],observed_delta_Q=row['observed_delta_Q'],
        historical_status=baseline['status'],historical_accepted=baseline['accepted'],unknown_reasons=unknown)


def _trace_tracks(summary,protocol,asymmetry):
    """FR : Suivre les douze vecteurs nominaux, même si colinéaires.
    EN: Follow the twelve nominal vectors, including collinear vectors.
    Every signed position occurrence is retained, including zeros.
    """
    rows={r['cell_id']:r for r in summary['cells']};props={p['proposal_id']:p for p in protocol['proposals']};tracks={}
    for pair in asymmetry['pairs']:
        positive=rows[pair['plus_cell_id']];negative=rows[pair['minus_cell_id']];factor=props[positive['cell_id']]['factor']
        nominal=tuple(v/factor for v in pair['positive_delta_pixels']);key=(pair['role'],pair['group_id'],*nominal)
        if not (nominal[0]>0 or nominal[0]==0 and nominal[1]>0):raise ValueError('Vecteur nominal invalide. / Invalid nominal vector.')
        if key not in tracks:tracks[key]=dict(track_id=pair['role']+'/'+pair['group_id']+'/'+str(nominal[0])+','+str(nominal[1]),role=pair['role'],group_id=pair['group_id'],nominal_positive_delta_pixels=list(nominal),steps=[])
        track=tracks[key]
        if pair['level']!=len(track['steps'])+1:raise ValueError('Ordre des niveaux différent. / Level order differs.')
        baseline=protocol['source_problem_context'][pair['role']]['selection']['source_cases'][positive['group_index']]
        plus=_recorded_state(positive,baseline);minus=_recorded_state(negative,baseline);previous=track['steps'][-1] if track['steps'] else None
        track['steps'].append(dict(level=pair['level'],factor=factor,pair=copy.deepcopy(pair),plus=plus,minus=minus,
            differences_plus_minus=_parameter_difference(plus['final_parameters'],minus['final_parameters']),
            differences_from_baseline=dict(plus=_parameter_difference(plus['final_parameters'],plus['original_parameters']),minus=_parameter_difference(minus['final_parameters'],minus['original_parameters'])),
            differences_previous_level=None if previous is None else dict(plus=_parameter_difference(plus['final_parameters'],previous['plus']['final_parameters']),minus=_parameter_difference(minus['final_parameters'],previous['minus']['final_parameters'])),
            previous_level_unknown_reason='first_level_has_no_predecessor' if previous is None else None))
    if len(tracks)!=48 or any(len(t['steps'])!=4 for t in tracks.values()):raise ValueError('Quarante-huit suivis complets requis. / Forty-eight complete tracks required.')
    groups={}
    for row in summary['cells']:
        key=(row['role'],row['group_id'],*row['delta_pixels']);baseline=protocol['source_problem_context'][row['role']]['selection']['source_cases'][row['group_index']]
        if key not in groups:groups[key]=dict(role=row['role'],group_id=row['group_id'],delta_pixels=copy.deepcopy(row['delta_pixels']),occurrences=[])
        group=groups[key];state=_recorded_state(row,baseline);first=group['occurrences'][0]['recorded'] if group['occurrences'] else None
        fields=('final_parameters','original_parameters','initial_nuisance','held_centre_native_pixels','linear_active_bounds','nonlinear_active_bounds','stop','residual_calls','diagnostic_complete','Q_final','own_Qref','observed_delta_Q','historical_status','historical_accepted','unknown_reasons')
        equal=None if first is None else {name:_same(state[name],first[name]) for name in fields}
        group['occurrences'].append(dict(cell_id=row['cell_id'],level=row['level'],proposal=copy.deepcopy(props[row['cell_id']]),recorded=state,
            exact_fields_equal_to_first=equal,exact_match_to_first=None if equal is None else all(equal.values())))
    for group in groups.values():
        group['is_repeated']=len(group['occurrences'])>1
        group['all_recorded_values_equal']=all(o['exact_match_to_first'] is not False for o in group['occurrences'])
        group['mismatch_is_descriptive_not_rejection']=True
    if len(groups)!=292 or sum(len(g['occurrences'])-1 for g in groups.values())!=108:raise ValueError('Registre des répétitions différent. / Repetition ledger differs.')
    return list(tracks.values()),list(groups.values()),copy.deepcopy(asymmetry['zeros'])



def _validate_tracks(tracks,summary,protocol,asymmetry,summary_sha,protocol_sha,asymmetry_sha,authorization_pin):
    """FR : Vérifier le registre S30 avant l'audit des preuves.
    EN: Verify the S30 ledger before auditing evidence.
    """
    if (tracks.get('schema')!='gar-recorded-direction-traces-1' or not _complete(tracks)
        or tracks.get('source_sha256')!='da7ce5ee2a34cd1ef5342052ab1ed1cb02dca68e359c39d254528b66187fed5b'
        or tracks.get('input_summary_sha256')!=summary_sha or tracks.get('input_protocol_sha256')!=protocol_sha
        or tracks.get('input_asymmetry_sha256')!=asymmetry_sha or tracks.get('authorization_pin')!=authorization_pin
        or tracks.get('input_kind')!=protocol['input_kind']
        or tracks.get('counts')!=dict(tracks=48,levels_per_track=4,pairs=192,nonzero_cells=384,zeros=16,position_groups=292,position_occurrences=400,repeated_occurrences=108)):
        raise ValueError('Suivis S30 substitués. / Substituted S30 traces.')
    for key in ('new_fits','new_pixel_decodes','new_PRF_calls','new_gradient_calls'):
        if type(tracks.get(key)) is not int or tracks[key]!=0:raise ValueError('Compteur S30 différent. / S30 counter differs.')
    for key in ('new_covariance_computed','historical_decisions_changed','zero_costs_subtracted','costs_recentered','slope_fitted','best_direction_selected','locality_threshold_fitted','jump_threshold_fitted','branch_classified','physical_cause_inferred','gradient_measured','instrumental_precision_qualified'):
        if tracks.get(key) is not False:raise ValueError('Portée S30 différente. / S30 scope differs.')
    _check_pin_list(tracks.get('input_JSON_pins'))
    expected,groups,zeros=_trace_tracks(summary,protocol,asymmetry)
    if not _same(tracks.get('tracks'),expected) or not _same(tracks.get('position_groups'),groups) or not _same(tracks.get('zeros'),zeros):raise ValueError('Contenu S30 substitué. / Substituted S30 contents.')


def _pointer(parent,token):return parent+'/'+str(token).replace('~','~0').replace('/','~1')


def _evidence(value,pin,pointer,scope='recorded_value_only'):
    """FR : Documenté signifie sourcé, jamais scientifiquement validé.
    EN: Documented means sourced, never scientifically validated.
    """
    return dict(state='unknown' if value is None else 'documented',value=copy.deepcopy(value),
        source=dict(path=pin['path'],sha256=pin['sha256'],pointer=pointer),scope=scope,
        reason='field_missing_or_null' if value is None else 'value_recorded_not_independently_validated',covariance_validated=False)


def _not_established(reason,sources):
    return dict(state='not_established',value=None,sources=copy.deepcopy(sources),reason=reason,scope='no_scientific_validity_established',covariance_validated=False)


def _derived(value,sources,reason=None,scope='arithmetic_description_only',formula='arithmetic_from_recorded_inputs'):
    return dict(state='unknown' if value is None else 'documented',value=value,sources=copy.deepcopy(sources),
        derivation=dict(formula=formula,input_sources=copy.deepcopy(sources),value_is_not_a_raw_JSON_field=True),
        reason=reason or ('input_missing_or_nonfinite' if value is None else 'arithmetic_from_recorded_values_only'),scope=scope,covariance_validated=False)


def _bound_distances(value,lower,upper,sources):
    if not all(_finite(v) for v in (value,lower,upper)):
        return dict(lower_distance=_derived(None,sources,formula='value - lower_bound'),upper_distance=_derived(None,sources,formula='upper_bound - value'))
    lo=value-lower;hi=upper-value
    return dict(lower_distance=_derived(lo if _finite(lo) else None,sources,'difference_nonfinite' if not _finite(lo) else None,formula='value - lower_bound'),
        upper_distance=_derived(hi if _finite(hi) else None,sources,'difference_nonfinite' if not _finite(hi) else None,formula='upper_bound - value'))


def _audit_reference(baseline,pin,pointer):
    """FR : Copier rang, échelle et matrices ; ne rien décomposer.
    EN: Copy rank, scale and matrices without decomposition.
    """
    fields=('status','accepted','refusal_reasons','shape','coefficients','linear_active_bounds','nonlinear_active_bounds','nonlinear_success',
        'full_jacobian_rank','full_parameter_count','normalised_jacobian_condition','weighted_rss','degrees_of_freedom','weighted_rss_per_dof',
        'conditional_covariance','shape_fixed_to_primary','formal_centre_covariance_pixels2','formal_parameter_covariance','centre_max_standard_error_pixels')
    values={key:_evidence(baseline.get(key),pin,_pointer(pointer,key),scope='original_full_fit_record_only_not_fixed_centre_reprofile') for key in fields}
    rank=baseline.get('full_jacobian_rank');count=baseline.get('full_parameter_count')
    equality=(rank==count) if type(rank) is int and type(count) is int else None
    sources=[values['full_jacobian_rank']['source'],values['full_parameter_count']['source']]
    criterion=dict(state='unknown',value=None,source=dict(path=pin['path'],sha256=pin['sha256'],pointer=pointer),
        reason='no_explicit_condition_threshold_or_justification_in_reference_record',scope='condition_criterion_not_inferred_from_historical_flag_or_code',covariance_validated=False)
    original_optimality=_evidence(baseline.get('optimality'),pin,pointer+'/optimality',scope='original_full_fit_metric_not_inferred_from_reprofile')
    original_gtol=_evidence(baseline.get('gtol'),pin,pointer+'/gtol',scope='original_full_fit_tolerance_not_inferred_from_reprofile')
    return dict(recorded=values,original_mask_scope='original_masks_copied_whole_parameter_order_not_inferred_or_mapped_to_three_nuisance_bounds',
        original_optimality=original_optimality,original_gtol=original_gtol,
        original_full_fit_options=_evidence(baseline.get('original_options'),pin,pointer+'/original_options',scope='original_full_fit_options_not_inferred_from_reprofile'),
        original_full_fit_bounds=_evidence(baseline.get('bounds'),pin,pointer+'/bounds',scope='original_full_fit_bounds_not_inferred_from_three_nuisance_bounds'),
        original_stationarity=dict(state='unknown',value=None,sources=[original_optimality['source'],original_gtol['source']],reason='original_stationarity_evidence_not_established_from_original_success_or_reprofile',scope='original_full_fit_separate_from_fixed_centre_nuisances',covariance_validated=False),
        rank_equals_parameter_count=_derived(equality,sources,scope='recorded_integer_comparison_not_rank_estimation',formula='recorded_rank == recorded_parameter_count'),
        condition_criterion=criterion,scientific_covariance_validity=_not_established('recorded_rank_scale_and_matrices_do_not_establish_covariance_validity',[dict(path=pin['path'],sha256=pin['sha256'],pointer=pointer)]))


def _audit_cell(row,baseline,summary_pin,baseline_pin,row_pointer,baseline_pointer):
    """FR : Décrire contraintes et arrêts depuis leurs seules sources JSON.
    EN: Describe constraints and stopping criteria from their JSON sources only.
    Native distances never become an interior-validity or proximity threshold.
    """
    result=row['result'];diagnostic=row.get('diagnostic') or {};fields=diagnostic.get('fields') or {};records=row.get('adapter_records') or []
    options=records[0].get('original_options',{}) if records and isinstance(records[0],dict) else {}
    if not isinstance(options,dict):options={}
    op=_pointer(_pointer(_pointer(row_pointer,'adapter_records'),0),'original_options');rp=_pointer(row_pointer,'result');dp=_pointer(_pointer(row_pointer,'diagnostic'),'fields')
    def re(key):return _evidence(result.get(key),summary_pin,_pointer(rp,key))
    def de(key):return _evidence(fields.get(key),summary_pin,_pointer(dp,key))
    def oe(key):return _evidence(options.get(key),summary_pin,_pointer(op,key))
    identities={key:_evidence(row.get(key),summary_pin,_pointer(row_pointer,key)) for key in ('cell_id','proposal_id','level','role','group_id','group_index','delta_pixels','first_proposal_id','repeated_position')}
    bounds=options.get('bounds');valid_bounds=isinstance(bounds,(list,tuple)) and len(bounds)==2 and all(isinstance(b,(list,tuple)) and len(b)==3 for b in bounds)
    initial=result.get('initial_nuisance');final=fields.get('x');native={};physical={}
    initial_shape=baseline.get('shape') or {};final_shape=result.get('final_shape') or {}
    for i,(name,physical_name) in enumerate(zip(('log_sigma_x','log_sigma_y','rho'),('sigma_x','sigma_y','rho'))):
        lower=bounds[0][i] if valid_bounds else None;upper=bounds[1][i] if valid_bounds else None
        bsrc=[dict(path=summary_pin['path'],sha256=summary_pin['sha256'],pointer=op+'/bounds/'+str(side)+'/'+str(i)) for side in (0,1)]
        ini=initial[i] if isinstance(initial,list) and len(initial)==3 else None;fin=final[i] if isinstance(final,list) and len(final)==3 else None
        isrc=dict(path=summary_pin['path'],sha256=summary_pin['sha256'],pointer=rp+'/initial_nuisance/'+str(i));fsrc=dict(path=summary_pin['path'],sha256=summary_pin['sha256'],pointer=dp+'/x/'+str(i))
        native[name]=dict(scope='fixed_centre_reprofile_bounds_not_original_full_fit_bounds',
            lower=_evidence(lower,summary_pin,bsrc[0]['pointer'],scope='recorded_fixed_centre_reprofile_bound'),upper=_evidence(upper,summary_pin,bsrc[1]['pointer'],scope='recorded_fixed_centre_reprofile_bound'),initial=_evidence(ini,summary_pin,isrc['pointer'],scope='original_shape_start_in_three_nuisance_reprofile_coordinates'),final=_evidence(fin,summary_pin,fsrc['pointer'],scope='final_three_nuisance_reprofile_coordinate'),
            initial_distances=_bound_distances(ini,lower,upper,bsrc+[isrc]),final_distances=_bound_distances(fin,lower,upper,bsrc+[fsrc]))
        pl=lower;pu=upper;conversion_reason=None
        if i<2:
            try:pl=math.exp(lower) if _finite(lower) else None;pu=math.exp(upper) if _finite(upper) else None
            except OverflowError:pl=None;pu=None;conversion_reason='recorded_log_bound_conversion_overflow'
        if not _finite(pl):pl=None
        if not _finite(pu):pu=None
        lower_reason=conversion_reason;upper_reason=conversion_reason
        if i<2 and pl==0 and _finite(lower):
            pl=None;lower_reason='recorded_log_lower_bound_conversion_underflow'
        if i<2 and pu==0 and _finite(upper):
            pu=None;upper_reason='recorded_log_upper_bound_conversion_underflow'
        pisrc=dict(path=baseline_pin['path'],sha256=baseline_pin['sha256'],pointer=baseline_pointer+'/shape/'+physical_name)
        pfsrc=dict(path=summary_pin['path'],sha256=summary_pin['sha256'],pointer=rp+'/final_shape/'+physical_name)
        pi=initial_shape.get(physical_name);pf=final_shape.get(physical_name)
        physical[physical_name]=dict(unit='model_pixels_not_calibrated_angular_size' if i<2 else 'dimensionless_native_rho',
            lower=_derived(pl,[bsrc[0]],lower_reason,scope='exp_of_recorded_log_bound' if i<2 else 'native_rho_bound',formula='exp(recorded_log_lower_bound)' if i<2 else 'identity(recorded_native_rho_lower_bound)'),upper=_derived(pu,[bsrc[1]],upper_reason,scope='exp_of_recorded_log_bound' if i<2 else 'native_rho_bound',formula='exp(recorded_log_upper_bound)' if i<2 else 'identity(recorded_native_rho_upper_bound)'),
            initial=_evidence(pi,baseline_pin,pisrc['pointer']),final=_evidence(pf,summary_pin,pfsrc['pointer']),
            initial_distances=_bound_distances(pi,pl,pu,[pisrc]+bsrc),final_distances=_bound_distances(pf,pl,pu,[pfsrc]+bsrc))
    tol={key:oe(key) for key in ('ftol','xtol','gtol')};opt=fields.get('optimality');gtol=options.get('gtol')
    comparison=bool(opt<=gtol) if _finite(opt) and _finite(gtol) and gtol>0 else None
    osources=[de('optimality')['source'],tol['gtol']['source']]
    gn=result.get('quadratic') or {};prerequisites=gn.get('prerequisites') or {};gp=_pointer(rp,'quadratic')
    historical={key:_evidence(prerequisites.get(key),summary_pin,gp+'/prerequisites/'+key,scope='historical_declaration_only') for key in PREREQUISITES}
    return dict(identity=identities,scope='fixed_centre_three_shape_nuisance_reprofile_not_original_full_fit',reference_source=dict(path=baseline_pin['path'],sha256=baseline_pin['sha256'],pointer=baseline_pointer),
        historical_prerequisites=historical,regular_interpretation_declared=_evidence(gn.get('regular_interpretation'),summary_pin,gp+'/regular_interpretation',scope='historical_declaration_only'),
        original_options=_evidence(options if options else None,summary_pin,op,scope='adapter_recorded_fixed_centre_reprofile_options_not_original_full_fit_options'),native_coordinates=native,physical_coordinates=physical,
        native_masks=dict(linear=re('linear_active_bounds'),nonlinear=re('nonlinear_active_bounds')),
        tolerances=tol,stopping={key:de(key) for key in ('status','message','success','optimality','nfev','njev')},
        original_shape=_evidence(baseline.get('shape'),baseline_pin,baseline_pointer+'/shape'),final_shape=re('final_shape'),
        original_coefficients=_evidence(baseline.get('coefficients'),baseline_pin,baseline_pointer+'/coefficients'),final_coefficients=re('final_coefficients'),
        Q_final=re('Q_final'),own_Qref=_evidence(baseline.get('weighted_rss'),baseline_pin,baseline_pointer+'/weighted_rss'),residual_calls=re('residual_calls'),
        optimality_at_most_recorded_gtol=_derived(comparison,osources,scope='recorded_fixed_centre_nuisance_scalar_comparison_not_centre_gradient_or_original_fit_stationarity',formula='recorded_nuisance_optimality <= recorded_nuisance_gtol'),
        stationarity=_not_established('fixed_centre_nuisance_success_termination_or_comparison_is_not_an_independent_stationarity_proof',osources),
        interior_regular_interpretation=_not_established('signed_distances_and_active_masks_do_not_establish_regular_interior_validity',[oe('bounds')['source'],re('nonlinear_active_bounds')['source']]),
        scientific_covariance_validity=_not_established('no_covariance_validity_established_by_this_audit',[dict(path=summary_pin['path'],sha256=summary_pin['sha256'],pointer=gp)]))


def _build_audit(summary,protocol,tracks,summary_pin,protocol_pin,tracks_pin):
    references=[];refpointers={}
    for role in ROLES:
        for group in (0,1):
            pointer='/source_problem_context/'+role+'/selection/source_cases/'+str(group);baseline=protocol['source_problem_context'][role]['selection']['source_cases'][group]
            refpointers[(role,group)]=pointer;references.append(dict(role=role,group_id=('parity_00','parity_01')[group],evidence=_audit_reference(baseline,protocol_pin,pointer)))
    cells=[];cell_index={}
    for index,row in enumerate(summary['cells']):
        baseline=protocol['source_problem_context'][row['role']]['selection']['source_cases'][row['group_index']]
        cells.append(_audit_cell(row,baseline,summary_pin,protocol_pin,'/cells/'+str(index),refpointers[(row['role'],row['group_index'])]));cell_index[row['cell_id']]=index
    track_index=[]
    for ti,track in enumerate(tracks['tracks']):
        links=[]
        for si,step in enumerate(track['steps']):
            for side in ('plus','minus'):
                cid=step[side]['cell_id'];links.append(dict(level=step['level'],side=side,audit_cell_pointer='/cells/'+str(cell_index[cid]),source=dict(path=tracks_pin['path'],sha256=tracks_pin['sha256'],pointer='/tracks/'+str(ti)+'/steps/'+str(si)+'/'+side+'/cell_id')))
        track_index.append(dict(track_id=_evidence(track['track_id'],tracks_pin,'/tracks/'+str(ti)+'/track_id'),nominal_positive_delta_pixels=_evidence(track['nominal_positive_delta_pixels'],tracks_pin,'/tracks/'+str(ti)+'/nominal_positive_delta_pixels'),cells=links))
    if len(cells)!=400 or len(references)!=4 or len(track_index)!=48:raise ValueError('Audit incomplet. / Incomplete audit.')
    return references,cells,track_index,copy.deepcopy(tracks['zeros'])


def _report(result):
    return '\n'.join(['# Audit des preuves / Evidence audit','',
        'Quatre références, 400 cellules et 48 suivis sont indexés.',
        'Four references, 400 cells and 48 tracks are indexed.',
        'Chaque valeur cite son fichier JSON, son SHA et son pointeur de champ.',
        'Each value cites its JSON file, SHA and field pointer.','',
        'documented : valeur sourcée, sans validation scientifique.',
        'documented: sourced value without scientific validation.',
        'not_established : la propriété scientifique n’est pas établie.',
        'not_established: the scientific property is not established.',
        'unknown : une valeur ou un critère manque dans les preuves.',
        'unknown: a value or criterion is missing from the evidence.',
        'Aucun état ne valide une covariance. / No state validates a covariance.','',
        'Les déclarations historiques met restent séparées des preuves.',
        'Historical met declarations remain separate from evidence.',
        'Les distances signées utilisent les bornes enregistrées dans les options de l’adaptateur.',
        'Signed distances use the bounds recorded in adapter options.',
        'Les bornes des largeurs sont converties par exp depuis les coordonnées log.',
        'Width bounds are converted with exp from log coordinates.',
        'rho conserve ses bornes natives. / rho retains its native bounds.',
        'Aucun seuil de proximité ou test d’admission nouveau.',
        'No new proximity threshold or admission test.',
        'Optimalité et gtol sont comparés comme nombres enregistrés, sans nouveau gradient.',
        'Optimality and gtol are compared as recorded numbers, without a new gradient.',
        'success ou un arrêt ftol ne prouve pas une stationnarité.',
        'success or an ftol stop does not prove stationarity.',
        'Les diagnostics des nuisances à centre fixé ne prouvent pas la stationnarité du centre ou du fit original.',
        'Fixed-centre nuisance diagnostics do not prove centre or original-fit stationarity.',
        'Les masques originaux restent séparés, sans ordre de paramètres inventé.',
        'Original masks remain separate without an invented parameter order.',
        'Les bornes de reprofil ne documentent pas les options complètes du fit original.',
        'Reprofile bounds do not document the full original-fit options.',
        'Les largeurs physiques restent des paramètres du modèle en pixels, sans taille céleste calibrée.',
        'Physical widths remain model parameters in pixels without calibrated celestial size.',
        'Les matrices sont copiées, jamais recalculées ou inversées.',
        'Matrices are copied, never recomputed or inverted.',
        'Aucune référence, décision, covariance ou zéro n’est corrigé.',
        'No reference, decision, covariance or zero is corrected.'])+'\n'


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)


def _publish(out,result,integrity):
    try:
        integrity();result.update(complete=True,products_valid=True,exit_code=0,completion_scope='through_final_integrity_check_only')
        _write(out/'audit.json',result);integrity();_write(out/'report.md',_report(result));integrity()
    except Exception as exc:
        result.update(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc))
        if (out/'audit.json').exists():
            with (out/'audit.json').open('w',encoding='utf-8') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False)
        if not (out/'failure.json').exists():_write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc)))
        raise


def analyze(summary_path,*,expected_summary_sha,protocol_path,expected_protocol_sha,authorization_path,expected_authorization_sha,asymmetry_path,expected_asymmetry_sha,tracks_path,expected_tracks_sha,output):
    """FR : Valider la filiation, puis indexer les preuves sans qualifier.
    EN: Verify lineage, then index evidence without scientific qualification.
    """
    _READ_PINS.clear();source=Path(__file__).absolute();source_sha=_source_hash(source)
    summary,sp,sd=_load_verified(summary_path,expected_summary_sha);protocol,pp,pd=_load_verified(protocol_path,expected_protocol_sha)
    authorization,apin=_load_authorization(authorization_path,expected_authorization_sha,protocol,pd);_validate_bundle(summary,protocol,authorization,pd,apin)
    asymmetry,_,ad=_load_verified(asymmetry_path,expected_asymmetry_sha);_validate_asymmetry(asymmetry,summary,protocol,sd,pd,apin)
    tracks,tp,td=_load_verified(tracks_path,expected_tracks_sha);_validate_tracks(tracks,summary,protocol,asymmetry,sd,pd,ad,apin)
    def pin(path,digest):return dict(path=path.relative_to(BASE).as_posix(),sha256=digest)
    references,cells,index,zeros=_build_audit(summary,protocol,tracks,pin(sp,sd),pin(pp,pd),pin(tp,td))
    out=_safe(output,json_only=False)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    result=dict(schema='gar-uncertainty-evidence-audit-1',input_kind=protocol['input_kind'],source_sha256=source_sha,
        input_summary_sha256=sd,input_protocol_sha256=pd,input_asymmetry_sha256=ad,input_tracks_sha256=td,authorization_pin=apin,
        input_JSON_pins=[dict(path=Path(p).relative_to(BASE).as_posix(),sha256=h) for p,h in _READ_PINS.items()],
        counts=dict(references=4,cells=400,nonzero_cells=384,zeros=16,tracks=48),references=references,cells=cells,track_index=index,zeros=zeros,
        covariance_validated=False,new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,new_covariance_computed=False,
        historical_decisions_changed=False,zero_costs_subtracted=False,costs_recentered=False,slope_fitted=False,best_direction_selected=False,
        locality_threshold_fitted=False,proximity_threshold_fitted=False,physical_cause_inferred=False,gradient_measured=False,instrumental_precision_qualified=False)
    def integrity():
        if _source_hash(source)!=source_sha:raise ValueError('Source modifiée. / Source changed.')
        for path,digest in _READ_PINS.items():
            if _hash(_safe(path))!=digest:raise ValueError('Entrée modifiée. / Input changed.')
    _publish(out,result,integrity);return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('command',choices=('analyze',));parser.add_argument('summary',type=Path)
    parser.add_argument('--expected-summary-sha',required=True);parser.add_argument('--protocol',type=Path,required=True);parser.add_argument('--expected-protocol-sha',required=True)
    parser.add_argument('--authorization',type=Path,required=True);parser.add_argument('--expected-authorization-sha',required=True);parser.add_argument('--asymmetry',type=Path,required=True);parser.add_argument('--expected-asymmetry-sha',required=True);parser.add_argument('--tracks',type=Path,required=True);parser.add_argument('--expected-tracks-sha',required=True);parser.add_argument('--output',type=Path,required=True)
    try:
        a=parser.parse_args(argv);analyze(a.summary,expected_summary_sha=a.expected_summary_sha,protocol_path=a.protocol,expected_protocol_sha=a.expected_protocol_sha,authorization_path=a.authorization,expected_authorization_sha=a.expected_authorization_sha,asymmetry_path=a.asymmetry,expected_asymmetry_sha=a.expected_asymmetry_sha,tracks_path=a.tracks,expected_tracks_sha=a.expected_tracks_sha,output=a.output);return 0
    except Exception as exc:
        print('Audit interrompu / Audit interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
