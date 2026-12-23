# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Steve Prud'Homme
# GNU GPL version 3 or later; WITHOUT ANY WARRANTY. See COPYING.
"""FR : Préparer des déplacements réduits depuis les preuves JSON, sans essai.
EN: Prepare smaller displacements from JSON evidence without running a trial.
No historical driver, image reader or numerical package is imported.
"""
import argparse
import copy
import hashlib
import html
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
_READ_PINS={}

# FR : Contrôles repris du lecteur S23 gelé ; aucune importation de ce lecteur.
# EN: Checks retained from the frozen S23 reader; that reader is never imported.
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

def _validate_bundle(plan,comparison,plan_sha):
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
    before=set(_READ_PINS);bundle=_validate_bundle(plan,comparison,document['input_plan_sha256'])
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


def _report(result):
    lines=['# Protocole de petits déplacements / Small-displacement protocol','',
        'Préparation seulement : aucun nouvel essai exécuté. / Preparation only: no new trial executed.',
        'Cette commande n’autorise pas le futur essai. / This command does not authorize the future trial.','',
        '400 propositions : 16 zéros et 384 non-zéros. / 400 proposals: 16 zeros and 384 nonzeros.',
        '292 clés distinctes et 108 répétitions. / 292 distinct keys and 108 repetitions.',
        'Chaque clé contient le rôle, le groupe et le décalage. / Each key contains the role, group and offset.',
        'Il ne s’agit pas de positions célestes observées. / These are not observed celestial positions.',
        'Les répétitions ne sont pas des observations indépendantes. / Repetitions are not independent observations.','',
        '| Niveau / Level | Facteur / Factor | Pas natif / Native step (px) | États / States |',
        '|---|---:|---:|---:|']
    for level,factor in enumerate(FACTORS):lines.append('| '+str(level+1)+' | '+str(factor)+' | '+str(.25*factor)+' | 100 |')
    lines+=['',
        'Chaque décalage S22 est multiplié par le facteur annoncé. / Each S22 offset is multiplied by its declared factor.',
        'Les distances héritées sont multipliées par ce facteur. / Inherited distances are multiplied by this factor.',
        'La prévision GN est multipliée par son carré. / The GN preview is multiplied by its square.',
        'Une prévision est une opération algébrique, pas une mesure. / A preview is algebra, not a measurement.',
        'Les valeurs observées et leurs rapports restent inconnus : not_executed.',
        'Observed values and their ratios stay unknown: not_executed.',
        'Les autres inconnues gardent une raison ; elles ne deviennent pas des zéros.',
        'Other unknowns retain a reason; they never become zeros.',
        'La norme divisée par les largeurs ne corrige pas rho. / The width-relative norm does not correct rho.',
        'La distance formelle ne valide aucune précision instrumentale. / Formal distance validates no instrumental precision.','',
        '## Contrat futur, sans autorisation / Future contract, without authorization','',
        'Chaque cellule repartirait des nuisances historiques originales. / Each cell would restart from original historical nuisance values.',
        'Les résidus S16, l’adaptateur rho S19, TRF/BVLS et leurs paramètres resteraient inchangés.',
        'S16 residuals, the S19 rho adapter, TRF/BVLS and their parameters would remain unchanged.',
        'Chaque niveau et rôle aurait deux zéros, puis 48 cellules après réussite des deux contrôles.',
        'Each level and role would have two zeros, then 48 cells after both checks pass.',
        'Le repère bilatéral serait 1e-6, égalité incluse. / The bilateral reference would be 1e-6, including equality.',
        'Une hausse ou baisse hors repère bloquerait la suite. / An increase or decrease beyond that reference would block continuation.',
        'Le plafond serait 400 ajustements et 16 décodages natifs. / The ceiling would be 400 fits and 16 native decodes.',
        'Un nouveau mandat et un exécuteur distinct seraient nécessaires. / A new mandate and a separate executor would be required.','',
        'Les centres, fonds, poids, masques, bornes et décisions restent propres à chaque problème.',
        'Centres, backgrounds, weights, masks, bounds and decisions remain specific to each problem.',
        'Aucun seuil, corrélation, meilleure cellule ou domaine quadratique n’est fixé.',
        'No threshold, correlation, best cell or quadratic domain is established.',
        'Aucune cause des refus ni covariance correcte n’est démontrée. / No refusal cause or correct covariance is established.']
    return '\n'.join(lines)+'\n'


def _svg(result):
    """FR : Montrer les quatre grilles natives sans résultat présumé.
    EN: Show the four native grids without a presumed result.
    """
    colors=('#005a9c','#276843','#9b3b00','#6c318a');shapes=('circle','square','diamond','triangle')
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="700" viewBox="0 0 1100 700" role="img" aria-labelledby="title desc">',
        '<title id="title">Quatre grilles proposées / Four proposed grids</title>',
        '<desc id="desc">Quatre panneaux montrent les mêmes 25 décalages réduits, répétés pour chaque rôle et groupe. Couleur et forme distinguent les niveaux. Les coordonnées sont en pixels natifs. Aucun point n’a été mesuré. / Four panels show the same 25 reduced offsets, repeated for each role and group. Color and shape distinguish levels. Coordinates are in native pixels. No point has been measured.</desc>',
        '<rect width="1100" height="700" fill="white"/><g font-family="sans-serif" fill="#17212b">',
        '<text x="25" y="30" font-size="20">Préparer, sans exécuter / Prepare, without execution</text>']
    for level,factor in enumerate(FACTORS):
        left=65+(level%2)*540;top=95+(level//2)*300;size=220;centre_x=left+size/2;centre_y=top+size/2
        parts.append('<text x="'+str(left)+'" y="'+str(top-20)+'" font-size="16">L'+str(level+1)+' ; facteur / factor '+str(factor)+' ; pas / step '+str(.25*factor)+' px</text>')
        parts.append('<path d="M '+str(left)+' '+str(centre_y)+' H '+str(left+size)+' M '+str(centre_x)+' '+str(top)+' V '+str(top+size)+'" stroke="#767676" fill="none"/>')
        # FR : Échelle commune entre panneaux ; le cadre ne suit pas les points.
        # EN: Panels share a scale; the frame does not follow the points.
        for dx in GRID:
            for dy in GRID:
                x=centre_x+dx*factor/.25*size/2;y=centre_y-dy*factor/.25*size/2
                kind=shapes[level];label='L'+str(level+1)+' dx='+str(dx*factor)+' dy='+str(dy*factor)+' px ; non exécuté / not executed'
                if kind=='circle':tag='circle';element='<circle cx="'+str(x)+'" cy="'+str(y)+'" r="4"'
                elif kind=='square':tag='rect';element='<rect x="'+str(x-4)+'" y="'+str(y-4)+'" width="8" height="8"'
                else:
                    tag='polygon';pts=[(x,y-5),(x+5,y+5),(x-5,y+5)] if kind=='triangle' else [(x,y-5),(x+5,y),(x,y+5),(x-5,y)]
                    element='<polygon points="'+' '.join(str(a)+','+str(b) for a,b in pts)+'"'
                parts.append(element+' fill="'+colors[level]+'" stroke="#17212b"><title>'+html.escape(label)+'</title></'+tag+'>')
        parts.append('<text x="'+str(left)+'" y="'+str(top+242)+'" font-size="14">25 positions × 4 problèmes / problems</text>')
        parts.append('<text x="'+str(left)+'" y="'+str(top+261)+'" font-size="13">'+shapes[level]+' ; axes : ±0.25 px</text>')
    parts.append('<text x="25" y="680" font-size="14">400 propositions ; 292 clés distinctes / distinct keys ; 108 répétitions / repetitions ; aucune mesure / no measurement</text>')
    return '\n'.join(parts+['</g></svg>'])


def _write(path,value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        if isinstance(value,dict):json.dump(value,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        else:stream.write(value)


def _publish(out,result,integrity):
    """FR : Invalider toute publication dont le contrôle tardif échoue.
    EN: Invalidate any publication whose late integrity check fails.
    """
    out=Path(out)
    try:
        integrity();result.update(complete=True,products_valid=True,exit_code=0,completion_scope='through_final_integrity_check_only')
        _write(out/'protocol.json',result);integrity()
        _write(out/'report.md',_report(result));integrity()
        _write(out/'grids.svg',_svg(result));integrity()
    except Exception as exc:
        result.update(complete=False,products_valid=False,exit_code=2,integrity_error=type(exc).__name__+': '+str(exc))
        if (out/'protocol.json').is_file():
            with (out/'protocol.json').open('w',encoding='utf-8',newline='\n') as stream:json.dump(result,stream,ensure_ascii=False,indent=2,allow_nan=False);stream.write('\n')
        if not (out/'failure.json').exists():_write(out/'failure.json',dict(complete=False,products_valid=False,exit_code=2,error=type(exc).__name__+': '+str(exc)))
        raise


def prepare(analysis_path,*,expected_analysis_sha,output):
    """FR : Vérifier les preuves et publier seulement un protocole.
    EN: Verify evidence and publish only a protocol.
    """
    _READ_PINS.clear();source=Path(__file__).absolute();source_sha=_source_hash(source)
    s23_source=ROOT/'examples/describe_stellar_locality.py'
    if _source_hash(s23_source)!=S23_SOURCE_SHA:raise ValueError('Source S23 modifiée. / S23 source changed.')
    analysis,path,digest=_load_verified(analysis_path,expected_analysis_sha);bundle=_validate_analysis(analysis)
    result=dict(schema='gar-small-displacement-protocol-1',input_kind=analysis['input_kind'],source_sha256=source_sha,
        S23_source_sha256=S23_SOURCE_SHA,input_analysis_sha256=digest,
        input_JSON_pins=[dict(path=Path(p).relative_to(BASE).as_posix(),sha256=h) for p,h in _READ_PINS.items()],
        source_problem_context=copy.deepcopy(bundle['plan']['roles']),source_manifest=copy.deepcopy(bundle['plan']['manifest']),
        factors=list(FACTORS),proposals=_proposals(bundle['states']),
        counts=dict(proposals=400,zero=16,nonzero=384,unique_positions=292,repeated_positions=108),
        execution_authorized=False,new_fits=0,new_pixel_decodes=0,new_PRF_calls=0,new_gradient_calls=0,
        new_covariance_computed=False,historical_decisions_changed=False,locality_threshold_fitted=False,
        correlation_fitted=False,best_position_selected=False,physical_cause_inferred=False,instrumental_precision_qualified=False,
        future_contract=dict(execution_authorized=False,separate_mandate_and_executor_required=True,maximum_new_fits=400,maximum_native_decodes=16,
            phases_per_level_and_role=['two_bilateral_zeros','48_nonzero_cells_after_both_pass'],zero_reference=1e-6,zero_equality_included=True,
            stop_on_increase_or_decrease_outside_reference=True,start_each_cell_from_original_historical_nuisance=True,
            residual='S16 unchanged',rho_adapter='S19 unchanged',solver='TRF/BVLS unchanged',parameters='historical tolerances, bounds and budgets unchanged',
            no_retuning_no_alternate_witness_no_scientific_retry=True))
    out=_safe(output,json_only=False)
    if out.exists():raise ValueError('Dossier neuf requis. / Fresh directory required.')
    out.mkdir(parents=True)
    def integrity():
        if _source_hash(source)!=source_sha or _source_hash(s23_source)!=S23_SOURCE_SHA:raise ValueError('Source modifiée. / Source changed.')
        for p,h in _READ_PINS.items():
            if _hash(_safe(p))!=h:raise ValueError('Entrée modifiée. / Input changed.')
    _publish(out,result,integrity);return result


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__);commands=parser.add_subparsers(dest='command',required=True)
    child=commands.add_parser('prepare');child.add_argument('analysis',type=Path);child.add_argument('--expected-analysis-sha',required=True);child.add_argument('--output',type=Path,required=True)
    try:
        args=parser.parse_args(argv);prepare(args.analysis,expected_analysis_sha=args.expected_analysis_sha,output=args.output);return 0
    except Exception as exc:
        print('Préparation interrompue / Preparation interrupted: '+type(exc).__name__+': '+str(exc),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
